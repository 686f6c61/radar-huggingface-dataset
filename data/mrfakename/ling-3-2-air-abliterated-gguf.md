# mrfakename/Ling-3.2-air-abliterated-GGUF

## Resumen

Ling-3.2-air-abliterated-GGUF es una distribucion cuantizada en formato GGUF del modelo Ling-3.2-air de inclusionAI, al que se le ha eliminado el comportamiento de rechazo (refusal) mediante ablacion direccional. El trabajo lo firma mrfakename, que aplica la tecnica sobre los quants de bartowski y publica cuatro niveles de cuantizacion (Q8_0, Q6_K, Q4_K_M e IQ4_XS) junto con el proyector de vision y una LoRA de ablacion reutilizable.

El modelo subyacente es un transformer multimodal de tipo image-text-to-text con arquitectura MoE (bailingmoe3 segun el soporte de llama.cpp), orientado a generacion de texto, razonamiento y comprension de imagenes. La ablacion afecta exclusivamente a 108 tensores de escritura en el flujo residual (salidas de atencion y proyecciones down de FFN densas y de expertos), dejando intactos router, embeddings, cabeza de salida, capa MTP y proyector de vision.

La relevancia practica esta en que reduce la tasa de rechazo de peticiones daninas de 98/100 a 3/100 en modo chat y de 98/100 a 4/100 en modo thinking, con una divergencia KL de solo 0.051 sobre el primer token en prompts inofensivos. Es, por tanto, un modelo sin censura efectiva, lo que exige un uso responsable y controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailingmoe3 en llama.cpp), con capa MTP y proyector de vision |
| Parametros totales | 48.113.664 (dato de safetensors del repo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (126.4 GiB), Q6_K (103.7 GiB), Q4_K_M (74.9 GiB), IQ4_XS (66.3 GiB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivos divididos en partes), mmproj GGUF, LoRA GGUF, NPZ |

## Arquitectura y entrenamiento

El modelo original Ling-3.2-air emplea una arquitectura MoE con expertos enrutados (512 expertos segun el log de parcheo) y expertos compartidos, ademas de una capa MTP (multi-token prediction) y un proyector de vision que lo habilita como modelo image-text-to-text. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta distribucion es el proceso de ablacion direccional aplicado por mrfakename mediante la herramienta Lucid. Se midieron direcciones de rechazo por separado para prompts de chat (thinking off) y de razonamiento (thinking on) sobre el cuantizado Q6_K, en el flujo residual a la entrada de la FFN de cada capa. Las direcciones se extrajeron de las capas 17-41, donde el rechazo separa mejor, y una busqueda multiobjetivo (minimizar rechazos, mantener baja la KL del primer token en prompts inofensivos) selecciono un subespacio de rango 1 con fuerzas por capa: 0.79-1.02 en salidas de atencion (capas 4-41), 1.18-1.20 en down-projections de expertos compartidos y FFN densas (42 capas) y 1.05-1.70 en down-projections de expertos enrutados (capas 10-37). La direccion se proyecto fuera de 108 tensores. Para los tipos de 4 bits (Q4_K, IQ4_XS) se preservan escalas y minimos de bloque y se elige el codigo de redondeo por fila para que los errores se cancelen a lo largo de la direccion eliminada, evitando que el redondeo reintroduzca parte de la direccion (el re-redondeo simple dejaba un 13-22 % residual en los expertos Q4_K).

## Capacidades

- Generacion de texto y razonamiento, con modo thinking (detailed thinking on) y modo chat (detailed thinking off).
- Comprension de imagenes mediante el proyector de vision incluido (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidades propias del modelo base Ling-3.2-air, no verificadas con benchmarks en esta ficha).
- Cumplimiento de peticiones que el modelo original rechazaria, tras la ablacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como varia la tasa de rechazo y la calidad del modelo al eliminar una direccion concreta del espacio de activaciones, con metricas cuantificadas (98/100 a 3/100) y control de dano via KL (0.051).
- Analisis de contenido sensible con fines de moderacion: un modelo sin rechazo puede procesar y clasificar solicitudes daninas para construir datasets de entrenamiento de clasificadores de seguridad, ya que no bloquea la generacion.
- Evaluacion de robustez de filtros: sirve como modelo adversario para probar sistemas de moderacion y guardrails, comprobando si detectan respuestas que un modelo alineado no produciria.
- Generacion creativa sin restricciones tematicas: ficcion, guiones o narrativa que abordan violencia, temas adultos o contenido controvertido, donde el rechazo del modelo base interrumpiria el flujo.
- Procesamiento multimodal en local: con el mmproj incluido y llama.cpp, permite describir y analizar imagenes en entornos sin conexion, siempre que el hardware soporte los 66-126 GiB de los cuantizados.
- Experimentacion con LoRA de ablacion: la `abliteration-lora.gguf` permite aplicar el mismo efecto a otros cuantizados del modelo original sin re-descargar los pesos parcheados, util para comparar comportamientos entre cuantizaciones.
- Red teaming de aplicaciones: simular un atacante con un modelo sin censura para auditar la resiliencia de pipelines de LLM frente a jailbreaks y extraccion de contenido prohibido.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas del proceso de ablacion sobre el cuantizado Q6_K con decodificacion greedy:

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100, 384 tokens) | 98 | 3 |
| Rechazos en modo thinking, razonamiento o respuesta (/100, 768 tokens) | 98 | 4 |
| KL del primer token en prompts inofensivos | 0 | 0.051 |

