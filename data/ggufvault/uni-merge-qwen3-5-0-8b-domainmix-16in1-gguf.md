# ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicada por el usuario ggufvault. Se trata de un modelo de 873 millones de parametros (772.845.888 segun los metadatos del Hub) con arquitectura Qwen3_5ForConditionalGeneration, capaz de procesar imagen y texto para generar texto (pipeline image-text-to-text). El modelo base es a su vez un merge de 16 dominios construido sobre Qwen/Qwen3.5-0.8B mediante tecnicas de model merging (Uni-Merge, ModuleFit).

La relevancia de esta publicacion reside en que permite ejecutar un modelo multimodal de menos de 1.000 millones de parametros en local con llama.cpp, Ollama, LM Studio o Jan, sin necesidad de GPU de gama alta. El repo ofrece cuantizaciones estaticas K-quant (Q6_K, Q5_K_M y Q4_K_M) con proyector multimodal mmproj, plantilla de chat ChatML compatible con modo thinking y soporte de tool calling. Segun los datos del autor, el merge mejora de forma sustancial los benchmarks respecto al modelo base, especialmente en tareas de razonamiento visual (MMBench-EN +17,50 puntos) y matematicas (GSM8K de 0,00 a 48,98).

La licencia Apache 2.0 facilita el uso comercial, y el multilingue cubre ingles, chino, frances y tailandes, con enfasis declarado en OCR de tailandes y dominios especializados (medicina, GUI, comercio electronico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 873 M (772.845.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-quant); variantes iMatrix en repo separado i1-GGUF |
| Idiomas soportados | en, zh, fr, th, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector multimodal mmproj); repo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de imagen y texto y produce texto. La plantilla Jinja2 incrustada en el GGUF gestiona el conteo de imagenes y el formato de mensajes, con plantilla ChatML (Qwen / Thinking-Ready) de 7.755 caracteres y tokens de parada `<|im_end|>` y `<|im_start|>`. El modelo es un merge de 16 dominios (DomainMix-16in1) derivado de Qwen/Qwen3.5-0.8B, aplicando metodologias Uni-Merge y ModuleFit para combinar capacidades generales y verticales en un unico checkpoint.

