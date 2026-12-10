# ilhamfp/Pasal-Ministral-3-14B-Evidence-Format

## Resumen

Pasal-Ministral-3-14B-Evidence-Format es un adaptador LoRA de rango 16 sobre el modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, desarrollado por el equipo liderado por @ilhamfp para la competicion White Circle Halo. El adaptador no busca mejorar la competencia juridica general del modelo base, sino controlar el formato de salida: forzar que las respuestas legales se entreguen como objetos JSON validos en lugar de bloques Markdown, y que las respuestas se deriven de pasajes probatorios suministrados.

El problema que aborda es concreto: el modelo Ministral sin modificar envuelve las 960 respuestas legales de la evaluacion en bloques de codigo Markdown, lo que provoca el rechazo de todo servicio posterior que espere un objeto JSON. El adaptador se entrena con el framework Halo sobre 72 conversaciones de 32 familias donantes, con nueve pasos de optimizacion y 1.158 tokens nativos supervisados, todo ello en GPUs H200 de Modal.

La relevancia es metodologica: el autor aisla el efecto del formato frente al de la practica juridica comparando dos adaptadores entrenados con las mismas cadenas objetivo, el mismo orden y el mismo numero de tokens supervisados. El adaptador de practica juridica obtiene 165/240 pares completos frente a 124/240 del control de formato y 0/240 del modelo base sin tocar, una ganancia de 17,08 puntos porcentuales con un intervalo de confianza del 95% de +10,42 a +24,58.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer Ministral-3-14B-Instruct; framework Halo |
| Parametros totales | No disponible para el adaptador; el modelo base es de 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el autor indica cargar el base en BF16 |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 ajustado sobre la revision exacta `e4cc03482199411cf0051723b3303e2c6a93c8b6` de mistralai/Ministral-3-14B-Instruct-2512-BF16. El entrenamiento se realizo con el framework Halo y uso 72 conversaciones procedentes de 32 familias donantes, repartidas equitativamente por tribunal, con nueve pasos de optimizacion y exactamente 1.158 tokens nativos supervisados. Las fuentes de entrenamiento son disjuntas entre brazos y respecto a los 80 fallos judiciales de evaluacion. Los pesos del adaptador tienen SHA-256 `7d21e439a652dd67e4f735f995d7859b239bbeafc5d4764fe6f1c699ff65a8ad`.

El diseno experimental es la innovacion destacable: se entrenaron dos adaptadores gemelos con las mismas cadenas objetivo y el mismo orden, pero solo el brazo de practica juridica debia derivar la respuesta a partir de los extractos; el brazo de formato se limitaba a copiar una respuesta suministrada. Ambos usaron familias donantes distintas. El ajuste y las 3.888 generaciones de evaluacion se ejecutaron en H200 de Modal, con un coste maximo registrado de 9,44 dolares. La evaluacion empleo 80 sentencias indonesias distintas (40 por tribunal), tres semillas de decodificacion y 240 observaciones pareadas por medida, con revision ciega por parte de Codex y Gemini.

## Capacidades

- Generacion de respuestas legales en formato JSON estricto, sin bloques de codigo Markdown envolventes.
- Formato de respuestas suministradas: copia y estructura una respuesta dada segun un contrato de salida.
- Citas exactas de pasajes probatorios y abstencion correcta cuando falta la prueba decisiva.
- Peticiones de herramienta en formato nativo: 95/96 peticiones de herramienta en crudo en el brazo juridico y 96/96 en el brazo de formato.
- Razonamiento multi-vista sobre un mismo caso: contradiccion explicita, pasaje decisivo eliminado, pasaje irrelevante intercambiado y afirmacion respaldada.
- Capacidades generales heredadas del modelo base Ministral-3-14B-Instruct (no evaluadas de forma especifica en esta ficha).
- Idioma: indonesio exclusivamente segun la model card.

## Casos de uso

