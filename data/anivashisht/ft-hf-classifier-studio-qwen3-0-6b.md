# Anivashisht/ft-hf-classifier-studio-qwen3-0.6b

## Resumen

El modelo `Anivashisht/ft-hf-classifier-studio-qwen3-0.6b` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario Anivashisht en el marco de la competicion "White Circle Halo" (equipo liderado por @ianakiara). No se trata de un modelo generativo de proposito general, sino de un clasificador de texto especializado en etiquetar conversaciones de atencion al cliente en ingles dentro de cinco categorias: account, billing, delivery, refund y technical.

El adaptador resuelve una tarea muy concreta: dado el texto de una conversacion de soporte, sugerir uno de esos cinco temas. Segun la model card, el adaptador aprendio de cuatro conversaciones sinteticas por tema y acerto 53 de 60 etiquetas de referencia en el conjunto de desarrollo, frente a 20 de 60 del modelo base sin adaptar. Los datos de entrenamiento son sinteticos, por lo que el autor advierte explicitamente que un especialista de soporte debe revisar las sugerencias antes de actuar sobre ellas.

Es relevante como ejemplo de adaptacion ligera (LoRA de rango 16, unos 20 MB de pesos) sobre un modelo pequeno de 0,6 mil millones de parametros para una tarea de clasificacion acotada. No es un modelo para generacion libre ni para razonamiento general: el propio autor declara que no reclama capacidad conversacional general ni precision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-0.6B |
| Parametros totales | No disponible (adaptador de 20.237.256 bytes; modelo base de 0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens, incluyendo la plantilla de chat |
| Tipos de cuantizacion | No disponible (la evaluacion del autor se realiza en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32, entrenado con learning rate 0,0001, tamano de lote 4, 40 pasos y semilla 17. Se aplica sobre el modelo base Qwen/Qwen3-0.6B en una revision concreta (c1899de289a04d12100db370d81485cdf75e47ca). El conjunto de entrenamiento son 20 conversaciones sinteticas del dataset Typed Decisions (LocalLLaMA/typed-decisions), cuatro por cada una de las cinco categorias objetivo.

La innovacion tecnica no reside en la arquitectura (es un transformer denso pequeno con un adaptador estandar), sino en el procedimiento de evaluacion: el scorer desactiva el modo de razonamiento (thinking) y selecciona la etiqueta comparando el logit del siguiente token entre las cinco palabras candidatas (account, billing, delivery, refund, technical), sin estimar probabilidades calibradas. El autor documenta que un reentrenamiento con los mismos datos, ajustes y semilla produjo pesos distintos y resultados ligeramente diferentes (52/60 en desarrollo y 39/60 en primeros mensajes), lo que indica variabilidad no despreciable en el proceso.

## Capacidades

- Clasificacion de texto en cinco categorias de soporte al cliente: account, billing, delivery, refund y technical.
- Funcionamiento en modo de un solo paso: predice la etiqueta comparando logits del siguiente token entre las cinco opciones.
- Desactivacion explicita del modo de razonamiento (etiquetas think) durante la inferencia.
- Procesamiento de conversaciones de soporte en ingles dentro de una ventana de 1.024 tokens.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No esta disenado para agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- Capacidad multilingue limitada al ingles.
- No se reclama capacidad conversacional general ni generacion libre fiable.

## Casos de uso

- Triaje automatico de tickets de soporte: el adaptador puede etiquetar la conversacion entrante con uno de los cinco temas para enrutarla al equipo adecuado, con revision humana previa dada la naturaleza sintetica de los datos de entrenamiento.
- Priorizacion de colas de atencion: clasificar mensajes por categoria (por ejemplo, refund frente a technical) para asignar SLA y recursos segun el tipo de incidencia.
- Etiquetado asistido en herramientas de helpdesk: integrar el adaptador como sugerencia en la interfaz del agente, que acepta o corrige la etiqueta, generando asi datos etiquetados para futuros reentrenamientos.
- Analisis de volumen por tema: procesar lotes de conversaciones historicas para medir la distribucion de temas y detectar picos en categorias como delivery o billing.
- Filtrado previo en pipelines de datos: descartar o separar conversaciones irrelevantes antes de pasarlas a modelos mayores o a sistemas de analitica.
- Prototipado rapido de clasificadores de dominio: servir como linea base ligera (adaptador de unos 20 MB, ejecutable en CPU) para validar la viabilidad de una taxonomia antes de invertir en un modelo mayor o en anotacion humana a escala.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card, medidos sobre datos sinteticos y con el scorer propio del autor:

| Estudio sintetico | Qwen con prompt | Este adaptador |
|---|---:|---:|
| Conversaciones de desarrollo | 20/60 | 53/60 |
| Primeros mensajes separados | 17/60 | 35/60 |

El autor indica ademas que un ajuste separado con los mismos datos, ajustes y semilla obtuvo 52/60 en desarrollo y 39/60 en primeros mensajes. En el desglose de primeros mensajes, las peticiones directas acertaron 23/30 y los casos con senales en conflicto 12/30. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,6B en FP32 ocupa aproximadamente 2,4 GB de pesos, y el adaptador anade unos 20 MB.
- La evaluacion documentada se ejecuta en CPU (`--device cpu`), lo que sugiere que el adaptador es viable sin GPU.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (RTX 3060, RTX 4090) seria suficiente, aunque no se documentan pruebas.
- Cabe en GPU consumer: si, por el tamano del modelo base (0,6B); no se han publicado mediciones especificas.
- Opciones de despliegue: PEFT con PyTorch y el scorer del repositorio de la competicion; compatible con frameworks que soporten LoRA sobre Qwen3 (por ejemplo, vLLM o TGI con adaptadores), aunque no se documenta su uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-0.6B + LoRA) | 0,6B base + adaptador | 1.024 tokens | Clasificacion de soporte (5 clases) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base, sin adaptar) | 0,6B | No disponible en la informacion | Generacion general | Apache 2.0 | Hugging Face |
| Clasificadores BERT pequenos (por ejemplo, DistilBERT) | ~66M | 512 tokens | Clasificacion de texto | Apache 2.0 / MIT | Hugging Face |