La cuantizacion se realizo con llama.cpp usando calibracion sobre un corpus denominado vlm_multimodal (mezcla VLM Vision / OCR / GUI), compuesto por sondas de OCR, GUI y graficas, junto con Bartowski v5 y teknium/OpenHermes-2.5. El objetivo declarado de la calibracion es preservar el rendimiento en prompts de layout OCR, analisis de graficas, grounding de coordenadas y dialogo multimodal. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento del modelo base, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo thinking (etiquetas think) y ventana de 16K declarada en los benchmarks de "16K Thinking".
- Comprension multimodal imagen-texto: analisis de graficas, OCR, grounding de coordenadas y dialogo sobre imagenes.
- Razonamiento matematico y resolucion de problemas (GSM8K, MATH-500).
- Tareas de vision para GUI y agentes: ScreenSpot-Pro (deteccion de elementos de interfaz).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` de ChatML.
- Capacidades multilingues: ingles, chino, frances y tailandes, con OCR especifico para tailandes (ThaiOCRBench).
- Dominios especializados: medicina (MedQA, MedMCQA) y comercio electronico chino (Chinese-EcomQA).
- Plantilla de chat lista para `--jinja` en llama.cpp, compatible con Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede responder consultas que incluyan capturas de pantalla o imagenes de producto, manteniendo conversaciones multi-turno con plantilla ChatML y tool calling para consultar sistemas internos. Su tamano de menos de 1.000 millones permite desplegarlo en un servidor modesto con baja latencia.
- Extraccion de datos de documentos con OCR: para facturas, formularios o tickets en ingles, chino, frances o tailandes, usando prompts de layout OCR calibrados especificamente en el corpus vlm_multimodal. Adecuado para pipelines de ingestion documental donde el coste por pagina debe ser minimo.
- Automatizacion de interfaces (GUI agents): el benchmark ScreenSpot-Pro indica capacidad de localizar elementos de interfaz por coordenadas. Puede usarse como componente de un agente que haga clic en elementos o extraiga informacion de capturas de pantalla.
- Analisis de graficas y paneles de control: interpretacion de graficas incluidas en informes, con extraccion de tendencias en una sola pasada local sin enviar datos a la nube.
- Asistente de razonamiento en local para escritorio: con Q4_K_M cabe en equipos de consumo, incluyendo portatiles sin GPU discreta, integrado en aplicaciones de escritorio via Ollama o llama.cpp. Util para resumen de documentos con imagenes.
- Soporte en dominio medico de bajo nivel asistencial: responde preguntas tipo MedQA/MedMCQA como apoyo preliminar en sistemas de triaje, siempre con revision humana dado el riesgo de alucinacion.
- Modulo de razonamiento matemático ligero: con 48,98 en GSM8K y 30,60 en MATH-500, puede resolver problemas aritmeticos basicos como submodulo dentro de pipelines de agentes donde no se requiere maxima precision.

## Benchmarks y rendimiento

Datos proporcionados por el autor del modelo base (referencia pre-cuantizacion, tabla Common-8):

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 66,30 | +22,87 |
| MMBench-EN | 62,70 | 80,20 | +17,50 |
| MMMU | 22,33 | 37,78 | +15,45 |
| BBH | 31,26 | 38,37 | +7,11 |
| IFEval | 52,50 | 57,30 | +4,80 |
| C-Eval | 42,35 | 46,73 | +4,38 |
| MMStar | 50,20 | 51,93 | +1,73 |
| Media Common-8 (7 benchmarks) | 43,54 | 54,09 | +10,55 |

Benchmarks especializados:

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| LLM general | GSM8K | 0,00 | 48,98 | +48,98 |
| LLM general | MMLU | 3,86 | 52,84 | +48,98 |
| LLM vertical | AfriMMLU | 24,40 | 29,60 | +5,20 |
| LLM vertical | MedQA | 38,65 | 41,95 | +3,30 |
| LLM vertical | MedMCQA | 38,30 | 40,20 | +1,90 |
| MLLM general | Jev-Decisions | 35,00 | 37,20 | +2,20 |
| MLLM general | ScreenSpot-Pro | 17,58 | 18,72 | +1,14 |
| MLLM vertical | EmbSpatial | 57,90 | 65,50 | +7,60 |
| MLLM vertical | ThaiOCRBench | 24,03 | 28,90 | +4,87 |
| MLLM vertical | Chinese-EcomQA | 67,05 | 69,36 | +2,31 |
| 16K thinking | MATH-500 | 0,00 | 30,60 | +30,60 |
| 16K thinking | LiveCodeBench | 0,00 | 6,29 | +6,29 |
| 16K thinking | GPQA-Diamond | 0,00 | 4,04 | +4,04 |
| Media 13 benchmarks | - | 23,60 | 36,48 | +12,88 |

Nota: hay un error tipografico en la model card original: MMLU muestra el mismo delta (+48,98) que GSM8K, aunque la diferencia real de 3,86 a 52,84 es +48,98. Los datos son de referencia pre-cuantizacion; no se han publicado resultados especificos de las cuantizaciones GGUF Q6_K, Q5_K_M y Q4_K_M.

## Requisitos de hardware

- VRAM estimada: un modelo de 873 M parametros con cuantizacion Q4_K_M ocupa aproximadamente 0,5-0,7 GB de pesos mas el proyector mmproj (unos 0,3-0,5 GB adicionales estimados). Q5_K_M alrededor de 0,7-0,9 GB y Q6_K aproximadamente 0,9-1,1 GB. El repo completo ocupa 2,1 GB (suma de todas las variantes).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 (12 GB), RTX 4060, RTX 4090, e incluso en portatiles con 4 GB de VRAM. Tambien funciona en CPU con llama.cpp.
- GPU profesionales (A100, H100) no son necesarias; el modelo no aprovecha su capacidad salvo en escenarios de alto throughput en batch.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Compatible con `--jinja` en llama.cpp para la plantilla estricta.
- Latencia y throughput: no disponible en la informacion proporcionada. Por tamano, se espera una respuesta interactiva en GPUs de consumo; no se ofrecen cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF (este) | 873 M | no disponible (benchmarks 16K thinking) | Texto + vision, multimodal, 4 idiomas | Apache 2.0 | GGUF en HF |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 873 M (mismo) | no disponible | Texto + vision | Apache 2.0 | Safetensors en HF |
| Qwen/Qwen3.5-0.8B | 0,8 B aprox. | no disponible | Texto (base de Uni-Merge) | Apache 2.0 segun el autor | HF |
| ggufvault i1-GGUF (variantes iQuants) | 873 M | no disponible | Texto + vision, cuantizacion iMatrix IQ4_NL/IQ4_XS/IQ3_M | Apache 2.0 | GGUF en HF |

No se dispone de datos comparativos frente a otras familias de modelos multimodales pequenos (por ejemplo, LLaVA o Phi-3 Vision) en la informacion proporcionada. La comparativa mas directa es frente al modelo base Qwen3.5-0.8B, del cual el merge mejora significativamente en los benchmarks recogidos.

## Limitaciones y advertencias

- Riesgo de alucinacion alto en dominios especializados: las puntuaciones en GPQA-Diamond (4,04), LiveCodeBench (6,29) y MATH-500 (30,60) son muy bajas, y el contexto es de solo 0,8 B parametros. No debe usarse como fuente fiable en medicina, codigo de produccion o matematicas avanzadas sin verificacion humana.
- Sesgos conocidos: no disponible. No hay documentacion en la informacion proporcionada sobre sesgos demograficos o culturales.
- Limitaciones de idioma: cobertura limitada a en, zh, fr y th; el espanol no esta entre los idiomas declarados, por lo que su rendimiento es incierto.
- Longitud de contexto: la model card menciona pruebas de "16K Thinking", pero no se confirma oficialmente el limite de contexto; no asumir 32K o mas.
- Benchmarks no verificados en la cuantizacion: los datos mostrados corresponden al modelo pre-cuantizacion; Q4_K_M puede degradar de forma notable tareas de vision y OCR sensible.
- Plantilla Jinja2 compleja (7.755 caracteres): requiere llama.cpp reciente con soporte `--jinja`; clientes antiguos pueden romper el formato.
- El repo GGUF lo publica un usuario comunitario (ggufvault), no el autor original; conviene verificar integridad y reproducibilidad de la cuantizacion, especialmente si se va a usar en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion. Sin restricciones adicionales conocidas.
- El modelo es un merge de 16 dominios: puede presentar interacciones no deseadas entre especialidades (por ejemplo, respuestas mezcladas de dominios medico y comercial). Conviene validar por caso de uso.

## Enlaces

- Repo GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Modelo base (merge): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variantes iQuants: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
