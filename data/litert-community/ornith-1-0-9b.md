# litert-community/Ornith-1.0-9B

## Resumen

Ornith-1.0-9B es un modelo de lenguaje denso de ~9.400 millones de parametros desarrollado por ornith-ai, post-entrenado a partir de Qwen/Qwen3.5-9B y especializado en codigo agentico (agentic coding). La version aqui documentada es la conversion a LiteRT-LM que mantiene litert-community para ejecucion local en dispositivos con el runtime LiteRT-LM de Google, en formato `.litertlm` y con cuantizaciones int8 y Mixed INT4.

El modelo conserva la arquitectura hibrida de Qwen3.5: 32 capas, de las cuales 24 son GatedDeltaNet de atencion lineal y 8 son atencion completa, con hidden size 4096, 16 cabezas de atencion y 4 cabezas KV de 256 dimensiones. El checkpoint original soporta 262.144 tokens de contexto, aunque los archivos LiteRT-LM de esta conversion trabajan con un presupuesto de 4096 tokens. El bloque de decodificador de texto contiene 8.953.803.264 parametros, ya que la torre de vision del modelo multimodal original no se incluye.

Su relevancia actual reside en que permite ejecutar un modelo de razonamiento orientado a agentes de codigo en un solo equipo de sobremesa o en un telefono, mediante LiteRT-LM. Los archivos van de 6,03 GB (Mixed INT4 para GPU en LiteRT-LM 0.20.0) a 9,20 GB (int8 para CPU), y en un Mac Studio M4 Max el archivo Mixed INT4 alcanza 44,9 tok/s en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida Qwen3.5 (24 capas GatedDeltaNet de atencion lineal + 8 capas de atencion completa) |
| Parametros totales | 8.953.803.264 en el decodificador de texto (9.409.813.744 en el checkpoint original multimodala) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en el modelo original; 4096 tokens en estos archivos LiteRT-LM |
| Tipos de cuantizacion | int8 (dinamica por capa lineal, embedding int8), Mixed INT4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (formato LiteRT-LM); el checkpoint base en Hugging Face esta en safetensors, segun el modelo original |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido heredado de Qwen3.5-9B. De sus 32 capas, 24 aplican GatedDeltaNet (atencion lineal con estado recurrente y convolucion de tamano constante) y 8 aplican atencion completa clasica, una cada cuatro capas. El hidden size es 4096, con 16 cabezas de atencion y 4 cabezas KV de dimension 256; en las capas de atencion lineal hay 16 cabezas de clave y 32 de valor de dimension 128. El vocabulario es de 248.320 tokens con embeddings no atados (untied embeddings). Solo las 8 capas de atencion completa mantienen una KV cache creciente, aqui limitada a 4096 tokens.

Ornith-1.0-9B es un post-entrenamiento de Qwen3.5-9B realizado con un framework que emplea refuerzo (RL) para aprender tanto el andamiaje (scaffold) que guia los rollouts de solucion como las soluciones mismas. Segun los datos del autor, el modelo alcanza Terminal-Bench 2.1 (Terminus-2) 43,1 frente a 21,3 de Qwen3.5-9B y SWE-bench Verified 69,4 frente a 53,2, datos reportados por el proveedor y no reproducidos en la conversion. El modelo es de razonamiento y su turno de asistente comienza por defecto con un bloque con etiquetas think; los archivos de esta conversion escriben el bloque vacio equivalente a `enable_thinking=false`, de modo que las respuestas salen sin razonamiento explicito.

## Capacidades

- Generacion de texto en modelo de razonamiento, aunque en esta conversion el modo pensamiento esta desactivado en la plantilla de chat.
- Codigo agentico: resolucion de tareas de desarrollo multi-paso, uso de terminal y depuracion, segun los benchmarks reportados por el autor.
- Razonamiento de varios pasos y ejecucion de soluciones con andamiaje aprendido.
- Conversacion multi-turno con ventana de 4096 tokens en estos archivos LiteRT-LM.
- Ejecucion local on-device mediante LiteRT-LM en CPU y GPU.
- No incluye torre de vision: solo decodificador de texto.

## Casos de uso

- Asistente de codigo local en escritorio: el archivo Mixed INT4 (6,03 GB) corre en la GPU de un Mac con LiteRT-LM 0.20.0 a 44,9 tok/s, suficiente para completar y revisar codigo sin conexion.
- Agente de automatizacion de tareas de desarrollo: usar el modelo con LiteRT-LM para ejecutar tareas de terminal y edicion acotadas con presupuesto de 4096 tokens de contexto.
- Prototipado de pipelines de CI/CD locales: ejecutar el archivo int8 (9,20 GB) en CPU para validar correcciones o resumenes de errores sin dependes de una API externa.
- Herramientas educativas de programacion: explicar fragmentos de codigo y proponer correcciones en un portatil, dado el tamano reducido de los archivos.
- Inferencia en borde para desarrolladores: desplegar el modelo en entornos sin nube donde se requiere un asistente de texto que opere en CPU con 9,2 GB de memoria.
- Evaluacion comparativa de runtimes LiteRT-LM: comparar el throughput del archivo Mixed INT4 frente al int8 en CPU y GPU para decidir despliegues en produccion.