La comparacion con alternativas de la misma categoria no esta respaldada por datos de rendimiento en la informacion disponible; solo se dispone de la comparacion interna frente al modelo base con prompt (20/60 frente a 53/60 en desarrollo).

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (20 conversaciones, cuatro por tema): el propio autor advierte que un especialista de soporte debe revisar las sugerencias.
- Rendimiento limitado en primeros mensajes (35/60) y especialmente en casos con senales en conflicto (12/30), lo que indica fragilidad ante entradas ambiguas.
- El scorer elige la etiqueta por el logit maximo entre cinco tokens, sin probabilidades calibradas; no debe interpretarse como nivel de confianza.
- Ventana de contexto de 1.024 tokens incluyendo la plantilla de chat: conversaciones largas pueden truncarse.
- Solo ingles; no se documenta soporte multilingue.
- Variabilidad entre reentrenamientos: un ajuste identico en datos, ajustes y semilla produjo pesos y resultados distintos.
- No se reclama capacidad conversacional general, precision humana ni ahorro de tiempo; la generacion libre queda fuera del alcance evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la calidad sobre datos reales no esta validada; se recomienda validar con etiquetas propias y mantener revision humana antes de actuar sobre las predicciones.
- Riesgo de alucinacion o etiquetado erroneo en produccion no cuantificado; no hay benchmarks estandar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anivashisht/ft-hf-classifier-studio-qwen3-0.6b
- Modelo base Qwen3-0.6B (revision de entrenamiento): https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Dataset Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions/tree/fa01e869d676b3098f6d1546f3c6594fa1230ea2
