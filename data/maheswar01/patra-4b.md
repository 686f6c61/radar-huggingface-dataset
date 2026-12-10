# Maheswar01/patra-4b

## Resumen

Patra-4B (ପତ୍ର) es un adaptador LoRA de rango 32 sobre el modelo base Qwen3.5-4B, desarrollado por Maheswar01 para responder preguntas sobre avisos y comunicados oficiales del Gobierno de Odisha en lengua odia. El modelo resuelve un problema muy concreto: la fidelidad numérica en document QA gubernamental, donde un dígito alterado en una fecha, un importe en rupias o un número de expediente puede tener consecuencias administrativas o legales. En lugar de responder de memoria, Patra copia literalmente las cifras del documento fuente y, cuando la respuesta no figura en el texto, devuelve una frase fija de rechazo en odia ("ଏହି ତଥ୍ୟ ଦିଆଯାଇଥିବା ଦସ୍ତାବିଜରେ ନାହିଁ।").

El adaptador se entrena con Adaption AutoScientist sobre datos construidos con Adaption Forge y Adaptive Data, y se presenta como entrada al reto Adaption × HackCulture Adaptive Intelligence Challenge. Técnicamente es un PEFT de 42,47 millones de parámetros entrenables sobre un transformer de 4B, con licencia Apache 2.0 y pipeline declarado como image-text-to-text (hereda la modalidad del base Qwen3.5-4B, aunque el caso de uso descrito es texto puro).

Su relevancia actual es doble: por un lado, demuestra que un adaptador pequeño y barato puede superar a modelos frontera en una métrica de fidelidad estricta (0,0 cifras erróneas por cada 100 respuestas frente a 1,4 del base y 0,0 de GLM-5.2); por otro, ejemplifica el patrón de adaptación vertical para lenguas de bajos recursos como el odia, con reglas de validación numérica implementadas en código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 32, alpha 64) sobre transformer Qwen3.5-4B; proyecciones de atención y MLP |
| Parametros totales | 42.467.328 (solo adaptador; el base Qwen3.5-4B no se incluye en el cómputo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B; no especificada en la información) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors y GGUF, pero no se detallan los tipos) |
| Idiomas soportados | odia (or) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer multimodal (image-text-to-text) del que no se detallan en la información proporcionada ni el número de capas ni la ventana de contexto. El LoRA tiene rango 32 y alpha 64, y se inserta en todas las proyecciones de atención y MLP. Un detalle crítico de implementación: las claves del adaptador apuntan a `model.language_model.*`, por lo que debe cargarse con `AutoModelForImageTextToText`; si se usa `AutoModelForCausalLM`, el adaptador no se engancha y el modelo se comporta como el base sin avisar.

El entrenamiento parte de 7.511 filas de pregunta-respuesta en odia (40% de ellas etiquetadas como "no está en el documento", incluyendo negativos difíciles: preguntas plausibles cuya respuesta el aviso no contiene). Las fuentes son 3.168 notas de prensa en odia de PIB Bhubaneswar, junto con avisos de la Oficina del Ministro Principal de Odisha y de departamentos del estado, todos anteriores al 1 de septiembre de 2026. Las respuestas se reescribieron con Adaption Adaptive Data bajo un Blueprint (cifras exactas, solo documento, odia sencillo) y se auditaron por código: cualquier reescritura que eliminara o inventara un número, o invirtiera un rechazo, se revertía. El ajuste fue instruction tuning con AutoScientist, 4 épocas, lr 5e-5 con decaimiento coseno. Además, se implementó una regla dura en código (`patra/numbers.py`, con soporte de dígitos odia y agrupación india) que exige que toda cifra de la respuesta aparezca en el aviso fuente; se usó tanto para filtrar datos como para evaluar.

## Capacidades

- Document QA en odia: responde preguntas sobre avisos gubernamentales copiando cifras, fechas e importes en rupias exactamente como aparecen en el texto.
- Abstención calibrada: devuelve una frase fija de rechazo cuando la respuesta no está en el documento, en lugar de alucinar.
- Manejo de negativos difíciles: entrenado explícitamente con preguntas tentadoras cuya respuesta no figura en el aviso.
- Fidelidad numérica verificable: la salida puede validarse automáticamente contra el documento fuente mediante la regla de `numbers.py`.
- Procesamiento de documentos escaneados: el pipeline declarado es image-text-to-text, aunque el autor indica que los escaneos requieren OCR previo (usaron Adaption Forge) y que los errores de OCR se propagan tal cual.
- Formato de prompt de un solo turno de usuario, sin mensaje de sistema separado; se recomienda `enable_thinking=False` en la generación.
- No se documentan tool calling, function calling, capacidades de agente multi-paso ni otros idiomas distintos del odia.

## Casos de uso

- Atención al ciudadano sobre avisos oficiales: un ciudadano pregunta por los plazos o requisitos de una subvención publicada en un comunicado y el modelo responde citando fechas y cuantías literales del documento, con rechazo explícito si el dato no consta.
- Verificación de importes en ayudas y esquemas: en un portal de consulta, el modelo extrae el importe en rupias de cada beneficiario o tramo tal como aparece en el aviso, y la regla numérica permite validar automáticamente la respuesta antes de mostrarla.
- Triaje documental en oficinas departamentales: un funcionario pega el texto de un comunicado y formula preguntas sobre números de expediente, fechas de publicación o departmentos responsables; el modelo responde solo con lo que está en el texto.
- Generación de resúmenes con abstención: para comunicados largos, el modelo produce respuestas breves en odia sencillo, y cuando la pregunta excede el contenido devuelve la frase de rechazo, lo que reduce el riesgo de difundir información no oficial.
- Control de calidad de OCR: tras digitalizar cartas departamentales escaneadas, se puede usar el modelo para comprobar si las cifras extraídas aparecen en el texto reconocido; las discrepancias señalan errores de OCR que requieren revisión humana.
- Asistencia a periodistas y organizaciones civiles: consulta rápida sobre notas de prensa de PIB Bhubaneswar para localizar cifras y fechas concretas sin riesgo de que el modelo las reformule o las redondee.
- Evaluación comparativa de modelos en lenguas de bajos recursos: sirve como referencia reproducible (código, datos y ablaciones publicados) para medir fidelidad numérica y tasas de rechazo en odia frente a modelos frontera.

