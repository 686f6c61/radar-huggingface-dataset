# hypermnesic/Qwen3-4B-TS2

## Resumen

Qwen3-4B-TS2 es un checkpoint derivado de Qwen/Qwen3-4B publicado por el usuario hypermnesic en Hugging Face, que aplica una técnica propia denominada "Toposynthesis" (TS²). Esta técnica actúa como una cuarta vía de reducción de modelos, junto a la poda clásica, la cuantización y la destilación: elimina físicamente un 30 % de las unidades MLP de cada capa (se conservan 6.810 de 9.728 unidades por capa en las 36 capas del modelo base), generando un checkpoint independiente en safetensors.

El modelo resuelve la reducción de huella sin depender de formatos cuantizados de bajo nivel: el checkpoint pesa 6.144,4 MB en disco y puede combinarse a posteriori con cuantización INT8, INT4 o GGUF. Está orientado a ejecución local ("local-first") y a despliegues compactos de generación de texto.

La relevancia actual reside en la validación de la técnica: el autor reporta que, con el mismo presupuesto de eliminación, TS² preserva un NLL de 3,8003 frente a 12,9381 de la poda por magnitud (la referencia completa es 3,2775). El modelo se publica bajo licencia Apache 2.0 con pesos en safetensors, compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base Qwen/Qwen3-4B), sin detalles adicionales disponibles |
| Parametros totales | 3.215.699.456 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Sin cuantizacion nativa; combinable con INT8, INT4 y GGUF segun el autor |
| Idiomas soportados | Frances e ingles (segun metadatos de la model card); residuo del modelo base no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6.144,4 MB en disco; peso completo del repo 6,4 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3-4B, con 36 capas y 9.728 unidades MLP por capa. La intervencion de Toposynthesis (TS²) elimina fisicamente un 30 % de las unidades MLP (6.810 conservadas de 9.728 por capa) y exporta un checkpoint safetensors independiente. No se especifica el criterio exacto de seleccion de las unidades conservadas ni si se realiza una fase de recuperacion o reconstruccion de pesos tras la eliminacion.

No hay informacion en la material proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el ajuste implica RLHF, DPO u otra fase de alineamiento. La model card indique que los pesos derivan del checkpoint Qwen/Qwen3-4B (Apache 2.0, pesos modificados) y que la evaluacion se realizao sin post-entrenamiento adicional.

## Capacidades

- Generacion de texto en conversacion multi-turno, gestionada por la libreria transformers mediante el pipeline text-generation.
- Razonamiento y tareas de comprension evaluadas en zero-shot (arc_challenge, hellaswag, winogrande).
- Capacidad multilingue limitada a frances e ingles segun los metadatos de la model card.
- Soporte de ejecucion local y despliegue en entornos compactos ("local-first").
- Compatible con text-generation-inference y endpoints compatibles, segun las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue local en portatil o equipos de usuario final: el checkpoint de 6,1 GB en BF16 puede cargarse con transformers en una GPU consumer de VRAM ≥ 6,3 GB y combinarse con GGUF INT4 para reducir requisitos adicionales.
- Generacion conversacional en frances e ingles: el modelo conserva la entrada en ambos idiomas y sirve para asistentes de chat offline sin llamadas a API externas.
- Investigacion sobre reduccion de modelos: el checkpoint sirve como caso de estudio reproducible de una cuarta via de compresion (eliminacion estructurada de unidades MLP) frente a poda por magnitud y cuantizacion.
- Pipelines de prototipado rapido en entornos con presupuesto de memoria ajustado: el checkpoint reducido permite iterar sin recurrir a cuantizacion y, aun asi, combinarse con INT8/INT4 cuando se necesita aun menos VRAM.
- Evaluacion de robustez de tecnicas de compresion en tareas de razonamiento zero-shot, usando la bateria arc_challenge/hellaswag/winogrande con lm-eval como banco de prueba.
- Despliegue de servicios de autocompletado o generacion de texto en pipelines de text-generation-inference, aprovechando la compatibilidad declarada con endpoints.

