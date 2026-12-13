# Harsha001/LFM3-VL-2B-ROCmFPX

## Resumen

LFM3-VL-2B-ROCmFPX es una cuantización comunitaria del modelo vision-lenguaje LiquidAI/LFM3-VL-2B de Liquid AI, un modelo de 2B parámetros diseñado para comprensión de imágenes, documentos, gráficos y capturas de pantalla en dispositivos locales. Esta versión concreta la publica el usuario Harsha001 y utiliza el formato ROCmFPX, un fork de llama.cpp orientado a tipos de peso de baja precisión para GPUs AMD, Vulkan y HIP/ROCm. El objetivo es hacer viable la inferencia multimodal en hardware de consumo y en placas integradas como AMD Strix Halo.

El modelo base emplea la arquitectura LFM3 de Liquid AI, con 1.728.801.742 parámetros reales según los pesos en safetensors del modelo original, y se distribuye como GGUF con un proyector visual separado que debe cargarse mediante `--mmproj`. La cuantización incluye variantes de 8, 6 y 4 bits, con una divergencia KL medida frente al BF16 que permite elegir el equilibrio entre calidad y tamaño. El archivo de 6 bits es el recomendado por el autor y supera al Q6_K estándar de llama.cpp en la misma huella de disco.

La relevancia de esta ficha es doble: por un lado documenta una alternativa práctica para ejecutar un VLM de 2B en GPUs AMD sin depender de CUDA; por otro, advierte de que los archivos serán eliminados en las próximas semanas según el aviso del propio autor (13 de diciembre de 2026), por lo que su disponibilidad a medio plazo no está garantizada. No es un lanzamiento oficial de Liquid AI y no se ha probado en hardware AMD real, solo en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base LFM3-VL de Liquid AI) con proyector visual separado; detalles internos no disponibles |
| Parámetros totales | 1.728.801.742 (pesos safetensors del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ROCmFPX 8 bits (`Q8_0_ROCMFPX`), ROCmFPX 6 bits (`Q6_0_ROCMFPX`), ROCmFP4-FAST 4 bits para Strix Halo; proyectores visuales en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial permitido a empresas con ingresos anuales inferiores a 10 millones de dólares |
| Formato de pesos | GGUF (llama.cpp fork ROCmFPX) más `mmproj` GGUF para visión |
| Tamaño de archivos | 1,80 GB (8 bits), 1,43 GB (6 bits), 1,06 GB (4 bits Strix); proyectores de 0,20 GB y 0,38 GB |
| Divergencia KL vs BF16 | 0,0032 (8 bits), 0,0162 (6 bits), 0,209 (4 bits Strix) |
| Coincidencia de token top vs BF16 | 96,4% (8 bits), 93,3% (6 bits), 76,5% (4 bits Strix) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B es un modelo vision-lenguaje de Liquid AI orientado a comprensión de imágenes y documentos en el dispositivo. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron etapas de RLHF o DPO. La arquitectura interna del transformer, el mecanismo de atención y la longitud de contexto del modelo base no se especifican en la documentación proporcionada.

La aportación técnica de esta publicación es el proceso de cuantización. Se parte de una conversión BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork ROCmFPX, se genera una importance matrix sobre el corpus de calibración `calibration_datav3` en fragmentos de 512 tokens y se cuantiza con `llama-quantize --imatrix`. El archivo de 6 bits emplea `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos y la aplica en tiempo de ejecución sin configuración adicional, además de `--token-embedding-type q6_K`. El archivo de 4 bits para Strix Halo usa pesos ROCmFP4-FAST con atención y capa de salida en 8 bits, lo que reduce la huella pero incrementa la divergencia respecto al BF16.

## Capacidades

- Generación de texto e inferencia conversacional multi-turno (etiqueta `conversational`).
- Comprensión de imágenes: el modelo base está orientado a imágenes, documentos, gráficos y capturas de pantalla.
- Descripción de documentos: el autor verificó que el proyector visual Q8_0 describe correctamente la portada de un periódico.
- Entrada image-text-to-text, con pipeline declarado `image-text-to-text`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión avanzada o audio: no disponible; el autor indica que LFM3-Omni y LFM3-Audio requerirán trabajo adicional en llama.cpp.

## Casos de uso

- Digitalización de documentos en local: el modelo puede recibir una imagen de una página y generar una descripción o extracción de texto; su tamaño de 1,43 GB en 6 bits permite ejecutarlo en un portátil o en una placa integrada sin GPU dedicada.
- Análisis de gráficos y capturas de pantalla: útil para generar resúmenes automáticos de dashboards o interfaces en herramientas de accesibilidad, con la ventaja de que el procesamiento no sale del dispositivo.
- Asistente de escritorio con entrada visual: integrado en un cliente de chat local, el modelo puede responder preguntas sobre una imagen pegada por el usuario, manteniendo la conversación multi-turno.
- Automatización de pruebas de interfaz: el modelo puede describir capturas de pantalla generadas por un pipeline de CI para detectar regresiones visuales evidentes, siempre que la latencia y la precisión sean suficientes.
- Procesamiento por lotes en hardware AMD: con el fork ROCmFPX y una GPU AMD o Vulkan, se puede desplegar `llama-server` para servir peticiones image-text-to-text en una red local.
- Prototipado de aplicaciones multimodales: al ser un GGUF de bajo peso, sirve para validar flujos de visión-lenguaje antes de migrar a un modelo mayor o a una API en la nube.
- Educación e investigación: permite experimentar con cuantización de baja precisión y comparar la divergencia KL frente al BF16 en un modelo multimodal pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU:

| Archivo | Tamaño | Divergencia KL vs BF16 | Coincidencia token top |
|---|---:|---:|---:|
| ROCmFPX 8 bits | 1,80 GB | 0,0032 | 96,4% |
| ROCmFPX 6 bits (recomendado) | 1,43 GB | 0,0162 | 93,3% |
| ROCmFPX 4 bits Strix | 1,06 GB | 0,209 | 76,5% |
| Q8_0 estándar (referencia) | 1,85 GB | 0,0032 | 96,9% |
| Q6_K estándar (referencia) | 1,43 GB | 0,0167 | 92,5% |
| Q4_K_M estándar (referencia) | 1,10 GB | 0,1248 | 80,7% |

El dato más relevante es que el archivo ROCmFPX de 6 bits mejora ligeramente al Q6_K estándar en la misma huella (0,0162 frente a 0,0167 de KL, 93,3% frente a 92,5% de coincidencia), mientras que el de 4 bits para Strix Halo es peor que el Q4_K_M estándar en este modelo concreto. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para el archivo de 6 bits más el proyector Q8_0 de 0,20 GB; alrededor de 2,0 GB para el de 8 bits con el mismo proyector; cerca de 1,3 GB para el de 4 bits.
- GPU recomendadas: el autor apunta a AMD Strix Halo (objetivo `gfx1151`) y a RX 7900 (`gfx1100`) para la compilación HIP; también se puede compilar con `-DGGML_VULKAN=ON` para GPUs AMD con soporte Vulkan.
- GPU de consumo: sí cabe en GPUs de consumo y en placas integradas por el reducido tamaño de los archivos, aunque el rendimiento dependerá del backend.
- Opciones de despliegue: `llama-server` y `llama-mtmd-cli` del fork ROCmFPX, con `--mmproj` para imágenes. El autor advierte que llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar los archivos.
- Estado de validación: los archivos se comprobaron en CPU y no se han probado en hardware AMD real, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| LFM3-VL-2B-ROCmFPX (esta ficha) | 1,73B | no disponible | GGUF ROCmFPX | LFM Open License v1.0 | Cuantización comunitaria para AMD/Vulkan; archivos con borrado anunciado |
| LiquidAI/LFM3-VL-2B (base) | 1,73B | no disponible | safetensors/GGUF | LFM Open License v1.0 | Modelo original de Liquid AI; referencia de calidad BF16 |
| Q6_K estándar de llama.cpp (mismo modelo) | 1,73B | no disponible | GGUF estándar | LFM Open License v1.0 | Misma huella de 1,43 GB; KL 0,0167 y 92,5% de coincidencia |
| Q4_K_M estándar de llama.cpp (mismo modelo) | 1,73B | no disponible | GGUF estándar | LFM Open License v1.0 | 1,10 GB; KL 0,1248 y 80,7% de coincidencia; mejor fidelidad que el 4 bits Strix |

No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) para comparar con otros modelos de la misma categoría, por lo que la comparativa se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Los archivos serán eliminados en una o dos semanas según el aviso del autor del 13 de diciembre de 2026; el repositorio y el README permanecerán como documentación.
- No es un lanzamiento oficial de Liquid AI; todos los créditos del modelo corresponden a sus autores originales.
- Los archivos ROCmFPX requieren el fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- No se han probado en hardware AMD real: la validación se hizo en CPU, lo que deja sin verificar el rendimiento y la estabilidad en GPU.
- El archivo de 4 bits para Strix Halo presenta una divergencia KL de 0,209, superior al Q4_K_M estándar (0,1248) en este modelo; no es recomendable cuando la calidad es prioritaria.
- Las imágenes con los archivos de 6 y 4 bits no se probaron por separado; solo se verificó el proyector con una build de 8 bits.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; aplican los riesgos habituales de un VLM de 2B.
- Idiomas soportados y longitud de contexto no documentados, lo que limita la planificación de despliegues multilingües o con contexto largo.
- Licencia LFM Open License v1.0: el uso comercial solo está cubierto para empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de ese umbral no está permitido.
- LFM3-Omni y LFM3-Audio no están soportados en este fork y requerirán trabajo adicional en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/LFM3-VL-2B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
- Licencia LFM Open License v1.0: archivo `LICENSE` dentro del repositorio de Hugging Face
