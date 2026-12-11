# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_789

## Resumen

CAMeLBERT_qdora_25-shot_seed_789 es un adaptador PEFT (LoRA con inicializacion QDoRA) sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT preentrenado en arabe por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. El adaptador forma parte del repositorio LABR-PEFT-Sent-Benchmark, cuyo nombre sugiere un banco de pruebas de analisis de sentimiento en arabe con aprendizaje few-shot (25 ejemplos) y una semilla concreta (789). El modelo resuelve la tarea de clasificacion de sentimiento en arabe mediante ajuste fino parametrizado eficiente, sin necesidad de reentrenar el encoder completo.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion reproducible, no de un modelo de proposito general. El repo tiene 0 descargas y 0 likes, el README es la plantilla por defecto de Hugging Face sin rellenar y la model card no documenta datos de entrenamiento, hiperparametros ni resultados. Su interes practico radica en servir como referencia para experimentos de PEFT sobre BERT arabe y para reproducir comparativas few-shot de clasificacion de sentimiento.

No se dispone de informacion sobre arquitectura del adaptador (rango, alpha, modulos objetivo), numero de parametros entrenables, composicion del dataset ni metricas. Todo lo que sigue distingue explicitamente entre lo inferible del identificador y los tags, y lo que la model card deja como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QDoRA) sobre encoder BERT (CAMeL-Lab/bert-base-arabic-camelbert-mix) |
| Parametros totales | no disponible (el modelo base BERT-base ronda 110-136 M, segun variante; el adaptador anade una fraccion no documentada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base admite 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en la model card; el modelo base CAMeL-BERT esta orientado al arabe (arabe moderno estandar y dialectos) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA (tag `lora`) sobre el encoder CAMeL-BERT mix, que combina texto arabe clasico, moderno y dialectal durante el preentrenamiento. El nombre del repositorio incluye "qdora", lo que apunta a una variante de inicializacion QDoRA (Quantized Weight-Decomposed Low-Rank Adaptation), aunque la model card no confirma ni el rango, ni el alpha, ni los modulos a los que se aplica el adaptador, ni si se cuantizo el modelo base durante el entrenamiento.

El regimen de entrenamiento se infiere solo del identificador: ajuste few-shot con 25 ejemplos por clase (o 25 ejemplos totales, no aclarado), semilla 789 y tarea de sentimiento. No hay informacion sobre el dataset, el numero de pasos, la tasa de aprendizaje, el optimizador ni si se aplico validacion cruzada. La model card declara PEFT 0.22.0 como version de framework. No se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.), lo cual es coherente con un encoder BERT clasico.

## Capacidades

- Clasificacion de sentimiento en arabe (positivo/negativo, o el esquema de etiquetas del benchmark LABR), segun se deduce del identificador del repositorio.
- Ajuste fino eficiente: el adaptador se carga sobre el modelo base con `peft`, sin reentrenar el encoder completo.
- Reproducibilidad experimental: la semilla y el numero de ejemplos few-shot estan fijados en el nombre, lo que facilita replicar el experimento.
- No soporta generacion de texto: es un encoder discriminativo, no un modelo causal.
- No hay evidencia de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo base esta especializado en arabe.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Analisis de sentimiento en redes sociales arabes: el adaptador puede clasificar posts y comentarios en dialectos arabes, aprovechando el preentrenamiento mix de CAMeL-BERT. Adecuado por su bajo coste de inferencia al ser un encoder pequeno.
- Moderacion de contenido en plataformas arabohablantes: clasificacion binaria de tono (positivo/negativo) como primera capa de filtrado antes de revision humana.
- Investigacion en PEFT few-shot: sirve como punto de partida reproducible (semilla 789, 25-shot) para comparar variantes LoRA, QDoRA y ajuste completo en tareas de clasificacion arabe.
- Benchmarking de modelos arabes: util para construir tablas comparativas de encoders arabes (CAMeL-BERT, AraBERT, MARBERT) bajo el mismo protocolo few-shot.
- Clasificacion de resenas de producto o servicio en arabe: integrable en un pipeline de `transformers` con `PeftModel.from_pretrained` sobre el encoder base.
- Etiquetado asistido de datasets: el adaptador puede preetiquetar grandes volumenes de texto arabe para luego revisar manualmente, reduciendo el coste de anotacion.
- Deteccion de quejas en atencion al cliente: clasificar tickets entrantes en arabe por polaridad para priorizar respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion rellenada, y el repositorio no expone metricas de accuracy, F1 ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; al tratarse de un encoder BERT-base (aprox. 110-136 M de parametros) mas un adaptador pequeno, la inferencia en fp32 requiere del orden de 0,5-1 GB de VRAM, y en fp16 alrededor de 0,3-0,5 GB. Cifra orientativa, no confirmada en la model card.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien cabe en CPU para lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base), exportacion a ONNX, y servicios de inferencia de encoders (Triton, TorchServe). No se documenta soporte de vLLM, llama.cpp ni Ollama, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_qdora_25-shot_seed_789 (este) | Adaptador sobre BERT-base arabe | no disponible | Clasificacion de sentimiento few-shot | no disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix (base) | ~110-136 M | 512 tokens (BERT estandar) | Encoder arabe general | no disponible en esta ficha | Hugging Face, ampliamente usado |
| aubmindlab/bert-base-arabertv02 | ~136 M | 512 tokens | Encoder arabe general | Apache 2.0 (segun su model card publica) | Hugging Face |
| UBC-NLP/MARBERT | ~163 M | 512 tokens | Encoder para dialectos arabes | no verificada en esta ficha | Hugging Face |

La comparativa es orientativa: los datos de los modelos alternativos provienen de sus model cards publicas y no se han verificado contra este repositorio. No hay metricas de rendimiento comparables para este adaptador.

## Limitaciones y advertencias

- Model card practicamente vacia: todos los campos de descripcion, datos, hiperparametros y evaluacion estan sin rellenar ("More Information Needed"), lo que impide auditar el entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor; el modelo base CAMeL-BERT tiene sus propias condiciones, que deben revisarse por separado.
- Artefacto de investigacion con 0 descargas y 0 likes: sin validacion externa ni evidencia de robustez en produccion.
- Riesgo de sobreajuste a la semilla: con 25 ejemplos few-shot y una unica semilla (789), los resultados pueden no generalizar a otras particiones de datos.
- Ambito limitado a clasificacion de sentimiento en arabe; no es un modelo generativo ni de proposito general.
- Sesgos potenciales del corpus de preentrenamiento (texto arabe clasico, moderno y dialectal) no documentados ni evaluados.
- Riesgo de alucinacion no aplicable en sentido estricto (tarea discriminativa), pero si de clasificaciones erroneas en dominios alejados del entrenamiento.
- Sin informacion sobre el esquema de etiquetas exacto (binario, tres clases o escala), lo que complica la integracion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_789
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Repositorio del autor en Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de LoRA (referenciado en los tags, arXiv:1910.09700 corresponde al calculo de impacto ambiental citado en la model card; el paper de LoRA es arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
