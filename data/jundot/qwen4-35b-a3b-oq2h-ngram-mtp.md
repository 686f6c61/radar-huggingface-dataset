# Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-ngram-mtp es una cuantizacion mixta en formato oQh trellis realizada por el usuario Jundot sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) de 35.038B parametros en el language model, de los que se activan aproximadamente 3B por token. El checkpoint anade a la arquitectura del modelo base dos componentes propios: una tabla de embeddings n-gram de 20.480B parametros (40.961 GB en BF16) y una cabeza de prediccion multi-token (MTP) de 0.859B parametros.

El modelo esta disenado para ejecutarse en hardware Apple Silicon mediante la libreria MLX y el runtime oMLX (version 0.8.6rc2 o posterior), un ecosistema de inferencia local para macOS. La cuantizacion oQh almacena la mayoria de los pesos como codigos trellis en lugar de niveles equiespaciados, lo que permite preservar mas calidad por bit que la cuantizacion affine tradicional y, segun la model card, reducir la divergencia KL frente al modelo BF16 entre un 42% y un 61% respecto al formato oQe en niveles equivalentes.

Es relevante ahora porque demuestra una via practica para desplegar un MoE vision-lenguaje de 35B parametros activos en 3B en un portatil o estacion de trabajo con Apple Silicon, manteniendo los pesos del language model en aproximadamente 13.176 GB / 12.271 GiB en disco y dejando la tabla n-gram de 41 GB en SSD mediante la opcion SSD N-gram Offload, con un total de pesos residentes en memoria de 14.6 GB / 13.6 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet + Qwen Sparse Attention (QSA) y Gated Residual streams; incluye language model, vision encoder, n-gram embedding y cabeza MTP |
| Parametros totales | 56.823B logicos (35.038B language model + 20.480B en n-gram embedding + 0.447B vision + 0.859B MTP head) |
| Parametros activos | Aproximadamente 3B por token en el language model (A3B); el reparto exacto por componente no esta detallado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2.5-bit, 3-bit y 6-bit con row scale; affine 4-bit group 64; affine 8-bit group 64 y 128; BF16 para la tabla n-gram y pesos residuales; media efectiva de 3.205 bits/peso sin la tabla n-gram y 7.817 bits/peso en el checkpoint completo |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | MLX safetensors con almacenamiento oQh trellis (formato v2); requiere MLX y oMLX 0.8.6rc2 o posterior |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura hibrida de mezcla de expertos que combina Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con Qwen Sparse Attention (QSA) y utiliza Gated Residual streams en las conexiones residuales. Esta combinacion suele perseguir una mayor eficiencia en inferencia con contexto largo que la atencion completa estandar. El checkpoint amplia el modelo base con una tabla de embeddings n-gram de 20.480B parametros almacenada en BF16 (38.148 GiB) y una cabeza de prediccion multi-token (MTP) de 0.859B parametros, tecnicas orientadas a mejorar la prediccion de tokens y a habilitar decodificacion especulativa.

