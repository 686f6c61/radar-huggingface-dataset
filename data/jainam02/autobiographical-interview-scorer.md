# jainam02/autobiographical-interview-scorer

## Resumen

Autobiographical Interview Scorer es un adaptador LoRA desarrollado por el usuario jainam02 sobre el modelo base Qwen/Qwen3.8-27B. Su función es anotar narrativas de memoria autobiográfica siguiendo las categorías de detalle del Autobiographical Interview (Levine et al., 2002), aplicadas según el manual de puntuación AI-CONS (Wardell et al.). El modelo recibe una memoria escrita o una transcripción de entrevista y devuelve el mismo texto con una etiqueta tras cada detalle, además de una línea que identifica el evento principal.

La relevancia del adaptador reside en su aplicación práctica a la investigación en psicología cognitiva: permite puntuar entrevistas y memorias escritas de estudios completos con las mismas categorías que usan los evaluadores humanos entrenados, de modo que el equipo investigador solo revisa una muestra en lugar de puntuar manualmente cada transcripción. El modelo no modifica el texto original: eliminar las etiquetas devuelve la entrada íntegra.

Se distribuye como adaptador PEFT (LoRA) en safetensors, con licencia Apache 2.0, y está orientado exclusivamente al inglés. No es una herramienta clínica ni diagnóstica, sino un instrumento de investigación. El repositorio ocupa 1.0 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.8-27B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.8-27B no detalla parametros en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA (Low-Rank Adaptation) sobre el modelo base Qwen/Qwen3.8-27B, un transformer de la familia Qwen3.8. La model card no detalla la configuración del adaptador (rango, alpha, módulos objetivo) ni el número de tokens de entrenamiento. El adaptador se aplica con la plantilla de chat de Qwen3.8 con el modo de razonamiento desactivado y un mensaje de sistema específico.

El entrenamiento se realizó con datos etiquetados por un profesor (GPT-6.1 Sol) al que se le proporcionaron las reglas escritas de puntuación del manual AI-CONS junto con 29 pares puntuados como ejemplos (dejando uno fuera en cada iteración). El conjunto de evaluación humano procede de los conjuntos de práctica y fiabilidad del manual AI-CONS: 60 narrativas (dos recuerdos de cada uno de 30 eventos) puntuadas por los autores del manual. El autor advierte que, cuando el profesor etiquetó los datos de entrenamiento, disponía de las 60 narrativas como ejemplos, por lo que ese conjunto no es completamente independiente de los datos de entrenamiento. La validación en datos retenidos se realizó sobre 3.353 historias y entrevistas construidas a partir de historias excluidas del entrenamiento.

## Capacidades

- Anotación de detalles en narrativas de memoria autobiográfica con nueve categorías: evento interno, tiempo interno, lugar interno, perceptual interno, emoción y pensamiento internos, evento externo, semántico externo, repetición externa y otros externos.
- Etiquetado por detalle: cada etiqueta cierra el detalle que la precede, de modo que el conteo de etiquetas produce las puntuaciones habituales de detalle interno y externo, por categoría y por fase de la entrevista.
- Identificación del evento principal de cada memoria mediante una línea adicional.
- Procesamiento de entrevistas estructuradas con secciones de recuerdo libre, sondeo general, sondeo específico y valoraciones, así como de historias escritas sin estructura de sección.
- Manejo de transcripciones con ruido: muletillas como `[um]`, palabras cortadas y marcas de pausa como `(2.1s)`.
- Robustez ante transcripciones degradadas: la eliminación de puntuación, la unión de respuestas en una sola frase o la inserción de pausas en medio de frases altera la concordancia en menos de un punto porcentual.
- No requiere ejemplos puntuados en el prompt (zero-shot respecto al manual).
- Preservación del texto original: el modelo nunca modifica el texto, solo inserta etiquetas.
- Procesamiento de varias historias escritas en una misma llamada, una por cada elemento `event`.

## Casos de uso

- Puntuación masiva de entrevistas en estudios de memoria autobiográfica: el adaptador anota cada detalle de las transcripciones con las categorías del manual AI-CONS, de modo que el equipo investigador puede puntuar estudios completos y limitar la revisión manual a una muestra de control.
- Investigación clínica comparativa: al alcanzar una concordancia de r = .974 en detalles internos y r = .932 en externos frente a evaluadores humanos entrenados, permite comparar perfiles de memoria episódica entre grupos de salud sin depender exclusivamente de la puntuación manual.
- Análisis de memoria episódica en estudios longitudinales: el modelo procesa grandes volúmenes de narrativas de forma consistente, lo que facilita el seguimiento de cambios en el detalle interno y externo a lo largo del tiempo.
- Procesamiento de memorias escritas: acepta historias sin estructura de entrevista (un único turno del participante dentro del evento), lo que permite puntuar recopilaciones de memorias escritas en lote, varias por llamada.
- Control de calidad de transcripciones: la robustez ante transcripciones sin puntuación, con frases unidas o con pausas insertadas permite aplicar el modelo a grabaciones transcritas automáticamente sin una limpieza exhaustiva previa.
- Formación de evaluadores humanos: las anotaciones detalladas por categoría sirven como material de referencia para entrenar a nuevos evaluadores en la aplicación del manual AI-CONS.
- Investigación sobre envejecimiento y cognición: la validación por forma de entrevista, grupo de salud, estilo de transcripción y condición de grabación (mínimo del 86,7% en todas las condiciones) respalda su uso en muestras diversas.

