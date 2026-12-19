# Harsha001/LFM3-VL-2B-ROCmFPX

## Resumen

LFM3-VL-2B-ROCmFPX es una cuantizacion en formato GGUF del modelo vision-lenguaje LiquidAI/LFM3-VL-2B de Liquid AI, publicada por el usuario Harsha001 y optimizada para el fork de llama.cpp denominado ROCmFPX, orientado a GPUs AMD (ROCm/HIP, Vulkan) y, en particular, a plataformas Strix Halo. El modelo base es un VLM de aproximadamente 1.728 millones de parametros (2B) disenado para comprension de imagenes, documentos, graficos y pantallas en dispositivos locales (edge).

La relevancia de esta publicacion radica en que ofrece tipos de peso de bajo bit (8, 6 y 4 bits) con escalas por tensor, junto con el proyector de vision en formato GGUF (mmproj), permitiendo ejecutar un VLM de 2B en hardware AMD de gama integrada o consumer con requisitos de VRAM muy reducidos (desde 1,06 GB de pesos en la variante de 4 bits). El autor advierte que los archivos se validaron en CPU y aun no se han probado en hardware AMD real, y que el repositorio tiene previsto eliminar los archivos en las proximas semanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B; arquitectura "liquid" segun tags, detalles no especificados) |
| Parametros totales | 1.728.801.742 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0_ROCMFPX con escalas por tensor), ROCmFPX 6-bit (Q6_0_ROCMFPX con escalas por tensor), ROCmFP4-FAST 4-bit para Strix Halo (atencion y capa de salida en 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (libreria gguf); proyector de vision en GGUF (mmproj F16 y Q8_0) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-VL-2B en la informacion proporcionada (los tags indican "liquid", lo que sugiere la familia de modelos Liquid de Liquid AI, pero no se especifica si es transformer, SSM o hibrida). El pipeline es image-text-to-text, con un proyector de vision independiente que se carga mediante `--mmproj`.

El proceso de cuantizacion si esta documentado: se convirtio el modelo BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork ROCmFPX; se genero una matriz de importancia (imatrix) a partir del archivo BF16 sobre un texto de calibracion general (`calibration_datav3`) en fragmentos de 512 tokens; y se cuantizo con `llama-quantize --imatrix`. La variante de 6 bits se genero con `LLAMA_ROCMFPX_TENSOR_SCALE=1` (escala potencia de dos por tensor de pesos) y `--token-embedding-type q6_K`. Las metricas de fidelidad frente a BF16 se midieron sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) en CPU.

## Capacidades

- Comprension de imagenes y texto (image-text-to-text): descripcion de fotografias, documentos, graficos y capturas de pantalla.
- Generacion de texto conversacional (tag "conversational").
- Razonamiento visual sobre documentos y graficos (orientado a comprension de documentos y pantallas segun la descripcion del modelo base).
- Soporte de modo conversacional con plantilla Jinja (`--jinja` en llama-server).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente local de lectura de documentos: el modelo puede recibir imagenes de facturas, recibos o paginas escaneadas y generar descripciones o extracciones de texto, ejecutandose en un portatil o mini-PC con GPU AMD integrada gracias a los 1,06-1,80 GB de pesos.
- Analisis de capturas de pantalla en escritorio Linux/Windows: con el proyector Q8_0 (0,20 GB) y la variante de 6 bits (1,43 GB), se puede integrar en un asistente de escritorio que interprete la pantalla actual y responda preguntas sobre ella.
- Comprension de graficos y tablas en entornos sin conexion: al ser un modelo de 2B ejecutable en CPU o GPU integrada, es adecuado para extraer informacion de graficos en entornos air-gapped donde no se permite enviar imagenes a la nube.
- Prototipado de pipelines VLM en hardware AMD: el fork ROCmFPX con soporte Vulkan y HIP permite validar flujos de vision-lenguaje en GPUs AMD (gfx1151 para Strix Halo, gfx1100 para RX 7900) sin depender de CUDA.
- Servidor de inferencia ligero con `llama-server`: el modelo se puede servir via API compatible con endpoints (`endpoints_compatible`) con parametros recomendados por Liquid AI (temperatura 0.1, top-k 50, repetition penalty 1.1) para aplicaciones de bajo volumen.
- Evaluacion comparativa de tecnicas de cuantizacion: las metricas de divergencia KL y coincidencia de token top frente a BF16 permiten usar estos archivos como referencia para estudiar el impacto de cuantizaciones de 4, 6 y 8 bits en modelos VLM pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la fidelidad de cuantizacion frente a BF16 sobre WikiText-2:

