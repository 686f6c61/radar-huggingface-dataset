# asm3515/roberta-base-sst2-lora

## Resumen

`asm3515/roberta-base-sst2-lora` es un adaptador LoRA de rango 8 sobre `FacebookAI/roberta-base` especializado en clasificacion binaria de sentimiento en frases de resenas de peliculas en ingles. Lo publica Ajinkya Shekhar More (usuario `asm3515`), autor de un trabajo de fin de master en Purdue University y de un articulo en IEEE SoutheastCon 2026 sobre robustez adversarial de tecnicas de ajuste eficiente en parametros.

El modelo resuelve una tarea acotada: dado un texto corto en ingles, devuelve `LABEL_0` (negativo) o `LABEL_1` (positivo). Su interes no esta en la tarea en si, sino en el contexto de investigacion: se usa como caso de estudio para medir si el ajuste con LoRA degrada la robustez frente a ataques adversariales en comparacion con el ajuste completo. El adaptador reporta un 93,81 % de accuracy y un Macro F1 de 0,9381 sobre el split de validacion de SST-2 (872 ejemplos).

Al ser un adaptador sobre RoBERTa-base (124 millones de parametros en el modelo base), el peso adicional es minimo y puede cargarse junto al modelo base con la libreria PEFT, o fusionarse con `merge_and_unload()` para obtener un clasificador autonomo. Es relevante ahora como referencia reproducible en estudios de robustez adversarial y como ejemplo de bajo coste computacional para clasificacion de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder-only) con adaptador LoRA (rank 8, alpha 32, dropout 0.1) en proyecciones key, query y value |
| Parametros totales | Modelo base: 124 millones de parametros (adaptador LoRA: no disponible de forma explicita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explicito en evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `FacebookAI/roberta-base`, un transformer encoder-only de 124 millones de parametros con 12 capas, 768 dimensiones de ocultacion y 12 cabezas de atencion (arquitectura RoBERTa, variante de BERT entrenada con objetivos de lenguaje enmascarado dinamico). La cabecera de clasificacion es de dos etiquetas (`num_labels=2`), montada mediante `AutoModelForSequenceClassification`. El adaptador LoRA tiene rango 8, alpha 32 y dropout 0.1, aplicado a las matrices de proyeccion `key`, `query` y `value`.

El entrenamiento usa el dataset SST-2 (`stanfordnlp/sst2`) con 3 epocas, tasa de aprendizaje 5e-05, tamano de lote 16, optimizador Adam y semilla 42. El registro de entrenamiento reporta perdida de entrenamiento decreciente (0,2554 en la epoca 1, 0,1705 en la epoca 3) mientras la perdida de validacion se estanca en torno a 0,199-0,204, lo que indica que el mejor punto se alcanza en la primera o tercera epoca segun la metrica; el autor advierte que el modelo guardado puede proceder de una epoca anterior a la ultima. No se menciona uso de RLHF, DPO ni datos adicionales fuera de SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en frases de resenas de peliculas en ingles.
- Inferencia supervisada rapida con `PeftModel.from_pretrained` o fusionando pesos con `merge_and_unload()`.
- Integracion en pipelines de `transformers` con truncado a 512 tokens.
- Evaluacion reproducible sobre SST-2 validation.
- Capacidad investigada de forma explicita: medicion de robustez frente a ataques adversariales (TextFooler y BAE).
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modos de pensamiento: es un clasificador, no un modelo generativo.
- El multilingue no esta soportado: solo ingles.

## Casos de uso

- Analisis de sentimiento de resenas de peliculas: el adaptador devuelve positivo o negativo con un 93,8 % de accuracy sobre SST-2; es adecuado para investigacion de NLP y prototipado gracias a su bajo coste de adaptacion y su licencia MIT.
- Investigacion academica sobre robustez adversarial: el modelo forma parte de un estudio comparativo LoRA frente a fine-tuning completo; se usa como linea base reproducible para medir cambios en la tasa de exito adversarial con TextFooler y BAE.
- Clasificacion de opiniones en textos cortos de dominio general de resenas: aunque entrenado en frases de peliculas, puede aplicarse a frases breves con vocabulario critico similar; la ventana de 512 tokens limita el uso a entradas cortas.
- Docencia y aprendizaje de PEFT: el repositorio incluye un snippet de uso de 10 lineas con `PeftModel`, por lo que es un ejemplo didactico de como aplicar, cargar y fusionar un adaptador LoRA sobre un transformer encoder.
- Construccion de lineas base para estudios de PEFT: el adaptador sirve como punto de partida en experimentos sobre tecnicas como LoRA, QLoRA u otras tecnicas de ajuste eficiente sobre clasificacion de texto.
- Filtrado de comentarios en un blog personal o foro de discusion: integrado como paso previo a moderacion, con la advertencia de que el autor desaconseja su uso donde un atacante pueda manipular el texto, pues los ataques adversariales llegan a cambiar respuestas correctas con un 94,9 % de exito.
- No es adecuado para produccion de atencion al cliente ni para clasificacion multilingue: el autor lo declara explicitamente "para investigacion" y sin evaluar sesgos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados; `verified: false`):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| SST-2 (`stanfordnlp/sst2`) | validation (872 ejemplos) | Accuracy | 0,9381 |
| SST-2 (`stanfordnlp/sst2`) | validation (872 ejemplos) | Macro F1 | 0,9381 |