## Benchmarks y rendimiento

Loss de validacion con presupuesto equivalente (30 % de unidades MLP eliminadas, conjunto held-out):

| Variante | NLL de referencia completa | NLL con poda por magnitud | NLL con TS² | Tamano de exportacion | VRAM asignada pico |
|---|---:|---:|---:|---:|---:|
| Qwen3-4B-TS2 | 3,2775 | 12,9381 | 3,8003 | 6.144,4 MB | 6,27 GB |

Evaluacion zero-shot con lm-eval (BF16, seed=0, use_kernels=False, batch_size=8 en cuda:0, limite de 200 items por tarea, sin ajuste posterior):

| Tarea (0-shot, n=200) | Metrica | Qwen/Qwen3-4B | Qwen3-4B-TS2 |
|---|---|---:|---:|
| arc_challenge | acc_norm | 0,540 (±0,0353) | 0,370 (±0,0342) |
| hellaswag | acc_norm | 0,580 (±0,0350) | 0,485 (±0,0354) |
| winogrande | acc | 0,645 (±0,0339) | 0,585 (±0,0349) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: 6,27 GB asignados como pico con 512 tokens de prompt y 128 de generacion, segun el autor.
- Tamano del checkpoint en disco: 6.144,4 MB en safetensors (repo completo: 6,4 GB).
- GPU recomendadas: cualquier GPU con ≥ 6,3 GB de VRAM en BF16; con cuantizacion INT8 o INT4 el requisito se reduce y puede ejecutarse en GPUs consumer de 8 GB o menos, aunque no se especifican cifras concretas.
- Cabe en GPU consumer: si, en BF16 cabe en RTX 4090, RTX 4080, RTX 4070 Ti, RTX 3090 y tarjetas de 8 GB o mas; con cuantizacion puede caber en tarjetas de 6-8 GB.
- Opciones de despliegue: transformers, text-generation-inference, llama.cpp (via GGUF), Ollama (via GGUF); no se documenta soporte de vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Comentarios |
|---|---:|---|---|---|
| Qwen3-4B-TS2 (este) | 3.215.699.456 | No disponible | Apache 2.0 | 30 % de unidades MLP eliminadas; NLL 3,8003 en held-out |
| Qwen/Qwen3-4B (base) | No disponible en la informacion | No disponible | Apache 2.0 | Referencia completa; NLL 3,2775; acc_norm 0,540 en arc_challenge |
| Alternativas de mismo tamano (p. ej., familias Llama 3.2 3B, Gemma 2 2B, Phi-3 Mini) | No disponible | No disponible | No disponible | No se aportan datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Caida significativa de rendimiento frente al modelo base: la diferencia es de 0,170 puntos en arc_challenge, 0,095 en hellaswag y 0,060 en winogrande (metricas acc_norm/acc, n=200). No se recomienda como sustituto directo del Qwen3-4B completo.
- El autor no detalla el criterio de seleccion de las unidades MLP eliminadas, lo que dificulta reproducir la tecnica o auditar el checkpoint.
- Sesgos: no se documentan, pero el modelo hereda los sesgos del checkpoint base Qwen3-4B.
- Riesgo de alucinacion: no se ha evaluado de forma especifica; los datos de NLL y de tareas de razonamiento no permiten cuantificarlo.
- Cobertura de idiomas limitada a frances e ingles segun la model card; el comportamiento en castellano u otros idiomas no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero se declara expresamente que los pesos son modificados respecto a Qwen/Qwen3-4B; conviene revisar las condiciones de la licencia base al redistribuir.
- La evaluacion fila a fila se realizao con lm-eval en un subconjunto de 200 items por tarea; los intervalos de confianza son amplios (±0,034 a 0,035) y los resultados no deben interpretarse como definitivos.
- El modelo tiene 59 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- No se documenta soporte de tool calling, agentes ni modo thinking; no se recomienda para flujos que dependan de esos mecanismos.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-4B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Sitio del autor: https://hypermnesic.ai
