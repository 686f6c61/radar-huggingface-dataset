# Harsha001/LFM3-VL-2B-ROCmFPX

## Resumen

LFM3-VL-2B-ROCmFPX es una cuantización comunitaria del modelo visión-lenguaje LFM3-VL-2B de Liquid AI, publicada por el usuario Harsha001 (repositorio ROCmFPX). El modelo base es un transformer de 1.728.801.742 parámetros (aproximadamente 1,73 mil millones) diseñado por Liquid AI para comprensión de imágenes, documentos, gráficos y capturas de pantalla en dispositivos locales (edge). Esta versión concreta no es un modelo nuevo, sino una conversión a formato GGUF con tipos de peso de baja precisión propios del fork ROCmFPX de llama.cpp, orientados a GPUs AMD (ROCm/HIP y Vulkan), con especial atención al hardware Strix Halo.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal pequeño y ejecutable en local; por otro, advierte de que los ficheros ROCmFPX requieren un fork específico de llama.cpp y de que, en el momento de la publicación, solo se habían validado en CPU, no en hardware AMD real. El repositorio incluye tres cuantizaciones ROCmFPX (8 bits, 6 bits y una de 4 bits para Strix Halo) más dos proyectores de visión (F16 y Q8_0), con métricas de divergencia KL frente al GGUF BF16 medidas sobre WikiText-2.

