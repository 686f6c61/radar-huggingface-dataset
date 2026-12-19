# Harsha001/SenseNova-Loop-9B-ROCmFPX

## Resumen

SenseNova-Loop-9B-ROCmFPX es una cuantizacion no oficial en formato GGUF del modelo SenseNova-Loop-9B, un modelo vision-lenguaje de 9.000 millones de parametros desarrollado por el equipo SenseNova. La aportacion principal del modelo original es una arquitectura de transformer con bucle (looped transformer): 24 de sus 32 capas del decoder se ejecutan dos veces, lo que da 56 pasadas de capa por token, y en la seccion con bucle se mezclan dos flujos residuales mediante un mecanismo denominado mHC. El modelo acepta texto e imagenes y genera texto.

Esta ficha se centra en la publicacion de Harsha001, que ofrece pesos cuantizados con el formato ROCmFPX (un fork de llama.cpp orientado a hardware AMD, Vulkan y Strix Halo) en variantes de 8, 6 y 4 bits, junto con el codificador de vision en F16. El modelo base tiene 8.956.949.625 parametros y licencia Apache-2.0. Su relevancia actual radica en que permite ejecutar un modelo vision-lenguaje con arquitectura experimental en GPUs de consumo y APUs AMD, aunque requiere una version concreta del fork (HV3002/ROCmFPX, build del 18 de noviembre de 2026 o posterior) porque la arquitectura `sensenova_loop` no existe en llama.cpp estandar.

