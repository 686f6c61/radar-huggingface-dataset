# abliter8-ai/NemoChonk-Nano-95B-A7B-Radiance-IQ8R

## Resumen

NemoChonk-Nano-95B-A7B-Radiance-IQ8R es un paquete cuantizado en 8 bits (formato IQ8R) del modelo mixto de expertos NemoChonk Nano 95B de Mistral, publicado por el usuario abliter8-ai dentro del ecosistema euroKitty. El modelo base tiene 95.200 millones de parámetros, de los que se activan aproximadamente 6.700 millones por token, y acepta texto e imagen con una ventana de contexto de 1.048.576 tokens.

La relevancia de este repositorio reside en que empaqueta el modelo en contenedores Radiance de un solo archivo de 55,15 GiB preparados para GPUs AMD con ROCm (probado en Radeon 8060S, arquitectura Strix Halo, gfx1151), e incluye una cabeza de predicción multi-token propia (s125) que redacta hasta 5 tokens de forma especulativa. Se ofrecen dos variantes de peso idéntico: una alineada y otra con una edición de reducción de rechazos (abliteración de rango 3) integrada. El repositorio ha registrado 125 descargas y fue creado el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts transformer multimodal con codificador de visión Pixtral de 30 capas (BF16) |
| Parametros totales | 95.200 millones |
| Parametros activos | Aproximadamente 6.700 millones por token (512 expertos enrutados por capa, 10 seleccionados por token más 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | IQ8R (rotación fwht128, group=128) en el tronco, i8 en la cabeza de salida, MXFP4 sin pérdida en los expertos enrutados, BF16 en el codificador de visión |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Contenedor Radiance NSCK (.rad), más adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo mixture-of-experts de Mistral, con 95.200 millones de parámetros totales y unos 6.700 millones activos por token. Cada capa de expertos contiene 512 expertos enrutados, de los que se seleccionan 10 por token junto con un experto compartido. La entrada admite texto e imagen mediante un codificador de visión Pixtral de 30 capas, que este repositorio conserva en BF16. La ventana de contexto alcanza 1.048.576 tokens.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset y si hubo RLHF o DPO) no se ha publicado información en la información disponible. Las innovaciones técnicas documentadas corresponden al empaquetado y a la decodificación especulativa: el checkpoint de Mistral incluye una cabeza de predicción multi-token (MTP) que redacta 3 tokens por adelantado, y abliter8-ai ha entrenado además su propia cabeza MTP, denominada s125, que redacta hasta 5 tokens. Los expertos enrutados se mantienen en MXFP4 sin pérdida y el tronco se cuantiza a IQ8R. Existe un decodificador opcional independiente, DFlash2, y una copia EXL3 de 8 bits por peso más ligera.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text) gracias al codificador de visión Pixtral.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y conversaciones largas.
- Decodificación especulativa nativa con la cabeza MTP de Mistral (3 tokens) o con la cabeza s125 entrenada por el autor (hasta 5 tokens).
- Variante aliterada con reducción de rechazos de rango 3 integrada en los pesos, más un adaptador LoRA opcional (2,21 MiB).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de audio: no disponibles.
- No se documentan modos de razonamiento explícitos ni etiquetas think.

## Casos de uso

