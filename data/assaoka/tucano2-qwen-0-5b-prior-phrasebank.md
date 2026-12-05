# Assaoka/Tucano2-qwen-0.5B-Prior-Phrasebank

## Resumen

Tucano2-qwen-0.5B-Prior-Phrasebank es un modelo de lenguaje pequeno (SLM) de 490.799.104 parametros, desarrollado por Assaoka y construido sobre la familia Tucano2 basada en Qwen3. No es un modelo generativo de proposito general, sino un modelo especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil (PT-BR), obtenido mediante la fusion de cuatro especialistas fuera de dominio y un ajuste fino supervisado posterior sobre un corpus financiero.

El modelo forma parte del trabajo de investigacion "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026, y su hipotesis central es evaluar la fusion de modelos como inicializacion previa fuera de dominio (out-of-domain initialization prior). Para ello se fusionan cuatro especialistas (FinBERT, ReLiSA, Brighter y GoEmotions) mediante TIES-Merging y despues se realiza SFT sobre Financial Phrasebank PT-BR.

Su relevancia practica radica en que demuestra que un modelo de menos de 500 millones de parametros puede alcanzar un Macro F1 de 85,32 en analisis de sentimiento financiero PT-BR mediante decodificacion guiada, lo que lo hace atractivo para despliegues con recursos limitados y para pipelines de clasificacion de alta concurrencia. La licencia Apache 2.0 y el formato safetensors estandar facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, familia Tucano2) |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 en su variante de 0,5B, adaptada por la familia Tucano2 para portugues. Sobre esa base se construyen cuatro especialistas independientes: FinBERT (sentimiento financiero), ReLiSA (resenas de libros), Brighter (6 emociones multi-etiqueta) y GoEmotions (28 emociones). Estos cuatro especialistas se fusionan mediante TIES-Merging con `weight = 0.25` y `density = 0.50`, generando un prior fuera de dominio que despues se somete a un ajuste fino supervisado (SFT) sobre Financial Phrasebank PT-BR.

La innovacion metodologica consiste en tratar la fusion como inicializacion previa en lugar de como sustituto del entrenamiento: el merge aporta conocimiento multi-tarea y el SFT posterior especializa el modelo en el dominio objetivo. La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic, lo que restringe la salida a las etiquetas validas de cada tarea. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de SFT ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento en portugues de Brasil, con especial rendimiento en texto financiero.
- Clasificacion de emociones multi-etiqueta (6 categorias en Brighter, 28 en GoEmotions).
- Clasificacion de resenas de libros y resenas de productos (ReLi-SA).
- Generacion de texto condicionada por decodificacion guiada para forzar etiquetas validas.
- Integracion con vLLM y Pydantic para structured output.
- Capacidades multilingues limitadas al portugues; no se declara soporte de otros idiomas.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Analisis de sentimiento financiero en produccion: el modelo alcanza un Macro F1 de 85,32 en Financial Phrasebank PT-BR, por lo que puede clasificar noticias y comunicados financieros en tiempo real con decodificacion guiada para garantizar etiquetas validas.
- Moderacion de resenas de libros y productos: con un Macro F1 de 45,44 en ReLi-SA y un Micro F1 de 70,95, es adecuado para preclasificar resenas y priorizar las negativas para revision humana.
- Deteccion de emociones en redes sociales: el modelo soporta 28 emociones de GoEmotions PT-BR, util para monitorizacion de marca y analisis de opinion publica.
- Clasificacion multi-etiqueta de emociones en soporte al cliente: con las 6 categorias de Brighter puede etiquetar tickets con emociones simultaneas y enrutarlos segun urgencia.
- Pipeline de enriquecimiento de datos a gran escala: al tener solo 490M de parametros, puede procesar grandes volumenes de texto PT-BR con coste computacional bajo en GPUs de consumo.
- Investigacion en fusion de modelos: sirve como referencia reproducible para estudiar TIES-Merging como prior fuera de dominio, con pesos publicos y linaje documentado.
- Clasificacion de sentimiento en el dominio financiero con structured output: la combinacion vLLM + Pydantic permite integrar el modelo en APIs que devuelven JSON validado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados con decodificacion guiada via vLLM + Pydantic:

| Dataset / tarea | Metrica | Modelo | Baseline zero-shot | Joint multi-task SFT |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 45,44 | 30,66 | 59,51 |
| ReLi-SA | Micro F1 | 70,95 | 37,07 | 74,51 |
| ReLi-SA | Accuracy | 70,95 | 37,07 | 74,51 |
| ReLi-SA | Hamming Loss | 0,2904 | 0,6293 | 0,2549 |
| BRIGHTER ptbr (emociones) | Macro F1 | 36,53 | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR | Macro F1 | 81,17 | no disponible | no disponible |
| Financial Phrasebank PT-BR | Macro F1 | 85,32 | no disponible | no disponible |
| GoEmotions PT-BR | Macro F1 | 21,93 | no disponible | no disponible |

El baseline zero-shot corresponde a `Polygl0t/Tucano2-qwen-0.5B-Instruct`. En ReLi-SA el modelo supera claramente al baseline pero queda por debajo del baseline Joint multi-task SFT, lo que sugiere que la fusion como prior no compensa en todas las tareas frente al entrenamiento conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (490M parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,5 GB; en 4 bits: en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100 o H100 para despliegues de alto throughput.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: vLLM (usado por el autor con decodificacion guiada), transformers, TGI (el repo incluye tag text-generation-inference), llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 ReLi-SA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-Prior-Phrasebank | 490,8M | no disponible | 45,44 | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline) | ~0,5B | no disponible | 30,66 | no disponible | Hugging Face |
| Baseline Joint multi-task SFT (mismo paper) | ~0,5B | no disponible | 59,51 | no disponible | no disponible |
| Assaoka/Tucano2-qwen-0.5B-FinBERT (padre) | ~0,5B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos del propio ecosistema Tucano2 y a los baselines del paper; no se dispone de datos de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en clasificacion de sentimiento y emociones; no es un generador de texto generalista y su uso fuera de esas tareas no esta validado.
- Solo soporta portugues de Brasil; el rendimiento en otros idiomas o variantes del portugues no esta documentado.
- Riesgo de alucinacion y de etiquetas invalidas si no se usa decodificacion guiada; el autor evalua exclusivamente con restriccion de salida via Pydantic.
- El rendimiento en GoEmotions PT-BR es bajo (Macro F1 de 21,93) y en BRIGHTER moderado (36,53), lo que limita su uso en clasificacion emocional fina.
- En ReLi-SA queda por debajo del baseline Joint multi-task SFT (45,44 frente a 59,51), por lo que la fusion como prior no es superior en todas las tareas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La retencion del modelo esta garantizada durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026); no se garantiza disponibilidad a largo plazo.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos especificos ni evaluaciones de robustez fuera de los cinco benchmarks del paper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Prior-Phrasebank
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face "United Experts": https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Modelo padre ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Modelo padre Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
