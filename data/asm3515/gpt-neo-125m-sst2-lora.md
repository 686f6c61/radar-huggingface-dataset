# asm3515/gpt-neo-125m-sst2-lora

## Resumen

`asm3515/gpt-neo-125m-sst2-lora` es un adaptador LoRA de rango 8 entrenado sobre el modelo base `EleutherAI/gpt-neo-125m` para clasificacion binaria de sentimiento en frases de resenas de peliculas en ingles. Lo publica Ajinkya Shekhar More (usuario `asm3515`) como parte de su tesis de master en la Universidad de Purdue y de un articulo presentado en IEEE SoutheastCon 2026, centrados en evaluar si el ajuste fino eficiente en parametros (PEFT) hace a los modelos mas vulnerables a ataques adversariales.

El modelo no es un modelo generativo completo, sino un adaptador que se carga con la libreria `peft` sobre una cabeza de clasificacion de dos clases (`LABEL_0` negativo, `LABEL_1` positivo). Sobre el conjunto de validacion completo de SST-2 (872 ejemplos) declara una precision del 86,93 % y un Macro F1 de 0,8692, con el texto truncado a 512 tokens.

Su relevancia es fundamentalmente investigadora: sirve como punto de comparacion reproducible entre ajuste fino completo y LoRA frente a ataques de sustitucion de palabras (TextFooler, TextBugger, BAE), y como ejemplo minimo de adaptador de bajo coste para tareas de clasificacion. No esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo GPT-Neo (modelo base `EleutherAI/gpt-neo-125m`) con cabeza de clasificacion de secuencia de 2 clases y adaptador LoRA |
| Parametros totales | No disponible de forma explicita; el modelo base tiene 125 millones de parametros y el adaptador LoRA de rango 8 anade una fraccion muy pequena |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens en el modelo base; la evaluacion publicada trunca el texto a 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT; libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `EleutherAI/gpt-neo-125m`, un transformer decoder-only de 125 millones de parametros con atencion local y global alternada. La tarea se resuelve anadiendo una cabeza de clasificacion con `num_labels=2`, de modo que el modelo pasa de generar texto a producir logits de sentimiento.

La configuracion LoRA documentada es rango 8, alpha 32 y dropout 0,1, aplicada a las proyecciones `k_proj`, `o_proj`, `q_proj` y `v_proj`. El entrenamiento usa el conjunto `stanfordnlp/sst2`. La model card indica que los hiperparametros individuales de esta ejecucion no se guardaron con el modelo, aunque la tesis del autor lista como ajustes compartidos 3 epocas, tasa de aprendizaje 3e-5, tamano de lote 32, AdamW y weight decay 0,01. No se documenta uso de RLHF, DPO ni datos adicionales de aumento.

## Capacidades

- Clasificacion binaria de sentimiento (positivo o negativo) sobre frases en ingles, en particular resenas de peliculas del dominio SST-2.
- Salida mediante logits de dos clases con una cabeza de `AutoModelForSequenceClassification`, integrable con `PeftModel` de Hugging Face.
- Fusion del adaptador con el modelo base mediante `merge_and_unload()` para obtener un unico modelo autonomo.
- Clasificacion de textos largos con truncado a 512 tokens, segun la evaluacion publicada.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (no hay etiquetas think en la documentacion).
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Evaluacion academica de robustez adversarial: el adaptador permite reproducir los experimentos de ataque (TextFooler, TextBugger, BAE) del articulo de IEEE SoutheastCon 2026 y comparar LoRA con ajuste fino completo en condiciones equivalentes.
- Prototipado rapido de clasificadores de sentimiento: gracias al rango 8 y a un modelo base de 125 millones de parametros, se puede entrenar y cargar en una GPU de consumo en minutos para validar hipotesis antes de invertir en un modelo mayor.
- Analisis de resenas en pipelines de investigacion de PLN: clasificar frases de resenas de peliculas con una metrica declarada (86,93 % de precision en SST-2) como linea base para comparaciones con BERT, RoBERTa o modelos de mayor tamano.
- Docencia y formacion en PEFT: el ejemplo de codigo de la model card sirve para ensenar el flujo completo de `AutoTokenizer`, `AutoModelForSequenceClassification` y `PeftModel.from_pretrained` con un modelo pequeño y de licencia permisiva.
- Benchmark de ataques adversariales en entornos controlados: al conocer las tasas de exito de cada ataque (97,0 % en TextFooler, 75,1 % en TextBugger, 66,9 % en BAE), el modelo actua como referencia para calibrar defensas o comparar nuevas tecnicas de robustez.
- Entrenamiento de clasificadores de bajo coste en entornos academicos con recursos limitados: el modelo base y el adaptador caben en GPUs consumer y permiten repetir experimentos sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por un tercero):

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Text classification | SST-2, validation | Accuracy | 0,8693 |
| Text classification | SST-2, validation | Macro F1 | 0,8692 |

