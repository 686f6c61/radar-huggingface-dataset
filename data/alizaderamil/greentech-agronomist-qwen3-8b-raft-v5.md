# alizaderamil/greentech-agronomist-qwen3-8b-raft-v5

## Resumen

`alizaderamil/greentech-agronomist-qwen3-8b-raft-v5` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3-8B`, publicado por el usuario alizaderamil el 22 de diciembre de 2026. Su propósito es responder preguntas sobre el funcionamiento del equipo de cultivo de tomate en invernaderos Greentech, apoyándose exclusivamente en notas que un recuperador inserta en el prompt (retrieval-augmented fine-tuning, RAFT). El adaptador no contiene las notas: sin ellas en el prompt, los resultados del examen publicado no son aplicables.

El adaptador está entrenado para producir respuestas en cuatro líneas etiquetadas (Mechanism, Check first, Live values needed, Applies to), sin citar valores numéricos de consigna, dosis o umbrales, y para rechazar preguntas que ninguna nota cubra. Soporta inglés, turco, ruso y azerbaiyano. El autor lo marca explícitamente como experimental y no aprobado: ningún agrónomo ha revisado los datos de entrenamiento ni las respuestas, y no hay revisión por hablantes nativos de ruso ni azerbaiyano.

El repositorio ocupa 0,2 GB (solo los pesos del adaptador, no el modelo base de 8B parámetros). Es relevante como ejemplo de adaptación ligera de un LLM de 8B a un dominio técnico estrecho con generación aumentada por recuperación y evaluación automatizada, aunque su utilidad en producción está limitada por la ausencia de la base de notas y de revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, 4-bit NF4) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre un modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion para entrenamiento; inferencia segun el modelo base (4-bit NF4 en el ejemplo de la model card) |
| Idiomas soportados | Ingles, turco, ruso, azerbaiyano |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en precision 4-bit NF4, rango 16, alpha 32, tasa de aprendizaje 1e-4 y tamano de lote 2. La perdida se calcula unicamente sobre la respuesta. El conjunto de entrenamiento consta de 4867 ejemplos de entrenamiento y 563 de validacion, generados por un modelo a partir de las unidades de conocimiento de Greentech, con notas recuperadas insertadas en cada prompt. De ellos, 2159 estan en ruso y azerbaiyano y fueron traducidos por un modelo desde los elementos en ingles y turco. La mejor perdida de validacion fue 0,266 en el paso 4800.

La innovacion metodologica es el uso de RAFT (retrieval-augmented fine-tuning): el modelo aprende a responder solo a partir de las notas presentes en el prompt, a ignorar las notas irrelevantes y a declinar cuando ninguna cubre la pregunta. El prompt de sistema exige cuatro lineas etiquetadas y prohibe citar valores numericos, nombrando en su lugar la variable en vivo que el llamador debe consultar. El ejemplo de inferencia desactiva el modo de razonamiento del modelo base (`enable_thinking=False`), es decir, usa etiquetas think desactivadas.

## Capacidades

- Generacion de texto conversacional en ingles, turco, ruso y azerbaiyano, respondiendo en el idioma de la pregunta.
- Respuesta estrictamente anclada a notas recuperadas: sintetiza y prioriza varias notas, descartando las que no aplican.
- Formato de salida estructurado en cuatro lineas etiquetadas (Mechanism, Check first, Live values needed, Applies to).
- Abstención controlada: declina preguntas fuera del alcance de las notas y remite al cultivador.
- Restriccion explicita de no emitir cifras de consigna, dosis o umbrales; en su lugar nombra los valores en vivo necesarios.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Asistente interno de consulta agronomica en invernadero: integrado en un pipeline RAG que recupera las seis notas relevantes por pregunta, el adaptador explica el mecanismo y que comprobar primero, remitiendo al cultivador cuando la nota no existe. Es adecuado porque su entrenamiento RAFT le ensena a ceñirse a las notas y a abstenerse.
- Soporte multilingue para equipos internacionales: el mismo adaptador atiende consultas en ingles, turco, ruso y azerbaiyano, util en equipos de campo con personal de distintas nacionalidades. Los resultados de examen en ruso (84%) y azerbaiyano (82%) son superiores a los de la version anterior.
- Formacion de nuevos operarios: las respuestas en cuatro lineas (mecanismo, que comprobar primero, valores en vivo necesarios, ambito de aplicacion) sirven como guia estructurada de procedimiento, siempre con revision humana.
- Prototipado rapido de asistentes de dominio: al ser un adaptador LoRA de 0,2 GB sobre Qwen3-8B, se puede cargar y evaluar en una GPU de consumo con cuantizacion 4-bit para validar el enfoque RAFT antes de invertir en datos revisados.
- Evaluacion de metodologias RAFT: el repositorio documenta el conjunto de entrenamiento, la configuracion QLoRA y un examen comparativo con la version v3, lo que lo hace util como referencia academica para disenar experimentos similares.
- Filtro de preguntas fuera de alcance: el adaptador logra 164 de 166 respuestas correctas en preguntas fuera de ambito en todos los examenes, por lo que puede usarse como primera capa que deriva al cultivador las consultas no cubiertas por la base de notas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un examen de respuestas completamente correctas a preguntas dentro del alcance, calificado por el modelo gemma4 26b. Se comparan con el adaptador RAFT v3:

| Examen | RAFT v3 | Este adaptador |
|---|---|---|
| Segundo examen, ingles (197) | 79% | 82% (dentro del ruido) |
| Segundo examen, turco (165) | 78% | 86% |
| Segundo examen, ruso (362) | 68% | 84% |
| Segundo examen, azerbaiyano (362; 358 para v3) | 51% | 82% |
| Primer examen, ingles (94) | 85% | 91% (dentro del ruido) |
| Primer examen, turco (103) | 74% | 85% |
| Preguntas fuera de alcance (todos los examenes) | 158 de 166 | 164 de 166 |

El autor advierte que estas cifras no deben compararse con las de la model card de v3, que uso otro modelo calificador mas estricto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de la model card carga el modelo base Qwen3-8B en 4-bit NF4 con doble cuantizacion, lo que situa el requisito en torno a los 5-6 GB de VRAM para los pesos, mas el overhead de activaciones y contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base (8B), cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 con cuantizacion 4-bit; en entornos de servidor, A100 o H100 permitirian precision completa y mayor contexto.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit (el propio ejemplo de la model card usa `BitsAndBytesConfig` con 4-bit NF4).
- Opciones de despliegue: el ejemplo usa `transformers` con `peft` y `bitsandbytes`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; al ser un adaptador LoRA sobre Qwen3-8B, seria necesario fusionarlo o cargarlo con soporte PEFT en el servidor elegido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| greentech-agronomist-qwen3-8b-raft-v5 | Adaptador LoRA sobre 8B | No disponible | 82-91% en examen propio (ingles, turco, ruso, azerbaiyano) | No disponible | Hugging Face (0 descargas, 0 likes) |
| greentech-agronomist-qwen3-8b-raft-v3 | Adaptador LoRA sobre 8B | No disponible | 51-85% en examen propio (calificador distinto) | No disponible | Referenciado en la model card |
| Qwen/Qwen3-8B (modelo base) | 8B | No disponible en la informacion proporcionada | No evaluado en el examen de dominio | No disponible en la informacion proporcionada | Hugging Face (modelo base publico) |

La comparativa con otros asistentes agronomicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Experimental y no aprobado: ningun agronomo ha revisado los datos de entrenamiento ni las respuestas; no debe usarse para decisiones en el invernadero.
- Las notas no estan en el repositorio: sin notas en el prompt, en el formato indicado, los resultados del examen no aplican.
- Datos y evaluacion generados por modelos: preguntas, traducciones y datos de entrenamiento provienen de un modelo grande, y otro modelo califico las respuestas; las preguntas reales pueden obtener puntuaciones inferiores.
- Traducciones con ruido: las preguntas de examen en ruso y azerbaiyano son traducciones del segundo examen y una muestra detecto un pequeno porcentaje con significado alterado.
- Incertidumbre en azerbaiyano: en respuestas calificadas por ambos modelos calificadores, la concordancia fue del 94% en turco, 88% en ingles, 82% en ruso y solo 68% en azerbaiyano, por lo que la cifra de azerbaiyano es la menos fiable.
- El calificador evaluo solo el contenido, no la calidad del idioma.
- Alucinacion: cuando se equivoca, responde con confianza y a veces anade un detalle que no esta en la nota.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar al autor y la licencia del modelo base Qwen3-8B.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alizaderamil/greentech-agronomist-qwen3-8b-raft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
