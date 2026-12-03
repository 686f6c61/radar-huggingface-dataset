# Angwyn/Stochastic-0.8B-SFT

## Resumen

Stochastic-0.8B-SFT es un ajuste fino supervisado (SFT) del modelo base Angwyn/Stochastic-0.8B, publicado por el usuario Angwyn en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de tipo conversacional construido sobre la arquitectura Qwen2, con 827.630.592 parametros totales (aproximadamente 0,8 mil millones), lo que lo situa en la categoria de modelos pequenos optimizados para despliegue con recursos limitados.

El modelo se ha entrenado con la libreria Transformers mediante el Trainer, partiendo del checkpoint base y aplicando un ajuste fino con un learning rate de 2e-05, optimizador Adafactor, scheduler coseno y 2 epocas completas. La model card generada automaticamente no documenta la composicion del dataset de entrenamiento ni los resultados de evaluacion, por lo que la informacion disponible sobre el proceso es limitada.

Su relevancia practica reside en el tamano reducido y la licencia permisiva: al ser un modelo de 0,8B bajo Apache 2.0, es adecuado para experimentacion, prototipado rapido y despliegue en hardware consumer, aunque la ausencia de documentacion sobre datos, idiomas y evaluacion limita seriamente su uso en produccion sin una validacion previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 827.630.592 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers es compatible con cuantizacion posterior (GPTQ, AWQ, GGUF) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, tal y como indican los tags del repositorio (`qwen2`). Con 827,6 millones de parametros, se trata de un modelo de escala pequena dentro de la familia Qwen2, pensado para inferencia eficiente. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni sobre la longitud de contexto nativa del checkpoint base.

El entrenamiento documentado corresponde a un ajuste fino supervisado sobre el modelo base Angwyn/Stochastic-0.8B. Los hiperparametros registrados son: learning rate 2e-05, batch size de entrenamiento 1 con acumulacion de gradientes de 16 pasos (batch efectivo de 16), optimizador Adafactor, scheduler coseno con 12 pasos de warmup, 2 epocas y precision mixta nativa (AMP). Se desconoce la composicion del dataset (la model card indica "None dataset"), el numero de tokens de entrenamiento y si se aplicaron fases posteriores de RLHF o DPO. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline `text-generation` indican un ajuste orientado a dialogos multi-turno.
- Generacion de texto general: hereda las capacidades del checkpoint base Qwen2, si bien no se documentan evaluaciones que las cuantifiquen.
- Compatibilidad con Text Generation Inference (TGI) y endpoints compatibles, segun los tags del repositorio.
- Integracion con el ecosistema Transformers y `generated_from_trainer`, lo que facilita su carga y ajuste posterior.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: no disponibles; la model card no declara idiomas.

## Casos de uso

- Prototipado de asistentes conversacionales: por su tamano de 0,8B y licencia Apache 2.0, permite iterar rapidamente en el diseno de chatbots sin incurrir en costes elevados de inferencia, validando flujos de dialogo antes de migrar a modelos mayores.
- Experimentacion academica y docencia: sirve como punto de partida para practicas de ajuste fino (fine-tuning) y evaluacion de tecnicas de entrenamiento, dado que reproduce un pipeline SFT completo con hiperparametros documentados.
- Despliegue en hardware consumer: al caber en GPU de gama media con cuantizacion, puede ejecutarse en entornos de desarrollo locales para pruebas de integracion con APIs de generacion de texto.
- Generacion de texto de bajo coste en entornos con restricciones de recursos: adecuado para tareas de completado o resumen de textos cortos donde la latencia y el coste por token son criticos.
- Base para ajustes especificos de dominio: al ser un checkpoint SFT pequeno y permisivo, puede reentrenarse con datasets propios (atencion al cliente, documentacion tecnica) con requisitos de computo moderados.
- Evaluacion comparativa de tecnicas de entrenamiento: util para investigadores que quieran medir el impacto de hiperparametros como Adafactor, warmup o acumulacion de gradientes en modelos de escala reducida.
- Integracion en pipelines de TGI: los tags indican compatibilidad con Text Generation Inference, lo que permite desplegarlo como endpoint en infraestructuras de serving estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio declara una entrada para Stochastic-0.8B-SFT con la lista de resultados vacia, por lo que no existen metricas oficiales (MMLU, HumanEval, GSM8K u otras) que permitan comparar su rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 3-4 GB en total para contextos moderados).
- VRAM estimada con cuantizacion de 8 bits: alrededor de 1 GB para pesos.
- VRAM estimada con cuantizacion de 4 bits (GGUF Q4): alrededor de 0,5-0,6 GB para pesos, con un consumo total tipico inferior a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); para cuantizacion 4 bits basta con GPUs integradas o de gama baja con 2 GB.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: Transformers (nativo), Text Generation Inference (declarado en tags), llama.cpp/Ollama y vLLM tras conversion a GGUF o cuantizacion compatible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Stochastic-0.8B-SFT | 827,6 M | no disponible | Apache 2.0 | Hugging Face | SFT sobre base Qwen2; sin benchmarks publicados |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (variante Instruct) | Apache 2.0 | Hugging Face, Ollama | Modelo oficial de Alibaba con evaluacion publicada |
| Qwen2.5-1.5B | 1.540 M | 32.768 tokens (variante Instruct) | Apache 2.0 | Hugging Face, Ollama | Mayor capacidad, benchmarks oficiales disponibles |
| Llama 3.2 1B | 1.240 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Ollama | Requiere aceptacion de licencia; contexto muy amplio |

La comparacion con modelos oficiales de la familia Qwen2.5 y Llama 3.2 resulta desfavorable en terminos de documentacion y evaluacion: mientras estos publican benchmarks, contexto nativo e idiomas soportados, Stochastic-0.8B-SFT carece de esa informacion, lo que dificulta una comparacion rigurosa de rendimiento.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: la model card indica "None dataset" y "More information needed" en las secciones de descripcion, usos previstos y datos de evaluacion, lo que impide conocer la procedencia y calidad de los datos.
- Riesgo elevado de alucinacion: al ser un modelo de 0,8B sin evaluacion publicada, su fiabilidad factica es incierta y probablemente limitada en comparacion con modelos mayores.
- Sesgos desconocidos: al no documentarse la composicion del corpus, no es posible evaluar sesgos de genero, etnicos, culturales o linguisticos.
- Idiomas no declarados: se desconoce si el modelo mantiene capacidades multilingues del checkpoint base o si el SFT las ha degradado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Sin benchmarks ni evaluacion: no existen metricas que respalden su calidad; cualquier uso en produccion requiere una evaluacion propia y exhaustiva.
- Licencia Apache 2.0: permisiva para uso comercial, pero el integrador asume toda la responsabilidad sobre el comportamiento del modelo y sobre posibles reclamaciones derivadas de los datos de entrenamiento no documentados.
- Modelo de nicho con muy baja adopcion (249 descargas, 0 likes en el momento de la consulta): no existe comunidad ni soporte que ayude a resolver problemas.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Angwyn/Stochastic-0.8B-SFT
- Modelo base: https://huggingface.co/Angwyn/Stochastic-0.8B
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Text Generation Inference: https://huggingface.co/docs/text-generation-inference
- Repositorio de Qwen2 (arquitectura base): https://github.com/QwenLM/Qwen2