## Benchmarks y rendimiento

Resultados publicados por el autor. El conjunto de evaluación son 300 preguntas sobre avisos emitidos después de los datos de entrenamiento (septiembre-noviembre de 2026); el autor advierte que las etiquetas de referencia son provisionales hasta completar la revisión por lectores nativos de odia.

| Sistema | Cifras erróneas / 100 respuestas | Cifras correctas | Rechaza lo no respondible | Rechazos erróneos |
|---|---|---|---|---|
| Qwen3.5-4B base | 1,4 | 79,6% | 93,3% | 6,7% |
| Patra-4B | 0,0 | 94,7% | 90,7% | 0,0% |
| GLM-5.2 (API) | 0,0 | 91,5% | 97,3% | 0,4% |

En un segundo conjunto fuera de dominio de 247 preguntas sobre cartas escaneadas de departamentos de Odisha: 0,0 cifras erróneas por cada 100 respuestas (base 3,6; GLM-5.2 1,4), 85,9% de cifras correctas (base 77,6%; GLM-5.2 89,4%) y rechazo del 92,0% de las preguntas no respondibles (GLM-5.2 100%). Los intervalos de confianza bootstrap al 95% y las ablaciones están en el archivo FINDINGS.md del repositorio.

## Requisitos de hardware

- El adaptador pesa 0,3 GB; el coste real de inferencia corresponde al base Qwen3.5-4B, que debe cargarse en fp16 (unos 8 GB de pesos) o cuantizado.
- VRAM estimada: alrededor de 9-10 GB en fp16 para pesos más caché KV con contexto moderado; en cuantización de 4 bits cabría en torno a 3-4 GB de pesos, aunque no se detallan los tipos de cuantización disponibles.
- GPU recomendadas: A100 o H100 para despliegue concurrente; RTX 4090, RTX 3090 o GPUs consumer de 12-16 GB para inferencia en fp16 de una sola petición.
- Cabe en GPU consumer: sí, en tarjetas de 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización, siempre que se cargue el base con `AutoModelForImageTextToText` y se aplique el adaptador con PEFT.
- Opciones de despliegue: transformers + peft (ruta documentada), llama.cpp u Ollama mediante los pesos GGUF incluidos en el repo, y potencialmente vLLM o TGI con soporte de adaptadores LoRA, aunque no se documenta configuración específica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad numérica (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patra-4B | 42,5 M de adaptador sobre 4B | no disponible | 0,0 cifras erróneas/100; 94,7% correctas | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen3.5-4B base | 4B | no disponible | 1,4 cifras erróneas/100; 79,6% correctas | Apache 2.0 (según base) | Hugging Face |
| GLM-5.2 (API) | no disponible | no disponible | 0,0 cifras erróneas/100; 91,5% correctas; 97,3% de rechazo | propietaria (API) | API |

La comparación se limita a los sistemas incluidos por el autor en su evaluación. No se dispone de datos de otros adaptadores de document QA en odia ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo responde a partir del texto proporcionado; no es una fuente de hechos sobre esquemas gubernamentales y no debe usarse sin el aviso original.
- Los avisos escaneados requieren OCR previo y los errores de OCR se propagan directamente a la respuesta.
- En cartas departamentales escaneadas, los modelos frontera siguen rechazando mejor las preguntas no respondibles (100% frente al 92% de Patra).
- Las etiquetas de test son provisionales hasta que se complete la revisión por lectores nativos de odia, por lo que los resultados deben tomarse como preliminares.
- No constituye asesoramiento legal ni oficial; siempre debe contrastarse con el aviso original.
- Ámbito lingüístico restringido al odia; no se documenta soporte de otros idiomas.
- No se documentan sesgos específicos ni evaluación de sesgo; el entrenamiento se limita a fuentes gubernamentales oficiales, lo que puede heredar el sesgo de selección de dichas fuentes.
- Riesgo de alucinación mitigado por diseño (regla numérica y rechazo entrenado), pero no eliminado: la validación automática solo cubre cifras, no otro tipo de afirmaciones.
- La carga incorrecta con `AutoModelForCausalLM` desactiva el adaptador de forma silenciosa, lo que puede llevar a desplegar el base sin saberlo.
- Licencia Apache 2.0 permite uso comercial, pero las fuentes de datos (PIB, CMO y departamentos de Odisha) se usan con atribución a la fuente, lo que conviene respetar en productos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maheswar01/patra-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio con código, pipeline de datos y resultados: https://github.com/Maheswar-Sah00/patra
- Resultados detallados y ablaciones: archivo FINDINGS.md del repositorio anterior
- Fuentes de datos: PIB Bhubaneswar, Oficina del Ministro Principal de Odisha y sitios web de departamentos del Gobierno de Odisha (citadas en la model card)
