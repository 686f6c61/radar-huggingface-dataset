# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt es una cuantización EXL3 de pesos empaquetados para el motor Basalt, publicada por abliter8-ai (euroKitty) a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral. El modelo original es un mixture-of-experts multimodal (texto e imagen) de 95.200 millones de parámetros totales, con unos 6.700 millones activos por token, ventana de contexto de 1.048.576 tokens y 512 expertos enrutados por capa de las que se seleccionan 10 por token más 1 experto compartido.

Este repositorio no distribuye pesos nuevos: contiene tres paquetes alternativos en formato `.basalt` (EXL3 de anchura mixta, cuantización gsq-rco) de 30,36 GiB, 40,04 GiB y 41,30 GiB, que corresponden a 2,18, 3,02 y 3,16 bits por peso. Cada paquete incluye el codificador visual Pixtral de 30 capas (unos 3,11 GiB) y la cabeza de predicción multi-token s125 entrenada por el autor. La relevancia actual está en que permite ejecutar un MoE multimodal de 95B con decodificación especulativa propia en GPUs NVIDIA Blackwell de consumo (RTX 5060 Ti y 5070 Ti de 16 GB, GB10 Grace Blackwell) y en DGX Spark.

El modelo está publicado bajo licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como "other") y su canal de despliegue es el motor Basalt, no compatible con llama.cpp, Ollama ni vLLM según la documentación del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal texto+imagen; 512 expertos enrutados por capa con 10 seleccionados por token más 1 experto compartido |
| Parametros totales | 95,2 mil millones |
| Parametros activos | Aproximadamente 6,7 mil millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 de anchura mixta (gsq-rco), tres paquetes: 2,18 bpw (30,36 GiB), 3,02 bpw (40,04 GiB) y 3,16 bpw (41,30 GiB); mínimo de 2,5 bits por experto enrutado en el paquete de 3,16 bpw |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other"); enlace a LICENSE.md en el repo de Mistral |
| Formato de pesos | `.basalt` (EXL3 empaquetado para el motor Basalt); repo de 233,8 GB con los tres paquetes (111,71 GiB de ficheros de modelo) |
| Biblioteca | basalt (librería `abliter8-ai/basalt`, versión v8) |
| Pipeline | image-text-to-text |
| Revision | `a484bd5ff929` |
| Tarea | Vision, texto e imagen como entrada |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con capas de expertos enrutados (512 expertos por capa, 10 activos por token, más un experto compartido), lo que da una ratio de activación de aproximadamente 7 % sobre 95,2B parámetros totales. El modelo acepta texto e imagen; la torre visual es un codificador Pixtral de 30 capas empaquetado en este repositorio en BF16/F32 (186 tensores `v.*` y 11 claves `mistral5.vision.*`, 3,11 GiB) y habilita entrada `image_url` en `/v1/chat/completions` con el flag `--vision dynamic` (o se desactiva con `--vision off`).

Sobre el entrenamiento del modelo base, la model card de Mistral no aporta aquí los datos de pretraining, composición del dataset ni si hubo RLHF/DPO, por lo que esos detalles no están disponibles en la información proporcionada. Donde sí hay datos es en el proceso de cuantización y destilación de decodificación especulativa: el checkpoint de Mistral incluye su propia cabeza de predicción multi-token (MTP) que adelanta 3 tokens, y el autor ha entrenado una cabeza MTP adicional llamada s125 que adelanta hasta 5 tokens, integrada en los paquetes `.basalt`, de modo que el motor puede hacer decodificación especulativa sin modelo borrador externo. Como drafter opcional independiente existe DFlash2 (`TensorFold/NemoChonk-Nano-95B-A7B-DFlash2`) y su versión cuantizada 8 bpw de abliter8-ai. La cuantización EXL3 gsq-rco usa anchura mixta: el paquete de 3,16 bpw mantiene al menos 2,5 bits por experto enrutado, mientras que el de 2,18 bpw baja de media a 2,18 bits por peso.

## Capacidades

