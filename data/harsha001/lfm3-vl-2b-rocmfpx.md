# Harsha001/LFM3-VL-2B-ROCmFPX

## Resumen

LFM3-VL-2B-ROCmFPX es una cuantización comunitaria en formato GGUF del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, publicada por el usuario Harsha001. El modelo base es un vision-language de aproximadamente 1.728 millones de parámetros orientado a comprensión de imágenes, documentos, gráficos y capturas de pantalla en dispositivos locales (edge). Esta versión aplica los tipos de peso de baja precisión propios del fork ROCmFPX de llama.cpp, pensados para GPUs AMD (HIP/ROCm), Vulkan y, en particular, el APU Strix Halo.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 2B en hardware AMD con cuantizaciones de 8, 6 y 4 bits que, según las mediciones del autor, igualan o superan en fidelidad a las cuantizaciones estándar de llama.cpp del mismo tamaño. No obstante, los archivos requieren el fork HV3002/ROCmFPX y, según la propia model card, fueron verificados solo en CPU y no se han probado todavía en hardware AMD real. Además, el autor ha anunciado la eliminación de los archivos del repositorio en un plazo de una a dos semanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia Liquid/LFM3; detalles internos no disponibles) |
| Parametros totales | 1.728.801.742 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX), ROCmFPX 6-bit (Q6_0_ROCMFPX), ROCmFP4-FAST 4-bit para Strix Halo; proyector de visión F16 y Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (licencia "other", nombre lfm1.0) |
| Formato de pesos | GGUF (con tensor scales en los archivos ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B es un modelo vision-lenguaje de 2B parámetros de Liquid AI, orientado a comprensión de imágenes en el dispositivo. La model card de esta cuantización no detalla la arquitectura interna (número de capas, tipo de atención, mecanismo de fusión visual) ni los datos de entrenamiento del modelo base, por lo que esa información no está disponible en la fuente consultada.

Esta versión concreta no ha sido reentrenada: es una cuantización post-entrenamiento del BF16 de LiquidAI/LFM3-VL-2B. El proceso seguido por el autor fue: conversión a GGUF con el script `convert_hf_to_gguf.py` del fork ROCmFPX (incluyendo el proyector visual en F16 y Q8_0), generación de una importance matrix con el archivo BF16 sobre texto de calibración general (`calibration_datav3`, fragmentos de 512 tokens) y cuantización con `llama-quantize --imatrix`. El archivo de 6 bits emplea `LLAMA_ROCMFPX_TENSOR_SCALE=1` (escala potencia de dos por tensor de pesos, aplicada en tiempo de ejecución) y `--token-embedding-type q6_K`. El soporte de LFM3 en el fork proviene del pull request #31252 de llama.cpp.

## Capacidades

- Generación de texto e imagen-texto (pipeline `image-text-to-text`): descripción y comprensión de imágenes, documentos, gráficos y capturas de pantalla.
- Conversación multimodal multi-turno (tag `conversational`).
- Comprensión de documentos y gráficos: el autor verificó la descripción de una portada de periódico con el proyector Q8_0 y el modelo de 8 bits.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think), audio o vídeo: no disponible; la model card indica que LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp upstream.

## Casos de uso

- Descripción y accesibilidad de imágenes en local: el modelo puede generar descripciones de fotografías y documentos en dispositivos sin conexión, usando el archivo de 6 bits (1,43 GB) más el proyector Q8_0 (0,20 GB), un conjunto de menos de 2 GB de memoria.
- Digitalización y lectura de documentos en el dispositivo: extracción de contenido de portadas, formularios o capturas de pantalla mediante `llama-mtmd-cli` o `llama-server` con `--mmproj`, adecuado para flujos de trabajo donde no se quiere enviar documentos a la nube.
- Comprensión de gráficos e interfaces: análisis de gráficas y capturas de pantalla para asistentes de escritorio o herramientas de automatización de UI en equipos con APU AMD Strix Halo.
- Asistente multimodal en portátiles y mini-PC AMD: la cuantización de 4 bits (1,06 GB) está optimizada para los kernels FP4 del fork en Strix Halo, pensada para ejecución en el propio dispositivo con baja huella de memoria.
- Servidor local de visión-lenguaje: despliegue con `llama-server -m ... --mmproj ... -ngl 99 --jinja` y los parámetros recomendados por Liquid AI (temperatura 0,1, top-k 50, repetition penalty 1,1) para prototipos de API multimodal.
- Evaluación y benchmarking de cuantizaciones: los datos de divergencia KL frente a BF16 (0,0032 para 8 bits, 0,0162 para 6 bits) permiten usar estos archivos como referencia para estudiar el impacto de la cuantización en modelos multimodales pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU:

