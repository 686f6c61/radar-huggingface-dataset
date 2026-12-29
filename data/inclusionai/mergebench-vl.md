# inclusionAI/MergeBench-VL

## Resumen
MergeBench-VL es un benchmark y una coleccion de checkpoints publicada por inclusionAI para evaluar el merging de modelos multimodales. Incluye 12 checkpoints expertos especificos de dominio, obtenidos mediante ajuste fino supervisado a partir de dos modelos fundacionales multimodales: Qwen3.5-9B y Gemma-4-12B-IT. Los dominios cubiertos son seis: grounding, chart, VQA, OCR, GUI y embodied.

El repositorio agrupa los checkpoints por familia y dominio (`experts/Qwen3.5-9B/<domain>/` y `experts/Gemma-4-12B-IT/<domain>/`), junto con resultados de evaluacion sobre 25 benchmarks (18 de dominio y 7 generales) y conjuntos de calibracion especificos por modelo. Es relevante ahora porque proporciona una infraestructura reproducible para estudiar tecnicas de model merging multimodal, con datos de calibracion etiquetados (muestras base-incorrecto/experto-correcto) y respuestas codiciosas de los expertos.

El tamano del repositorio es de 321 GB, y cada checkpoint experto es un modelo independiente (por ejemplo, el experto Grounding de Qwen3.5-9B ocupa aproximadamente 18,84 GB). La licencia es Apache 2.0. No se proporcionan detalles de arquitectura, contexto, cuantizacion ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoints derivados de Qwen3.5-9B y Gemma-4-12B-IT) |
| Parametros totales | No disponible (familias de 9B y 12B segun nomenclatura) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El repositorio no describe la arquitectura interna de los modelos base. Los 12 expertos se entrenaron mediante ajuste fino supervisado (SFT) sobre datasets especificos de dominio, actualizando unicamente los pesos del modelo de lenguaje y manteniendo congelados el codificador de vision y el proyector vision-lenguaje. Los datos de entrenamiento por dominio son: Grounding (RefCOCO, RefCOCO+, RefCOCOg, GRefCOCO, Visual Genome, Flickr30k); Chart (NVIDIA ChartQA-CoT v3, DVQA, OpenCQA, split de validacion de ChartX QA); VQA (GQA, VQA v2, OK-VQA, VizWiz, ejemplos de un turno de CogVLM y LLaVA-Instruct); OCR (DocVQA, InfographicVQA, OCRVQA, TextVQA, TextCaps, ST-VQA, SynthDog-en, LLaVAR, DeepForm, Kleister Charity, TabFact); GUI (GUI-SD y 10.000 ejemplos de DeskForge con un click por episodio); Embodied (imagenes estaticas de VSI-590K, QA multivista de MindCube y QA de 20 frames de LLaVA-3D).

Para el experto Chart de Gemma-4-12B-IT se filtro el SFT a respuestas de menos de 2.000 tokens (eliminando trazas de razonamiento repetitivas) y se aplico post-entrenamiento con RL GRPO anclado con KL (hasta 8.192 tokens de finalizacion, actualizando solo los pesos del modelo de lenguaje) para mitigar bucles de razonamiento y truncamientos. El repositorio incluye datos de calibracion para merging: 1.024 muestras por dominio donde el modelo base falla y el experto acierta, 3.000 muestras aleatorias de entrenamiento por dominio, respuestas codiciosas de expertos sobre 256 prompts y un archivo de imagenes unificado con 34.269 imagenes unicas.