- Generación de texto y razonamiento de largo alcance gracias a la ventana de 1.048.576 tokens.
- Comprensión de imágenes (image-text-to-text) mediante el codificador Pixtral de 30 capas incluido en cada paquete.
- Codificación y matemáticas: heredadas del modelo base, aunque no hay benchmarks publicados en la información disponible.
- Decodificación especulativa integrada con cabeza MTP s125 (hasta 5 tokens adelantados) y compatible con la cabeza MTP nativa de Mistral (3 tokens).
- Capacidad de cuantización EXTREMA: 95,2B en 30,36 GiB, pensada para GPUs de 16 GB y equipos con memoria de sistema limitada.
- Decodificación en GPUs NVIDIA Blackwell (RTX 5060 Ti, RTX 5070 Ti, GB10 Grace Blackwell).
- Soporte de la librería basalt (v8 / v0.10.0) con demos registradas en 8 ejecuciones sobre 3 combinaciones de dispositivo y motor.
- Carece de confirmación de muchas capacidades habituales (tool calling, function calling, agentes, modo thinking, audio, multilingüismo) en la información disponible; no están documentadas en la model card.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener hilos de conversación multi-turno muy largos, incluido historial completo de tickets y documentación, sin truncar; su coste de memoria activa (6,7B parámetros por token) permite ejecutarlo en un RTX 5060 Ti con el paquete de 2,18 bpw.
- Análisis de documentos extensos con imágenes: el paquete incluye el codificador Pixtral de 30 capas y admite `image_url`, lo que sirve para extraer datos de facturas, planos, tablas escaneadas y fotos junto a texto de referencia muy largo (libros, expedientes).
- Descripción y accesibilidad de imágenes: procesamiento masivo de capturas de pantalla y fotografías para generar alt-text y descripciones en pipelines de publicación, con salida ajustable según el paquete elegido (más bits por peso, más fidelidad).
- Inferencia local en estación de trabajo: con 30,36 GiB de pesos y una GPU de 16 GB más memoria de sistema, un desarrollador puede desplegar un MoE multimodal de 95B en local usando el motor Basalt y el drafter s125, reduciendo la latencia mediante decodificación especulativa.
- Enrutado de consultas con modelos mixtos: el esquema MoE de 512 expertos y 10 activos permite servir un único conjunto de pesos para multitud de dominios (código, redacción, visual) en una GPU consumer, con la ventaja de que cada token activa solo el 7 % de los parámetros.
- Prototipado de agentes visuales en DGX Spark: el paquete de 3,16 bpw está indicado por el autor para DGX Spark o GPUs Blackwell con 64 GB o más de RAM de sistema, lo que permite ejecutar el flujo completo (visión y texto) en un equipo aarch64 sin red.
- Evaluación comparativa de cuantizaciones EXL3: los tres paquetes (2,18, 3,02 y 3,16 bpw) permiten medir la degradación de calidad frente al modelo base en un rango de memoria concreto, con la salvedad de que 3,02 bpw queda sustituido por 3,16 bpw según el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta mediciones de ejecución (8 ejecuciones sobre RTX 5070 Ti 16 GB, GB10 Grace Blackwell y RTX 5060 Ti 16 GB con Basalt v8/v0.10.0), cuyos valores concretos no aparecen en el fragmento proporcionado.

## Requisitos de hardware

