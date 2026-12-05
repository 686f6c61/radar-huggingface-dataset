# Assaoka/Tucano2-qwen-0.5B-TaskAdd-WEQ-Merge

## Resumen

Tucano2-qwen-0.5B-TaskAdd-WEQ-Merge es un modelo de lenguaje pequeno (SLM) de aproximadamente 490 millones de parametros, resultado de la fusion de cinco checkpoints derivados de la familia Tucano2 sobre la arquitectura Qwen3. Lo desarrolla el autor independiente Assaoka en el contexto del articulo ENIAC 2026 "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging". El modelo esta especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil (PT-BR), y su proposito es demostrar que la fusion de modelos (model merging) permite consolidar multiples tareas de clasificacion en un unico modelo compacto sin reentrenamiento conjunto.

Tecnicamente es un checkpoint de ablacion (`Final Merge_{w,eq}`): combina los cinco checkpoints de la trayectoria de pesos equilibrados con pesos uniformes de 0,20 en el paso 6, con el fin de aislar el efecto de la ponderacion en el paso final. La fusion se realiza con TIES merging mediante mergekit. Su relevancia actual reside en que ofrece un SLM de menos de 500 millones de parametros, con licencia Apache 2.0, capaz de abordar cinco benchmarks distintos de sentimiento y emociones en portugues, lo que lo hace atractivo para despliegues con recursos limitados.

El modelo se distribuye en formato safetensors bajo la libreria transformers, con un repositorio de aproximadamente 1 GB, y esta etiquetado como compatible con text-generation-inference y endpoints. Su ventana de contexto no esta documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), fusion de modelos mediante TIES merging |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 en su variante de 0,5B parametros, un transformer decoder-only. No se trata de un entrenamiento desde cero, sino de una fusion (merge) de cinco checkpoints especializados: Tucano2-qwen-0.5B-GoEmotions, Tucano2-qwen-0.5B-TaskAdd-Brighter, Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA, Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank y Tucano2-qwen-0.5B-TaskAdd-W-FinBERT. La fusion se realiza con la tecnica TIES (Trim, Elect Sign, Merge) implementada en mergekit, aplicando pesos uniformes de 0,20 a cada uno de los cinco checkpoints en el paso 6 de la trayectoria.

Los datos de entrenamiento subyacentes corresponden a cinco conjuntos en portugues: ReLi-SA (resenas de libros), BRIGHTER ptbr (6 emociones multietiqueta), Sentiments-FinBERT-PT-BR (noticias financieras), Financial Phrasebank PT-BR (traduccion al portugues, via Kaggle) y GoEmotions PT-BR (28 emociones, con un 50 % de split de entrenamiento aleatorio). No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion guiada (guided decoding) mediante vLLM y Pydantic, lo que constituye un detalle tecnico relevante para reproducir los resultados.

## Capacidades

- Clasificacion de sentimiento en portugues de Brasil: positivo, negativo y neutro, entrenado sobre dominios de resenas, finanzas y frases financieras.
- Clasificacion de emociones multietiqueta: 6 categorias en BRIGHTER y 28 categorias en GoEmotions PT-BR.
- Generacion de texto conversacional: el pipeline declarado es text-generation, con soporte para conversaciones multi-turno.
- Clasificacion con decodificacion guiada: compatible con vLLM y Pydantic para forzar salidas estructuradas y etiquetas validas.
- Capacidades multilingues: limitadas al portugues (PT-BR); no se documenta soporte de otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a clasificacion, no a razonamiento agentico.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de sentimiento en resenas de productos o libros: el modelo puede clasificar resenas en portugues (dominio ReLi-SA) y devolver la polaridad con salida estructurada mediante decodificacion guiada con Pydantic, lo que facilita su integracion en pipelines de analitica.
- Monitorizacion de sentimiento en noticias financieras: entrenado sobre Sentiments-FinBERT-PT-BR y Financial Phrasebank PT-BR, es adecuado para procesar titulares y notas de prensa economicas en portugues y agregar la polaridad de mercado.
- Deteccion de emociones en redes sociales: con las 28 emociones de GoEmotions PT-BR y las 6 de BRIGHTER, puede etiquetar comentarios de usuarios para moderacion o estudios de opinion, siempre que se acepte su precision limitada (ver benchmarks).
- Enrutamiento y triaje de atencion al cliente: al ser un SLM de 0,5B, puede desplegarse en CPU o GPU de gama baja para clasificar rapidamente el tono de los mensajes entrantes y derivarlos al agente adecuado.
- Etiquetado automatico de corpus para investigacion en PLN: util como anotador preliminar de grandes volumenes de texto en portugues antes de una revision humana, reduciendo el coste de anotacion manual.
- Clasificacion en entornos con recursos limitados: su tamano (menos de 500M de parametros, repositorio de 1 GB) permite ejecutarlo en dispositivos de borde o en contenedores sin GPU dedicada, con latencias bajas.
- Experimentacion academica sobre model merging: sirve como checkpoint de referencia para reproducir la ablacion WEQ del articulo ENIAC 2026 y comparar estrategias de fusion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con decodificacion guiada via vLLM y Pydantic. Metrica: Macro F1.

