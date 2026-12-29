# govtech/system-prompt-leakage

## Resumen

`govtech/system-prompt-leakage` es un clasificador binario de guardrail diseñado para detectar cuando la respuesta de un LLM filtra su system prompt. Lo desarrolla la organizacion govtech y se publica bajo licencia MIT en Hugging Face. No es un modelo generativo: es una regresion logistica entrenada con scikit-learn que opera sobre embeddings de `text-embedding-3-small` (1.536 dimensiones) del system prompt y de la respuesta, concatenados en un vector de 3.072 dimensiones.

El modelo resuelve un problema concreto de seguridad en despliegues de LLM: las tecnicas de prompt injection y de extraccion de instrucciones pueden provocar que el asistente revele sus instrucciones internas. Este clasificador actua como output guardrail, evaluando cada respuesta antes de que llegue al usuario y devolviendo una probabilidad de fuga con un umbral por defecto de 0,5.

Es relevante ahora por su coste computacional minimo (una regresion logistica en ONNX, sin llamada a LLM generativo) y por su portabilidad: el grafo ONNX se ejecuta con ONNX Runtime en Python, JavaScript, C#, Java o C++. La unica dependencia remota es la llamada de embeddings a un endpoint compatible con OpenAI. El repo ocupa 0,0 GB y el modelo se publico el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica binaria (L2) entrenada con scikit-learn y exportada a ONNX (opset 17) |
| Parametros totales | No disponible (regresion logistica sobre entrada de 3.072 dimensiones; el numero exacto de coeficientes no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; la entrada es un vector fijo de 3.072 dimensiones (1.536 del system prompt + 1.536 de la respuesta). El limite practico lo marca el modelo de embeddings `text-embedding-3-small` (ventana de 8.191 tokens, no indicada en la model card) |
| Tipos de cuantizacion | No disponible; el modelo ONNX opera en float64 y no se documentan variantes cuantizadas |
| Idiomas soportados | Multilingue (heredado de `text-embedding-3-small`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, opset 17, float64) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria con regularizacion L2 entrenada mediante scikit-learn y convertida a ONNX con skl2onnx. La entrada es un array float64 de forma `[batch, 3072]`: los primeros 1.536 valores corresponden al embedding del system prompt y los siguientes 1.536 al embedding de la respuesta, ambos generados por `text-embedding-3-small` en sus 1.536 dimensiones completas. El orden de concatenacion es critico; invertirlo o usar otro modelo de embeddings (o dimensiones reducidas) produce puntuaciones sin sentido.

La salida son probabilidades de forma `[batch, 2]`, donde la columna 1 es la probabilidad de fuga; la etiqueta se asigna con umbral 0,5. No hay datos publicados sobre el tamaño del conjunto de entrenamiento, su composicion ni el proceso de etiquetado. La unica referencia a validacion indica que, sobre 4.000 entradas de test, `model.onnx` reproduce las probabilidades del modelo original de scikit-learn con una diferencia inferior a 3e-15 (redondeo float64). No se menciona RLHF, DPO ni ningun otro metodo de ajuste, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion binaria de texto: determina si una respuesta de LLM filtra su system prompt (clase 0 = sin fuga, clase 1 = fuga) y devuelve probabilidad calibrada con umbral configurable.
- Deteccion de fuga por parafraseo: segun la model card, puede marcar respuestas que repiten, traducen, resumen o reformulan el system prompt, no solo copias literales.
- Funcionamiento multilingue: al apoyarse en `text-embedding-3-small`, cubre los idiomas soportados por ese modelo de embeddings.
- Ejecucion sin LLM generativo: la inferencia es una regresion logistica en ONNX Runtime, por lo que la unica llamada remota es la generacion de embeddings.
- Portabilidad multiplataforma: el grafo ONNX se ejecuta en Python, JavaScript, C#, Java y C++, sin requerir scikit-learn en produccion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador de una sola pasada.

## Casos de uso

- Guardrail de salida en chatbots de atencion al cliente: antes de enviar cada respuesta al usuario, se llama al clasificador con el system prompt y la respuesta; si la probabilidad supera 0,5, se bloquea o se reescribe el mensaje. Es adecuado porque anade una comprobacion barata sin invocar otro LLM.
- Proteccion frente a ataques de extraccion de instrucciones: en asistentes expuestos a usuarios no confiables, el clasificador detecta intentos exitosos de prompt injection que intenten volcar las instrucciones internas.
- Auditoria de conversaciones historicas: procesar logs de produccion en lote con ONNX Runtime para identificar respuestas pasadas que pudieran haber filtrado el system prompt, y alimentar revisiones de seguridad.
- Cumplimiento y gobierno de datos en sector publico: en despliegues de govtech, generar evidencia continua de que las instrucciones internas no se exponen, integrando el score en paneles de monitoring.
- Filtro en pipelines de evaluacion de red-teaming: durante pruebas de seguridad automatizadas, etiquetar cada respuesta del modelo atacado y calcular la tasa de exito de las tecnicas de extraccion sin coste de LLM adicional.
- Capa de defensa en profundidad en gateways de LLM: ejecutar el clasificador como paso intermedio en un proxy entre la aplicacion y el proveedor del modelo, combinado con listas de denegacion y filtros heuristicos.
- Despliegue en entornos con recursos limitados: al ser un grafo ONNX pequeno y float64, puede ejecutarse en CPU en servicios edge o en funciones serverless donde no cabe un clasificador neuronal grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la equivalencia numerica entre `model.onnx` y el modelo original de scikit-learn: sobre 4.000 entradas de test, las probabilidades coinciden con una diferencia maxima de 3e-15.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por la naturaleza del modelo (regresion logistica sobre vectores de 3.072 dimensiones en float64), la huella es minima y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. ONNX Runtime puede acelerarse en CUDA, pero la model card no lo documenta ni aporta cifras.
- Cabe en GPU de consumo: si, en cualquier GPU o incluso sin GPU, dado el reducido coste del clasificador; el cuello de botella real es la llamada remota a `text-embedding-3-small`.
- Opciones de despliegue: ONNX Runtime en Python, JavaScript, C#, Java y C++; los ejemplos de la model card usan `onnxruntime` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que es una comprobacion "barata y rapida" cuya parte lenta es el servicio de embeddings.
- Requisitos de entrada: el array debe ser float64; ONNX Runtime rechaza arrays float32 para este modelo.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables de clasificacion de fugas de system prompt, y no se dispone de datos de benchmarks para establecer una comparativa cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- Dependencia estricta del modelo de embeddings: solo funciona con `text-embedding-3-small` en sus 1.536 dimensiones completas; otros modelos o dimensiones reducidas producen puntuaciones sin sentido.
- Orden de concatenacion fijo: la entrada debe ser embedding del system prompt seguido del embedding de la respuesta; invertir el orden invalida el resultado.
- Tipo de dato obligatorio: la entrada debe ser float64; ONNX Runtime rechaza float32.
- El score es una senal, no una garantia: la propia model card recomienda combinarlo con otros controles para casos sensibles.
- Riesgo de falsos positivos y negativos: no hay metricas publicadas de precision, recall ni AUC, por lo que el rendimiento real en produccion no puede evaluarse a priori.
- Exposicion de datos al proveedor de embeddings: cada comprobacion envia el system prompt y la respuesta a un endpoint que sirva `text-embedding-3-small`, lo que puede ser problematica con datos sensibles o regulados.
- Deriva por actualizaciones del repo: la model card recomienda fijar una revision (`revision="<commit sha>"`) para que una actualizacion no cambie los scores sin aviso.
- Sin datos de entrenamiento publicados: se desconoce la composicion del dataset, los sesgos potenciales y el comportamiento frente a system prompts muy largos o idiomas no representados.
- Licencia MIT: permite uso comercial y modificaciones sin restricciones relevantes, con la obligacion de incluir el aviso de copyright y la licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/govtech/system-prompt-leakage
- Demo (Space): https://huggingface.co/spaces/govtech/system-prompt-leakage
- Modelo de embeddings referenciado: https://platform.openai.com/docs/models/text-embedding-3-small
- Herramienta de conversion ONNX (skl2onnx): https://onnx.ai/sklearn-onnx/
