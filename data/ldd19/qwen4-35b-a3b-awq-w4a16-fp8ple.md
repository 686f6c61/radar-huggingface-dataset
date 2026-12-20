# ldd19/Qwen4-35B-A3B-AWQ-W4A16-FP8PLE

## Resumen

`ldd19/Qwen4-35B-A3B-AWQ-W4A16-FP8PLE` es una cuantizacion comunitaria en int4 del modelo `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del propio identificador. No es un lanzamiento oficial de Qwen: la model card indica explicitamente que se trata de una cuantizacion no oficial publicada por el usuario `ldd19`, empaquetada en el formato `compressed-tensors` (`pack-quantized`) con un total de 45,4 GB en el repositorio.

La propuesta tecnica es una cuantizacion mixta: los expertos MoE enrutados se comprimen a int4 simetrico con tamano de grupo 128 y calibracion con reconocimiento de activaciones (estilo AWQ), mientras que la tabla de embeddings por capa se guarda en FP8 e4m3 y el resto de pesos permanece en bf16, identico al modelo base. El objetivo es reducir la huella de memoria de un modelo multimodal de imagen-texto a texto sin degradar en exceso la calidad de los expertos, que son la mayor parte de los parametros.

Su relevancia es practica: permite servir un MoE de 35B con capacidades de vision en hardware mas asequible que la version bf16, siempre que el motor de inferencia soporte la arquitectura Qwen4 MoE. La model card advierte de que se necesita SGLang en su rama principal o una nightly reciente de vLLM, y que los benchmarks estan en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tipo `qwen4_moe` |
| Parametros totales | 35B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | Aproximadamente 3B por token (segun el identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 (int4 simetrico, grupo 128) en expertos enrutados; FP8 e4m3 en embeddings por capa; bf16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, `compressed-tensors` (`pack-quantized`) |
| Tarea (pipeline) | image-text-to-text |
| Tamano del repositorio | 45,4 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4, con enrutamiento disperso: de los 35B de parametros totales solo se activan unos 3B por token, lo que reduce el coste de calculo por token frente a un modelo denso del mismo tamano. La cuantizacion actua sobre los expertos enrutados, que concentran la mayor parte del peso: se aplica int4 simetrico con grupo de 128 y calibracion consciente de activaciones al estilo AWQ, mientras que las tablas de embeddings por capa se almacenan en FP8 e4m3 y el resto de tensores (atencion, normalizaciones, proyecciones no expertas, cabezales) se mantiene en bf16 sin cambios respecto al original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base (por ejemplo, decodificacion especulativa o atencion lineal). La model card remite al archivo `README-base-Qwen4-35B-A3B.md` para los detalles del modelo original, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional con arquitectura MoE de activacion dispersa.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`): el pipeline declarado acepta imagenes junto con texto.
- Capacidad de codigo y matematicas: no confirmada por la model card, no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue gestionado, pero no se detalla.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y responder en conversaciones multi-turno; la cuantizacion int4 reduce el coste por instancia desplegada en comparacion con bf16.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de facturas, tickets o formularios escaneados, combinando el encoder de vision del modelo base con generacion de texto.
- Clasificacion y moderacion de contenido visual: etiquetado automatico de imagenes con justificacion textual en pipelines de revision de contenido, aprovechando la ventana de contexto del modelo base (no disponible en la ficha).
- Prototipado de agentes con vision en entornos de investigacion: al ser una cuantizacion de 45,4 GB, permite experimentar con un MoE de 35B en nodos con menos memoria que la version bf16, usando SGLang o vLLM nightly.
- Servicio de inferencia de bajo coste por token: con unos 3B de parametros activos, el modelo es adecuado para cargas de generacion de texto de alto volumen donde el coste de calculo por token importa mas que la calidad maxima.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de AWQ W4A16 frente al modelo base en tareas de imagen-texto, aunque los benchmarks del autor aun estan en curso.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de la cuantizacion facilita su uso comercial, sujeto a las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los benchmarks estan en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 45,4 GB en disco, por lo que la carga de pesos requiere al menos unos 46 GB de VRAM o memoria unificada; el pico real depende del motor y del tamano de lote y de la cache KV, no disponible.
- GPU recomendadas: no hay datos del autor; por tamano de pesos, encajan GPUs de 48 GB o mas (A6000, L40S, A100 80GB, H100 80GB) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) sin tecnicas adicionales de offload o cuantizacion mas agresiva, no documentadas.
- Opciones de despliegue: la model card exige un motor con soporte de Qwen4 MoE, concretamente SGLang en su rama principal o una nightly reciente de vLLM. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ldd19/Qwen4-35B-A3B-AWQ-W4A16-FP8PLE | 35B totales / ~3B activos (no verificado) | no disponible | apache-2.0 | Hugging Face, 21 descargas | Cuantizacion comunitaria AWQ W4A16 + FP8 PLE, 45,4 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (no verificado) | no disponible | apache-2.0 | Hugging Face | Version bf16 de referencia; mayor huella de memoria |
| Otros MoE de ~30-40B (por ejemplo, familias Qwen3-MoE o Mixtral) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Cuantizacion no oficial: no es un lanzamiento de Qwen; la calidad puede diferir de la version bf16 y los benchmarks del autor aun no estan publicados.
- Requiere motores especificos: SGLang main o vLLM nightly con soporte de Qwen4 MoE; otros motores (llama.cpp, Ollama, TGI) no estan soportados segun la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de vision.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no informados, por lo que no se puede garantizar un rendimiento multilingue concreto.
- Contexto: la longitud de contexto no esta documentada en la ficha; conviene verificarla en la model card del modelo base antes de usarlo en produccion.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base.
- Recuento de parametros no verificado: el tamano de 35B/3B proviene del identificador del modelo y no de un recuento confirmado.
- Madurez: solo 21 descargas y 0 likes en el momento de la consulta; el repositorio se creo y actualizo el 19 de diciembre de 2026, lo que indica un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ldd19/Qwen4-35B-A3B-AWQ-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card del modelo base referenciada en el repositorio: `README-base-Qwen4-35B-A3B.md` (no disponible como enlace directo en la informacion proporcionada)