| Archivo | Tamano | Pesos | Divergencia KL vs BF16 | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| LFM3-VL-2B-Q8_0_ROCMFPX.gguf | 1,80 GB | ROCmFPX 8-bit | 0,0032* | 96,4%* |
| LFM3-VL-2B-Q6_K_ROCMFPX.gguf (recomendado) | 1,43 GB | ROCmFPX 6-bit | 0,0162 | 93,3% |
| LFM3-VL-2B-Q4_0_ROCMFP4_STRIX_O8.gguf | 1,06 GB | ROCmFP4-FAST 4-bit | 0,209* | 76,5%* |
| stock Q8_0 (referencia, no subido) | 1,85 GB | llama.cpp Q8_0 | 0,0032 | 96,9% |
| stock Q4_K_M (referencia, no subido) | 1,10 GB | llama.cpp Q4_K_M | 0,1248 | 80,7% |
| stock Q6_K (referencia, no subido) | 1,43 GB | llama.cpp Q6_K | 0,0167 | 92,5% |

*Los valores de 8 y 4 bits provienen de una ejecucion de octubre con recetas casi identicas; los archivos nuevos pasaron una prueba corta de respuesta y sus cifras definitivas estan pendientes. La variante 6-bit ROCmFPX supera a stock Q6_K al mismo tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,06 GB (4-bit), 1,43 GB (6-bit) o 1,80 GB (8-bit) para los pesos, mas 0,20 GB (mmproj Q8_0) o 0,38 GB (mmproj F16) para el proyector de vision, mas overhead de contexto KV.
- GPU recomendadas: AMD Strix Halo (gfx1151) para la variante 4-bit ROCmFP4-FAST; RX 7900 (gfx1100) u otras GPUs AMD con soporte HIP/ROCm o Vulkan para las variantes 6 y 8 bits.
- Cabe en GPU consumer: si, en GPUs AMD integradas o de gama media/baja con al menos ~2-2,5 GB de VRAM libre; el autor indica que los archivos se validaron en CPU, no en GPU AMD.
- Opciones de despliegue: fork HV3002/ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), `llama-server` y `llama-mtmd-cli`. Stock llama.cpp, LM Studio y Ollama pueden no cargar los archivos ROCmFPX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-ROCmFPX (esta ficha) | 1,73B | no disponible | KL 0,0162 (6-bit) vs BF16 | lfm1.0 | GGUF ROCmFPX, requiere fork |
| LiquidAI/LFM3-VL-2B (base) | ~2B | no disponible | referencia BF16 | lfm1.0 | Hugging Face, pesos originales |
| stock llama.cpp Q6_K del mismo modelo | 1,73B | no disponible | KL 0,0167 vs BF16 | lfm1.0 | GGUF estandar, llama.cpp/LM Studio/Ollama |

No se dispone de datos de otros modelos VLM de 2B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos ROCmFPX requieren el fork HV3002/ROCmFPX de llama.cpp; stock llama.cpp, LM Studio, Ollama y otras builds pueden no cargarlos.
- Los archivos se comprobaron en CPU y no se han probado en hardware AMD real, segun el propio autor.
- La variante de 4 bits para Strix Halo se aleja mas de BF16 (KL 0,209) que stock Q4_K_M (0,125); se recomienda usar 6 u 8 bits cuando la calidad prime sobre velocidad y tamano.
- Las imagenes solo se probaron con el modelo de 8 bits y ambos proyectores; las variantes de 6 y 4 bits no se probaron por separado con imagenes.
- El autor anuncia que los archivos del repositorio se eliminaran en una o dos semanas (aviso de 13 de diciembre de 2026); el repositorio y el README permaneceran como documentacion.
- Licencia LFM Open License v1.0: uso comercial permitido solo para empresas con ingresos anuales inferiores a 10 millones de dolares; por encima no esta cubierto.
- No es una publicacion oficial de Liquid AI; todos los creditos del modelo corresponden a sus autores.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- LFM3-Omni y LFM3-Audio no estan soportados aun en el fork; requieren trabajo adicional upstream en llama.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/LFM3-VL-2B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Pull request de llama.cpp con soporte LFM3: https://github.com/ggml-org/llama.cpp/pull/31252
- Repositorio relacionado del autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
