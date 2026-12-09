# kacytran1122/fluent-pro-quiz-qwen36-35b-a3b

## Resumen

Fluent Pro Quiz Adapter es un adaptador LoRA de rango 8 entrenado sobre el modelo base Qwen/Qwen3.6-35B-A3B, publicado por el usuario kacytran1122. Su propósito es generar preguntas de práctica de inglés con explicaciones en vietnamita para estudiantes vietnamitas, cubriendo siete tipos de ejercicio: significado de vocabulario, rellenar huecos, colocaciones, gramática, modismos, comprensión auditiva y reescritura de oraciones.

No se trata de un modelo completo, sino de un adaptador PEFT que requiere cargar el modelo base Qwen3.6-35B-A3B. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (1.720.320 parámetros, unos 1,7 millones) y una versión GGUF en F16, con un tamaño de repositorio de 0,0 GB. La licencia declarada es Apache 2.0.

La relevancia de esta publicación es acotada: se trata de un lanzamiento de investigación con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso muy específico (generación de cuestionarios para aprendices vietnamitas de inglés). El autor documenta una evaluación comparativa entre dos versiones del adaptador (v2 y v3) sobre 54 casos, con resultados moderados que exigen revisión humana antes de usar el contenido con estudiantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre transformer Qwen3.6-35B-A3B (posiblemente MoE, no confirmado en la informacion) |
| Parametros totales | 1.720.320 (solo adaptador); modelo base no disponible en la informacion |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Adaptador en F16 GGUF; modelo base evaluado en Q4_K_M |
| Idiomas soportados | en, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (F16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (según la model card) entrenado con PEFT sobre Qwen3.6-35B-A3B. El autor menciona también QLoRA entre las etiquetas, lo que sugiere cuantización durante el entrenamiento, aunque no se detalla la configuración exacta (learning rate, epochs, composición del dataset). No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; el adaptador se limita a ajustar el comportamiento generativo del modelo base hacia la producción de cuestionarios estructurados en JSON.

La innovación principal no está en la arquitectura sino en el flujo de evaluación: el autor compara dos versiones del adaptador (v2 y v3) sobre 54 oraciones nuevas, con comprobaciones estructurales y de revisión de respuestas, usando un entorno RTX A6000 en caliente, prompt fijo, renderizador y flujo de revisión idénticos, y cero tokens de entrada en caché. La model card indica que la versión v2 fue la seleccionada por su mejor puntuación global. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de preguntas de práctica de inglés en siete formatos: significado de vocabulario, rellenar huecos, colocaciones, gramática, modismos, comprensión auditiva y reescritura de oraciones.
- Producción de salida estructurada en JSON con campos question, cuatro opciones distintas, correctIndex (0 a 3) y explanationVi (explicación en vietnamita).
- Explicaciones de respuesta en vietnamita para aprendices cuya lengua materna es el vietnamita.
- Soporte de modo sin razonamiento explícito mediante el parámetro enable_thinking=false en la plantilla de chat.
- Compatibilidad con el endpoint /v1/chat/completions de llama-server, incluyendo response_format tipo json_object.
- Las preguntas de comprensión auditiva requieren un renderizador de audio externo, no incluido en el adaptador.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la mención al renderizador externo para listening.

## Casos de uso

- Generación de bancos de preguntas de vocabulario para academias de inglés en Vietnam: el adaptador produce preguntas de opción múltiple con cuatro opciones y explicación en vietnamita, listas para revisión docente antes de publicarse.
- Creación de ejercicios de rellenar huecos a partir de oraciones nuevas: el modelo recibe una frase y devuelve la pregunta estructurada en JSON, lo que permite integrarla en un pipeline de generación por lotes.
- Práctica de colocaciones y modismos para estudiantes intermedios: el adaptador genera preguntas centradas en combinaciones léxicas y expresiones idiomáticas, con la explicación del significado en vietnamita.
- Ejercicios de gramática y reescritura de oraciones: útil para plataformas de aprendizaje que necesitan variantes de una misma estructura gramatical con clave de respuesta y justificación.
- Generación de guiones para comprensión auditiva: el adaptador redacta la pregunta y las opciones; un renderizador de audio externo convierte el texto en audio para el ejercicio de listening.
- Prototipado rápido de contenido educativo en investigación: al ser un adaptador ligero (1,7 M de parámetros) sobre un base de 35B, permite experimentar con distintos prompts y temperaturas sin reentrenar el modelo completo.
- Integración en un servidor llama.cpp local: el ejemplo de la model card muestra cómo servir el adaptador junto al base Q4_K_M en un endpoint compatible con OpenAI, adecuado para entornos de evaluación controlados.

## Benchmarks y rendimiento

La model card presenta una comparación pareada entre la versión v2 (publicada) y la v3 sobre 54 oraciones nuevas:

| Comprobacion | v2 | v3 |
|---|---:|---:|
| Rellenar huecos | 8/12 | 7/12 |
| Significados en vietnamita | 9/12 | 3/12 |
| Los siete formatos | 37/54 | 23/54 |
| Mediana de generacion y revision por nueve candidatos | 8,06 s | 8,19 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa muy poco (1,7 M de parámetros, repositorio de 0,0 GB), pero requiere cargar el modelo base Qwen3.6-35B-A3B.
- La evaluación del autor se realizó en una RTX A6000 (48 GB de VRAM) con el base en Q4_K_M; esa configuración es la referencia documentada.
- Con el base en Q4_K_M, se necesita VRAM suficiente para un modelo de 35B cuantizado a 4 bits; no se dispone de cifra exacta en la información proporcionada.
- No se confirma que quepa en GPU de consumo (RTX 4090, 24 GB) con el base completo; probablemente requiera cuantizaciones más agresivas o offloading a CPU, pero no hay dato verificado.
- Despliegue documentado: llama.cpp build b13065 con llama-server, flag --lora para el adaptador F16 GGUF, --jinja, -ngl 999, -c 8192, -np 1.
- Para PEFT: cargar la revisión concreta del base (345d467b117d1fd5eda9b879a5988de9ae5f47a7) y usar PeftModel.from_pretrained con el ID de este repositorio.
- Latencia documentada: mediana de 8,06 s para generar y revisar nueve candidatos en el entorno del autor; no se especifica throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico para generación de cuestionarios inglés-vietnamita sobre Qwen3.6-35B-A3B, y no se han publicado comparaciones con otros adaptadores o modelos de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fluent Pro Quiz Adapter (v2) | 1,7 M (adaptador) | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que la generación independiente puede producir opciones ambiguas o una glosa incorrecta en vietnamita; es obligatorio revisar cada pregunta y clave de respuesta antes de dársela a estudiantes.
- Los resultados de la evaluación son moderados: 37/54 en los siete formatos y 9/12 en significados en vietnamita para la versión publicada.
- El adaptador solo cubre inglés y vietnamita; no se documenta soporte para otros idiomas.
- Las preguntas de comprensión auditiva requieren un renderizador de audio externo que no forma parte del repositorio.
- El adaptador no es un modelo autónomo: sin el base Qwen3.6-35B-A3B no funciona, y la licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base.
- La model card señala que la configuración de entrenamiento preservada apunta a un directorio local ./weights, lo que puede complicar la reproducibilidad.
- Riesgo de alucinación en las explicaciones y en la corrección de opciones; no se han publicado evaluaciones de sesgo.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria independiente.
- No se documentan garantías de calidad para uso comercial en producción educativa sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kacytran1122/fluent-pro-quiz-qwen36-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Revisión concreta del base usada en la evaluación: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/tree/345d467b117d1fd5eda9b879a5988de9ae5f47a7
- GGUF del base para llama.cpp: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
