# nassimjp/Nazo-LFM3-1.7B

## Resumen

Nazo-LFM3-1.7B es un ajuste fino (fine-tuning) supervisado del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario nassimjp, orientado especificamente al pashto (ps) como lengua de bajos recursos. El objetivo del modelo es servir de asistente para definicion de vocabulario, interpretacion semantica y razonamiento linguistico en pashto, con el ingles como lengua secundaria. Se distribuye bajo licencia Apache 2.0 y esta pensado como herramienta de borrador y explicacion, no como autoridad gramatical.

El modelo hereda la arquitectura LFM3 de Liquid AI, con 1.728.801.536 parametros totales (aproximadamente 1,7 mil millones) en precision FP16, y un tamano de repositorio de 3,5 GB en formato safetensors. El entrenamiento se realizo sobre el dataset nassimjp/nazo-istadlal-beta, compuesto exclusivamente por muestras de un solo turno (40.320 filas, unos 239 MB), lo que condiciona fuertemente su comportamiento: rinde bien en consultas autocontenidas y falla en tareas de revision multiturno.

Su relevancia actual radica en que aborda un nicho poco cubierto, el procesamiento del lenguaje natural en pashto, una lengua de bajos recursos con escasa representacion en modelos abiertos. No obstante, la propia model card documenta limitaciones severas en la generacion de frases de ejemplo, lo que obliga a verificacion por hablantes nativos antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (hereda de LiquidAI/LFM3-1.7B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor publica pesos en FP16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | pashto (ps), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parametros del que no se detallan en la informacion disponible aspectos como el mecanismo de atencion, la composicion exacta del preentrenamiento o la ventana de contexto. El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, partiendo del modelo base y entrenando sobre el dataset nassimjp/nazo-istadlal-beta, formado por 40.320 muestras conversacionales en formato JSONL con roles system/user/assistant y metadatos de generacion. Todas las muestras son de un unico turno, lo que explica la distribucion de entrenamiento y el comportamiento observado en evaluacion.

No se documenta en la informacion proporcionada el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el proceso descrito es un ajuste fino supervisado sobre datos conversacionales. Algunas muestras de entrenamiento incluyen etiquetas think, y el autor recomienda a los usuarios downstream inspeccionar y decidir si las conservan o las eliminan. La salida se publica en precision FP16.

## Capacidades

- Generacion de texto en pashto e ingles, con estructura por secciones, encabezados y listas.
- Definicion y explicacion de vocabulario y terminologia en pashto en consultas de un solo turno.
- Busqueda de vocabulario y colocaciones con ejemplos contextuales (con reservas sobre la validez de las frases).
- Redaccion de explicaciones simplificadas para publico infantil sobre terminos en pashto.
- Seguimiento de instrucciones en pashto en preguntas bien delimitadas y autocontenidas.
- Recuperacion de reglas gramaticales basicas cuando se proporcionan en el contexto: caso directo frente a oblicuo (څوک / چا), interrogativos de cantidad frente a masa (څو / څومره), adverbios de lugar, tiempo, causa y modo (چېرې / کله / ولې / څنګه).
- Capacidad de reconocer correcciones y revisar terminologia en el turno (por ejemplo, reclasificar «خپل» como pronombre posesivo).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento es de un solo turno.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito: algunas muestras incluyen etiquetas think, pero no se garantiza un modo thinking consistente.

## Casos de uso

- Consulta de vocabulario en pashto: un usuario pregunta por el significado de un termino y el modelo responde con una definicion estructurada. Es adecuado porque las tareas de un solo turno son su punto fuerte, aunque la respuesta debe revisarse.
- Explicacion de terminologia linguistica para estudiantes: el modelo puede redactar explicaciones por secciones sobre conceptos como pronombres interrogativos o cliticos pronominales, utiles como material de borrador para docentes.
- Redaccion de contenido divulgativo infantil: generar explicaciones sencillas de palabras en pashto para materiales educativos, con verificacion posterior por un hablante nativo.
- Asistencia a traductores y lexicografos: obtener primeras propuestas de definiciones y colocaciones que el profesional contrasta con fuentes normativas.
- Investigacion en PLN de bajos recursos: servir como punto de partida para experimentos de ajuste fino instruccional en pashto, dado que el dataset y el procedimiento estan documentados.
- Prototipado de asistentes conversacionales en pashto: integrable via transformers o text-generation-inference para demos de un solo turno, con la advertencia de no desplegarlo en atencion al cliente real sin verificacion humana.
- Generacion de borradores de ejemplos gramaticales: util como punto de partida para que un linguista corrija, nunca como fuente final, dado el fallo documentado en la validez de las frases de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion descrita por el autor es cualitativa: una conversacion multiturno sobre gramatica pashto (pronombres interrogativos, relativos, cliticos pronominales y el posesivo «خپل») y una consulta de un solo turno sobre la letra «ښ». No se aportan puntuaciones numericas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 3,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100, H100 o L40S para despliegue con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090. En GPUs de 8 GB puede requerir cuantizacion, que no esta documentada por el autor.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta tgi), y en principio llama.cpp u Ollama si se generan pesos GGUF, aunque no se proporcionan en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Nazo-LFM3-1.7B | 1,73 B | no disponible | ps, en | Apache 2.0 | Ajuste fino especializado en pashto; evaluacion cualitativa |
| LiquidAI/LFM3-1.7B | 1,7 B | no disponible | multilingue (segun modelo base) | no disponible en esta ficha | Modelo base sin especializacion en pashto |
| Alternativas especializadas en pashto de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos especializados en pashto de tamano equivalente; se indica "no disponible".

## Limitaciones y advertencias

- Distribucion de entrenamiento de un solo turno: el modelo no tiene politica aprendida para correccion multiturno, eliminacion de ejemplos erroneos ni consistencia entre turnos.
- Generacion de frases de ejemplo poco fiable: produce oraciones agramaticales o sin sentido etiquetadas como correctas (por ejemplo, «چا راغلل؟», «پر چک باندې څښتې», «هغه خپله کور ته ځي»). Toda frase debe verificarse con un hablante nativo.
- Autocorreccion contradictoria: en un mismo turno puede etiquetar una oracion como incorrecta y correcta a la vez.
- Terminologia inventada: genera terminos no estandar que requieren correccion externa.
- Sin etiquetado de dialecto: no distingue realizaciones del sur y del norte de pashto (por ejemplo, /ʂ/ ~ /ʃ/ ~ /x/ para ښ) y puede presentar una variante como universal.
- No es autoridad gramatical: las reglas y terminologia deben contrastarse con una referencia estandar de gramatica pashto.
- Riesgo de alucinacion en definiciones y ejemplos, especialmente bajo presion de correccion.
- Etiquetas think en algunas muestras de entrenamiento: el usuario downstream debe decidir si las conserva o las elimina.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo en tareas criticas exige supervision humana; no se ofrecen garantias implicitas.
- Idiomas limitados a pashto e ingles; no se documenta soporte para otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Nazo-LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/nassimjp/nazo-istadlal-beta
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