- **Procesamiento de documentos extensos con imágenes**: el modelo acepta texto e imagen y dispone de 1.048.576 tokens de contexto, por lo que puede analizar contratos, informes o expedientes completos con figuras y tablas incrustadas sin trocear el documento.
- **Atención al cliente automatizada**: la ventana de contexto permite mantener conversaciones multi-turno largas y recordar el historial completo del cliente; el paquete aliterado reduce los rechazos a peticiones legítimas.
- **Generación de código en producción**: el modelo puede integrarse en pipelines de desarrollo, aunque en la información disponible no se confirma soporte de tool calling ni su rendimiento en benchmarks de código.
- **Despliegue local en hardware AMD**: los contenedores Radiance están probados en Radeon 8060S (Strix Halo), lo que permite ejecutar un modelo de 95.200 millones de parámetros en una GPU unificada de consumo con 55,15 GiB de memoria.
- **Inferencia de baja latencia con decodificación especulativa**: la cabeza s125 redacta hasta 5 tokens y muestra una aceptación de 3 tokens del 45,1–48,1 %, lo que reduce el número de pasos de decodificación sin cargar un modelo borrador adicional.
- **Análisis visual con salida textual**: clasificación y descripción de imágenes, extracción de datos de capturas o escaneos y respuesta a preguntas sobre imágenes dentro de un flujo multimodal.
- **Investigación sobre aliteración**: el adaptador LoRA de rango 3 permite aplicar o retirar la edición de reducción de rechazos sobre el modelo base sin modificar los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento registrados son de decodificación especulativa: la cabeza s125 alcanza una aceptación de 3 tokens del 45,1–48,1 % en dos ejecuciones registradas sobre una Radeon 8060S con el motor `stilldeadcode/radiance:2.12.0`.

## Requisitos de hardware

- **VRAM estimada para inferencia**: cada paquete IQ8R ocupa 55,15 GiB; hace falta memoria unificada o dedicada equivalente a la del contenedor completo, más margen para el contexto y el codificador de visión.
- **GPU recomendadas**: la única plataforma probada es AMD Radeon 8060S (Strix Halo, gfx1151) con ROCm. Otros hardware no están probados, lo que no implica falta de soporte.
- **GPU de consumo**: cabe en una Radeon 8060S de 128 GB de memoria unificada; en GPUs de consumo con menos de 64 GB de memoria dedicada no es viable a esta cuantización.
- **Opciones de despliegue**: motor Radiance (`stilldeadcode/radiance:2.12.0`, imagen de contenedor) con contenedores .rad; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles. Solo se registra la aceptación de 3 tokens por paso de la cabeza s125 (45,1–48,1 %).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Radiance-IQ8R (este repositorio) | 95.200 M / 6.700 M | 1.048.576 | mistral-5-ecosystem-open-weight-license | Contenedor Radiance IQ8R, 55,15 GiB por paquete |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.200 M / 6.700 M | 1.048.576 | mistral-5-ecosystem-open-weight-license | Checkpoint original de Mistral |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | No disponible | No disponible | No disponible | Copia EXL3 de 8 bits por peso del decodificador opcional |

No se dispone en la información proporcionada de modelos comparables de otras familias con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- **Riesgo de alucinación**: como cualquier modelo generativo de este tamaño, puede producir contenido plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- **Licencia**: la licencia mistral-5-ecosystem-open-weight-license no es de código abierto estándar; hay que revisar sus términos antes de un uso comercial.
- **Idiomas**: no se documentan los idiomas soportados; el rendimiento en castellano no está confirmado.
- **Aliteración**: el paquete `abliter8` incluye una edición de reducción de rechazos que puede aumentar la probabilidad de respuestas inapropiadas; el paquete `s125` conserva el comportamiento original de Mistral.
- **Hardware**: solo está probado en AMD ROCm con Radeon 8060S y el motor Radiance 2.12.0; no hay pruebas con CUDA, vLLM o llama.cpp.
- **Formato propietario**: los contenedores .rad no son safetensors ni GGUF, por lo que no se pueden cargar directamente con las herramientas habituales de inferencia.
- **Tool calling y agentes**: no se documenta soporte de function calling ni de evaluación en tareas de agente.
- **MTP opcional**: la decodificación especulativa con la cabeza s125 requiere que el motor admita esa característica.

## Enlaces

- [Hugging Face: abliter8-ai/NemoChonk-Nano-95B-A7B-Radiance-IQ8R](https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-Radiance-IQ8R)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Licencia](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md)
- [Repositorio euroKitty](https://github.com/abliter8-ai/euroKitty)
- [Script de entrenamiento MTP](https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py)
- [Decodificador DFlash2](https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2)
- [Copia EXL3 de 8 bits](https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw)
- [Archivos de la revisión actual](https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-Radiance-IQ8R/tree/0205aa41407a867e25bc8d4415aecba645724011)
