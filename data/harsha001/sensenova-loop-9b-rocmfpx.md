# Harsha001/SenseNova-Loop-9B-ROCmFPX

## Resumen

SenseNova-Loop-9B-ROCmFPX es una cuantizacion no oficial en formato GGUF del modelo SenseNova-Loop-9B, un modelo vision-language de 9.000 millones de parametros desarrollado por el equipo SenseNova. La cuantizacion la firma el usuario Harsha001 y esta orientada a hardware AMD, en particular a los sistemas con GPU integrada Strix Halo, mediante el formato propietario ROCmFPX.

El modelo base destaca por una arquitectura poco convencional: ejecuta 24 de sus 32 capas del decodificador dos veces por token (56 pasadas de capa en total) y mezcla dos flujos residuales dentro de la parte repetida (mHC). Acepta texto e imagenes y genera texto, con soporte de razonamiento y modo de pensamiento.

Su relevancia practica reside en que permite ejecutar un modelo de vision-lenguaje de 9B con razonamiento en equipos AMD de consumo, algo que los formatos GGUF habituales no cubren de forma nativa. La contrapartida es que requiere un fork especifico de llama.cpp (ROCmFPX, compilado a partir del 18 de noviembre de 2026) y que no ha sido probado aun en hardware AMD por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (looped transformer) y mezcla de flujos residuales (mHC); 32 capas de decodificador, 24 de ellas ejecutadas dos veces (56 pasadas por token) |
| Parametros totales | 8.956.949.625 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8 bits), Q6_K ROCmFPX (6 bits), Q4_0 ROCmFP4_STRIX_O8 (4 bits con atencion y salida en 8 bits), mas el codificador de vision en F16 (`mmproj`) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`); requiere el fork ROCmFPX de llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con un esquema de capas repetidas: de las 32 capas del decodificador, 24 se ejecutan dos veces por token, lo que da 56 pasadas de capa por token generado. Dentro de la parte repetida se mezclan dos flujos residuales mediante mHC (multi-stream residual mixing). El decodificador comparte el diseno hibrido de capas de Qwen3.5, motivo por el cual el soporte en el fork de llama.cpp reutiliza el codigo de ese modelo. Incluye un codificador de vision separado que se distribuye como `mmproj-SenseNova-Loop-9B-F16.gguf` (0,9 GB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base incorpora una cabeza de prediccion multi-token (MTP) que no se incluye en estos archivos cuantizados. La model card del autor de la cuantizacion indica que el modelo es especialmente sensible a la cuantizacion: con las mismas recetas, un fine-tune de Qwen3.5-9B derivo entre siete y diez veces menos, probablemente porque los errores de redondeo en las capas compartidas atraviesan el bucle dos veces.

## Capacidades

- Generacion de texto en ingles y chino.
- Comprension de imagenes y respuesta en texto (pipeline `image-text-to-text`), incluyendo descripcion de contenido visual.
- Razonamiento con modo de pensamiento: la plantilla de chat incluye un bloque de pensamiento; para responder sin pensar, la model card indica empezar la respuesta con un bloque think vacio.
- Capacidad de vision: el archivo de 8 bits describio correctamente una imagen de prueba con un circulo rojo y un cuadrado azul.
- Conversacion multi-turno mediante plantilla de chat.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No consta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino con plantilla de chat, y ademas interpretar imagenes enviadas por el usuario (capturas, fotos de producto) gracias al codificador de vision incluido en el `mmproj`.
- Analisis de imagenes en local sobre hardware AMD: en equipos con GPU integrada Strix Halo, la variante Q4_0 ROCmFP4_STRIX_O8 (6,6 GB) permite ejecutar tareas de descripcion y pregunta-respuesta visual sin depender de la nube.
- Asistente de razonamiento en estaciones de trabajo AMD: el modo de pensamiento del modelo sirve para tareas que requieren cadena de razonamiento, ejecutadas con el archivo Q8_0 (9,3 GB) cuando se busca la mayor fidelidad al modelo original.
- Prototipado de pipelines multimodales en entornos con Vulkan o ROCm: al ser GGUF y funcionar sobre el fork ROCmFPX, se integra en aplicaciones C++ o servidores compatibles con llama.cpp sin necesidad de stack CUDA.
- Evaluacion comparativa de cuantizaciones: los datos de KL frente a BF16 publicados (0,0012 para Q8_0, 0,013 para Q6_K) permiten usar el modelo como caso de estudio de sensibilidad a la cuantizacion en arquitecturas con capas repetidas.
- Despliegue en entornos con memoria limitada: la variante de 4 bits (6,6 GB) y el `mmproj` de 0,9 GB caben en equipos de gama de consumo con 16 GB de memoria unificada, a costa de una fidelidad menor.
- Investigacion sobre arquitecturas looped transformer: al estar disponible el codigo PyTorch original en el repositorio OpenSenseNova/SenseNova-Loop, estos GGUF permiten contrastar el comportamiento del modelo portado frente a la implementacion de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion solo incluye metricas de fidelidad de la cuantizacion frente a BF16, medidas con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), con perplejidad BF16 de 14,46:

| Archivo | Tamano | KL a BF16 | Mismo token top-1 |
|---|---:|---:|---:|
| Q8_0 ROCmFPX | 9,3 GB | 0,0012 | 98,7% |
| Q6_K ROCmFPX | 7,4 GB | 0,013 | 95,5% |
| Q4_0 ROCmFP4_STRIX_O8 | 6,6 GB | no medido | no medido |
| Referencia: Q6_K estandar | 7,4 GB | 0,012 | 95,9% |
| Referencia: Q8_0 estandar | 9,5 GB | 0,0023 | 98,5% |

La comprobacion de portabilidad frente al codigo PyTorch del modelo original, con el modelo completo en F32 y un prompt de 37 tokens, dio coseno 0,9999998, KL maxima 0,0000012 y el mismo token top-1 en todas las posiciones. Estas metricas no dicen nada directo sobre los benchmarks de la model card original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB para Q8_0, 7,4 GB para Q6_K y 6,6 GB para Q4_0 ROCmFP4_STRIX_O8, mas 0,9 GB del `mmproj` si se usan imagenes. Hay que anadir la memoria del contexto KV.
- GPU recomendadas: el autor indica que no se ha probado en hardware AMD todavia; el formato esta pensado para AMD con ROCm y Vulkan, en particular Strix Halo. Las mediciones de KL se hicieron en una NVIDIA GB10 expandiendo cada archivo a F16.
- Cabe en GPU de consumo con memoria unificada de 16 GB o superior usando la variante de 4 bits; la de 8 bits requiere unos 10 GB solo de pesos.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX de llama.cpp, compilado a partir del 18 de noviembre de 2026. llama.cpp estandar, LM Studio, Ollama y versiones anteriores de ROCmFPX no cargan estos archivos, incluido el de 6 bits.
- Latencia y throughput: no disponibles. El autor advierte de que el bucle y la mezcla de flujos convierten cada token en muchas operaciones pequenas de GPU, por lo que la generacion es mas lenta que un modelo plano de 9B del mismo tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-ROCmFPX (esta ficha) | 9B | no disponible | Si | Apache-2.0 | GGUF para fork ROCmFPX |
| SenseNova-Loop-9B (original) | 9B | no disponible | Si | Apache-2.0 | Pesos originales en Hugging Face, codigo en GitHub |
| Qwen3.5-9B (fine-tune citado) | 9B | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos concretos que aparece en la informacion es la sensibilidad a la cuantizacion: con las mismas recetas, un fine-tune de Qwen3.5-9B derivo entre siete y diez veces menos que SenseNova-Loop-9B. No hay datos de rendimiento comparado en benchmarks.

## Limitaciones y advertencias

- Cuantizacion no oficial: no es un lanzamiento del equipo SenseNova y no ha sido probada en hardware AMD por el autor.
- Requiere un fork concreto de llama.cpp; cualquier otro runtime falla al cargar los archivos.
- El modelo es mucho mas sensible a la cuantizacion que un 9B plano comparable; para la mayor fidelidad al original hay que usar el archivo de 8 bits.
- La variante de 4 bits para Strix Halo prioriza velocidad y memoria, no la fidelidad; su KL no se ha medido.
- Generacion mas lenta que un 9B convencional por la doble pasada de 24 capas y la mezcla de flujos.
- No se incluye la cabeza de prediccion multi-token (MTP).
- Solo ingles y chino; no consta soporte de otros idiomas.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre evaluaciones de sesgo o tasas de alucinacion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el fork de llama.cpp tienen sus propias condiciones que deben verificarse.
- Las metricas de KL se midieron sobre texto general en ingles, no sobre razonamiento, codigo ni tareas de agente, por lo que no predicen el rendimiento en esos dominios.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Harsha001/SenseNova-Loop-9B-ROCmFPX
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Codigo del modelo original: https://github.com/OpenSenseNova/SenseNova-Loop
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Otro proyecto del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
