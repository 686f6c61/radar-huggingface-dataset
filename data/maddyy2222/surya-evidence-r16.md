# maddyy2222/surya-evidence-r16

## Resumen

Surya Evidence r16 es un adaptador LoRA de rango 16 publicado por el usuario maddyy2222 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito declarado es generar respuestas breves y citadas sobre cribado solar (solar screening) en India, a partir de un mensaje de usuario en formato JSON con una pregunta y un array ordenado de evidencias. El adaptador se distribuye en formato PEFT (safetensors) y tambien como adaptador GGUF F16 para usar con llama.cpp sobre la base Qwen3-4B-Instruct-2507 cuantizada en Q4_K_M.

El modelo se entrena con NF4 QLoRA sobre las proyecciones de atencion q, k, v y o, con rango 16, alpha 32, dropout 0,05 y tasa de aprendizaje inicial de 0,0001, durante dos epocas y con perdida de solo completado. El dataset de entrenamiento, generado por la aplicacion del autor, contiene 3.124 ejemplos sinteticos construidos a partir de supuestos financieros sinteticos, coordenadas de ciudades, datos meteorologicos de NASA POWER y documentacion recuperada. El checkpoint publicado corresponde al paso 781, con perdida de validacion de 0,00589336.

La relevancia de esta ficha es limitada: se trata de un adaptador especializado de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y con una evaluacion que el propio autor reconoce como no verificada por humanos y sin evidencia de mejora frente al modelo base. Es util como ejemplo de adaptacion LoRA de bajo coste para tareas de respuesta con citas, pero no debe considerarse un modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B-Instruct-2507; rango 16, alpha 32, dropout 0,05, proyecciones q, k, v y o |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B-Instruct-2507 tiene 4B (dato del nombre del base model, no verificado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa -c 4096 |
| Tipos de cuantizacion | Base Q4_K_M en el ejemplo de llama.cpp; adaptador GGUF F16; PEFT en safetensors; entrenamiento con NF4 QLoRA |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | No disponible (el modelo base Qwen3-4B-Instruct-2507 se cita como Apache 2.0) |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer de 4B parametros. El entrenamiento emplea NF4 QLoRA sobre las proyecciones de atencion q, k, v y o, con rango 16, alpha 32, dropout 0,05, tasa de aprendizaje inicial de 0,0001 y perdida de solo completado (completion-only loss). Se entrenaron dos epocas y el checkpoint publicado es el paso 781, con perdida de validacion de 0,00589336. Un suplemento de entrenamiento posterior fue excluido.

El dataset de entrenamiento fue generado por la aplicacion del autor y contiene 3.124 ejemplos sinteticos construidos a partir de supuestos financieros sinteticos, coordenadas de ciudades, datos meteorologicos de NASA POWER y documentacion recuperada. La validacion uso 398 ejemplos y el test original 393. El autor advierte que el enunciado del test original aparecio en el entrenamiento en 385 de las 393 filas, lo que invalida ese conjunto como medida de generalizacion. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto breve y citado sobre cribado solar en India, con numeros exactos y citas que empiezan en [1].
- Procesamiento de mensajes de usuario en formato JSON con una pregunta y un array ordenado de evidencias.
- Respuesta con citas indexadas a las evidencias proporcionadas.
- Refuerzo de rechazo explicito cuando la evidencia es insuficiente (segun la evaluacion del autor, 6 de 10 casos de evidencia insuficiente produjeron rechazo explicito).
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues no declaradas; la model card esta en ingles y no especifica idiomas.
- El autor indica que el adaptador no puede calcular rendimiento (yield) ni determinar la viabilidad de un proyecto de forma independiente.

## Casos de uso

- Borrador de respuestas con citas para informes de cribado solar: el adaptador recibe una pregunta y un array de evidencias y devuelve una respuesta breve con citas indexadas, pensada como borrador para revision humana.
- Asistente interno de consulta documental: integrado en un flujo que recupera documentacion y la pasa como evidencias, el modelo genera respuestas trazables con numeros exactos.
- Filtro de evidencia insuficiente: el comportamiento de rechazo explicito en casos sin evidencia suficiente permite usarlo como primera capa de triaje antes de escalar a un revisor humano.
- Evaluacion de pipelines RAG: sirve como caso de estudio de adaptacion LoRA de bajo coste sobre un modelo de 4B para tareas de respuesta citada.
- Despliegue local con llama.cpp: el adaptador GGUF F16 se carga sobre la base Q4_K_M con llama-server, lo que permite ejecutar el sistema en hardware modesto para pruebas internas.
- Prototipado de asistentes de dominio financiero-solar: los ejemplos sinteticos de supuestos financieros y datos NASA POWER permiten experimentar con respuestas basadas en evidencias numericas.
- Revision de calidad de citas: el guard del autor comprueba numeros e indices de cita, por lo que el adaptador puede usarse junto a validadores automaticos en un pipeline de control.

## Benchmarks y rendimiento

Los unicos datos disponibles son la evaluacion de despliegue publicada por el autor en la model card. No hay comparacion con el modelo base ni con otros modelos.

| Test | Resultado |
|---|---|
| Guard de la aplicacion con recuperacion | 30/30 |
| Evidencia fija original | 393/393 guard, 377/393 exactas |
| Evidencia fija nueva | 50/50 guard, 0/50 exactas, 39/50 aceptadas en revision del asistente |
| Preguntas nuevas respondibles | 33/40 aceptadas |
| Casos nuevos de evidencia insuficiente | 6/10 rechazos explicitos |

El autor advierte que el guard comprueba numeros e indices de cita, pero no detecto comparaciones incompletas, referencias ambiguas ni rechazos indirectos. Ademas, el enunciado del test original aparecio en el entrenamiento en 385 de 393 filas, y las 50 preguntas nuevas y su revision fueron generadas por IA. Estos resultados no establecen precision verificada por humanos ni mejora frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base es de 4B parametros, pero no se dan cifras de VRAM.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo de despliegue usa llama.cpp con base Q4_K_M, lo que sugiere que puede ejecutarse en hardware modesto, pero no se especifica.
- Opciones de despliegue: llama.cpp mediante llama-server con el adaptador GGUF F16 sobre la base Q4_K_M; carga PEFT con la libreria peft sobre Qwen3-4B-Instruct-2507. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Comando de ejemplo del autor: `llama-server -m qwen3-4b-Q4_K_M.gguf --lora surya-evidence-r16.gguf -c 4096 --port 8091`.
- El autor advierte de no combinar este adaptador con el modelo Surya fusionado anterior.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. El unico punto de referencia es el modelo base Qwen/Qwen3-4B-Instruct-2507 (4B parametros, licencia Apache 2.0 segun la model card), pero no hay benchmarks del adaptador frente a la base ni frente a otras alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| surya-evidence-r16 (adaptador LoRA) | No disponible (base 4B) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B (segun nombre) | No disponible | Apache 2.0 (segun model card) | Hugging Face |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento usa datos sinteticos y documentacion recuperada, lo que puede introducir sesgos de la fuente y de los supuestos financieros sinteticos.
- Riesgo de alucinacion: el autor pide tratar las salidas como borradores para revision humana; el guard no detecta comparaciones incompletas, referencias ambiguas ni rechazos indirectos.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; el ejemplo usa 4096 tokens.
- Restricciones de licencia: la licencia del adaptador no esta disponible; el modelo base se cita como Apache 2.0, pero no se confirma la compatibilidad para uso comercial del adaptador.
- El adaptador no puede calcular rendimiento ni determinar viabilidad de proyectos de forma independiente.
- La evaluacion no esta verificada por humanos y no demuestra mejora sobre el modelo base.
- El test original esta contaminado: el enunciado aparecio en entrenamiento en 385 de 393 filas.
- Las 50 preguntas nuevas y su revision fueron generadas por IA.
- No debe combinarse con el modelo Surya fusionado anterior.
- Uso en produccion: no recomendado sin validacion adicional, dado el estado de la evaluacion y la ausencia de licencia declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maddyy2222/surya-evidence-r16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de reproduccion y fallos: https://github.com/sauravkushwaha2244/solar_atlas/tree/main/solar-atlas/evaluation
- Dataset: maddyy2222/surya-evidence (referenciado en la model card; no se proporciona URL directa)