- VRAM de modelo: 30,36 GiB (paquete 2,18 bpw), 40,04 GiB (3,02 bpw) o 41,30 GiB (3,16 bpw). Hay que sumar la caché de contexto, que no está cuantificada, y cada paquete ya incluye la torre Pixtral (3,11 GiB) y la cabeza s125.
- GPU verificado por el autor: NVIDIA GeForce RTX 5070 Ti (16 GB GDDR7), RTX 5060 Ti (16 GB) y NVIDIA GB10 Grace Blackwell Superchip (DGX Spark, DGX OS 7 Ubuntu 24.04.4 LTS aarch64). Todas las ejecuciones registradas son con Basalt v8 o v0.10.0.
- En GPUs de 16 GB el paquete de 2,18 bpw debe combinarse con memoria de sistema/RAM; el propio autor indica que el paquete de 3,16 bpw va dirigido a DGX Spark o GPUs Blackwell con 64 GB o más de RAM del sistema.
- La etiqueta `blackwell` restringe el ejecutable Basalt a GPUs NVIDIA Blackwell en el estado actual; no se documenta soporte para A100, H100, RTX 4090 ni RTX 3090.
- Motor de despliegue: Basalt (https://github.com/abliter8-ai/basalt). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` es propietario del motor, por lo que esas alternativas no son opciones documentadas.
- Latencia y throughput: no hay cifras en la información disponible; solo se indica que hay 8 ejecuciones registradas y que la decodificación especulativa usa la cabeza s125 (hasta 5 tokens) o la MTP nativa (3 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt | 95,2B | ~6,7B | 1.048.576 | texto + imagen | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere motor Basalt |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | ~6,7B | 1.048.576 | texto + imagen | mistral-5-ecosystem-open-weight-license | Hugging Face, safetensors originales |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2B | ~6,7B | 1.048.576 | texto + imagen (drafter opcional) | no disponible | Hugging Face |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada; la comparativa se limita a las variantes del mismo modelo y sus derivados.

## Limitaciones y advertencias

- La cuantización EXL3 a 2,18 bpw reduce la precisión drásticamente; el propio autor indica que el paquete de 3,16 bpw es el más cercano al modelo sin cuantizar y que 3,02 bpw está sustituido por 3,16 bpw, por lo que un uso exigente debería considerar 3,16 bpw o el modelo base en semiprecisión.
- El repositorio ocupa 233,8 GB en total pero solo se debe descargar un paquete; descargar los tres es un error común y no aporta nada.
- Licencia `mistral-5-ecosystem-open-weight-license` (other): puede tener condiciones específicas de uso comercial, atribución y redistribución; hay que leer el LICENSE.md de Mistral antes de explotarlo, ya que no es equivalente a Apache 2.0 ni MIT.
- Dependencia de un motor propietario y de GPUs NVIDIA Blackwell: no hay ruta documentada para A100, H100 ni GPUs AMD/Apple. La etiqueta `abliteration` y el autor `abliter8-ai` sugieren un fine-tuning que elimina mecanismos de rechazo; las salvaguardas del modelo original pueden estar relajadas, por lo que no debería desplegarse en aplicaciones expuestas sin filtros de seguridad propios.
- Riesgo de alucinación no evaluado: no hay benchmarks que cuantifiquen la fidelidad factual ni la degradación tras la cuantización y la ablación.
- El modelo no documenta idiomas soportados; no se puede asumir cobertura multilingüe más allá de lo que el autor escriba en documentos adicionales.
- La versión revisada es `a484bd5ff929`; el repositorio se actualizó el 26 de diciembre de 2026 y los ficheros pueden cambiar (hay revisiones anteriores con 3,02 bpw).
- La cabeza drafter s125 no es un fichero independiente, va embebida en cada `.basalt`; el drafter DFlash2 es opcional y no está incluido.
- Al ir empaquetado para Basalt v8, las interfaces de API (por ejemplo, `/v1/chat/completions` con `image_url` y flags `--vision dynamic` / `--vision off`) se rigen por las versiones del motor, no por un estándar abierto como llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt
- Ficheros en la revisión actual: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt/tree/a484bd5ff9294c73c357ecb252f6f8ec639d68a1
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revisión del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Drafter opcional DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- DFlash2 en 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Script de entrenamiento de la cabeza MTP s125: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO/blob/aba210c67bb6e5c1f0df42966937c5d2257f412e/scripts/mtp_train_v2.py
- AGENTS.md del repositorio: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt/blob/main/AGENTS.md
- Papers referenciados en las etiquetas: arXiv 2406.11235, arXiv 2604.18556, arXiv 2605.00649
