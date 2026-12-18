# hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit

## Resumen

Qwen4-35B-A3B-abliterated-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo Qwen/Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de la familia Qwen4 desarrollada por Alibaba. La ficha corresponde a una variante "abliterated" (tambien etiquetada como uncensored), es decir, con las direcciones de rechazo suprimidas mediante tecnicas de edicion de pesos, publicada por el usuario hiyori-akane.

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B), lo que reduce el coste computacional por inferencia frente a un modelo denso equivalente. La cuantizacion MLX 4-bit esta orientada a ejecucion local en hardware Apple Silicon (M-series), y el pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto.

La relevancia de esta ficha es acotada: se trata de una publicacion de terceros con cero descargas en el momento de la consulta, acceso restringido (gated) y sin datos de benchmarks publicados. Debe tratarse como un artefacto experimental de la comunidad, no como una distribucion oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Otros datos: tamano del repositorio 32,1 GB; libreria `mlx`; acceso restringido (gated); modelo base `Qwen/Qwen4-35B-A3B`; pipeline `image-text-to-text`; creado el 2026-12-06 y actualizado el 2026-12-09.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE), identificado por el tag `qwen4_moe` y por la nomenclatura del modelo base Qwen4-35B-A3B. En un MoE de este tipo, cada token activa solo un subconjunto de expertos, de modo que el coste de inferencia se aproxima al de un modelo denso de ~3B de parametros activos mientras la capacidad total de parametros alcanza los 35B. El pipeline `image-text-to-text` indica que el modelo base acepta imagenes junto con texto como entrada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base en la informacion proporcionada. La variante "abliterated" implica una modificacion post-entrenamiento de los pesos para suprimir la direccion de rechazo, pero no se documenta el metodo exacto (por ejemplo, ortogonalizacion de activaciones) ni el impacto en capacidades. La cuantizacion MLX 4-bit es una transformacion de pesos para ejecucion en Apple Silicon, no un reentrenamiento.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Entrada multimodal image-text-to-text: el pipeline declarado sugiere capacidad de procesar imagenes junto con texto.
- Razonamiento y generacion de codigo: capacidad esperable del modelo base Qwen4, aunque no verificada en esta ficha por ausencia de benchmarks.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a japones e ingles segun los tags de idioma.
- Modo "uncensored": la edicion abliterated reduce los rechazos del modelo, lo que puede alterar el comportamiento en consultas sensibles.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: la cuantizacion MLX 4-bit permite cargar un MoE de 35B en memoria unificada de equipos M-series, algo inviable con pesos en precision completa en hardware consumer.
- Prototipado de asistentes conversacionales en japones e ingles: el modelo puede mantener dialogos multi-turno en ambos idiomas, aunque la longitud de contexto no esta documentada.
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning o respuesta a preguntas sobre imagenes en entornos locales.
- Investigacion sobre edicion de pesos y seguridad: la variante abliterated sirve como objeto de estudio para analizar el efecto de suprimir direcciones de rechazo en un MoE cuantizado.
- Evaluacion comparativa de cuantizaciones MLX: util para medir la degradacion de calidad de 4-bit frente a pesos originales en un modelo MoE grande.
- Experimentacion academica sin requisitos de produccion: dado el acceso restringido y la ausencia de benchmarks, es adecuado para pruebas exploratorias, no para despliegues criticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 32,1 GB en formato MLX 4-bit; se requiere memoria unificada suficiente para cargar los pesos mas el overhead de inferencia (orientativamente 36-40 GB, estimacion no oficial).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M-series Pro/Max/Ultra); no esta pensado para GPU NVIDIA en formato MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta con 36 GB o mas de memoria unificada; no en GPU consumer NVIDIA con 24 GB en este formato.
- Opciones de despliegue: framework MLX (libreria declarada); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-MLX-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | Gated, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Modelo base oficial |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | comunidad |

La comparativa se limita al modelo base oficial y a variantes de comunidad; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La edicion abliterated suprime los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o danino y reduce las salvaguardas del modelo base.
- Riesgo de alucinacion: no cuantificado; la cuantizacion 4-bit puede degradar la calidad respecto a los pesos originales.
- Idiomas limitados a japones e ingles segun los tags; el rendimiento en castellano no esta documentado.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Publicacion de terceros con cero descargas y sin benchmarks: no apta para produccion sin evaluacion propia.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM a partir del nombre del modelo.
- El formato MLX limita el despliegue a hardware Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