## Benchmarks y rendimiento

Concordancia con evaluadores humanos entrenados (conjuntos de práctica y fiabilidad del manual AI-CONS, 60 narrativas, conteos por evento con sus dos recuerdos, correlación de Pearson):

| Métrica | Este modelo | Profesor (GPT-6.1 Sol) |
|---|---|---|
| Palabras con la etiqueta de los evaluadores | 80,9% | 78,9% |
| Detalles internos (IC 95%) | .974 (.956-.989) | .964 (.941-.985) |
| Detalles externos (IC 95%) | .932 (.890-.967) | .923 (.880-.961) |
| Evento | .928 | .905 |
| Tiempo | .872 | .958 |
| Lugar | .884 | .867 |
| Perceptual | .877 | .798 |
| Emoción y pensamiento | .934 | .949 |
| Evento externo | .891 | .755 |
| Semántico | .919 | .901 |
| Repetición | .782 | .696 |
| Otros | .840 | .914 |

Rendimiento frente al profesor en datos retenidos (3.353 historias y entrevistas):

| Métrica | Valor |
|---|---|
| Palabras con la etiqueta del profesor | 90,9% |
| F1 de detalles | .884 |
| Correlación detalles internos | .976 |
| Correlación detalles externos | .981 |
| Mínimo por forma de entrevista, grupo de salud, estilo de transcripción y condición de grabación | 86,7% |

Robustez ante transcripciones degradadas (444 grabaciones retenidas y las 60 narrativas puntuadas por humanos): la eliminación de puntuación, la unión de respuestas en una frase o la inserción de pausas altera la concordancia en menos de un punto porcentual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA en safetensors ocupa 1.0 GB, pero requiere cargar el modelo base Qwen3.8-27B, cuyos requisitos de VRAM no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card especifica el uso de la plantilla de chat de Qwen3.8 con el modo de razonamiento desactivado y un mensaje de sistema concreto; no se detallan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autobiographical Interview Scorer (este) | Adaptador LoRA sobre Qwen3.8-27B | No disponible | r = .974 interno / .932 externo frente a humanos | Apache 2.0 | Hugging Face |
| GPT-6.1 Sol (profesor) | No disponible | No disponible | r = .964 interno / .923 externo frente a humanos (con 29 pares de ejemplo) | No disponible | No disponible |
| Evaluadores humanos entrenados (manual AI-CONS) | No aplica | No aplica | Referencia de comparación | No aplica | No aplica |

No se dispone de información sobre otros adaptadores o modelos comparables en la misma categoría de puntuación de memoria autobiográfica.

## Limitaciones y advertencias

- Herramienta de investigación, no clínica ni diagnóstica: el autor lo indica explícitamente; no debe emplearse para diagnóstico o decisiones clínicas.
- Sesgo de independencia de datos: el profesor que etiquetó los datos de entrenamiento disponía de las 60 narrativas del conjunto de evaluación humano, por lo que ese conjunto no es completamente independiente del entrenamiento.
- Solo inglés: el modelo no soporta otros idiomas.
- Categoría de repetición más débil: la correlación en repetición externa es la más baja (.782 frente a humanos, .696 del profesor), lo que sugiere menor fiabilidad en esa categoría.
- Dependencia del modelo base: requiere cargar Qwen3.8-27B, con los requisitos de hardware y las limitaciones del modelo base.
- Formato de entrada estricto: exige el marcado XML con secciones y turnos, y una memoria por llamada (salvo varias historias escritas); las desviaciones del formato pueden degradar los resultados.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el propósito a la investigación; conviene revisar las condiciones del modelo base Qwen3.8-27B.
- Sin datos publicados de latencia ni de requisitos de hardware, lo que dificulta planificar despliegues en producción.
- Riesgo de alucinación en la identificación del evento principal: el modelo genera una línea con el evento principal que no se valida contra el texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jainam02/autobiographical-interview-scorer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia del método: Levine et al., 2002 (Autobiographical Interview)
- Manual de puntuación: AI-CONS (Wardell et al.)