| Tarea | Dataset | Macro F1 |
|---|---|---|
| Analisis de sentimiento | ReLi-SA | 48,16 |
| Clasificacion de emociones | BRIGHTER (ptbr) | 41,60 |
| Analisis de sentimiento | Sentiments-FinBERT-PT-BR | 67,30 |
| Analisis de sentimiento | Financial Phrasebank PT-BR | 76,36 |
| Clasificacion de emociones | GoEmotions PT-BR | 25,79 |

No se han publicado en la informacion disponible resultados comparativos frente a la linea base zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) ni frente al baseline de SFT multi-tarea conjunto, aunque la model card menciona que dicha comparacion existe en el articulo completo.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp16/bf16) el modelo ocupa aproximadamente 1 GB de pesos; con cuantizacion a 8 bits rondaria 0,5 GB y a 4 bits unos 0,25 GB, mas el overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB o superior permite ejecutarlo con comodidad y margen para lotes grandes. Tambien cabe en GPUs de 4-8 GB (GTX 1650, RTX 3050) e incluso en CPU.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion con guided decoding), text-generation-inference (etiqueta endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque no se distribuyen en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (mejor tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-WEQ-Merge | 490,8 M | no disponible | 76,36 (Phrasebank PT-BR) | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (linea base zero-shot) | ~0,5 B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Baseline SFT multi-tarea conjunto | ~0,5 B | no disponible | no disponible en la informacion | no disponible | no disponible |

La informacion proporcionada no incluye los valores numericos de las lineas base, por lo que la comparacion cuantitativa no puede completarse. Como referencia cualitativa, este checkpoint es un modelo de fusion especializado en clasificacion PT-BR, mientras que la linea base es un modelo instructivo generalista.

## Limitaciones y advertencias

- Precision limitada en clasificacion de emociones: el Macro F1 de 25,79 en GoEmotions PT-BR y 41,60 en BRIGHTER indica un rendimiento bajo para produccion sin revision humana.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre resenas, noticias financieras y redes sociales en portugues, puede heredar sesgos de dominio y de registro linguistico de esos corpus.
- Riesgo de alucinacion: aunque el modelo esta orientado a clasificacion, su naturaleza generativa permite que produzca etiquetas fuera del conjunto valido si no se aplica decodificacion guiada; se recomienda forzar salidas estructuradas con Pydantic o gramaticas.
- Limitacion de idioma: solo se declara portugues (PT-BR); su uso en otros idiomas no esta soportado ni evaluado.
- Limitacion de contexto: la longitud de contexto no esta documentada, lo que impide garantizar el procesamiento de textos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos padres y de los datasets subyacentes (algunos, como Financial Phrasebank en Kaggle, pueden tener terminos propios).
- Caveat de produccion: los resultados son declarados por el autor y no estan verificados (`verified: false`); ademas, dependen de decodificacion guiada con vLLM, por lo que la inferencia con transformers estandar podria arrojar metricas distintas.
- Politica de retencion: el autor garantiza el alojamiento publico durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026), lo que supone un riesgo de disponibilidad a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-WEQ-Merge
- Articulo ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del articulo: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face "United Experts": https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Modelo padre Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Modelo padre ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-ReLiSA
- Modelo padre Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-Phrasebank
- Modelo padre FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-W-FinBERT
- Dataset ReLi-SA: https://huggingface.co/datasets/ruanchaves/reli-sa
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset Financial Phrasebank PT-BR (Kaggle): https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Repositorio ReLi: https://github.com/ruanchaves/reli
- Linea base zero-shot: https://huggingface.co/Polygl0t/Tucano2-qwen-0.5B-Instruct
