# mlx-community/Qwen4-35B-A3B-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). El checkpoint lo publica la comunidad mlx-community y esta optimizado para ejecutarse con MLX, el framework de Apple para inferencia en silicio propio. El modelo base activa 3B parametros de un total de 35B en el backbone de lenguaje, lo que permite un equilibrio entre calidad y coste computacional.

La version cuantizada incorpora tres componentes adicionales sobre el backbone: un embedding n-gram de 20B parametros, un cabezal de prediccion multi-token (MTP) de 2B y un codificador de vision de 0,447B. En total, el checkpoint almacena 56,82B de pesos logicos en 38,98 GiB, con una media efectiva de 5,893 bits por peso. La cuantizacion oQ5e asigna bits por sensibilidad medida de cada capa, con una politica propia para la tabla n-gram (minimo 4 bits).

Es relevante ahora porque demuestra la viabilidad de ejecutar un modelo MoE vision-lenguaje de gran tamano en hardware Apple con un formato de cuantizacion que preserva calidad mediante redondeo por matriz de importancia y refit de escala y sesgo. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams |
| Parametros totales | 56.823.261.843 (backbone 35.038B + n-gram 20.480B + vision 0.447B + MTP 0.859B) |
| Parametros activos | 3B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e mixta: affine 5-bit grupo 64, 6-bit grupo 64, 8-bit grupo 128, 8-bit grupo 64, BF16, n-gram affine 5-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un backbone MoE de 35B parametros con 3B activos por token, un codificador de vision de 0,447B, una tabla de embedding n-gram de 20,48B y un cabezal MTP de 0,859B. La arquitectura del backbone integra Gated DeltaNet (una variante de atencion lineal con estado recurrente), Qwen Sparse Attention (QSA) para atencion dispersa y Gated Residual streams. El cabezal MTP permite decodificacion especulativa multi-token, acelerando la generacion.

La cuantizacion oQ5e, realizada con oMLX v0.8.5, asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un refit de minimos cuadrados ponderados de escala y sesgo. Los tensores no cuantizados, incluyendo el codificador de vision, se almacenan en BF16. La tabla n-gram se cuantiza con su propia politica (minimo 4 bits) fuera del presupuesto de bits de los pesos residentes. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en el backbone MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision.
- Decodificacion especulativa multi-token gracias al cabezal MTP, con aceleracion de inferencia.
- Recuperacion aumentada mediante tabla de embedding n-gram de 20B parametros.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el checkpoint MLX permite ejecutar un MoE vision-lenguaje de 35B en un unico equipo, con la tabla n-gram en SSD (24,7 GiB en memoria) o en RAM (39,0 GiB), adecuado para desarrolladores que trabajan sin GPU dedicada.
- Descripcion y analisis de imagenes en local: el codificador de vision y el pipeline image-text-to-text permiten tareas de captioning, VQA o extraccion de informacion de documentos sin enviar datos a la nube.
- Prototipado de asistentes multimodales: la combinacion de vision, texto y decodificacion MTP acelera iteraciones en entornos de desarrollo con MLX y oMLX.
- Generacion de texto con contexto largo: el backbone MoE con 3B activos reduce el coste por token frente a modelos densos de tamano similar, util para resumenes y redaccion asistida.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para evaluar tecnicas de cuantizacion mixta (oQe) y su impacto en calidad frente al modelo base en BF16.
- Despliegue de bajo consumo en portatiles Apple: el modo SSD N-gram Offload reduce la huella en memoria a 24,7 GiB, permitiendo ejecutar el modelo en equipos con 32 GB de RAM unificada.
- Evaluacion de decodificacion especulativa: el cabezal MTP actualizado permite medir ganancias de throughput en pipelines de generacion sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 39,0 GiB con la tabla n-gram en memoria (modo por defecto); 24,7 GiB con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- GPU recomendadas: hardware Apple con silicio propio (serie M) y memoria unificada suficiente; no aplica a GPU NVIDIA por el formato MLX.
- Cabe en consumer GPU: no en GPU NVIDIA consumer; en Apple, requiere al menos 32 GB de memoria unificada para el modo offload y 48 GB o mas para el modo por defecto.
- Opciones de despliegue: MLX y oMLX (v0.8.5 o superior); requiere activar Trust Remote Code por el tokenizador y el chat rendering en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada; el cabezal MTP actualizado mejora la velocidad de decodificacion segun la model card, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5e-mtp | 56,8B (35B backbone) | 3B | no disponible | Apache 2.0 | MLX safetensors 5-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B backbone | 3B | no disponible | Apache 2.0 | safetensors BF16 |
| Alternativas MoE vision-lenguaje de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el chat rendering ejecutan codigo Python incluido en el repositorio, lo que implica riesgos de seguridad si no se audita.
- Formato exclusivo MLX: no es directamente compatible con vLLM, llama.cpp, Ollama o TGI; el despliegue queda limitado a hardware Apple y al stack MLX/oMLX.
- La cuantizacion a 5,893 bits medios puede degradar la calidad frente al modelo base en BF16, especialmente en tareas de razonamiento complejo o vision.
- La tabla n-gram de 20B parametros anade 15,4 GB de almacenamiento y consume memoria significativa; el modo offload a SSD puede aumentar la latencia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad para este checkpoint.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los componentes de terceros.
- No se han publicado benchmarks de este checkpoint cuantizado; el rendimiento real debe validarse en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ5e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mejora oQe: https://github.com/jundot/omlx/pull/4930
- PR de refit de redondeo oQe: https://github.com/jundot/omlx/pull/5292
