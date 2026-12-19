# laion/Alexandria-Inkling-2-Mini-Knowledge-Units-LoRA-r128

## Resumen

Alexandria-Inkling-2-Mini-Knowledge-Units-LoRA-r128 es un adaptador LoRA de rango 128 desarrollado por LAION dentro del proyecto Alexandria, entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini. Su funcion es convertir articulos cientificos en "Knowledge Units" (KU): notas estructuradas en JSON donde cada unidad describe un pasaje concreto e incluye un resumen de contexto, entidades nombradas con sus atributos y relaciones, y referencias a offsets de palabras y huellas (fingerprints) del texto original para permitir la verificacion de cada afirmacion.

El adaptador resuelve un problema concreto de extraccion de conocimiento a partir de literatura cientifica: transformar texto largo y no estructurado en datos verificables y trazables sin perder detalles. Segun la model card, en una evaluacion con 20 articulos reservados, un lector independiente respondio correctamente 181 de 200 preguntas usando estas notas, frente a 182 usando los articulos completos y 89 usando solo las preguntas, lo que indica que las notas conservan casi toda la utilidad informativa del documento original.

El modelo es relevante porque propone un pipeline reproducible y auditable (offsets de origen, hashes SHA-256, trazas de prompt, salida JSON estructurada) para extraccion de conocimiento cientifico, con licencia CC-BY-4.0 y pesos en formato PEFT/safetensors. El repositorio ocupa aproximadamente 0,2 GB y esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rank 128) sobre transformer thinkingmachines/Inkling-2-Mini |
| Parametros totales | No disponible (adaptador de ~0,2 GB; parametros del modelo base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el pipeline trocea el texto en fragmentos de 500 palabras) |
| Tipos de cuantizacion | No disponible (la model card describe inferencia en vLLM con el checkpoint fusionado) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA; se fusiona con el base para obtener checkpoint completo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 aplicado sobre thinkingmachines/Inkling-2-Mini. La fusion con el modelo base se realiza mediante `merge.py`, que lee los nombres fisicos de los tensores de atencion, calcula cada actualizacion como `W + 2 × B × A` en float32 y la convierte de vuelta al dtype original; los expertos empaquetados permanecen sin cambios. El archivo opcional de prediccion multi-token (`mtp.safetensors`) no se utiliza. La model card advierte de que una utilidad de fusion generica puede fallar al mapear los nombres del checkpoint de entrenamiento a los nombres empaquetados.

Segun la model card, esta version contiene el estudiante entrenado sobre respuestas finales generadas por Inkling. El prompt de extraccion consta de un turno de sistema fijo ("You extract factual knowledge from source text with exceptional care. Never add facts from memory. Do not copy expressive prose. Return only valid JSON.") y un turno de usuario con instrucciones, ejemplos y formato JSON. El estudiante directo usa `reasoning_effort="none"`, plantilla de chat fijada, `add_special_tokens=False` y los IDs nativos `[200001, 200004]` anadidos una sola vez. La configuracion de muestreo es temperatura 0.1, top-p 0.95 y salida JSON estructurada, con tokens de parada 200010 o 200006. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de conocimiento estructurado: convierte pasajes de articulos cientificos en Knowledge Units en JSON con resumen de contexto, entidades nombradas, atributos y relaciones.
- Trazabilidad de origen: cada unidad incluye offsets de palabras (rango semiabierto) e indice de fragmento, ademas de huellas para volver al pasaje original y verificar la afirmacion.
- Salida JSON estricta: disenado para devolver unicamente JSON valido, con modo de objeto JSON estructurado en vLLM.
- Procesamiento secuencial con historial: `sequential_prompt` recibe los ultimos 10 KUs como contexto para resolver referencias entre pasajes.
- Troceado consciente de fronteras: `split_text(fulltext, 500)` divide el texto respetando limites de frase cuando es posible.
- Extraccion por lotes con gestion de fallos: salida por documento con `status`, `failed_indices`, `trace` (hashes de prompt, longitudes, semillas, motivos de finalizacion y reintentos) y recibo de checksum.
- Soporte de documentos largos: la model card propone usar IDs de capitulo con un ID de libro padre y offsets globales de pagina o palabra en metadatos.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido (el estudiante usa `reasoning_effort="none"`).

## Casos de uso

