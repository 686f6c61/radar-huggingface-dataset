# assknju/qwen3-4b-heretic

## Resumen

Qwen3-4B-Heretic es una variante "abliterated" del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario assknju (con referencias en la model card a DreamFast). El proceso de abliteración se realizó con la herramienta Heretic v1.2.0, que identifica y neutraliza la dirección de activación responsable de las negativas del modelo, reduciendo los rechazos de 100/100 a 3/100 en las pruebas del autor sin divergencia KL medible.

El modelo conserva la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales, y está pensado principalmente como codificador de texto sin censura para modelos de generación de imágenes como Z-Image y FLUX.2 Klein 4B en flujos de ComfyUI. El autor distribuye cinco formatos cuantizados nativos de ComfyUI (FP8, INT8, INT4, NVFP4, MXFP8) además de los pesos en safetensors y variantes GGUF.

Su relevancia radica en que ofrece un codificador de texto con calidad cercana al original pero sin los filtros de rechazo que pueden degradar prompts creativos en pipelines de generación de imágenes. La licencia Apache 2.0 y la disponibilidad en múltiples cuantizaciones lo hacen desplegable tanto en GPUs de consumo como en entornos de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16, FP8 (E4M3 row-wise), INT8 (ConvRot row-wise), INT4 (W4A4 ConvRot), NVFP4 (E2M1), MXFP8, GGUF (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, formatos ComfyUI nativos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.000 millones de parámetros. Sobre ese checkpoint se aplicó abliteration con Heretic v1.2.0: se ejecutaron 200 trials de optimización que buscan la dirección de rechazo en el espacio de activaciones y la eliminan mediante edición de pesos. El trial 96 fue el seleccionado por combinar la menor tasa de rechazos (3/100 frente a 100/100 del original) con una divergencia KL de 0.0000, lo que según el autor indica que la intervención no dañó las capacidades del modelo.

No se detalla en la información disponible el volumen de tokens de entrenamiento original de Qwen3-4B ni la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Las cuantizaciones ComfyUI se generaron con SVD-guided learned rounding (AdaRound mediante convert_to_quant), que optimiza la dirección de redondeo de cada peso para minimizar el error de reconstrucción, en lugar de un redondeo naive round-to-nearest.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen3-4B.
- Codificación de texto para modelos de difusión: Z-Image y FLUX.2 Klein 4B en ComfyUI.
- Reducción drástica de negativas: 3/100 rechazos según las pruebas del autor, útil para prompts creativos que el modelo base rechazaría.
- Compatibilidad con transformers, llama.cpp (GGUF) y ComfyUI 0.30.0 o superior sin plugins.
- Soporte de cuantizaciones de 4 y 8 bits con aceleración hardware en GPUs Blackwell (NVFP4, MXFP8) y desquantización software en GPUs anteriores.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión o audio específicas de esta variante.

## Casos de uso

- Codificador de texto para Z-Image en ComfyUI: se carga el archivo FP8 o INT4 en `ComfyUI/models/text_encoders/` y se selecciona con el nodo ClipLoader para convertir prompts en embeddings sin rechazos por contenido.
- Codificador de texto para FLUX.2 Klein 4B: misma integración vía ClipLoader, con la ventaja de que la abliteración permite descripciones explícitas o estilizadas que el Qwen3-4B original podría bloquear.
- Generación de texto sin filtros en local: despliegue con llama.cpp usando el GGUF Q4_K_M (~2.3 GB) en una GPU de consumo para experimentación con prompts creativos.
- Prototipado de pipelines de imagen en GPUs de gama media: la variante INT4 (2.5 GB) o NVFP4 (2.7 GB) permite mantener el codificador en VRAM junto al modelo de difusión en tarjetas de 8-12 GB.
- Investigación sobre abliteration: el modelo sirve como caso de estudio reproducible del método Heretic y de su impacto medido en tasa de rechazos y divergencia KL.
- Evaluación de cuantizaciones: los cinco formatos ComfyUI permiten comparar fidelidad y velocidad entre FP8, INT8, INT4, NVFP4 y MXFP8 sobre el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas del proceso de abliteración: 3/100 rechazos (frente a 100/100 del base) y divergencia KL de 0.0000 en el trial seleccionado.

## Requisitos de hardware

- VRAM estimada: ~7.5 GB en bf16, ~4.2 GB en FP8/INT8/MXFP8, ~2.5-2.7 GB en INT4/NVFP4, ~2.3 GB en GGUF Q4_K_M.
- GPU recomendadas: RTX 4090 o superior para bf16; RTX 5090/5080 (Blackwell) para máximo rendimiento con NVFP4 y MXFP8; GPUs Ada/Hopper para FP8.
- Cabe en GPUs de consumo: sí, desde 8 GB de VRAM con cuantizaciones INT4 o NVFP4; las variantes FP8 requieren 12 GB o más para dejar espacio al modelo de difusión.
- Opciones de despliegue: transformers, llama.cpp (llama-server), ComfyUI 0.30.0 o superior, ComfyUI-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que NVFP4/MXFP8 son más rápidos en Blackwell y que la desquantización software funciona en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Heretic | 4.022 M | no disponible | Apache 2.0 | Abliterated, 5 formatos ComfyUI, GGUF |
| Qwen/Qwen3-4B | 4.022 M | no disponible | Apache 2.0 | Modelo base, rechazos 100/100 según el autor |
| FLUX.2 Klein 4B | no disponible | no disponible | no disponible | Modelo de difusión que usa este codificador |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce pero no elimina los rechazos: quedan 3/100 según las pruebas del autor.
- Hereda todas las limitaciones del Qwen3-4B original, incluidas posibles alucinaciones y sesgos del modelo base.
- Idioma declarado únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- El uso como codificador de texto sin censura puede generar contenido no apto; la responsabilidad de filtrado recae en el integrador.
- La model card referencia el repositorio `DreamFast/qwen3-4b-heretic` en los ejemplos de código, distinto del ID `assknju/qwen3-4b-heretic`; conviene verificar la ruta antes de descargar.
- El repositorio ocupa 145.8 GB por incluir todos los formatos; descargar solo el archivo necesario.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución al modelo base Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/assknju/qwen3-4b-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Heretic: https://github.com/p-e-w/heretic
- Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- convert_to_quant: https://github.com/silveroxides/convert_to_quant
- Discord del autor: https://discord.gg/AqmDnBjPvM
