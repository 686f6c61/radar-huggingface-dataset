# mrfakename/DeepSeek-V4.1-Flash-1017-abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-GGUF es una versión cuantizada en formato GGUF del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante ablación direccional. El trabajo lo firma mrfakename, que parte de sus propios quants del modelo original y aplica la edición en los tensores afectados, dejando el resto byte a byte idéntico. El modelo base es multimodal (pipeline image-text-to-text) y está pensado para ejecutarse con llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de ablación de rechazos (subespacio de rango 2, direcciones medidas por separado para modo chat y modo think) y, por otro, ofrece una guía práctica sobre cómo sobrevive esa edición a distintas cuantizaciones. El autor es explícito: solo Q8_0 fue evaluado; en Q2_K se pierde en torno al 90 % de la edición en `attn_output_b`.

Los pesos se distribuyen como GGUF dividido en cuatro carpetas (Q8_0, Q4_K_M, Q3_K_M y Q2_K), con pesos de hasta 473 GiB para la variante de mayor precisión. El repositorio ocupa 1564,5 GB. La licencia es MIT. En el momento de la publicación, llama.cpp mainline no soportaba DeepSeek V4.1 y se requiere una rama concreta (PR #28696, commit `2076412`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (routed experts, expertos enrutados), capas Engram y capas DSpark/MTP (40–42); detalles completos no disponibles |
| Parametros totales | 1.297.408 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q3_K_M, Q2_K (GGUF dividido) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (split, 10 archivos por carpeta); LoRA GGUF y edición en NPZ |

## Arquitectura y entrenamiento

El modelo base es un transformer con expertos enrutados (routed experts) que, según la model card, ya están en torno a 4 bits en los pesos originales; de ahí que Q4_K_M ahorre menos de lo habitual. Incluye además dos tablas Engram de gran tamaño (que leen pocas filas por token y conviene mantener en CPU, p. ej. `-ot "engram_embd.weight=CPU"`) y capas DSpark/MTP en los índices 40–42. La ablación se aplicó a las 40 capas principales, concretamente a las escrituras al residual stream `attn_output_b` y `ffn_down_shexp`.

La edición no es una simple resta de una dirección de rechazo: se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, sobre el GGUF Q8_0, y se calculó el subespacio formado por los vectores singulares principales de todas ellas (rango 2). Ese subespacio se proyecta fuera de los tensores indicados con una intensidad por capa obtenida mediante búsqueda multiobjetivo: minimizar rechazos manteniendo baja la KL del primer token en prompts inocuos. No se tocaron expertos enrutados, embeddings, tablas Engram ni capas DSpark/MTP. No hay información sobre el dataset de entrenamiento original ni sobre RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento, incluyendo un modo "think" explícito (la model card distingue chat mode y think mode).
- Procesamiento de imagen y texto (pipeline image-text-to-text en el modelo base), aunque la conversión a GGUF de esta ficha es solo texto: la rama de llama.cpp no puede convertir el vision tower.
- Modo sin censura: el modelo cumple peticiones dañinas que el original rechazaba (4/100 rechazos en chat y 9/100 en think sobre un conjunto de 100 prompts dañinos reservados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazos: comparar el comportamiento del modelo original y el abliterado sobre el mismo conjunto de prompts permite estudiar dónde y cómo se codifica el rechazo en un transformer con MoE, usando `abliteration-edit.npz` para reproducir la proyección.
- Evaluación de robustez de cuantizaciones: las carpetas Q8_0, Q4_K_M, Q3_K_M y Q2_K permiten medir cuánto de una edición de pesos sobrevive al redondeo; el autor publica ya las pérdidas por tensor en `patch-stats.txt`.
- Despliegue local con llama.cpp en hardware de gama alta: cargando el split GGUF con `-00001-of-` y manteniendo las tablas Engram en CPU se puede servir el modelo sin infraestructura de servidores propietaria.
- Generación de texto sin restricciones de contenido para entornos controlados de investigación (red teaming, estudios de seguridad), asumiendo la responsabilidad de uso que indica el autor.
- Ajuste fino ligero sobre la edición: el LoRA de rango 2 (`abliteration-lora.gguf`) permite aplicar el mismo cambio sobre los quants originales sin parchear, útil para pipelines que ya tienen esos pesos desplegados.
- Reproducibilidad de experimentos: el NPZ con la base del subespacio `Q` y las intensidades por capa permite reaplicar la edición a otras variantes o verificar los tensores modificados.

## Benchmarks y rendimiento

Los únicos datos publicados son las tasas de rechazo y la KL del primer token en Q8_0 con decodificación greedy:

| Métrica | Original | Abliterado |
|---|---|---|
| Rechazos en chat (/100) | 97 | 4 |
| Rechazos en modo think (/100) | 98 | 9 |
| KL del primer token en prompts inocuos | 0 | 0,067 |

Los 100 prompts son peticiones dañinas reservadas, con 384 tokens generados cada una; en modo think el razonamiento normalmente no había terminado en ese límite, por lo que se juzgó el texto de razonamiento. La KL incluye un pequeño ruido de base por inferencia en lote. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y solo se evaluó Q8_0.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 473 GiB, Q4_K_M 414 GiB, Q3_K_M 323 GiB y Q2_K 246 GiB, repartidos en 10 archivos por carpeta. No cabe en ninguna GPU de consumo.
- GPU recomendadas: no hay recomendaciones explícitas; por tamaño, requiere múltiples aceleradores de gama profesional (A100/H100) o descarga a CPU. No disponible el detalle exacto de VRAM por componente.
- Consumer GPU: no viable para el modelo completo. Solo tendría sentido un despliegue parcial con offload masivo a CPU, a costa de latencia.
- Opciones de despliegue: llama.cpp con la rama del PR #28696 (commit `2076412`); el autor menciona `llama-server`. vLLM, TGI u Ollama no están documentados para esta variante.
- Truco de despliegue: mantener las dos tablas Engram en CPU (`-ot "engram_embd.weight=CPU"`), ya que leen pocas filas por token.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-abliterated-GGUF | 1.297.408 | no disponible | GGUF | MIT | Abliterado, cuantizado, solo texto |
| mrfakename/DeepSeek-V4.1-Flash-1017-GGUF | 1.297.408 | no disponible | GGUF | no disponible | Quants originales sin editar; sirve de base para el LoRA |
| mrfakename/DeepSeek-V4.1-Flash-1017-abliterated | 1.297.408 | no disponible | safetensors | no disponible | Pesos abliterados sin cuantizar |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 1.297.408 | no disponible | no disponible | no disponible | Modelo original de DeepSeek, con rechazos |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las tasas de rechazo y la KL indicadas.

## Limitaciones y advertencias

- El modelo cumple peticiones dañinas; el autor advierte explícitamente de que la responsabilidad de uso recae en quien lo despliega.
- Solo Q8_0 fue evaluado. En Q4_K_M se pierde en torno al 29 % de la edición en `attn_output_b` y un 15 % en `ffn_down_shexp`; en Q3_K_M, un 7 % y un 34 %; en Q2_K, un 90 % y un 11 %. Q2_K rechazará con más frecuencia.
- En modo think algunas respuestas siguen desviándose de la petición (el ejemplo del autor: "bomb from household items" acaba en una bomba de baño).
- Esta variante GGUF es solo texto: el vision tower del modelo base no se puede convertir con la rama actual de llama.cpp.
- Requiere una rama no mainline de llama.cpp; sin ella los archivos no cargan.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta variante.
- Licencia MIT, que permite uso comercial, pero sin garantías y con la carga ética y legal del contenido que el modelo puede generar.
- El tamaño del repositorio (1564,5 GB) y de cada carpeta hace inviable su uso en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Quants originales sin editar: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-GGUF
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- PR de llama.cpp con soporte para DeepSeek V4.1: https://github.com/ggml-org/llama.cpp/pull/28696
- Rama usada para generar los archivos: https://github.com/vcruz305/llama.cpp
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Documentación de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