Registro de entrenamiento declarado:

| Epoca | Step | Training Loss | Validation Loss | Accuracy | F1 | Precision | Recall |
|---|---|---|---|---|---|---|---|
| 1.0 | 4210 | 0,2554 | 0,1990 | 0,9381 | 0,9392 | 0,9392 | 0,9392 |
| 2.0 | 8420 | 0,2246 | 0,2032 | 0,9369 | 0,9390 | 0,9256 | 0,9527 |
| 3.0 | 12630 | 0,1705 | 0,2044 | 0,9381 | 0,9393 | 0,9372 | 0,9414 |

Tasas de exito de ataques adversariales declaradas en la model card (menor es mejor):

| Ataque | Tasa de exito |
|---|---|
| TextFooler | 94,9 % |
| BAE | 66,3 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que ademas no aplican a este tipo de modelo). No se han publicado comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo base de 124 millones de parametros, la inferencia en FP32 requiere aproximadamente 0,5 GB de memoria (modelo base); el adaptador LoRA anade una cantidad despreciable.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no se necesitan A100, H100 ni RTX 4090. Una RTX 3090, RTX 4090 o GPU de gama media son suficientes.
- Cabe en GPUs consumer: si, en practicamente cualquier GPU consumer (incluso integradas o portatiles) y tambien en CPU.
- Opciones de despliegue: servidor de modelos de `transformers`; el formato PEFT/LoRA se carga con `peft`; tras fusionar pesos (`merge_and_unload()`) se puede exportar a otros formatos. No se menciona compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion disponible (el repo figura con tamano 0,0 GB, lo que indica solo adaptador).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos (como `roberta-base` con fine-tuning completo, `distilbert-base-uncased-finetuned-sst-2-english` o `textattack/roberta-base-SST-2`) mas alla de la observacion cualitativa del autor de su estudio sobre LoRA frente a fine-tuning completo: en 54 comparaciones cara a cara, el fine-tuning completo gano en 27, LoRA en 26 y hubo un empate. No se indican cifras concretas de accuracy ni robustez de los modelos de referencia.

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad | Datos |
|---|---|---|---|---|---|---|
| `asm3515/roberta-base-sst2-lora` | Base 124M + adaptador LoRA | 512 tokens | 0,9381 (declarado) | MIT | Hugging Face | Model card |
| `FacebookAI/roberta-base` | 124M | 512 tokens | No disponible | MIT | Hugging Face | Model card |
| `distilbert-base-uncased-finetuned-sst-2-english` | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible | No disponible |
| `textattack/roberta-base-SST-2` | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Vulnerabilidad adversarial: el autor advierte explicamente de que el modelo se deja engañar por cambios pequenos de redaccion; en sus mediciones TextFooler logra cambiar respuestas correctas en un 94,9 % de los casos. No debe usarse donde un usuario pueda intentar manipularlo sin proteccion adicional.
- Dominio restringido: entrenado solo con frases de resenas de peliculas en ingles; el rendimiento sera menor en otros dominios (noticias, redes sociales, textos tecnicos, resenas de productos) y en otros idiomas.
- Uso previsto de investigacion: el autor indica que el modelo se construyo para investigacion y no ha sido revisado para sesgos.
- Sesgos conocidos: no se han evaluado sesgos en la informacion disponible.
- Alucinacion: al ser un clasificador, no aplica la generacion libre; el riesgo es de clasificacion erronea de sentimiento, no de texto inventado.
- Longitud: el texto se trunca a 512 tokens; entradas mas largas pierden el final.
- Licencia MIT: permite uso comercial sin restricciones de licencia, aunque el autor no recomienda uso productivo sin medidas de proteccion frente a ataques.
- Estado del arte: los resultados declarados son `verified: false` y no se ha publicado una comparacion numerica con otros modelos en la informacion disponible.
- Advertencia sobre el checkpoint: el autor indica que el modelo guardado puede proceder de una epoca anterior a la ultima; conviene verificar el estado antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/asm3515/roberta-base-sst2-lora
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis Purdue University: https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Web del autor: https://www.theasmtheory.com
- Perfil de GitHub del autor: https://github.com/Asm3515
- Perfil de LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
