# braces157/orbit-qa-bilingual

## Resumen

Orbit QA bilingual es un adaptador LoRA de rango 8 entrenado sobre el modelo base Qwen/Qwen3.5-0.8B para tareas de question answering extractivo en ingles y vietnamita. Lo publica el usuario braces157 como parte del proyecto Orbit (repositorio doc2tex), una herramienta que responde preguntas sobre notas de proyecto proporcionadas como extractos numerados. El adaptador debe copiar una respuesta corta, citar la frase de soporte e identificar la fuente; si la pregunta no esta respaldada por los extractos, debe devolver una lista vacia de afirmaciones.

El modelo resuelve un problema acotado: extraer respuestas verificables de un contexto breve y devolverlas en un formato JSON estricto que el sistema Orbit valida contrastando las citas con los extractos antes de mostrar la respuesta. Es relevante como ejemplo de adaptacion ligera (135.168 parametros entrenables) sobre un modelo de 0,8B para una tarea de formato muy restringido, con entrenamiento realizado en una GPU Intel Arc 130T.

El adaptador no es autonomo: usa un layout de safetensors personalizado, carece de configuracion PEFT y requiere el merger incluido en el repositorio de Orbit para aplicarse sobre los pesos Q8_0 del modelo base. Su evaluacion estricta de secuencias objetivo exactas alcanza 263/320 frente a 0/320 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre transformer Qwen3.5-0.8B; actualizaciones en attention output y feed-forward gate, up y down del ultimo bloque transformer |
| Parametros totales | 135.168 parametros entrenables en el adaptador; modelo base Qwen3.5-0.8B (tamano total del base no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el adaptador se aplica sobre pesos Q8_0 del modelo base mediante el merger de Orbit |
| Idiomas soportados | en, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con layout personalizado; sin configuracion PEFT; no ejecutable de forma autonoma |

## Arquitectura y entrenamiento

El adaptador aplica actualizaciones LoRA de rango 8 a las proyecciones de salida de atencion y a las proyecciones gate, up y down del feed-forward del ultimo bloque transformer de Qwen3.5-0.8B, congelado en la revision `2fc06364715b967f1860aea9cf38778875588b17`. El entrenamiento consta de tres epocas con activaciones en cache y un vocabulario de entrenamiento reducido, ejecutado en una GPU Intel Arc 130T. La seleccion de checkpoint se hizo por perdida con vocabulario completo sobre 128 ejemplos de validacion.

Todos los datos de entrenamiento son sinteticos: 3.200 ejemplos del dataset braces157/orbit-project-qa, sin registros reales de workspace. La tarea objetivo es generar JSON con respuesta corta, cita de soporte y fuente, o una lista vacia de afirmaciones si la pregunta no esta respaldada. La evaluacion mide coincidencia exacta de secuencias objetivo (cada token del JSON y del marcador final debe ser la opcion mas probable sobre el vocabulario completo), lo que evalua formato y contenido de forma conjunta.

## Capacidades

- Question answering extractivo sobre extractos numerados en ingles y vietnamita.
- Generacion de JSON estructurado con respuesta corta, cita de la frase de soporte e identificacion de la fuente.
- Deteccion de preguntas no respaldadas mediante devolucion de lista vacia de afirmaciones.
- Copia literal de fragmentos del contexto proporcionado.
- No dispone de entrenamiento para acciones autonomas, interpretacion legal ni aprobacion de facturas.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistente de documentacion de proyecto: integrado en Orbit, el adaptador responde preguntas sobre notas de proyecto aportadas como extractos y devuelve citas que el sistema valida antes de mostrar la respuesta, lo que reduce el riesgo de respuestas sin respaldo.
- Extraccion verificable de datos de actas o notas: para preguntas sobre plazos, responsables o decisiones, el modelo devuelve la frase exacta de soporte y la fuente, permitiendo auditoria manual rapida.
- Sistemas bilingues ingles-vietnamita: atiende consultas en ambos idiomas sobre el mismo corpus de notas, util en equipos distribuidos con documentacion mixta.
- Filtrado de preguntas fuera de alcance: al devolver una lista vacia de afirmaciones cuando la pregunta no esta respaldada por los extractos, sirve como capa de rechazo en pipelines de QA documental.
- Prototipado en hardware modesto: con 135.168 parametros entrenables y un base de 0,8B, permite experimentar con adaptacion de dominio en GPUs de consumo o integradas como la Intel Arc 130T usada en el entrenamiento.
- Evaluacion de pipelines de formato estricto: el criterio de coincidencia exacta de secuencias lo hace util como banco de pruebas para validar la robustez de serializacion JSON en sistemas de extraccion.

## Benchmarks y rendimiento

Evaluacion de coincidencia exacta de secuencias objetivo (cada token del JSON y del marcador final debe ser la opcion mas probable sobre el vocabulario completo; checkpoint original antes del merge Q8; no mide precision en respuestas en vivo):

| Secuencias objetivo exactas | Ingles | Vietnamita | Total |
|---|---:|---:|---:|
| Base | 0/160 | 0/160 | 0/320 |
| Primer adaptador | 57/160 | 25/160 | 82/320 |
| Adaptador bilingue | 128/160 | 135/160 | 263/320 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador se aplica sobre los pesos Q8_0 de un modelo base de 0,8B, lo que en la practica implica un consumo reducido compatible con GPUs de consumo.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una Intel Arc 130T.
- Cabe en GPU de consumo: si, al estar basado en un modelo de 0,8B cuantizado en Q8_0.
- Opciones de despliegue: Ollama descarga el modelo base por separado; el adaptador se aplica con el instalador y merger de Orbit (`node team/start.mjs --tuned` con Docker Compose, Node.js 24+ y uv). No es compatible con PEFT estandar ni ejecutable de forma autonoma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de QA extractivo bilingue sobre modelos de menos de 1B).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el entrenamiento usa exclusivamente datos sinteticos (3.200 ejemplos), lo que puede limitar la generalizacion a texto real.
- Riesgo de alucinacion: el autor advierte que el adaptador puede citar un hecho irrelevante o perder un plazo; recomienda verificar la fuente antes de actuar.
- La evaluacion estricta no mide precision en respuestas en vivo: las preguntas de test usan formulaciones no vistas, pero las plantillas sinteticas se parecen a las de entrenamiento y las respuestas se proporcionan directamente en los extractos.
- Una serializacion JSON valida alternativa puede fallar el criterio de coincidencia exacta.
- Limitaciones de contexto o idioma: solo ingles y vietnamita; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion; el modelo base Qwen3.5-0.8B tiene su propia licencia que debe respetarse.
- Caveat de produccion: el adaptador usa un layout de safetensors personalizado sin configuracion PEFT, no funciona de forma autonoma y requiere el merger suministrado en el repositorio de Orbit.
- Sin entrenamiento para acciones autonomas, interpretacion legal ni aprobacion de facturas.
- Integridad del adaptador verificable por SHA-256 `c0e5df66bab12bfa9ab02a0568b801fa66db8c67549d1a38c47bcb1862c49ffa`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braces157/orbit-qa-bilingual
- Dataset: https://huggingface.co/datasets/braces157/orbit-project-qa
- Repositorio Orbit (doc2tex): https://github.com/braces157/doc2tex
- Instalador y merger: https://github.com/braces157/doc2tex/tree/main/team/ai
- Guia de reproduccion: https://github.com/braces157/doc2tex/blob/main/team/ai/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