El modelo se distribuye bajo la licencia LFM Open License v1.0, que permite uso comercial solo a empresas con ingresos anuales inferiores a 10 millones de dólares. La información disponible no detalla la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); detalles internos del modelo base no disponibles |
| Parametros totales | 1.728.801.742 (dato real en safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFPX 8 bits (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6 bits (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4 bits para Strix Halo (atención y capa de salida en 8 bits); proyectores de visión F16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (uso comercial permitido por debajo de 10 millones de USD de ingresos anuales) |
| Formato de pesos | GGUF (con tipos de peso propios del fork ROCmFPX) |

Tamaños de fichero publicados:

| Fichero | Tamaño | Pesos | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| LFM3-VL-2B-Q8_0_ROCMFPX.gguf | 1,80 GB | ROCmFPX 8 bits | 0,0032* | 96,4%* |
| LFM3-VL-2B-Q6_K_ROCMFPX.gguf (recomendado) | 1,43 GB | ROCmFPX 6 bits | 0,0162 | 93,3% |
| LFM3-VL-2B-Q4_0_ROCMFP4_STRIX_O8.gguf | 1,06 GB | ROCmFP4-FAST 4 bits | 0,209* | 76,5%* |
| mmproj-LFM3-VL-2B-Q8_0.gguf (recomendado) | 0,20 GB | Proyector de visión Q8_0 | — | — |
| mmproj-LFM3-VL-2B-F16.gguf | 0,38 GB | Proyector de visión F16 | — | — |

Referencias de comparación con cuantizaciones estándar de llama.cpp (no subidas al repo): Q8_0 stock, 1,85 GB, KL 0,0032, 96,9% de coincidencia; Q4_K_M stock, 1,10 GB, KL 0,1248, 80,7%; Q6_K stock, 1,43 GB, KL 0,0167, 92,5%. Las métricas se midieron sobre 40 fragmentos de 512 tokens del split de test de WikiText-2, contra el GGUF BF16, en CPU. El asterisco indica que los datos del 8 bits y del 4 bits provienen de una ejecución de octubre con recetas casi idénticas.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base LFM3-VL-2B más allá de su naturaleza multimodal (pipeline image-text-to-text): se trata de un modelo visión-lenguaje de Liquid AI que procesa imágenes junto con texto y genera respuestas. El repositorio cuantizado documenta el proceso de conversión, no el entrenamiento original: conversión del modelo a GGUF BF16 con el script convert_hf_to_gguf.py del fork, generación de una importance matrix a partir del fichero BF16 sobre el texto de calibración calibration_datav3 en fragmentos de 512 tokens, y cuantización con llama-quantize --imatrix para cada fichero, incluidos los de referencia.

Como innovación técnica destacable en esta distribución, el fichero de 6 bits se generó con LLAMA_ROCMFPX_TENSOR_SCALE=1, que almacena una escala potencia de dos por tensor de pesos (el runtime la aplica sin configuración adicional) y usa --token-embedding-type q6_K. El fichero de 4 bits emplea pesos ROCmFP4-FAST que se ejecutan en los kernels FP4 rápidos del fork, manteniendo atención y capa de salida en 8 bits. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Comprensión de imágenes y generación de texto: el modelo base está orientado a imagen, documento, gráfico y captura de pantalla, según la model card.
- Descripción de imágenes: el proyector de visión Q8_0 fue validado con una foto de la portada de un periódico, describiéndola correctamente con una build de 8 bits del modelo.
- Conversación multi-turno: la etiqueta conversational figura entre las del repositorio.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integración con APIs compatibles, aunque no se detalla el alcance.
- Ejecución en local: al ser un modelo de aproximadamente 1,73 mil millones de parámetros en GGUF, está pensado para inferencia en dispositivos de borde.
- Tool calling, agentes, razonamiento multi-paso, modo thinking, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de documentos escaneados: el modelo puede recibir una imagen de una página y generar una descripción o extracción textual; el proyector Q8_0 fue validado precisamente con la portada de un periódico, lo que lo hace adecuado para digitalización asistida en local.
- Comprensión de gráficos y tablas en informes: al estar orientado a gráficos según la model card, puede emplearse para resumir o responder preguntas sobre figuras en documentos técnicos, con el proyector de visión cargado mediante --mmproj.
- Análisis de capturas de pantalla en herramientas de soporte: un modelo de 1,06-1,80 GB permite procesar capturas de pantalla enviadas por usuarios en un escritorio de asistencia, ejecutándose en la misma máquina sin enviar datos a la nube.
- Asistente visual en dispositivos de borde con GPU AMD: con el fichero de 6 bits (1,43 GB) y el proyector Q8_0 (0,20 GB) se puede desplegar un servidor llama-server local con --jinja y -ngl 99, siempre que se compile el fork ROCmFPX con Vulkan o HIP (por ejemplo, gfx1151 para Strix Halo o gfx1100 para RX 7900).
- Procesamiento por lotes de imágenes desde línea de comandos: llama-mtmd-cli con los mismos parámetros -m y --mmproj permite analizar imágenes individuales en scripts, útil para clasificación o etiquetado masivo de capturas.
- Prototipado de aplicaciones multimodal en CPU: dado que los ficheros se validaron en CPU, sirven para desarrollar y probar pipelines de imagen-texto antes de migrar a hardware AMD, con la advertencia de que el fork es requisito.
- Evaluación de cuantizaciones de baja precisión: el repositorio ofrece métricas de divergencia KL y coincidencia de token top frente a BF16, lo que permite comparar el compromiso calidad/tamaño (por ejemplo, 6 bits ROCmFPX frente a Q6_K stock al mismo tamaño) antes de elegir un fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización frente al GGUF BF16, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (test) en CPU:

| Fichero | Divergencia KL vs BF16 | Coincidencia token top |
|---|---:|---:|
| ROCmFPX 8 bits | 0,0032* | 96,4%* |
| ROCmFPX 6 bits | 0,0162 | 93,3% |
| ROCmFPX 4 bits Strix | 0,209* | 76,5%* |
| Q8_0 stock (referencia) | 0,0032 | 96,9% |
| Q6_K stock (referencia) | 0,0167 | 92,5% |
| Q4_K_M stock (referencia) | 0,1248 | 80,7% |

El fichero ROCmFPX de 6 bits supera al Q6_K stock al mismo tamaño en divergencia KL (0,0162 frente a 0,0167) y en coincidencia de token top (93,3% frente a 92,5%). El fichero de 4 bits para Strix Halo se aleja más del BF16 que el Q4_K_M stock (0,209 frente a 0,1248), por lo que el autor recomienda 6 u 8 bits cuando prima la calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,06 GB (4 bits) más 0,20 GB de proyector Q8_0; alrededor de 1,43 GB (6 bits) más proyector; en torno a 1,80 GB (8 bits) más proyector. Cabe holgadamente en GPUs de consumo con 4 GB o más de VRAM.
- GPUs recomendadas: el fork soporta Vulkan y HIP/ROCm; el autor cita gfx1151 (Strix Halo) y gfx1100 (RX 7900) como objetivos de compilación. El fichero de 4 bits está construido específicamente para AMD Strix Halo.
- Compatibilidad con GPU de consumo: sí por tamaño, pero los ficheros ROCmFPX requieren el fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargarlos. Los ficheros se comprobaron en CPU y no se probaron en hardware AMD en el momento de la publicación.
- Opciones de despliegue: llama-server del fork ROCmFPX con -m, --mmproj, -ngl 99 y --jinja; llama-mtmd-cli para imágenes individuales; compilación con -DGGML_VULKAN=ON o -DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151 (o gfx1100).
- Parámetros de muestreo recomendados por Liquid AI: temperatura 0,1, top-k 50 y repetition penalty 1,1.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-ROCmFPX (esta ficha) | ~1,73 mil millones | No disponible | LFM Open License v1.0 (comercial bajo 10 M USD) | GGUF en Hugging Face, requiere fork ROCmFPX | Cuantización comunitaria; validada en CPU |
| LiquidAI/LFM3-VL-2B (base) | ~1,73 mil millones | No disponible | LFM Open License v1.0 | Pesos originales en Hugging Face | Modelo oficial de Liquid AI; referencia BF16 de las métricas |
| Q6_K stock de llama.cpp (misma base) | ~1,73 mil millones | No disponible | LFM Open License v1.0 | Generado con llama.cpp estándar (no subido) | Mismo tamaño que el 6 bits ROCmFPX; KL 0,0167 frente a 0,0162 |
| Q4_K_M stock de llama.cpp (misma base) | ~1,73 mil millones | No disponible | LFM Open License v1.0 | Generado con llama.cpp estándar (no subido) | 1,10 GB; KL 0,1248, mejor fidelidad que el 4 bits ROCmFPX |

No se dispone de información sobre otros modelos visión-lenguaje comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los ficheros ROCmFPX requieren el fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- Los ficheros se comprobaron en CPU y no se probaron en hardware AMD en el momento de la publicación; el rendimiento real en ROCm/HIP o Vulkan está sin verificar.
- El fichero de 4 bits para Strix Halo presenta una divergencia KL notablemente mayor que el Q4_K_M stock (0,209 frente a 0,1248) y solo un 76,5% de coincidencia de token top; no es recomendable cuando prima la calidad.
- Las imágenes con los ficheros de 6 y 4 bits no se probaron por separado; la validación visual documentada se hizo con una build de 8 bits y el proyector Q8_0.
- Los datos del 8 bits y del 4 bits provienen de una ejecución de octubre con recetas casi idénticas y están pendientes de sustituirse por mediciones propias de los ficheros nuevos.
- No es una release oficial de Liquid AI; todo el crédito del modelo corresponde a sus autores.
- Licencia LFM Open License v1.0: el uso comercial solo está cubierto para empresas con ingresos anuales inferiores a 10 millones de dólares; por encima de ese umbral no queda cubierto. Es necesario leer el fichero LICENSE.
- Sesgos conocidos, riesgo de alucinación, limitaciones de contexto e idioma: no disponible en la información proporcionada.
- El soporte de LFM3 en el fork proviene del pull request #31252 de llama.cpp; LFM3-Omni y LFM3-Audio requieren trabajo adicional upstream y no están cubiertos.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/Harsha001/LFM3-VL-2B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de soporte LFM3 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31252
