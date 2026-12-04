# ginigen-ai/Rogue-28B-MIX

## Resumen

Rogue-28B-MIX es un modelo multimodal de tipo image-text-to-text desarrollado por ginigen-ai, orientado a razonamiento en coreano con soporte de ingles. Se construye mediante el merge de dos modelos base: FINAL-Bench/Darwin-28B-KR (especializado en razonamiento en coreano) y NewenAI/QuettaLLMs-27B-Koreasoner-V3 (primer puesto en el K-AI Leaderboard). Sobre esa mezcla de pesos se aplica un ajuste fino supervisado (SFT) adicional con datos de dominio K-AI.

El modelo cuenta con 27.781.427.952 parametros reales (aproximadamente 28B) y conserva tanto la cabeza multimodal como las trazas de razonamiento con etiquetas think del modelo base. Esta pensado para tareas de razonamiento y conocimiento en coreano en dominios como medicina, historia, derecho y linguistica, y su formato de salida es compatible con el entorno Docker del K-AI Leaderboard.

Es relevante por su enfoque en el ecosistema coreano de IA open source, un nicho con menos oferta que el ingles, y porque combina capacidades multimodales con razonamiento explicito bajo licencia Apache 2.0. Su contexto declarado es de 8K tokens, ampliable, y se distribuye en formato safetensors con pesos en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en la familia Qwen-3.5/3.6 segun la model card |
| Parametros totales | 27.781.427.952 (~28B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (ampliable, segun la model card) |
| Tipos de cuantizacion | bf16 (declarado); no se listan otras cuantizaciones oficiales |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB) |

## Arquitectura y entrenamiento

La model card describe una genealogia que situa al modelo en la estirpe Qwen-3.6-27B, pasando por Darwin-3.6-28B y FINAL-Bench/Darwin-28B-KR como "padre", y NewenAI/QuettaLLMs-27B-Koreasoner-V3 como "madre". El proceso de entrenamiento consta de tres pasos declarados: (1) merge de los pesos de ambos modelos progenitores, (2) SFT adicional con datos de dominio K-AI, y (3) adaptacion del formato de salida para compatibilidad con el entorno Docker del K-AI Leaderboard. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El modelo conserva dos caracteristicas tecnicas heredadas: la cabeza multimodal (procesa entradas de imagen y texto) y las trazas de razonamiento con etiquetas think, que permiten al modelo exponer su cadena de razonamiento. Los datos de SFT provienen de corpus del AI Hub del NIA coreano (Instituto Nacional de la Sociedad de la Informacion), incluyendo dialogos, corpus medico y legal, documentos financieros, registros nacionales y datos de razonamiento de sentido comun. No se detalla la innovacion arquitectonica propia; el modelo se apoya en la arquitectura del base Qwen.

## Capacidades

- Generacion de texto y razonamiento explicito con trazas de razonamiento (etiquetas think).
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto.
- Razonamiento en dominios especializados en coreano: medicina, historia, derecho y linguistica, segun los benchmarks reportados.
- Soporte bilingue coreano-ingles.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Compatibilidad con el formato del K-AI Leaderboard (entorno Docker).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (aunque las trazas de razonamiento sugieren capacidad de razonamiento encadenado).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia en consultas medicas en coreano: el modelo obtiene un 81% en KMMLU Health, por lo que puede emplearse para responder preguntas de conocimiento medico o resumir documentacion clinica en coreano, con supervision humana.
- Analisis de documentacion legal y financiera: entrenado con corpus legal y financiero del AI Hub, puede extraer y resumir clausulas o responder preguntas sobre contratos en coreano.
- Atencion al cliente en coreano: con contexto de 8K tokens y soporte multi-turno, gestiona conversaciones con historial amplio para soporte tecnico o comercial.
- Educacion y tutoria en historia y linguistica coreanas: sus resultados en HAERAE History (89%) y HAERAE Linguistics (90%) lo hacen adecuado para generar material didactico o responder preguntas de estas areas.
- Procesamiento de documentos escaneados con imagen y texto: al ser multimodal, puede extraer informacion de imagenes de documentos junto con el texto asociado.
- Evaluacion y benchmarking en el K-AI Leaderboard: su formato de salida compatible con Docker permite integrarlo directamente en pipelines de evaluacion del leaderboard coreano.
- Traduccion y adaptacion de contenido entre coreano e ingles en contextos tecnicos o especializados.

