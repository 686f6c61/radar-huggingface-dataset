# howxyz/Llama-3.2-3B-MultiWOZ2.2-DST-QLoRA

## Resumen

Llama-3.2-3B-MultiWOZ2.2-DST-QLoRA es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base meta-llama/Llama-3.2-3B-Instruct, especializado en dialogue state tracking (DST) sobre el corpus MultiWOZ 2.2. Lo desarrolla el usuario howxyz y su funcion es generar, tras cada turno de usuario, el belief state completo de la conversacion como pares `domain-slot=value` ordenados alfabeticamente y separados por `; `. Resuelve un problema acotado y bien definido dentro de los sistemas de dialogo orientados a tareas: mantener el estado acumulado de la conversacion (restaurantes, hoteles, taxis, trenes, atracciones, etc.) sin depender de una ontologia cerrada.

El modelo base es un transformer decoder-only de 3.000 millones de parametros con ventana de contexto de 128.000 tokens, pero el adaptador se entreno con longitud maxima de 1.536 tokens, por lo que en la practica el contexto util queda limitado por el entrenamiento. El adaptador ocupa unos 0,1 GB en el repositorio y se distribuye en formato safetensors bajo la licencia Llama 3.2 Community License.

Es relevante como ejemplo reproducible de ajuste fino eficiente (una sola T4 de Kaggle, una epoca, 2.108 pasos) para una tarea de extraccion estructurada, con resultados publicados de JGA del 57,4% en test y Slot F1 del 92,7%. No es un modelo de proposito general: es un componente de pipeline para asistentes de reservas y dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 3B en el modelo base; el adaptador LoRA no declara recuento propio (r=16, alpha=32, dropout 0,05) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 1.536 tokens de longitud maxima durante el entrenamiento del adaptador |
| Tipos de cuantizacion | Base cargada en 4 bits NF4 con doble cuantizacion y computo fp16; el adaptador se aplica sobre esa base |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama-3.2-3B-Instruct, un transformer decoder-only con atencion causal estandar, y se entrena con QLoRA: base cuantizada en 4 bits NF4 con doble cuantizacion y computo en fp16, con modulos LoRA de rango 16, alpha 32 y dropout 0,05 insertados en todas las proyecciones de atencion y MLP. La perdida se calcula unicamente sobre los tokens del belief state, no sobre el prompt, lo que concentra el aprendizaje en el formato de salida estructurado. Hiperparametros: learning rate 2e-4 con scheduler coseno, batch efectivo 16, una epoca (2.108 pasos), longitud maxima 1.536.

Los datos provienen del dataset pfb30/multi_woz_v22. Se utilizo el 60% de los dialogos de entrenamiento de MultiWOZ 2.2 tras deduplicacion, manteniendo completos los splits de validacion y test. El entrenamiento se ejecuto en una sola NVIDIA T4 en Kaggle, con una unica semilla. La innovacion practica no esta en la arquitectura sino en el formato de salida: el modelo genera el estado completo de forma libre (sin restringir a una ontologia), lo que simplifica la integracion pero introduce errores de valores inventados en dialogos largos.

## Capacidades

- Generacion del belief state completo de una conversacion MultiWOZ tras cada turno de usuario, como pares `domain-slot=value` ordenados y separados por `; `.
- Salida `none` cuando el usuario aun no ha solicitado nada, segun el prompt de sistema de entrenamiento.
- Extraccion de valores de multiples dominios (hotel, restaurante, taxi, tren, atraccion, etc.) a partir de lenguaje natural del usuario.
- Acumulacion de estado a lo largo de turnos multi-turno dentro de la ventana de 1.536 tokens usada en entrenamiento.
- Capacidad de seguir instrucciones del prompt de sistema exacto con el que fue entrenado.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito; hereda del modelo base unicamente las capacidades que el adaptador no ha desplazado, pero no estan evaluadas en esta ficha.

## Casos de uso