## Benchmarks y rendimiento

Datos reportados por el autor (no reproducidos en la conversion). El modelo no incluye una tabla exhaustiva de benchmarks en la informacion disponible; solo se citan dos resultados:

| Benchmark | Ornith-1.0-9B | Qwen3.5-9B |
|---|---:|---:|
| Terminal-Bench 2.1 (Terminus-2) | 43,1 | 21,3 |
| SWE-bench Verified | 69,4 | 53,2 |

Rendimiento de la conversion LiteRT-LM (medido el 2026-10-15 en un Mac Studio M4 Max): el archivo Mixed INT4 decodifica a 44,9 tok/s en GPU. Los archivos GPU de la familia `v0190` frente al archivo base: el Mixed INT4 nuevo hace prefill un 29,4 % mas rapido y decodifica un 24,8 % mas rapido en GPU con LiteRT-LM 0.19.2. No hay resultados publicados para el archivo int8 en CPU mas alla de una prueba de `run` simple.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 6,03 GB para el archivo Mixed INT4 en GPU y 9,20 GB para el archivo int8 en CPU; el repo completo ocupa 60,9 GB por incluir varios archivos.
- GPU recomendadas: segun la model card, GPU de Mac (procesadores Apple) con LiteRT-LM 0.20.0 usando el archivo `mixed_int4_gpu_composite_v0200`; el archivo GPU `int8_gpu_composite_v0200` ocupa 9,17 GB.
- CPU: cualquier CPU moderna con 10-12 GB de RAM libre para el archivo int8.
- Cabe en GPU de consumo: si, en GPU de Apple con 8 GB o mas de memoria unificada para el archivo Mixed INT4; en GPU dedicadas requere verificar el soporte de LiteRT-LM.
- Opciones de despliegue: LiteRT-LM 0.20.0 (para archivos `v0200`), LiteRT-LM 0.19.x (para `v0190` y archivos base), litert-torch para conversion.
- Latencia y throughput: 44,9 tok/s de decodificacion en GPU en un Mac Studio M4 Max con el archivo Mixed INT4; el archivo `mixed_int4_gpu_composite_v0190` mejora prefill un 29,4 % y decodificacion un 24,8 % respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato de despliegue |
|---|---|---|---|---|---|
| Ornith-1.0-9B (esta conversion LiteRT-LM) | ~8,95 B (decodificador) | 4096 en estos archivos / 262.144 original | Terminal-Bench 2.1: 43,1; SWE-bench Verified: 69,4 | MIT | `.litertlm` |
| Qwen3.5-9B | ~9 B | 262.144 | Terminal-Bench 2.1: 21,3; SWE-bench Verified: 53,2 | No disponible en la informacion proporcionada | safetensors en Hugging Face |
| Qwen3.5-4B (conversion LiteRT-LM) | ~4 B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | `.litertlm` |

El modelo base de la comparacion es Qwen3.5-9B, del cual deriva; la mejora reportada en tareas agenticas es sustancial (mas del doble en Terminal-Bench 2.1). Las conversiones de LiteRT-LM de Qwen3.5 (4B, 2B, 0,8B) son alternativas del mismo runtime con menor tamano.

## Limitaciones y advertencias

- La ventana de contexto de estos archivos es de 4096 tokens, muy inferior a los 262.144 tokens del modelo original; no usar para tareas que requieran contexto largo.
- La torre de vision no esta incluida: el modelo solo procesa texto.
- El modo de razonamiento esta desactivado por la plantilla de chat de esta conversion (bloque con etiquetas think vacio); las tareas que requieran razonamiento explicito pueden rendir por debajo de los benchmarks reportados.
- Los benchmarks (Terminal-Bench 2.1 y SWE-bench Verified) son proveedor-reportados y no se han reproducido en la conversion.
- Riesgo habitual de alucinacion en modelos de 9B, especialmente en dominios no cubiertos por el entrenamiento.
- Idiomas soportados no disponibles en la informacion de la model card; verificar cobertura multilingue antes de uso en produccion.
- Licencia MIT, lo que permite uso comercial; verificar no obstante las condiciones del modelo base Qwen3.5-9B si se requiere redistribucion.
- Los repositorios LiteRT-LM dependen de versiones concretas del runtime (0.19.x frente a 0.20.0); usar el archivo correcto segun la version.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/litert-community/Ornith-1.0-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Modelo Qwen3.5-9B del que deriva: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversiones LiteRT-LM de Qwen3.5:
  - https://huggingface.co/litert-community/Qwen3.5-4B
  - https://huggingface.co/litert-community/Qwen3.5-2B
  - https://huggingface.co/litert-community/Qwen3.5-0.8B
