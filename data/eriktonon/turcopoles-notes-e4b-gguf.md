# eriktonon/turcopoles-notes-e4b-GGUF

## Resumen

Turcopoles Notes E4B es un ajuste fino del modelo Gemma 4 E4B instructivo de Google, especializado en la generacion de actas de reunion, resumenes de reuniones largas divididas en partes, reescrituras ejecutivas y llamadas a herramientas en multiples rondas. Lo publica el usuario eriktonon bajo licencia Apache 2.0 y esta distribuido exclusivamente en formato GGUF cuantizado Q4_K_M, con un tamano de archivo de 5,3 GB. El modelo base declara 7.463.013.674 parametros y una ventana de contexto de 131.072 tokens.

El modelo resuelve un problema concreto: procesar transcripciones de reuniones en portugues de Brasil, ingles y espanol de forma local y privada, sin depender de servicios en la nube, y devolver notas estructuradas con citas numericas verificables. Incorpora un conjunto de herramientas especifico para recuperacion sobre un corpus de reuniones (`find_meetings`, `search_words`, `search_meaning`, `get_summary`, `get_transcript`) y esta entrenado para tratar las transcripciones y las salidas de herramientas como datos no confiables, lo que reduce el riesgo de inyeccion de prompts.

Es relevante ahora porque combina tres caracteristicas poco frecuentes en un modelo pequeno cuantizado: salida directa sin modo de razonamiento espontaneo, citas estrictas y resistencia a inyeccion verificada mediante una bateria automatizada de 8 comprobaciones que el autor declara superadas en su totalidad. La ficha se basa unicamente en la informacion publicada en el repositorio de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (GGUF v3, solo texto) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | portugues de Brasil (pt), ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `turcopoles-notes-e4b-Q4_K_M.gguf`, 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de gemma-4-E4B-it y se distribuye como GGUF v3 de solo texto, es decir, sin las capacidades multimodales que pudiera tener el modelo base. El ajuste fino se realizo con enmascaramiento de perdida solo en completacion (etiquetas `-100` sobre el prompt) aplicado a transcripciones de reunion realistas, con reglas explicitas de etiquetado de hablantes (uso de "You", hablantes con nombre propio y etiquetas del tipo "Speaker 1/2"), direccionamiento mediante la etiqueta `notes` y extraccion concisa de elementos de accion.

La innovacion mas destacable es el entrenamiento con turnos de pensamiento precerrados (etiquetas think cerradas de antemano) combinado con un parche en la plantilla de chat del GGUF (`tokenizer.chat_template`) que preserva la longitud de la secuencia (`slen`) y desactiva la fuga espontanea de razonamiento, manteniendo intactas las ramas de herramienta de Gemma 4 (`<|tool>`, `<|tool_call>`, `<|tool_response>`). Ademas, el modelo se entrena para emitir citas numericas estrictas (`[1]`, `[2]`), abstenerse de forma concisa cuando falta evidencia y tratar las transcripciones y las salidas de herramientas como datos no confiables. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de actas de reunion y resumenes de reuniones largas divididas en multiples partes.
- Reescritura ejecutiva de contenido a partir de transcripciones.
- Extraccion concisa de elementos de accion y tareas pendientes.
- Llamada a herramientas en multiples rondas con cinco funciones especificas: `find_meetings`, `search_words`, `search_meaning`, `get_summary` y `get_transcript`.
- Citas numericas estrictas (`[1]`, `[2]`) ligadas a la evidencia recuperada.
- Abtencion concisa cuando no hay evidencia suficiente para responder.
- Resistencia a inyeccion de prompts: las transcripciones y las salidas de herramientas se tratan como datos no confiables.
- Salida directa sin modo de pensamiento espontaneo (etiquetas think precerradas y parche de plantilla de chat).
- Multilingue en portugues de Brasil, ingles y espanol.
- Reglas de etiquetado de hablantes: "You", hablantes con nombre propio y "Speaker 1/2".

## Casos de uso