- Asistentes de reservas de hotel y restaurante: el adaptador mantiene el estado acumulado de restricciones del usuario (ciudad, precio, zona, parking) turno a turno, lo que permite a un motor de busqueda consultar la ontologia de MultiWOZ con los slots ya rellenados.
- Reserva de transporte (taxi y tren): tras cada intervencion del usuario se extraen origen, destino, hora y numero de pasajeros, alimentando un backend de reservas sin necesidad de reglas manuales por dominio.
- Evaluacion y prototipado de pipelines DST: sirve como baseline reproducible (JGA 57,4% en test) para comparar con otros trackers sobre MultiWOZ 2.2 antes de invertir en modelos mayores.
- Investigacion academica sobre QLoRA: el repositorio incluye auditoria de datos y write-up, lo que lo hace util como referencia de ajuste eficiente en una sola GPU consumer.
- Despliegue en entornos con VRAM limitada: al cargar la base en 4 bits, el conjunto cabe en GPUs de gama media y permite ejecutar un tracker de estado en produccion de bajo coste.
- Preprocesado de conversaciones para analitica: convertir transcripciones de atencion al cliente en estados estructurados que alimenten dashboards de intenciones y restricciones solicitadas.
- Filtrado y enrutado de dialogos: usar el belief state generado para decidir a que dominio o cola derivar una conversacion en un contact center.

## Benchmarks y rendimiento

| Split | Turnos | JGA | JGA (lenient) | Slot F1 |
|---|---|---|---|---|
| Validacion | 7.374 | 60,9% | 62,0% | 93,5% |
| Test | 7.372 | 57,4% | 58,7% | 92,7% |

JGA (joint goal accuracy): un turno se considera correcto solo si todos los slots coinciden con el estado gold. Decodificacion greedy. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la base en 4 bits NF4 con el adaptador ocupa aproximadamente 2-2,5 GB de pesos; con overhead de activaciones y cache KV para 1.536 tokens, el consumo realista se situa en torno a 4-6 GB.
- GPU recomendadas: NVIDIA T4 (fue la usada en entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas de VRAM usando cuantizacion 4 bits.
- Opciones de despliegue: transformers + peft + bitsandbytes (ruta oficial de la model card), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| howxyz/Llama-3.2-3B-MultiWOZ2.2-DST-QLoRA | 3B base + LoRA | 1.536 tokens de entrenamiento | DST MultiWOZ 2.2 con QLoRA | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128.000 tokens | Instrucciones generales | llama3.2 | Hugging Face |
| Modelos DST especializados sobre MultiWOZ (p. ej. arquitecturas seq2seq dedicadas) | variable | variable | DST con ontologia | variable | variable |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado con una sola epoca sobre el 60% de los dialogos de entrenamiento y una unica semilla, lo que limita la robustez y la generalizacion.
- Los valores se generan libremente sin restriccion a ontologia, por lo que puede producir valores inexistentes o mal formados.
- El JGA cae en dialogos largos a medida que crece el estado acumulado.
- Solo soporta ingles; no hay evaluacion multilingue.
- El adaptador espera exactamente el prompt de sistema de la model card; variaciones en el prompt degradan la salida.
- La longitud de contexto practica queda limitada por el entrenamiento a 1.536 tokens, aunque el modelo base soporte 128.000.
- Licencia Llama 3.2 Community License: el uso comercial esta sujeto a sus terminos, incluida la clausula de denominacion y las restricciones de uso aceptable; revisar antes de desplegar.
- Riesgo de alucinacion en valores de slots no presentes en la conversacion.
- Sin descargas ni likes en el momento de la consulta; no hay validacion independiente de los resultados publicados.
- No apto como modelo de proposito general: su uso fuera de DST no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/howxyz/Llama-3.2-3B-MultiWOZ2.2-DST-QLoRA
- Repositorio con codigo, auditoria de datos y write-up: https://github.com/howxyz/multiwoz-dst-qlora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/pfb30/multi_woz_v22