## Capacidades
- Generacion de respuestas multimodales en seis dominios especializados: grounding, chart, VQA, OCR, GUI y embodied.
- Grounding visual con referencias espaciales y deteccion de objetos referidos.
- Comprension de graficos y tablas (ChartQA, DVQA, OpenCQA, ChartX).
- Visual Question Answering general y de conocimiento abierto (GQA, VQA v2, OK-VQA, VizWiz).
- Reconocimiento y razonamiento OCR sobre documentos, infografias y texto en imagenes.
- Interaccion con interfaces graficas (GUI) y grounding de elementos de pantalla.
- Razonamiento embodied con imagenes estaticas, multivista y secuencias de 20 frames.
- Capacidades generales heredadas de los modelos base (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Evaluacion de tecnicas de model merging multimodal: utilizar los 12 expertos y los datos de calibracion (muestras base-incorrecto/experto-correcto) para comparar metodos como Task Arithmetic, TIES o DARE con una metodologia reproducible.
- Investigacion en grounding visual: el experto Grounding de Qwen3.5-9B alcanza 91,08 frente a 78,59 del base, util para estudiar como el merging preserva o degrada capacidades espaciales.
- Analisis de documentos con OCR: el experto OCR de Qwen3.5-9B mejora 16,46 puntos (75,14 a 91,60), adecuado para pipelines de extraccion de texto en facturas y formularios.
- Automatizacion de interfaces graficas: el experto GUI puede usarse como base para agentes que localizan elementos de UI, aunque con rendimiento modesto (55,85 en Qwen3.5-9B).
- Investigacion en razonamiento embodied: el experto Embodied mejora 25,46 puntos en Qwen3.5-9B (42,28 a 67,74), util para experimentos con QA multivista y secuencias de video cortas.
- Calibracion de merges con datos especificos: los conjuntos de 1k/3k y las respuestas codiciosas de expertos permiten ajustar pesos de merging sin reentrenar los modelos base.
- Comparativa entre familias: evaluar Qwen3.5-9B frente a Gemma-4-12B-IT en los mismos 25 benchmarks para decidir que base usar en produccion multimodal.

## Benchmarks y rendimiento

Rendimiento in-domain (Base → Expert, cambio en puntos porcentuales):

| Dominio | Qwen3.5-9B | Gemma-4-12B-IT |
|:--|--:|--:|
| Grounding | 78,59 → 91,08 (+12,49) | 71,49 → 90,33 (+18,84) |
| Chart | 74,68 → 78,84 (+4,16) | 71,15 → 72,37 (+1,22) |
| VQA | 72,86 → 79,82 (+6,96) | 68,33 → 71,82 (+3,49) |
| OCR | 75,14 → 91,60 (+16,46) | 52,47 → 76,12 (+23,65) |
| GUI | 51,69 → 55,85 (+4,16) | 4,96 → 10,65 (+5,69) |
| Embodied | 42,28 → 67,74 (+25,46) | 43,10 → 57,58 (+14,48) |
| Media (18) | 69,22 → 81,48 (+12,26) | 55,10 → 68,81 (+13,71) |

Los resultados por benchmark individual y los resultados cross-domain estan disponibles en `results/Qwen3.5-9B.csv`, `results/Gemma-4-12B-IT.csv` y `results/README.md`. No se proporcionan resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para un experto: aproximadamente 18,84 GB en el caso del experto Grounding de Qwen3.5-9B (tamano del checkpoint descargado); para Gemma-4-12B-IT el tamano sera mayor segun el numero de parametros, no disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de checkpoint, se requiere una GPU con al menos 24 GB de VRAM para cargar un experto en precision de checkpoint.
- Cabe en GPU consumer: no confirmado; un checkpoint de ~18,84 GB puede cargarse en GPUs de 24 GB como RTX 3090 o RTX 4090, pero no se proporcionan requisitos oficiales.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama, TGI no mencionados). Los checkpoints estan en formato safetensors.
- Latencia y throughput: no disponible.
- Espacio en disco: el repositorio completo ocupa 321 GB; los datos de calibracion con imagenes ocupan aproximadamente 7,30 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MergeBench-VL (Qwen3.5-9B experts) | 9B (nominal) | No disponible | Media in-domain 81,48 | apache-2.0 | Hugging Face |
| MergeBench-VL (Gemma-4-12B-IT experts) | 12B (nominal) | No disponible | Media in-domain 68,81 | apache-2.0 | Hugging Face |
| Qwen3.5-9B base | 9B (nominal) | No disponible | Media in-domain 69,22 | No disponible | No disponible |
| Gemma-4-12B-IT base | 12B (nominal) | No disponible | Media in-domain 55,10 | No disponible | No disponible |

No se identifican en la informacion disponible otros benchmarks de merging multimodal comparables.

## Limitaciones y advertencias
- Cada experto esta especializado en un unico dominio y puede degradar capacidades fuera de su dominio; los resultados cross-domain deben consultarse en `results/README.md`.
- El experto GUI de Gemma-4-12B-IT tiene un rendimiento muy bajo (10,65), lo que limita su uso en produccion para tareas de interfaz.
- El experto Chart de Gemma-4-12B-IT mejora solo 1,22 puntos, por lo que su utilidad practica es marginal.
- El SFT solo actualiza los pesos del modelo de lenguaje, manteniendo congelados vision encoder y proyector; esto puede limitar la adaptacion a distribuciones visuales muy distintas.
- No se proporcionan datos sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base subyacentes (Qwen3.5-9B y Gemma-4-12B-IT) pueden tener licencias propias que deben verificarse antes de uso en produccion.
- El repositorio ocupa 321 GB; descargar solo los expertos necesarios mediante patrones `--include` es recomendable.
- Los datos de calibracion requieren extraer `image.zip` en `validation_dataset/` para que las rutas relativas de las imagenes resuelvan correctamente.

## Enlaces
- Hugging Face: https://huggingface.co/inclusionAI/MergeBench-VL
- Checkpoints: https://huggingface.co/inclusionAI/MergeBench-VL/tree/main/experts
- Resultados: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/results/README.md
- Datos de calibracion: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/validation_dataset/README.md
- Indice del repositorio: https://huggingface.co/inclusionAI/MergeBench-VL/blob/main/meta.yaml
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