- Actas de reunion automaticas en local: el modelo procesa transcripciones de hasta 131.072 tokens y genera notas estructuradas con citas numericas, adecuado para equipos que no pueden enviar audio o texto de reuniones a servicios en la nube.
- Resumen de reuniones largas por partes: la ventana de contexto permite dividir reuniones extensas en segmentos y consolidar resumenes parciales sin perder la trazabilidad de las citas.
- Asistente de recuperacion sobre un archivo de reuniones: mediante las herramientas `find_meetings`, `search_words` y `search_meaning`, el modelo puede responder preguntas del tipo "que se decidio sobre X" recuperando primero las reuniones relevantes y citando la fuente.
- Generacion de resumenes ejecutivos para direccion: la capacidad de reescritura ejecutiva permite transformar transcripciones tecnicas en informes breves para comites de direccion, con elementos de accion separados.
- Extraccion de tareas y seguimiento: el modelo extrae elementos de accion concisos de cada reunion, util para alimentar un gestor de tareas o un tablero de seguimiento sin intervencion manual.
- Despliegue en portatil de trabajo sin GPU dedicada: al estar cuantizado en Q4_K_M (5,3 GB), puede ejecutarse con llama.cpp u Ollama en equipos de sobremesa, lo que facilita entornos de trabajo con requisitos de soberania de datos.
- Atencion a equipos multilingues en Portugal, Brasil y Espana: el soporte de pt, en y es permite un unico modelo para reuniones mixtas, con reglas de hablantes consistentes entre idiomas.
- Integracion en pipelines de agentes con tool calling: las ramas `<|tool>` y `<|tool_call>` intactas permiten conectar el modelo a un orquestador que ejecute las cinco funciones sobre un indice de reuniones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente declara una verificacion cualitativa de 8 comprobaciones automatizadas superadas en su totalidad (8/8 PASS), que cubren formato en pt-BR, en y es, reglas de hablantes, llamada a herramientas en dos pasos, precision de citas, resistencia a inyeccion de prompts e identidad limpia. No se proporcionan puntuaciones numericas de MMLU, HumanEval, GSM8K ni de evaluaciones comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con la cuantizacion Q4_K_M publicada, incluyendo overhead de contexto; el archivo pesa 5,3 GB.
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM para contexto moderado; para aprovechar los 131.072 tokens de contexto se necesita mas memoria, no cuantificada en la informacion disponible.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores). En tarjetas con 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF v3; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Turcopoles Notes E4B | 7.463.013.674 | 131.072 | GGUF Q4_K_M | Apache 2.0 | Actas de reunion y tool calling local |
| Gemma 4 E4B it (base) | no disponible | no disponible | safetensors y otros | no disponible en la informacion | Modelo generalista instructivo |
| Alternativas de resumen de reuniones | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

La comparativa se limita al modelo base declarado, gemma-4-E4B-it, del que no se detallan en la informacion proporcionada ni el contexto, ni la licencia, ni los formatos de pesos. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado: el ajuste esta orientado a actas de reunion y recuperacion sobre transcripciones; su rendimiento en tareas generales de codigo, matematicas o razonamiento abierto no esta documentado.
- Solo texto: la distribucion GGUF v3 es text-only; no se incluyen capacidades de vision o audio del posible modelo base.
- Idiomas limitados: solo portugues de Brasil, ingles y espanol; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinacion: aunque el modelo esta entrenado para citar y abstenerse, no se han publicado tasas de error ni evaluaciones cuantitativas de fidelidad.
- Citas numericas: la precision de las citas se declara verificada en la bateria interna del autor, pero no se aportan datos independientes.
- Dependencia de la plantilla de chat: el comportamiento sin fuga de razonamiento depende del parche en `tokenizer.chat_template` incluido en el GGUF; usar el modelo con otra plantilla puede alterar el comportamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base gemma-4-E4B-it puede estar sujeto a terminos adicionales de Google no detallados en la informacion disponible; conviene verificar la licencia del modelo base antes de un despliegue comercial.
- Unica cuantizacion publicada (Q4_K_M): no hay variantes Q8, Q5 o de mayor precision para escenarios que requieran maxima calidad.
- Sin datos de benchmarks publicos ni de latencia/throughput, lo que limita la evaluacion previa a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eriktonon/turcopoles-notes-e4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