## Benchmarks y rendimiento

Resultados reportados por el autor en 10 datasets publicos coreanos (100 preguntas por dataset, 1 semilla), comparados con el modelo "madre" (Quetta):

| Dataset | Rogue-28B-MIX | Quetta (modelo madre) |
|---|---:|---:|
| CLIcK | 84% | 85% |
| KMMLU History | 48% | 45% |
| KMMLU Law | 25% | 26% |
| KMMLU Health | 81% | 80% |
| HAERAE GK | 63% | 66% |
| HAERAE History | 89% | 90% |
| HAERAE Linguistics | 90% | 95% |
| KoBEST Hellaswag | 95% | 97% |
| KoBEST COPA | 98% | 99% |
| KoBEST BoolQ | 97% | 97% |
| Media macro | 77,0% | 78,0% |

El modelo supera al modelo madre en KMMLU History y KMMLU Health, pero queda por debajo en la media macro global (77,0% frente a 78,0%). No se han publicado resultados de benchmarks estandar internacionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para los pesos (28B x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 64-80 GB de VRAM.
- GPU recomendadas para bf16: A100 80GB, H100 80GB, o multiples GPU con device_map="auto".
- En GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) no cabe en bf16; requeriria cuantizacion a 4 bits (aproximadamente 14-16 GB) mediante herramientas como llama.cpp, GPTQ o AWQ, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (declarado en la model card), vLLM, TGI, llama.cpp u Ollama (no verificados oficialmente para este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Rogue-28B-MIX | ~28B | 8K | ko, en | Apache 2.0 | Merge + SFT, multimodal, macro 77,0% en coreano |
| NewenAI/QuettaLLMs-27B-Koreasoner-V3 | ~27B | no disponible | ko, en | no disponible | Modelo madre; 1.º en K-AI Leaderboard; macro 78,0% |
| FINAL-Bench/Darwin-28B-KR | ~28B | no disponible | ko, en | no disponible | Modelo padre; razonamiento especializado en coreano |

No se dispone de datos de benchmarks de los modelos comparables mas alla de los reportados en la model card; la comparacion con alternativas internacionales (Qwen, Llama, etc.) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en coreano e ingles; su rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea limitado.
- Los benchmarks reportados usan solo 100 preguntas por dataset y 1 semilla, lo que reduce la significancia estadistica de las diferencias (especialmente en KMMLU History, 48% frente a 45%).
- Resultados bajos en KMMLU Law (25%), lo que indica conocimiento limitado en derecho coreano pese al entrenamiento con corpus legal.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios especializados (medico, legal) donde no debe usarse sin supervision.
- Las trazas de razonamiento con etiquetas think pueden aumentar la longitud de salida y el coste de inferencia si no se controlan.
- El contexto de 8K es limitado para documentos largos; la ampliacion indicada no esta cuantificada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; se desconoce el filtrado de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte oficial.
- El modelo tiene pocas descargas (23) y pocos likes (10), lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ginigen-ai/Rogue-28B-MIX
- Modelo padre: https://huggingface.co/FINAL-Bench/Darwin-28B-KR
- Modelo madre: https://huggingface.co/NewenAI/QuettaLLMs-27B-Koreasoner-V3
- Dataset AI Hub - Dialogos en coreano: https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=272
- Dataset AI Hub - Corpus medico y legal: https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=71487
- Dataset AI Hub - Registros nacionales: https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=71788
- Dataset AI Hub - Documentos financieros y legales: https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=71610
- Dataset AI Hub - Multisesion y dialogo: https://aihub.or.kr/aihubdata/data/view.do?currMenu=511&topMenu=100&aihubDataSe=dataPckage&dataPckageSn=1
- Dataset AI Hub - Conocimiento medico especializado: https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=71874
- Dataset AI Hub - Razonamiento de sentido comun en coreano: https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=459