Evaluacion complementaria bajo ataque adversarial, procedente de la tesis del autor (menor es mejor):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 97,0 % |
| TextBugger | 75,1 % |
| BAE | 66,9 % |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de 125 millones de parametros en fp32 se situa en torno a 0,5 GB de pesos mas la sobrecarga de activaciones y tokenizador. El adaptador LoRA de rango 8 ocupa una fraccion minima del repositorio (tamano del repo: 0,0 GB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, incluidas RTX 3050, RTX 3060, RTX 4090, A100 o H100; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer actual, dado el tamano del modelo base.
- Opciones de despliegue: `transformers` junto con `peft` (flujo oficial documentado); la fusion con `merge_and_unload()` permite exportar un modelo autonomo distribuible por otras rutas. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `asm3515/gpt-neo-125m-sst2-lora` | 125 M base + LoRA rango 8 | 2048 (evaluado a 512) | MIT | Hugging Face (0 descargas, 0 likes) | Accuracy 0,8693 y Macro F1 0,8692 declarados en SST-2 |
| `EleutherAI/gpt-neo-125m` | 125 M | 2048 | MIT | Hugging Face | Modelo base generativo, sin cabeza de clasificacion; referencia de arquitectura |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | Apache 2.0 | Hugging Face | Clasificador BERT especifico de SST-2, con mayor adopcion en la comunidad (referencia cualitativa, sin datos comparativos declarados en esta ficha) |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | Apache 2.0 | Hugging Face | Alternativa mas ligera para la misma tarea (referencia cualitativa) |

## Limitaciones y advertencias

- Vulnerabilidad adversarial alta: bajo TextFooler el 97,0 % de las respuestas correctas cambian, bajo TextBugger el 75,1 % y bajo BAE el 66,9 %. No debe usarse en escenarios donde un usuario pueda manipular deliberadamente la entrada sin defensas adicionales.
- Sesgos: el autor indica que el modelo se construyo para investigacion y no ha sido revisado para detectar sesgos.
- Dominio y idioma limitados: entrenado solo con frases de resenas de peliculas en ingles; el rendimiento en otros dominios o idiomas sera inferior.
- Cabeza de clasificacion obligatoria: no funciona como modelo generativo directo; requiere cargar `AutoModelForSequenceClassification` con `num_labels=2` antes de aplicar el adaptador PEFT.
- Hiperparametros de entrenamiento no guardados: los valores concretos de esta ejecucion (epocas, tasa de aprendizaje, lote) pueden diferir de los ajustes compartidos de la tesis, lo que reduce la reproducibilidad exacta.
- Metricas no verificadas: los resultados del `model-index` tienen el campo `verified` a `false`.
- Contexto efectivo reducido en la evaluacion: el texto se trunca a 512 tokens, por lo que frases o resenas mas largas pierden informacion.
- Adopcion nula: 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso comunitario ni mantenimiento activo mas alla de la actualizacion de metadatos.
- Licencia MIT: permite uso comercial, pero no exime de la responsabilidad sobre el rendimiento y la robustez del modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/gpt-neo-125m-sst2-lora
- Modelo base: https://huggingface.co/EleutherAI/gpt-neo-125m
- Conjunto de datos SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Paper (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