El proceso de cuantizacion es el elemento diferencial de esta ficha. La model card documenta que fue generado con el cuantizador de precision mixta oQ de oMLX en formato oQh trellis (referencia jundot/omlx#6211). El planner oQ asigna el numero de bits por tensor, manteniendo un tamanio de archivo similar a oQe en el mismo nivel. En el reparto final, 39.682% de los pesos logicos (22.549B) se almacenan en trellis 2.5-bit, 14.172% (8.053B) en trellis 3-bit, 36.869% (20.950B) en BF16 —mayoritariamente la tabla n-gram—, y el resto se distribuye entre trellis 2-bit, 6-bit y affine 4-bit y 8-bit. La model card no detalla composicion del dataset de entrenamiento, numero de tokens ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no son reproducidos aqui.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos en el language model.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text), con un vision encoder de 0.447B parametros.
- Decodificacion acelerada por prediccion multi-token mediante la cabeza MTP de 0.859B parametros.
- Modelado de n-gramas mediante una tabla de embeddings dedicada de 20.480B parametros, con opcion de mantenerla en SSD y leer solo las filas necesarias por token.
- Soporte de thinking mode: la model card de quantizacion documenta metricas de divergencia KL con thinking desactivado ("with thinking off"), lo que implica la existencia de un modo de razonamiento.
- Capacidades multilingues: la evaluacion de la cuantizacion usa un conjunto Aya de 304 documentos en 7 idiomas, aunque los idiomas concretos del modelo no se listan en la informacion disponible.
- Generacion y comprension de codigo: la evaluacion de calidad incluye un conjunto de 64 documentos Python.

## Casos de uso

- Ejecucion local en Mac Apple Silicon como asistente de vision y lenguaje: el checkpoint residente en memoria ocupa 14.6 GB / 13.6 GiB con SSD N-gram Offload, lo que permite ejecutar el modelo en un MacBook Pro de gama alta o un Mac Studio.
- Analisis de imagenes con descripcion textual en flujos offline: el pipeline image-text-to-text permite etiquetar, describir o resumir imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Asistente de programacion local: el modelo base es un MoE de activacion 3B, por lo que el coste de decodificacion por token es bajo, y la cabeza MTP puede acelerar la generacion en herramientas de autocompletado y revision de codigo.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking documentado en las metricas permite separar fases de razonamiento y respuesta en tareas de planificacion o resolucion de problemas.
- Investigacion sobre cuantizacion de MoE y modelos de vision-lenguaje: este checkpoint permite comparar oQh trellis frente a oQe y BF16 con las metricas KL publicadas (Aya: 0.525 frente a 0.206 en oQ2; 0.0869 frente a 0.0672 en oQ4), como referencia reproducible para nuevas tecnicas de compresion.
- Evaluacion de decodificacion especulativa con MTP: la cabeza de prediccion multi-token incluida permite medir aceleraciones de decodificacion en motores MLX compatibles.
- Despliegue periférico/embarcado en plataformas Apple: con cargas de language model de 12.271 GiB y vision de 0.832 GiB, encaja en equipos con 16 GB unificados si se aplica SSD N-gram Offload y se controla la ocupacion del KV cache.

## Benchmarks y rendimiento

La model card no reporta benchmarks estandar como MMLU, HumanEval o GSM8K. En su lugar publica metricas de divergencia KL frente al modelo BF16 en oMLX (menor es mejor), con thinking desactivado, sobre un conjunto Aya de 304 documentos en 7 idiomas y 64 documentos Python. Los tamanios de referencia excluyen la tabla n-gram y la cabeza MTP.

| Nivel | Tamanio oQe / oQh | Aya KL oQe -> oQh | Code KL oQe -> oQh |
|---|---|---|---|
| oQ2 | 13.09 GB / 13.18 GB | 0.525 -> 0.206 (-61%) | 0.0455 -> 0.0205 (-55%) |
| oQ2.5 | 13.62 GB / 13.68 GB | 0.469 -> 0.186 (-60%) | 0.0438 -> 0.0159 (-64%) |
| oQ3 | 16.68 GB / 16.77 GB | 0.182 -> 0.106 (-42%) | 0.0179 -> 0.00912 (-49%) |
| oQ4 | 21.01 GB / 21.00 GB | 0.0869 -> 0.0672 (-23%) | 0.00963 -> 0.00673 (-30%) |
| oQ6 | 29.19 GB / 29.02 GB | 0.0448 -> 0.0435 (-3%) | 0.0049 -> 0.0044 (-10%) |

La model card aclara que la tabla anterior corresponde al build oQ2h-mtp con una tabla n-gram de 4 bits, mientras que este build mantiene la tabla n-gram en BF16. Sobre los mismos documentos, este build obtiene Aya KL 0.203 y Code KL 0.0217, frente a 0.206 y 0.0205 respectivamente para oQ2h-mtp. En tareas estandar tipo MMLU, HumanEval o GSM8K no hay datos publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 14.6 GB / 13.6 GiB de pesos residentes con SSD N-gram Offload activado; el KV cache y los buffers de runtime se anaden a esa cifra. Sin offload, la tabla n-gram de 40.961 GB / 38.148 GiB estaria en memoria.
- Tamanio total en disco: 55.521 GB / 51.708 GiB por componente (language model 13.176 GB / 12.271 GiB, n-gram embedding 40.961 GB / 38.148 GiB, vision 0.893 GB / 0.832 GiB, MTP head 0.492 GB / 0.458 GiB).
- GPU/plataformas compatibles: Apple Silicon con MLX. La informacion disponible no detalla modelos concretos de CPU Apple ni cantidades minimas de memoria unificada.
- No hay soporte documentado para GPUs NVIDIA (A100, H100, RTX 4090) en esta informacion: el formato oQh trellis es propio de oMLX y el formato affine 4-bit de MLX no es equivalente a GGUF ni a safetensors CUDA.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (requerido; versiones anteriores no pueden cargar el checkpoint). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras absolutas. La model card indica que la decodificacion en oQh es "unos pocos por ciento mas lenta" que en oQe al mismo nivel. No hay mediciones de tokens por segundo.
- Requisito adicional: en oMLX 0.8.6rc2 es necesario activar Trust Remote Code porque el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio; oMLX 0.8.6 y posteriores cargan ese codigo sin ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp | 56.823B logicos (35.038B LM, ~3B activos) | No disponible | oQ2h trellis, 3.205 b/peso LM; 7.817 b/peso total | Apache 2.0 | MLX / oMLX |
| Qwen/Qwen4-35B-A3B | 35.038B LM, ~3B activos | No disponible | BF16 en el modelo base | Apache 2.0 | Multiplataforma (segun el modelo base) |
| Qwen4-35B-A3B oQ2h-mtp (variante con tabla n-gram 4-bit) | 56.823B logicos | No disponible | oQ2h trellis con n-gram 4-bit | Apache 2.0 | MLX / oMLX |
| Qwen4-35B-A3B oQe (mismo nivel) | 56.823B logicos | No disponible | Affine/MLX estandar, 13.09-29.19 GB segun nivel | Apache 2.0 | Cualquier motor MLX compatible |

Comparacion relevante: frente al modelo base BF16, esta cuantizacion reduce el language model de un BF16 puro a 13.176 GB / 12.271 GiB con una media efectiva de 3.205 bits por peso, a cambio de una divergencia KL medible (0.203 en el conjunto Aya y 0.0217 en codigo en el nivel oQ2). Frente a la variante oQ2h-mtp con n-gram 4-bit, este build ocupa mas en disco pero no incrementa la memoria residente si se activa SSD N-gram Offload, con una penalizacion minima en KL (0.203 frente a 0.206 en Aya). No hay datos de modelos comparables de otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- Solo compatible con oMLX 0.8.6rc2 o posterior: las versiones anteriores no pueden cargar este checkpoint, y la decodificacion es unos pocos por ciento mas lenta que en formato oQe.
- En oMLX 0.8.6rc2 hay que habilitar Trust Remote Code, lo que implica ejecutar codigo Python del repositorio del autor; esto es un riesgo de seguridad en entornos no auditados.
- La cuantizacion a 2 bits introduce degradacion medible: la divergencia KL frente a BF16 en el nivel oQ2 es de 0.203 en el conjunto Aya y 0.0217 en codigo, con el consiguiente aumento potencial de errores y alucinaciones respecto al modelo BF16.
- La tabla n-gram de 20.480B parametros ocupa 40.961 GB / 38.148 GiB en BF16; sin SSD N-gram Offload no cabe en la mayoria de equipos Apple Silicon de consumo, y con offload la latencia depende del almacenamiento SSD.
- El checkpoint completo pesa 55.521 GB / 51.708 GiB, lo que exige espacio de disco considerable incluso si la mayor parte permanece en SSD.
- No hay informacion publicada sobre sesgos, idiomas exactos soportados, politicas de seguridad ni comportamiento en contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero debe cumplirse con las obligaciones de atribucion y de redistribucion del modelo base Qwen/Qwen4-35B-A3B.
- El autor y el runtime oMLX no son los desarrolladores del modelo base, por lo que la calidad del checkpoint depende de la cuantizacion y no esta validada de forma independiente en la informacion disponible.
- La informacion de descargas y likes (369 descargas, 21 likes) es limitada y no garantiza estabilidad de mantenimiento del repositorio.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX y cuantizador oQ: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
