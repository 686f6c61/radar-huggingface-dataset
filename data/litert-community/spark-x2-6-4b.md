# litert-community/Spark-X2.6-4B

## Resumen

Spark-X2.6-4B es un modelo de lenguaje denso de 4.110 millones de parámetros desarrollado por el equipo SparkLLM (XHToken), presentado como el primer miembro de la serie Spark-X2.6. Según su model card, parte de la arquitectura de Spark-X2.5-4B y obtiene su mejora de capacidad principalmente mediante un post-entrenamiento más refinado. Es un modelo de razonamiento: genera su cadena de pensamiento antes de emitir la respuesta final, lo que lo hace adecuado para tareas que requieren cómputo intermedio explícito.

La ficha que nos ocupa corresponde a la conversión del modelo original al formato LiteRT-LM (`.litertlm`) realizada por la comunidad litert-community, orientada a inferencia en dispositivo (on-device y edge). El repositorio incluye tres variantes cuantizadas: int4 (2483 MB), int8 (4238 MB) e int8 con caché KV recortada a 2048 tokens (4238 MB). La conversión se hizo con litert-torch 0.9.3 para LiteRT-LM 0.19.0.

La relevancia actual del modelo reside en su combinación de tamaño contenido, licencia Apache-2.0 y artefactos listos para ejecutarse en GPU de Apple, CPU de escritorio y teléfonos Android (se reportan medidas en Galaxy S26 y Pixel 11 Pro), con velocidades de decodificación de hasta 91,2 tok/s en una GPU Apple M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con atención de ventana deslizante híbrida, puertas sigmoideas por cabeza en la salida de atención y MLP con compuerta exact-GELU |
| Parametros totales | 4,11 mil millones (4.11B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Caché KV de 4096 tokens en los ficheros int4 e int8; 2048 tokens en la variante int8-kv2048; presupuesto de razonamiento por defecto de 3584 tokens de salida |
| Tipos de cuantizacion | int4 (blockwise-128 + OCTAV en capas lineales, tabla de embeddings int8), int8 (dinámica por canal en capas lineales y embeddings) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en formato no especificado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder densa de 36 capas con tamaño oculto de 2560, 16 cabezas de consulta y 4 cabezas KV de dimensión 256. Incorpora tres capas de ventana deslizante de 512 tokens por cada capa de atención completa, puertas sigmoideas por cabeza sobre la salida de atención, MLPs con compuerta exact-GELU y un vocabulario atado de 131.072 entradas. El modelo base es XHToken/Spark-X2.6-4B y, según su model card, la mejora respecto a Spark-X2.5-4B proviene fundamentalmente del post-entrenamiento, manteniendo la arquitectura del predecesor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO en la información proporcionada. La conversión a LiteRT-LM declara activaciones fp32 en GPU; el fichero int4 utiliza operaciones compuestas de LiteRT-LM para las escrituras en caché KV y los productos de atención, mientras que los dos ficheros int8 conservan el grafo tal como se exportó.

## Capacidades

- Generación de texto con razonamiento explícito: el modelo piensa antes de responder y el runtime separa el pensamiento de la respuesta final mediante un canal `thought`.
- Razonamiento aritmético y matemático de varios pasos (evaluado en GSM8K con prompting de cadena de pensamiento).
- Respuesta a preguntas factuales cortas: capitales, traducción, comparación de decimales, opuestos, días de la semana.
- Conversación multi-turno con retención de hechos plantados en turnos anteriores.
- Control de esfuerzo de razonamiento mediante el parámetro `reasoning_effort` (valores `high` y `low` documentados).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del razonamiento interno del modelo.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo puede gestionar conversaciones multi-turno con retención de contexto dentro de su caché KV de 4096 tokens, ejecutándose localmente en teléfonos Android (5,3 tok/s en Galaxy S26 con int8) sin enviar datos a la nube.
- Aplicaciones de razonamiento aritmético en el borde: con GSM8K en torno a 89-93 según variante y plataforma, es adecuado para cálculos y problemas de varios pasos en asistentes de finanzas personales o educación, manteniendo el pensamiento separado de la respuesta.
- Autocompletado y generación de texto en aplicaciones de escritorio: la variante int4 alcanza 91,2 tok/s en GPU Apple M4 Max, lo que permite experiencias interactivas de escritura asistida en Mac.
- Procesamiento por lotes en CPU de servidor: la variante int8 con caché de 2048 tokens decodifica a 1,49 veces la velocidad de la int8 estándar en CPU de Galaxy S26 y 1,40 veces en CPU de Mac, útil para tareas de clasificación o extracción con respuestas cortas.
- Traducción y respuestas factuales puntuales: el modelo resuelve correctamente preguntas de traducción y comparación en las pruebas de corrección reportadas (8/8 en CPU y GPU para int4 e int8).
- Prototipado de aplicaciones LiteRT-LM: al ser una conversión oficial de la comunidad con tokenizador y plantilla de chat verificados byte a byte frente al original, sirve como referencia para validar pipelines LiteRT-LM antes de desplegar en producción.
- Integración en asistentes de voz o interfaces de baja latencia en móvil: la variante kv2048 con `reasoning_effort` `low` prioriza velocidad (8,2 tok/s en Galaxy S26) para respuestas breves en tiempo real.

## Benchmarks y rendimiento

| Benchmark / metrica | int4 (GPU Mac) | int4 (CPU) | int8 (GPU Mac) | int8 (CPU) | int8-kv2048 (CPU, low) | bf16 (referencia) |
|---|---|---|---|---|---|---|
| GSM8K (primeras 100, greedy, 0-shot CoT) | 89 | no disponible | 93 | 90 | 93 | 90 (CPU) / 92 (low) |
| Decodificacion (tok/s) | 91,2 | no disponible | 49,8 | no disponible | x1,49 vs int8 en Galaxy S26 CPU; x1,40 en Mac CPU | no disponible |
| Correccion 8 preguntas (CPU/GPU) | 8/8 / 8/8 | 8/8 | 8/8 / 8/8 | 8/8 | 8/8 | no disponible |
| Multi-turno (3 turnos) | pasa en GPU; 3 de 8 conversaciones fallan en CPU | fallo parcial | pasa en GPU y CPU | pasa | pasa | no disponible |
| Galaxy S26 CPU (tok/s) | no disponible | no disponible | 5,3 | no disponible | 8,2 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para la variante int4 y 4,2 GB para las variantes int8 (tamaños de fichero reportados).
- GPU recomendadas: Apple M4 Max (medido a 91,2 tok/s con int4); no se reportan medidas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, la variante int4 (2,5 GB) y las int8 (4,2 GB) caben en GPUs con 6-8 GB de VRAM; no se especifican modelos concretos de NVIDIA.
- Despliegue: LiteRT-LM 0.19.0 (runtime principal); el CLI `litert-lm` de las versiones 0.15.0 a 0.19.2 carga los tres ficheros en CPU de Mac, excepto el int4 en 0.15.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91,2 tok/s (int4, GPU M4 Max, prefill de 1024 tokens y 256 generados); 49,8 tok/s (int8, GPU M4 Max); 5,3 tok/s (int8, Galaxy S26 CPU); 8,2 tok/s (int8-kv2048 con `low`, Galaxy S26 CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B (esta ficha) | 4,11B | 4096 tokens (KV) | 89-93 | Apache-2.0 | `.litertlm` (int4, int8, int8-kv2048) |
| Spark-X2.5-4B (predecesor) | 4,11B (misma arquitectura según model card) | no disponible | no disponible | no disponible | no disponible en esta información |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- El fichero int4 en CPU falló en 3 de 8 conversaciones multi-turno (respuesta vacía tras el pensamiento); el autor recomienda int8 para CPU e int4 solo para GPU.
- El fichero int8-kv2048 recorta la caché a 2048 tokens, que deben contener prompt, pensamiento y respuesta; no es apto para el presupuesto por defecto de 3584 tokens de razonamiento.
- El modelo es de razonamiento y consume tokens en el pensamiento antes de responder, lo que aumenta la latencia y el coste frente a modelos sin cadena de pensamiento.
- Riesgo de alucinación: no se documentan tasas específicas; las pruebas de corrección se limitan a 8 preguntas cortas y GSM8K.
- Idiomas soportados no documentados; el tokenizador se validó con Latin-1, Extended-A, emoji y CJK, pero no se garantiza calidad multilingüe.
- No hay información sobre sesgos conocidos ni sobre tool calling, agentes o capacidades multimodales.
- Licencia Apache-2.0 permite uso comercial, pero la información sobre el modelo base XHToken/Spark-X2.6-4B y sus condiciones no se detalla en esta ficha.
- Las medidas de rendimiento provienen de un único entorno (Mac Studio M4 Max, LiteRT-LM 0.19.0, 2026-10-31) y de un Galaxy S26; no hay datos en GPUs NVIDIA ni en servidores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Spark-X2.6-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
