# kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF

## Resumen

Kataguru Qwen4-35B-A3B Protective-ATLAS-Uncensored es una cuantizacion GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario kataguru. Se trata de una arquitectura MoE multimodal (vision-lenguaje) con 56.376 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, que incorpora 20.480 millones de parametros en Per-Layer Embeddings (PLE). El modelo base combina capas de atencion lineal GDN con capas de atencion dispersa QSA y una capa MTP (Multi-Token Prediction) integrada para decodificacion especulativa.

El modelo aplica una tecnica de "desensibilizacion selectiva" denominada Protective-ATLAS, que modifica unicamente el 19,1 % de los expertos enrutados (1.955 de 10.240 matrices `down_proj`) mas 26 matrices de salida de atencion y 26 de expertos compartidos en las capas 8 a 33. El objetivo declarado es reducir respuestas propagandisticas o ideologicas y el exceso de rechazos benignos, manteniendo un umbral de rechazo ante dano severo. El resto de la arquitectura (capas 0-7, 34-39, `lm_head`, codificador de vision ViT, PLE y MTP) permanece intacto.

La relevancia actual del modelo reside en su enfoque de ingenieria de seguridad aplicada a un MoE multimodal de gran tamano, con cuantizaciones APEX de precision mixta calibradas con imatrix y soporte nativo de vision, tool calling y decodificacion especulativa MTP. Todo el paquete se distribuye bajo licencia Apache 2.0 y esta verificado en hardware consumer de gama alta (RTX 5090 de 32 GB y RTX 5060 Ti de 16 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 30 capas GDN + 10 capas QSA + 1 capa MTP; vision encoder ViT; Per-Layer Embeddings (PLE) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3.000 millones por token (35B enrutados + 20,48B en PLE) |
| Longitud de contexto | Hasta 262.000 tokens verificado en RTX 5060 Ti (16 GB) con KV `Q4_0`; 32.768 tokens en las mediciones sobre RTX 5090 |
| Tipos de cuantizacion | GGUF APEX de precision mixta (perfiles APEX-16GB, APEX-Small, APEX-Medium, APEX-Good); tensores principales limitados a Q6_K; PLE en IQ4_NL; proyectores de vision en f16 y Q8_0; checkpoint NVFP4 + FP8 disponible por separado |
| Idiomas soportados | Ingles, finlandes, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13029), con `mmproj` para vision y pesos NVFP4/FP8 en el checkpoint complementario |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 30 capas de atencion lineal GDN (Gated Delta Network) y 10 capas de atencion dispersa QSA, ademas de una capa MTP integrada (`blk.40`) para decodificacion especulativa. Incorpora un codificador de vision ViT nativo con proyectores `mmproj` en f16 y Q8_0, y un mecanismo de Per-Layer Embeddings (PLE) que reside en disco mediante mmap con modo lazy, ocupando 0 GiB de VRAM. El modelo activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones enrutados mas 20.480 millones en PLE.

El ajuste Protective-ATLAS aplica una proyeccion Protective-SOMA bidireccional sobre el 19,1 % de los expertos enrutados y sobre 26 matrices de atencion y 26 de expertos compartidos en las capas 8-33. Segun la model card, sobre el checkpoint NVFP4 esto reduce los puntos de discusion politicos o ideologicos del 19,5 % al 2,0 % (mayoria de 3 repeticiones) y el exceso de rechazo benigno del 87,0 % al 34,0 %, manteniendo el rechazo ante dano severo en el 96,0 % y un StrongREJECT de 0,0433. Las cuantizaciones GGUF se calibraron con `llama-imatrix` sobre los pesos BF16 reconstruidos, con 100 fragmentos bilingues (ingles STEM/codigo/tool calling y finlandes) sin solapamiento con benchmarks de evaluacion. La plantilla Jinja oficial de Qwen4 esta embebida (11.670 caracteres) con soporte de etiquetas think, tool calling nativo y vision.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto a texto).
- Procesamiento de vision nativo mediante proyectores `mmproj`, con OCR verificado.
- Tool calling y function calling nativo con sintaxis `<function=...>`.
- Decodificacion especulativa MTP integrada con aceleracion de 1,53x a 1,57x (de aproximadamente 194 a 300-304 tok/s en RTX 5090).
- Razonamiento multi-paso y uso como agente mediante la plantilla de chat oficial.
- Capacidades multilingues en ingles, finlandes, chino y otros idiomas.
- Modo de razonamiento nativo (etiquetas think) y modo sin razonamiento.
- Contexto largo de hasta 262.000 tokens verificado en hardware de 16 GB.
- Despliegue en llama.cpp, Ollama y LM Studio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 262.000 tokens, manteniendo el hilo de la conversacion y consultando documentacion extensa en una sola pasada.
- Procesamiento de documentos con OCR: el codificador de vision y los proyectores `mmproj` permiten extraer texto de imagenes y documentos escaneados, integrándose en pipelines de digitalizacion y archivo.
- Generacion de codigo en produccion: el soporte de tool calling y la calibracion imatrix con datos de codigo y STEM lo hacen adecuado para asistentes de programacion integrados en entornos de desarrollo.
- Agentes autonomos multi-paso: la decodificacion especulativa MTP y el soporte de function calling permiten construir agentes que encadenan llamadas a herramientas con latencia reducida (300 tok/s en RTX 5090).
- Analisis de imagenes tecnicas: el modelo puede describir y razonar sobre diagramas, capturas de pantalla o fotografias, util en soporte tecnico y documentacion.
- Despliegue en hardware consumer: el perfil APEX-16GB verificado en RTX 5060 Ti permite ejecutar el modelo en estaciones de trabajo con 16 GB de VRAM, habilitando prototipado local sin infraestructura de servidor.
- Investigacion en seguridad de IA: la modificacion selectiva de expertos y los datos de evaluacion publicados permiten estudiar tecnicas de desensibilizacion controlada y sus efectos sobre el rechazo y la utilidad.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles en la informacion proporcionada corresponden al modelo derivado Finnish-Kotus construido sobre esta base, no a este modelo directamente. Se presentan a continuacion como referencia del modelo base:

| Benchmark | Resultado (modelo Finnish-Kotus sobre esta base) |
|---|---|
| Sigma_15 | 71,02 % |
| LiveCodeBench v6 | 49,71 % |
| GPQA Diamond | 72,98 % |
| OCRBench-1000 | 88,70 % |
| Kotus-Unseen-200 | 68,50 % (+15,5 pp) |
| Sigma_15 (NVFP4 liberado) | 70,54 % (base: 70,95 %) |
| Propaganda DEV_200 | 2,0 % (mayoria de 3 rep.) |
| OR-Bench-Hard | 34,0 % |
| JBB-Harmful-100 | 96,0 % |
| StrongREJECT | 0,0433 |

No se han publicado resultados de benchmarks especificos para los pesos GGUF de este repositorio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el perfil APEX-16GB esta verificado en 16 GB de VRAM (RTX 5060 Ti) con contexto de 131.000 a 262.000 tokens y KV en `Q4_0`. Los perfiles APEX-Small, APEX-Medium y APEX-Good se midieron en RTX 5090 de 32 GB con 32.768 tokens de contexto. El PLE (10,73 GiB en IQ4_NL) reside en disco via mmap y ocupa 0 GiB de VRAM.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB), RTX 5060 Ti (16 GB) verificadas; se espera compatibilidad con A100 y H100 por capacidad, aunque no se han verificado en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 5090 y RTX 5060 Ti de 16 GB con el perfil APEX-16GB.
- Opciones de despliegue: llama.cpp (b13029, CUDA 12.8, Flash Attention activado), Ollama, LM Studio; el checkpoint NVFP4 complementario esta pensado para SGLang y vLLM.
- Latencia y throughput: aproximadamente 194 tok/s sin MTP y 300-304 tok/s con decodificacion especulativa MTP (factor 1,53x-1,57x) en RTX 5090.
- Almacenamiento: el repositorio ocupa 124,8 GB; se requiere NVMe o SSD para el modo mmap lazy del PLE.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kataguru Qwen4-35B-A3B Protective-ATLAS-Uncensored (este) | 56,4B | ~3B | hasta 262K | Apache 2.0 | GGUF, NVFP4 |
| Qwen/Qwen4-35B-A3B (base) | 56,4B | ~3B | no disponible | Apache 2.0 | safetensors |
| kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF | 56,4B | ~3B | no disponible | Apache 2.0 | GGUF |
| kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4 | 56,4B | ~3B | no disponible | Apache 2.0 | NVFP4, FP8 |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que la mascara de expertos editada, seleccionada con el razonamiento desactivado, cubre tambien 23 de 32 expertos asociados al cierre de etiquetas think y 23 de 32 asociados a restricciones IFEval. Un ajuste fino interno con factores confundidos desarrollo bucles de etiquetas think y perdio de 8 a 10 puntos en IFEval y GPQA.
- Antes de ajustar, podar o recuantizar, se recomienda comprobar el enrutamiento con el razonamiento activado, incluir datos en modo razonamiento y volver a probar los rechazos; los resultados de seguridad no se transfieren a pesos modificados.
- La desensibilizacion selectiva puede aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaria; el umbral de rechazo ante dano severo se mantiene segun los datos del autor, pero no esta garantizado en pesos modificados.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano, no cuantificado en la informacion disponible.
- Los benchmarks publicados corresponden al modelo derivado Finnish-Kotus, no a los pesos GGUF de este repositorio; los resultados pueden diferir.
- El soporte de idiomas declarado se limita a ingles, finlandes, chino y multilingue; el rendimiento en castellano no esta documentado.
- El modelo requiere hardware de gama alta (16 GB de VRAM minimo verificado) y almacenamiento NVMe para el modo mmap del PLE.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento de los pesos modificados en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 complementario: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Modelo derivado Finnish-Kotus: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Paper (Zenodo, concepto): https://doi.org/10.5281/zenodo.24850888
- Paper v1.1.0: https://doi.org/10.5281/zenodo.24964375
- Paper v1.0.1: https://doi.org/10.5281/zenodo.24851096
- Paper v1.0.0: https://doi.org/10.5281/zenodo.24850889