El autor advierte de que los archivos no se han probado todavia en hardware AMD real y de que el modelo es especialmente sensible a la cuantizacion: las mismas recetas aplicadas a un fine-tune de Qwen3.5-9B derivaron entre siete y diez veces menos, probablemente porque los errores de redondeo en las capas compartidas atraviesan el bucle dos veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), 32 capas de decoder con 24 ejecutadas dos veces (56 pasadas de capa por token), mezcla de dos flujos residuales (mHC) |
| Parametros totales | 8.956.949.625 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8 bits), Q6_K ROCmFPX / Q6_0_ROCMFPX (6 bits), Q4_0 ROCmFP4 Strix O8 (4 bits, ROCmFP4-FAST con atencion y salida en 8 bits); codificador de vision en F16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`); pesos originales en safetensors en el modelo base |
| Tamano del repositorio | 31,6 GB |
| Pipeline | image-text-to-text |
| Modelo base | sensenova/SenseNova-Loop-9B |
| Relacion con el base | Cuantizado (no oficial) |
| Descargas | 4.379 |
| Fecha de creacion | 2026-11-18 |
| Ultima actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

El modelo original es un transformer de 9B con una innovacion estructural: de sus 32 capas de decoder, 24 se ejecutan dos veces, de modo que cada token atraviesa 56 pasadas de capa. En la parte con bucle, el modelo mezcla dos flujos residuales (mHC), lo que multiplica el numero de operaciones pequenas por token en la GPU. El decoder comparte el diseno hibrido de capas de Qwen3.5, motivo por el cual el fork ROCmFPX reutiliza el codigo de Qwen3.5 de llama.cpp para dar soporte a la arquitectura `sensenova_loop`.

La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada. Si se documenta que el modelo soporta un modo de razonamiento con etiquetas think en su plantilla de chat, que la cabeza de prediccion multi-token (MTP) no se incluye en los GGUF, y que la verificacion del port frente al codigo PyTorch original de SenseNova en F32 sobre un prompt de chat de 37 tokens dio una similitud coseno de 0,9999998, una KL maxima de 0,0000012 y el mismo token top en todas las posiciones.

Las metricas de cuantizacion publicadas son las siguientes (KL frente a BF16, wikitext-2 en ingles, 40 fragmentos de 512 tokens, GPU NVIDIA GB10, tras expandir a F16):

| Archivo | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| `SenseNova-Loop-9B-Q8_0_ROCMFPX.gguf` | 9,3 GB | 0,0012 | 98,7% |
| `SenseNova-Loop-9B-Q6_K_ROCMFPX.gguf` | 7,4 GB | 0,013 | 95,5% |
| `SenseNova-Loop-9B-Q4_0_ROCMFP4_STRIX_O8.gguf` | 6,6 GB | No medida | No disponible |
| `mmproj-SenseNova-Loop-9B-F16.gguf` | 0,9 GB | No aplica | No aplica |
| Referencia: Q6_K estandar | 7,4 GB | 0,012 | 95,9% |
| Referencia: Q8_0 estandar | 9,5 GB | 0,0023 | 98,5% |

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino.
- Comprension de imagenes y generacion de texto a partir de imagen y texto (pipeline image-text-to-text), con codificador de vision separado (`mmproj-SenseNova-Loop-9B-F16.gguf`).
- Modo de razonamiento con etiquetas think integrado en la plantilla de chat; se puede desactivar iniciando la respuesta con un bloque think vacio.
- Razonamiento de varios pasos segun los tags del repositorio (`reasoning`).
- Capacidad de descripcion de imagenes: en una prueba corta con decodificacion greedy en CPU, el archivo de 8 bits describio correctamente una imagen de prueba con un circulo rojo arriba a la izquierda y un cuadrado azul abajo a la derecha sobre fondo blanco.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada con entrada multimodal: el modelo puede recibir el texto de la consulta y una captura o foto del producto o del error para responder en ingles o chino. La ventana de contexto no esta documentada, por lo que conviene limitar la longitud de las conversaciones multi-turno hasta medirla.
- Descripcion y etiquetado de imagenes en pipelines de datos: el par GGUF + `mmproj` en F16 permite generar descripciones y etiquetas en local para catalogos, moderacion o accesibilidad, sin depender de APIs externas.
- Prototipado de razonamiento en estaciones de trabajo AMD: el archivo de 8 bits (9,3 GB) cabe en GPUs de consumo de 12-16 GB y en APUs Strix Halo con memoria unificada, lo que facilita experimentar con el modo think en entornos sin NVIDIA.
- Asistente de documentacion tecnica bilingue ingles-chino: el soporte nativo de ambos idiomas lo hace adecuado para traduccion y resumen de documentacion tecnica en equipos con personal en ambos idiomas.
- Evaluacion de cuantizacion en investigacion: las metricas KL publicadas y el codigo de referencia permiten reproducir estudios de sensibilidad a la cuantizacion en arquitecturas con bucle, comparando ROCmFPX frente a recetas estandar.
- Despliegue en portatiles o mini-PC con APU AMD: la variante de 4 bits (6,6 GB) esta pensada para Strix Halo y permite ejecutar un modelo vision-lenguaje de 9B en memoria unificada, priorizando velocidad y huella de memoria sobre fidelidad al BF16.
- Generacion de codigo: el modelo no declara capacidades especificas de codigo y el autor no ha medido benchmarks de programacion; no se recomienda como modelo principal para esta tarea sin evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion cuantitativa publicada es la divergencia KL frente a BF16 en wikitext-2 que aparece en la tabla de la seccion de arquitectura, junto con dos pruebas cualitativas cortas en CPU con decodificacion greedy: una de texto ("The capital of France is Paris.") y otra de vision (descripcion correcta de una imagen de prueba).

El autor indica explicitamente que estas metricas corresponden a texto general en ingles y no dicen nada directo sobre los benchmarks de la model card original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB para el archivo Q8_0, 7,4 GB para el Q6_K y 6,6 GB para el Q4_0 Strix, mas 0,9 GB del codificador de vision F16 si se procesan imagenes, mas la memoria del contexto KV.
- GPU recomendadas: el cuantizador apunta a hardware AMD (ROCm, Vulkan) y en particular a APUs Strix Halo con memoria unificada; las mediciones de KL se realizaron en una NVIDIA GB10 tras expandir a F16.
- GPU de consumo: el archivo de 8 bits cabe en GPUs de 12-16 GB; el de 4 bits esta disenado para APUs Strix Halo; no hay datos de ejecucion en RTX 4090, A100 ni H100 en la informacion proporcionada.
- Opciones de despliegue: exclusivamente HV3002/ROCmFPX (fork de llama.cpp) en builds del 18 de noviembre de 2026 o posteriores. llama.cpp estandar, LM Studio, Ollama y builds antiguos de ROCmFPX no cargan estos archivos, incluido el de 6 bits.
- Latencia y throughput: no disponibles. El autor advierte de que el bucle y la mezcla de flujos convierten cada token en muchas operaciones pequenas de GPU, por lo que la generacion es mas lenta que en un modelo plano de 9B del mismo tamano. No se han probado en hardware AMD real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-ROCmFPX (esta ficha) | 9B (8.956.949.625) | No disponible | GGUF ROCmFPX (8, 6 y 4 bits) + mmproj F16 | Apache-2.0 | Hugging Face, requiere fork ROCmFPX |
| SenseNova-Loop-9B (modelo base) | 9B | No disponible | Pesos originales (safetensors) | Apache-2.0 | Hugging Face, codigo en GitHub |
| Qwen3.5-9B fine-tune (referencia del autor) | 9B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a estas referencias porque la informacion proporcionada no incluye datos de contexto, benchmarks ni licencias de otros modelos de la misma categoria. El autor menciona un fine-tune de Qwen3.5-9B como termino de comparacion para la sensibilidad a la cuantizacion (deriva de KL entre siete y diez veces menor con las mismas recetas), pero no aporta cifras concretas de ese modelo.

## Limitaciones y advertencias

- Cuantizacion no oficial: todos los creditos del modelo pertenecen al equipo SenseNova; esta publicacion solo aporta los pesos cuantizados.
- Sensibilidad alta a la cuantizacion: los errores de redondeo en las capas compartidas del bucle se amplifican. Para el resultado mas fiel al BF16 debe usarse el archivo de 8 bits (KL 0,0012); el de 6 bits tiene una KL de 0,013, ligeramente peor que un Q6_K estandar (0,012).
- La variante de 4 bits para Strix Halo no tiene metricas KL publicadas y esta orientada a velocidad y memoria, no a fidelidad.
- No probado en hardware AMD: el autor solicita a la comunidad que reporte velocidad y calidad; no hay datos de rendimiento real en ROCm, Vulkan ni Strix Halo.
- Dependencia de un fork concreto: sin HV3002/ROCmFPX (build del 18 de noviembre de 2026 o posterior) los archivos no cargan en ninguna herramienta estandar.
- La cabeza de prediccion multi-token (MTP) no esta incluida en los GGUF.
- Idiomas limitados a ingles y chino; no se declara soporte de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; debe conservarse el archivo `LICENSE`.
- Rendimiento: la arquitectura con bucle hace la generacion mas lenta que un modelo plano de 9B equivalente, por el gran numero de operaciones pequenas por token.
- La plantilla de chat incluye un bloque de razonamiento con etiquetas think; para respuestas directas hay que iniciar la respuesta con un bloque think vacio.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Harsha001/SenseNova-Loop-9B-ROCmFPX
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Codigo del modelo original: https://github.com/OpenSenseNova/SenseNova-Loop
- Fork ROCmFPX requerido: https://github.com/HV3002/ROCmFPX
- Publicacion relacionada del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