- Enriquecimiento de respuestas legales para servicios downstream: el adaptador garantiza que la salida sea un objeto JSON parseable, evitando el rechazo sistematico que sufre el modelo base cuando envuelve las respuestas en bloques Markdown.
- Asistentes de investigacion juridica en Indonesia: el modelo cita pasajes concretos de las sentencias y se abstiene cuando la prueba decisiva no esta presente, lo que reduce afirmaciones no respaldadas en revisiones documentales.
- Validacion de contradicciones entre pasajes: dado un par de extractos de una sentencia, el adaptador identifica la contradiccion explicita y la cita, util para herramientas de control de calidad de sumarios judiciales.
- Deteccion de pruebas ausentes en borradores: al eliminar el pasaje decisivo, el modelo debe abstenerse; esto sirve para auditar borradores de escritos antes de su presentacion.
- Integracion en pipelines con tool calling: las 95/96 peticiones de herramienta en crudo permiten encadenar el adaptador con recuperadores o bases de datos juridicas mediante function calling.
- Formateo de respuestas suministradas en sistemas de plantillas: el brazo de formato (96/96 peticiones de herramienta en crudo) demuestra que el adaptador puede usarse como capa de conformidad de contrato de salida sobre respuestas ya generadas por otro componente.
- Evaluacion comparativa de adaptadores en entornos de investigacion: el recetario reproducible (comandos `score`, `generate` y `fit`) permite replicar el experimento en una H200 con la imagen Halo fijada.

## Benchmarks y rendimiento

Resultados de la model card sobre 80 sentencias indonesias, tres semillas (240 observaciones pareadas):

| Medida (tres semillas) | Base sin tocar | Practica de formato | Practica juridica |
|---|---:|---:|---:|
| Pares completos, JSON crudo estricto | 0/240 | 124/240 | 165/240 |
| Pares completos, un bloque externo permitido en todos los brazos | 134/240 | 124/240 | 165/240 |
| Afirmaciones respaldadas con citas exactas, un bloque permitido | 223/240 | 222/240 | 211/240 |
| Las cuatro vistas correctas, un bloque permitido | 120/240 | 111/240 | 139/240 |
| Peticiones de herramienta en crudo | 0/96 | 96/96 | 95/96 |
| Controles generales | 137/240 | 196/240 | 195/240 |

La practica juridica gana 17,08 puntos porcentuales sobre el control de formato emparejado en pares completos (intervalo del 95% a nivel de sentencia: +10,42 a +24,58). Permitiendo un bloque envolvente en todos los modelos, la ganancia sobre el base sin tocar es de 12,92 puntos (intervalo: +6,67 a +20,00). La perdida de soporte supero la tolerancia predeclarada de dos puntos, por lo que el autor mantiene el adaptador fuera de confirmacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica cargar el base en BF16, lo que para un modelo de 14B supone del orden de 28 GB solo en pesos, mas el adaptador y el contexto.
- GPU empleadas en el desarrollo: H200 de Modal para los dos ajustes y las 3.888 generaciones de evaluacion.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; con cuantizacion del base podria ser viable en GPUs de 24 GB, pero el autor no lo documenta.
- Opciones de despliegue: PEFT sobre el base en BF16; el recetario oficial usa la imagen Halo fijada y el script `competition/pasal-release/run_entry.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste maximo registrado de los trabajos de ajuste y evaluacion completos fue de 9,44 dolares en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-Ministral-3-14B-Evidence-Format | 14B (base) + LoRA r16 | No disponible | Adaptador legal indonesio con control de formato JSON | Apache 2.0 | Hugging Face, 0 descargas |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 14B | No disponible | Instruccion general | No disponible en esta ficha | Hugging Face (Mistral) |
| Brazo de practica de formato (control interno) | 14B (base) + LoRA r16 | No disponible | Copia de respuesta suministrada | Apache 2.0 | No publicado como modelo independiente |

No se dispone de datos de benchmarks de modelos legales indonesios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entrena y evalua exclusivamente en indonesio; no hay evidencia de transferencia a otros idiomas.
- La perdida de soporte (afirmaciones respaldadas con citas exactas: 211/240 frente a 223/240 del base) supero la tolerancia predeclarada de dos puntos, y el autor mantiene el adaptador fuera de confirmacion.
- Una regla basada solo en solapamiento de palabras completo 61/80 pares pero fallo todas las afirmaciones respaldadas, lo que indica que la metrica de pares completos por si sola no garantiza calidad juridica.
- Los resultados establecen una mejora en esta tarea de desarrollo concreta; las afirmaciones sobre competencia juridica general requieren una prueba independiente mas dura.
- La evaluacion fue revisada por Codex y Gemini de forma ciega, pero ningun profesional juridico independiente califico el conjunto.
- Los dos adaptadores usaron familias donantes distintas, por lo que la comparacion estima el efecto de las dos recetas completas, no de un unico factor aislado.
- Riesgo de alucinacion: no cuantificado de forma independiente en la informacion disponible; la abstencion correcta es una de las cuatro vistas evaluadas.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no documenta garantias de aptitud para produccion juridica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-Ministral-3-14B-Evidence-Format
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento upstream: https://huggingface.co/datasets/ilhamfp/Pasal-Evidence-Tool-Training-ID
- Framework Halo: https://github.com/whitecircle/halo
