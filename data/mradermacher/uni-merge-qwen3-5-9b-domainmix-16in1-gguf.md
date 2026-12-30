# mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal (LLM/MLLM/VLM) de 9.197 millones de parámetros obtenido mediante fusion de modelos (model merging) con la técnica Uni-Merge, según la referencia al paper arXiv:2612.38977. El modelo original lo publica inclusionAI y esta ficha corresponde a la version cuantizada en GGUF elaborada por mradermacher, disponible en Hugging Face desde el 27 de diciembre de 2026.

El modelo combina dominios muy diversos en una sola "mezcla 16 en 1": OCR, agentes de interfaz gráfica (GUI agent), programacion, matematicas, razonamiento, razonamiento espacial, medicina y salud, IA encarnada (embodied AI), comercio electronico y traduccion multilingue. Esta orientacion por dominios lo hace relevante para equipos que necesitan un unico checkpoint de ~9.000 millones de parametros que cubra visual + texto y varias tareas especializadas, sin ensamblar varios modelos.

La distribucion en GGUF de mradermacher facilita su despliegue en entornos locales y consumer GPU con cuantizaciones desde Q2_K (4,1 GB) hasta f16 (18,5 GB), ademas de ficheros mmproj para el componente multimodal. La licencia Apache 2.0 permite uso comercial sin restricciones de tipo copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM/MLLM/VLM); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en Hugging Face transformers / safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

No es un modelo entrenado desde cero: es un checkpoint derivado de fusión de modelos. El ID del modelo base es inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 y los tags indican el uso de las técnicas uni-merge y calibflow, ligadas al paper arXiv:2612.38977. La base es la familia Qwen 3.5 en variante 9B (9.197.093.888 parámetros). El modelo es multimodal: incluye ficheros mmproj (proyección multimodal) en las cuantizaciones GGUF, lo que confirma soporte de imagen y visión.

No se dispone de detalles sobre la composición exacta de los datasets de entrenamiento, el número de tokens procesados, ni si se aplicaron etapas de RLHF o DPO. La model card no especifica ni la arquitectura interna (número de capas, atención, cabezas) ni innovaciones técnicas como decodificación especulativa o atención lineal. Los únicos indicios de entrenamiento son los sufijos de dominio en el nombre (DomainMix-16in1) y los tags que mencionan dominios como OCR, GUI, coding, math, medical, embodied-ai, ecommerce y translation, lo que sugiere una fusión de 16 modelos o expertos por dominio.

## Capacidades

- Generación de texto conversacional y razonamiento (tags reasoning).
- Razonamiento visual y espacial: el modelo es MLLM/VLM con soporte multimodality y spatial-reasoning.
- OCR: reconocimiento de texto en imágenes.
- Agentes GUI: interacción con interfaces gráficas (tag gui-agent).
- Programación (coding) y matemáticas (math).
- Dominio médico y sanitario (medical, healthcare).
- IA encarnada (embodied-ai), orientado a robótica o agentes en entornos físicos.
- Comercio electrónico (ecommerce).
- Traducción multilingüe (pipeline: translation; idiomas en y zh, además de multilingüe).
- Uso conversacional (tag conversational) y compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades adicionales con etiquetas think, visión o audio: el modelo es multimodal, pero no se detalla en la información proporcionada si usa etiquetas think ni audio.

## Casos de uso

- Procesamiento de documentos escaneados con OCR: el modelo reconoce texto en imágenes y puede combinar esa extracción con traducción en/al chino para digitalizar y traducir facturas, formularios o documentos legales.
- Agente de automatización de GUI: con el tag gui-agent, puede controlar aplicaciones de escritorio mediante capturas de pantalla y acciones de ratón/teclado, por ejemplo para pruebas end-to-end o automatización de tareas RPA repetitivas.
- Asistente médico de segunda opinión: gracias a los dominios medical y healthcare, puede resumir historiales clínicos o extraer datos de informes radiológicos multimodales, siempre con supervisión profesional.
- Copiloto de programación con soporte visual: puede analizar capturas de pantallas de depuración, diagramas de arquitectura o errores en consola, y generar código (coding), integrándose en entornos de desarrollo.
- Traducción técnica inglés-chino: el pipeline de la tarjeta es translation; es adecuado para traducir documentación técnica, fichas de producto o subtítulos con terminología de programación y medicina.
- Atención al cliente de comercio electrónico: el tag ecommerce sugiere capacidad para consultar fichas de producto y responder incidencias, combinando imagen (foto del producto defectuoso) y texto.
- Robótica y agentes embarcados: el dominio embodied-ai permite a un robot interpretar instrucciones en lenguaje natural y entender escenas mediante visión, por ejemplo en tareas de pick-and-place sobre consumer GPU con Q4_K_M.
- Evaluación de razonamiento matemático y espacial: útil como base para investigación en benchmarks de math y spatial-reasoning sobre pesos abiertos con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamaño del fichero + overhead, según la cuantización): Q2_K ~4,1 GB; Q3_K_S ~4,5 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. Añadir ~0,7–1,0 GB si se usa el mmproj multimodal.
- Consumer GPU: cabe con holgura en RTX 4090 (24 GB) en cualquier cuantización; con Q4_K_M (~6 GB) es viable en GPUs de 8–12 GB como RTX 3060 12 GB o RTX 4070; la versión f16 cabe en 24 GB con margen ajustado.
- GPU profesionales: A100, H100 o L40S están sobradamente capacitadas; el modelo requiere una única GPU para inferencia estándar.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama y cualquier runtime compatible con GGUF; para el checkpoint original en Hugging Face, transformers. No se confirma soporte de vLLM o TGI para esta versión GGUF.
- Latencia y throughput estimados: no disponibles. La model card recomienda Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (GGUF) | 9.197 M | No disponible | Apache 2.0 | Hugging Face (GGUF) | Fusion multimodal de 16 dominios |
| Qwen 3.5 9B (base) | ~9B | No disponible en esta info | No disponible en esta info | Hugging Face | Modelo original del que deriva la fusión |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9.197 M | No disponible | Apache 2.0 | Hugging Face | Versión original sin cuantizar en GGUF |

Los comparadores se limitan al modelo base y al checkpoint original porque no se dispone de datos de otros modelos de fusión comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenado y fusionado por dominios (médico, comercio electrónico, etc.), puede heredar sesgos de cada modelo componente.
- Riesgo de alucinación: como cualquier LLM/MLLM, puede generar contenido incorrecto, especialmente en dominios sensibles como medical/healthcare. No hay datos de evaluación publicados.
- Limitaciones de contexto e idioma: no se informa de la longitud de contexto; los idiomas en los metadatos se limitan a inglés, chino y multilingüe, sin garantía de calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución; no hay restricciones copyleft, pero conviene revisar avisos de atribución del autor y del modelo base.
- Caveat de producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_*) degradan la calidad; la propia tarjeta marca Q3_K_M como "lower quality". Para uso serio en código o razonamiento se recomienda Q5_K_M o superior.
- Multimodalidad: hay que descargar además el fichero mmproj correspondiente; sin él, el modelo no procesará imágenes.
- Sobre la fusión: los modelos fusionados pueden degradar capacidades específicas respecto a los modelos fuente; no se aportan comparativas de benchmarks que lo valoren.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Modelo original: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Página auxiliar de mradermacher: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Paper (referencia arxiv): arxiv:2612.38977
- Guía de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