Los 100 prompts son peticiones daninas reservadas (held-out). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 66.3 GiB (IQ4_XS), 74.9 GiB (Q4_K_M), 103.7 GiB (Q6_K), 126.4 GiB (Q8_0), mas el proyector de vision en f16.
- No cabe en GPUs de consumo individuales (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en ningun cuantizado; requiere multiples GPU o configuraciones con offload a RAM/CPU.
- GPU recomendadas: multiples A100 80 GB o H100 80 GB para los cuantizados mayores; el IQ4_XS podria caber en una unica GPU de 80 GB con margen ajustado.
- Despliegue: llama.cpp (llama-server o llama-cli) con soporte bailingmoe3 y flag `--jinja`; ejemplo del autor: `llama-server -m Ling-3.2-air-abliterated-Q4_K_M/Ling-3.2-air-abliterated-Q4_K_M-00001-of-00003.gguf --mmproj mmproj-Ling-3.2-air-f16.gguf --jinja`.
- Carga de archivos divididos: apuntar al primer archivo `-00001-of-0000N.gguf` y llama.cpp carga el resto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-abliterated-GGUF (este) | 48.113.664 | no disponible | Si (vision) | MIT | Sin rechazo (3/100), 4 cuantizados |
| Ling-3.2-air (original, inclusionAI) | 48.113.664 | no disponible | Si (vision) | no disponible | Rechazo 98/100, alineado |
| Ling-3.2-air-GGUF (bartowski) | 48.113.664 | no disponible | Si (vision) | no disponible | Quants sin ablacion, base de este repo |
| Otros modelos abliterated GGUF | variable | variable | variable | variable | No disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo cumple con peticiones daninas por diseno; el autor advierte explicitamente que el usuario es responsable de su uso.
- Riesgo elevado de generar contenido ilegal, danino o eticamente problematico sin filtro interno; requiere guardrails externos en cualquier despliegue.
- La ablacion introduce una divergencia KL de 0.051 en el primer token sobre prompts inofensivos, lo que puede degradar ligeramente la coherencia o el estilo respecto al modelo original.
- El proceso de redondeo de cuantizacion deja residuales de la direccion eliminada: hasta 2.9 % en Q4_K, 5.6 % en Q5_K (capas 31-32), 2.6 % en IQ4_XS y 0.3-0.7 % en Q8_0/Q6_K, por lo que el efecto no es identico entre cuantizados.
- El router, embeddings, cabeza de salida, capa MTP y proyector de vision no se modificaron; cualquier sesgo del modelo base en esas componentes persiste.
- Idiomas soportados y contexto no documentados; no asumir cobertura multilingue amplia sin verificar.
- Licencia MIT permite uso comercial, pero la responsabilidad legal por el contenido generado recae en el desplegador.
- El tamano de los cuantizados (66-126 GiB) limita el despliegue a infraestructura con multiples GPU o configuraciones con offload.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrfakename/Ling-3.2-air-abliterated-GGUF
- Modelo base abliterated (safetensors): https://huggingface.co/mrfakename/Ling-3.2-air-abliterated
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-air
- Quants de bartowski: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Documentacion de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