- Construccion de bases de conocimiento cientifico verificables: procesar articulos completos en orden de lectura y almacenar las KUs en JSON para consulta posterior; los offsets y fingerprints permiten auditar cada afirmacion contra el texto fuente.
- Revision sistematica asistida: extraer entidades, atributos y relaciones de cientos de articulos en lotes y usar las notas para responder preguntas de sintesis; en la evaluacion del autor, las notas respondieron 181/200 preguntas frente a 182/200 con los articulos completos.
- Enriquecimiento de buscadores academicos: indexar las KUs junto con los offsets de origen para ofrecer resultados con enlace directo al pasaje exacto que respalda cada dato.
- Pipelines de extraccion reproducibles en produccion: ejecutar `extract.py` por shards modestos con recibo de checksum, reanudar tras interrupciones comprobando hashes y estado de finalizacion, y aislar filas incompletas para reintentar solo los documentos afectados.
- Extraccion de relaciones entre entidades dentro de un documento: las KUs capturan relaciones entre entidades nombradas con IDs locales basados en texto, utiles para grafos de conocimiento por articulo.
- Procesamiento de libros y tesis largas: dividir por capitulos con IDs de capitulo y offsets globales en metadatos para mantener la trazabilidad en documentos que exceden el tamano de un articulo.
- Generacion de resumenes estructurados con control de fidelidad: el prompt prohibe anadir hechos de memoria y copiar prosa expresiva, lo que reduce el riesgo de contenido inventado en las notas extraidas.

## Benchmarks y rendimiento

La model card reporta una evaluacion de utilidad aguas abajo con 20 articulos reservados y 200 preguntas respondidas por un lector independiente:

| Condicion del lector | Preguntas correctas (de 200) |
|---|---|
| Solo con las preguntas | 89 |
| Con las Knowledge Units extraidas | 181 |
| Con los articulos completos | 182 |

El autor advierte de que estas cifras miden la utilidad aguas abajo en una prueba pequena y no el porcentaje de hechos extraidos que son verdaderos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card indica reservar unos 20 GB para el modelo base y otros 20 GB para el checkpoint fusionado, mas espacio para salidas.
- GPU: el experimento de referencia se ejecuto en una GH200 con CUDA 13; no se documentan requisitos minimos ni GPU de consumo compatibles.
- Entorno: Linux con GPU CUDA y versiones compatibles de vLLM, Transformers y PyTorch (el run de investigacion uso Python 3.11, PyTorch 2.14.0, Transformers 5.25.1 y vLLM 0.35.0).
- Despliegue: inferencia con vLLM sobre el checkpoint fusionado local; la model card indica usar los IDs de token directamente en vLLM y no aplicar una segunda plantilla de chat. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo de extraccion usa `--batch-size 24`.
- Red: descargar los pesos en una maquina con red y ejecutar la extraccion sin llamadas a APIs de inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico del proyecto Alexandria y del modelo base thinkingmachines/Inkling-2-Mini; no se han encontrado en la informacion disponible alternativas de extraccion de Knowledge Units con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta comportamiento en otros idiomas.
- La evaluacion de 181/200 mide utilidad aguas abajo en 20 articulos y no la precision de los hechos extraidos; no hay garantia de que todas las KUs sean verdaderas.
- Los IDs de entidad son identificadores locales basados en texto y no establecen que nombres similares se refieran a la misma persona u objeto entre articulos distintos.
- Debe aplicarse sobre el texto original en orden de lectura; usar un resumen o abstract pierde detalles antes de la extraccion.
- El pipeline descarta el cuerpo completo del documento en la salida, por lo que la verificacion depende de conservar el texto fuente y los offsets.
- La fusion del adaptador requiere `merge.py`; utilidades genericas pueden fallar por el mapeo de nombres del checkpoint empaquetado. No se debe aplicar un segundo adaptador al directorio fusionado.
- Diferencias de redondeo entre maquinas pueden alterar el SHA-256 del checkpoint fusionado respecto al valor de referencia.
- El texto vacio y los IDs repetidos dentro de un shard son errores; los shards incompletos salen con codigo 2 y deben reintentarse en una ruta nueva.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; deben respetarse las condiciones de la licencia y los derechos sobre los metadatos procesados.
- No se documentan sesgos conocidos ni tasas de alucinacion medidas; el prompt de sistema prohibe anadir hechos de memoria, pero no elimina el riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/laion/Alexandria-Inkling-2-Mini-Knowledge-Units-LoRA-r128
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Dataset Scientific Summaries: https://huggingface.co/datasets/laion/Scientific-Summaries
- Ejemplos de mensajes: examples/messages.json (en el repositorio)
- Puntuaciones de comparacion: evaluation.json (en el repositorio)
- Constructor de prompts: project_alexandria/prompts.py (en el repositorio)
- Requisitos: requirements.txt (en el repositorio)
