# HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DT-Native es una conversión comunitaria del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario HCHs. No se trata de un modelo nuevo ni de un afinado: el autor declara que la conversión es sin pérdida y que preserva todos los valores, formas y tipos de dato de los tensores originales, incluidos los expertos MXFP4 empaquetados y sus escalas. No añade entrenamiento ni recuantización adicional.

El valor del artefacto es el formato: los pesos se distribuyen en tres ficheros `.dt` propietarios del motor `doit` (núcleo, 14.336 expertos enrutados más 512 expertos MTP, y codificador de visión), lo que permite ejecutar un modelo de mezcla de expertos de 95.000 millones de parámetros con unos 7.000 millones activos en hardware AMD RDNA 3/4 con ROCm. Es relevante para quien quiera probar pesos Mistral de gran escala en GPU de consumo o workstation AMD sin depender de formatos estándar.

El repositorio ocupa 63,3 GB y está bajo la licencia Mistral 5 Ecosystem Open-Weight License, no bajo la licencia MIT del motor `doit`. La ficha se basa exclusivamente en la model card y en los metadatos disponibles; no hay resultados de benchmarks ni datos de entrenamiento publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificador de visión y cabezas MTP; detalles de capas no disponibles |
| Parámetros totales | 95B (según el nombre del checkpoint) |
| Parámetros activos | 7B (según el nombre del checkpoint) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 nativo para expertos (14.336 expertos enrutados y 512 expertos MTP), con escalas originales; sin recuantización adicional |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (el código del motor `doit` es MIT) |
| Formato de pesos | `.dt` nativo de `doit` (`nano-core.dt`, `nano-experts.dt`, `nano-vision.dt`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint base es una mezcla de expertos de tipo transformer con 95.000 millones de parámetros totales y 7.000 millones activos, según la nomenclatura del identificador. La model card de esta conversión desglosa los componentes en tres particiones: el núcleo contiene el modelo de lenguaje, los expertos compartidos, el router, los pesos comunes de MTP, el tokenizador y los metadatos originales; la partición de expertos contiene 14.336 expertos enrutados y 512 expertos MTP; y la partición de visión incluye el codificador de visión, el fusionador de parches (patch merger) y el adaptador. Esta estructura confirma que el modelo es multimodal (texto e imagen) y que incorpora cabezas de predicción multi-token (MTP) de la familia Mistral.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni sobre innovaciones técnicas del modelo base. Respecto a esta conversión concreta, el único dato técnico relevante es que conserva la representación MXFP4 nativa de los expertos que suministra Mistral, verificable mediante un comprobador que reconstruye cada flujo de bytes safetensors original y compara su SHA-256 con el manifiesto upstream. Esa verificación acredita fidelidad de almacenamiento, no paridad de inferencia. El motor `doit` incluye MTP3 y expertos borrador residentes en GPU cuando hay memoria suficiente.

## Capacidades

- Generación de texto y razonamiento, presumiblemente con modo de pensamiento asociado a las cabezas MTP3 del motor, aunque la model card no detalla el comportamiento.
- Procesamiento de imágenes mediante el codificador de visión, el fusionador de parches y el adaptador incluidos en `nano-vision.dt`.
- Mezcla de expertos con 14.336 expertos enrutados, lo que implica un gran volumen de conocimiento parametrizado con un coste de cómputo por token reducido (aproximadamente 7B activos).
- Predicción multi-token (MTP) para decodificación acelerada.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes en la información disponible.
- Cobertura multilingüe: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de modelos MoE de gran escala en GPU AMD: el formato `.dt` y el runtime basado en ROCm PyTorch e HIP RTC permiten cargar un modelo de 95B/7B activos en tarjetas RDNA 3/4, un escenario donde las herramientas habituales (vLLM, llama.cpp) no cubren este formato.
- Investigación sobre cuantización MXFP4 nativa: al conservar los expertos empaquetados y sus escalas sin recuantizar, el repositorio sirve como referencia verificable (SHA-256 frente al manifiesto upstream) para estudiar el impacto de MXFP4 frente a FP8 o BF16.
- Pruebas de decodificación especulativa con MTP3: el motor aprovecha las cabezas MTP del checkpoint para acelerar la decodificación, lo que permite medir ganancias de throughput reales sobre hardware de consumo.
- Prototipado multimodal texto-imagen: la partición de visión permite tareas de descripción de imágenes, extracción de información de documentos escaneados o razonamiento visual en entornos locales, siempre que el usuario disponga de suficiente VRAM o descarga desde SSD.
- Validación de paridad de conversiones: el comando `doit_dt verify` reconstruye los safetensors originales, por lo que es útil para auditar pipelines de conversión de pesos de terceros.
- Desarrollo de servidores de inferencia locales: el repositorio incluye `server.py` con una API local, adecuado para desplegar un endpoint de pruebas interno en una estación de trabajo AMD sin servicios en la nube.
- Comparación de arquitecturas MoE de 95B en entornos con presupuesto de memoria limitado: los 7B activos hacen viable la inferencia interactiva frente a un modelo denso del mismo tamaño, aunque con offloading a SSD como mecanismo de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y la única verificación documentada es la de integridad de almacenamiento (SHA-256 de los flujos safetensors reconstruidos).

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 63,3 GB; la inferencia necesita cargar al menos el núcleo y los expertos activos en GPU, con offloading a SSD para el resto de expertos enrutados, según indica la guía de configuración del motor.
- GPU recomendadas: AMD RDNA 3 y RDNA 4 con ROCm; el runtime experimental usa ROCm PyTorch y HIP RTC. No hay soporte documentado para GPU NVIDIA (A100, H100, RTX 4090) ni para Apple Silicon.
- GPU de consumo: el motor está orientado a RDNA 3/4, por lo que tarjetas como las de la serie RX 7000/9000 en AMD serían el objetivo; no se especifican modelos concretos ni capacidad de VRAM mínima.
- Opciones de despliegue: exclusivamente `doit` (`python server.py --model-dir ...`) y el motor/convertidor del proyecto `doit`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.dt` es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DT-Native | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | `.dt` (doit) | Conversión comunitaria sin pérdida del checkpoint Mistral; runtime AMD ROCm |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | safetensors (original) | Checkpoint upstream; hardware y formato estándar |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No hay información de modelos comparables en la búsqueda web |

## Limitaciones y advertencias

- La conversión no ha sido entrenada ni recuantizada; cualquier defecto del modelo base se hereda íntegramente.
- La verificación SHA-256 acredita integridad de almacenamiento, no paridad de inferencia: el comportamiento en el runtime `doit` puede diferir del checkpoint original.
- El runtime es experimental y está limitado a AMD RDNA 3/4 con ROCm; no hay soporte documentado para CUDA ni para CPU.
- El formato `.dt` es propietario de `doit`; de lo contrario no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- La licencia no es MIT: los pesos quedan bajo Mistral 5 Ecosystem Open-Weight License, con condiciones comerciales separadas que deben leerse completas antes de usar en producción.
- No hay datos de idiomas soportados, sesgos conocidos ni tasas de alucinación en la información disponible.
- El repositorio no registra descargas ni likes (0 en ambos) en el momento de la consulta, por lo que no existe evidencia pública de uso o validación por terceros.
- No se declara afiliación con Mistral; se trata de un trabajo comunitario y no oficial.
- La ventana de contexto no está documentada, lo que impide planificar aplicaciones que dependan de prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native
- Archivos del modelo: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native/tree/main
- Checkpoint original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checksums y informe de reconstrucción: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native/blob/main/nano-native.json
- Motor `doit`: https://github.com/hanchangha1127/doit
- Guía de configuración del motor: https://github.com/hanchangha1127/doit/blob/main/agent.md
- Licencia de los pesos (LICENSE.md del repositorio): https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native/blob/main/LICENSE.md
- Licencia MIT del código del motor: https://github.com/hanchangha1127/doit/blob/main/LICENSE
- Parte núcleo: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native/resolve/main/nano-core.dt
- Parte de expertos: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native/resolve/main/nano-experts.dt
- Parte de visión: https://huggingface.co/HCHs/NemoChonk-Nano-95B-A7B-Preview-DT-Native/resolve/main/nano-vision.dt