| Archivo | Tamano | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---:|---:|
| Q8_0_ROCMFPX | 1,80 GB | 0,0032* | 96,4%* |
| Q6_K_ROCMFPX (recomendado) | 1,43 GB | 0,0162 | 93,3% |
| Q4_0_ROCMFP4_STRIX_O8 | 1,06 GB | 0,209* | 76,5%* |
| Q8_0 estandar (referencia) | 1,85 GB | 0,0032 | 96,9% |
| Q4_K_M estandar (referencia) | 1,10 GB | 0,1248 | 80,7% |
| Q6_K estandar (referencia) | 1,43 GB | 0,0167 | 92,5% |

\* Los archivos de 8 y 4 bits ROCmFPX se añadieron el 20 de noviembre de 2026 y sus cifras proceden de una ejecución de octubre con recetas casi idénticas; los archivos nuevos solo pasaron una prueba corta de respuesta. El archivo de 4 bits para Strix Halo diverge más del BF16 que el Q4_K_M estándar (0,125), por lo que el autor recomienda 6 u 8 bits cuando prime la calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB con el archivo de 6 bits más el proyector Q8_0 (0,20 GB); unos 2,0 GB con el de 8 bits más proyector; unos 1,3 GB con el de 4 bits más proyector.
- GPU recomendadas: el fork soporta HIP/ROCm con `AMDGPU_TARGETS=gfx1151` (Strix Halo) o `gfx1100` (RX 7900), además de Vulkan (`-DGGML_VULKAN=ON`).
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con 2-3 GB de VRAM libre es suficiente, aunque el rendimiento y la compatibilidad dependen del soporte del fork ROCmFPX.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (`llama-server`, `llama-mtmd-cli`). Los archivos ROCmFPX de 8, 6 y 4 bits para Strix no cargan en llama.cpp estándar, LM Studio, Ollama ni otras builds ROCmFPX según advierte el autor.
- Latencia y throughput: no disponibles. El autor indica que los archivos se comprobaron en CPU y no se han probado en hardware AMD.
- Nota importante: el repositorio tiene 7,8 GB, pero los archivos de modelo se eliminarán en una o dos semanas según el aviso del 13 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-ROCmFPX (esta ficha) | 1,73B | No disponible | GGUF ROCmFPX (8/6/4 bits) | LFM Open License v1.0 | Hugging Face (archivos con borrado anunciado) |
| LiquidAI/LFM3-VL-2B (base) | 1,73B | No disponible | Pesos originales / GGUF BF16 | LFM Open License v1.0 | Hugging Face (oficial) |
| Q6_K / Q4_K_M estándar de LFM3-VL-2B | 1,73B | No disponible | GGUF llama.cpp estándar | LFM Open License v1.0 | Conversión propia o builds estándar |

La comparativa con otros modelos vision-lenguaje de 2B (por ejemplo, familias Qwen-VL o Gemma) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos ROCmFPX requieren el fork HV3002/ROCmFPX; llama.cpp estándar, LM Studio y Ollama pueden no cargarlos.
- Sin verificación en GPU AMD: el autor indica explícitamente que los archivos se comprobaron en CPU y no se han probado en hardware AMD.
- El archivo de 4 bits para Strix Halo pierde más fidelidad que el Q4_K_M estándar (KL 0,209 frente a 0,125; 76,5% de coincidencia en token top), por lo que no es recomendable cuando la calidad es prioritaria.
- Las métricas de los archivos de 8 y 4 bits proceden de una ejecución anterior con recetas casi idénticas, no de los archivos finales.
- El proyector visual solo se probó con el modelo de 8 bits; las imágenes con los archivos de 6 y 4 bits no se probaron por separado.
- Licencia: LFM Open License v1.0 permite uso comercial solo a empresas con ingresos anuales inferiores a 10 millones de dólares; por encima, no está cubierto. Leer `LICENSE` antes de usar.
- Riesgo de alucinación y sesgos: no hay información específica en la fuente; aplican los riesgos habituales de modelos de 2B cuantizados.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Los archivos de modelo se eliminarán en una o dos semanas según el aviso del autor; el repositorio y el README permanecerán como documentación.
- No es una versión oficial de Liquid AI; todo el mérito del modelo corresponde a sus autores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/LFM3-VL-2B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252 (referenciado como PR #31252)
- Modelo relacionado anunciado por el autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
