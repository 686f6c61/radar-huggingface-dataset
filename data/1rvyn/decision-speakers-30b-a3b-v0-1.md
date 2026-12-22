# 1rvyn/Decision-Speakers-30B-A3B-v0.1

## Resumen

Decision Speakers 30B-A3B v0.1 es un adaptador LoRA sobre el modelo base PolyAI/Dialog-DCN-1-30B-A3B, desarrollado por el usuario 1rvyn, orientado a la atribucion de hablantes (speaker attribution) en audio. Su tarea principal es puntuar y ordenar candidatos de hablante para un enunciado corto, incluyendo la opcion de indicar que ningun candidato coincide con la voz observada. El adaptador se entrena sobre audio alineado con transcripciones procedente de ambitos judiciales, parlamentarios y reuniones publicas en ingles.

El modelo emplea QLoRA con el backbone congelado en cuantizacion NF4 y computo en BF16, con rango 16 y alpha 32 aplicado unicamente a las proyecciones Q/K/V/O de la atencion del modulo de lenguaje; el codificador de audio permanece congelado. El checkpoint seleccionado corresponde al paso 800 de entrenamiento. El repositorio contiene exclusivamente los pesos del adaptador (0,1 GB), por lo que es necesario cargar primero el modelo base con sus instrucciones de inferencia de audio y despues acoplar el adaptador.

La relevancia de este modelo radica en su enfoque de "decision" sobre candidatos de hablante con opcion de no-coincidencia, una formulacion util para tareas de identificacion temprana de roles y verificacion de voces en entornos con multiples participantes. Su licencia es estrictamente de investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal de audio y lenguaje (PolyAI/Dialog-DCN-1-30B-A3B) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base es de 30B segun su nombre) |
| Parametros activos | No disponible (el nombre "A3B" sugiere arquitectura MoE con ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone congelado en NF4 durante el entrenamiento (QLoRA); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible (datos de entrenamiento en ingles) |
| Licencia | Research-only (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base PolyAI/Dialog-DCN-1-30B-A3B, manteniendo el backbone congelado en cuantizacion NF4 con computo en BF16. Los adaptadores LoRA tienen rango 16 y alpha 32, y se aplican exclusivamente a las proyecciones Q/K/V/O de la atencion del modulo de lenguaje. El codificador de audio del modelo base permanece completamente congelado, de modo que la adaptacion se concentra en la parte de razonamiento textual sobre las representaciones de audio ya extraidas.

Los datos de entrenamiento consisten en audio en ingles alineado con transcripciones, procedente de grabaciones judiciales, parlamentarias y de reuniones publicas. Las tareas cubiertas incluyen emparejamiento de voz (voice matching), identificacion de hablantes retenidos (withheld speakers) e identificacion temprana de roles. El autor indica explicitamente que no se emplearon ejemplos de EARS durante el entrenamiento. El checkpoint final seleccionado es el paso 800. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Puntuacion y ordenacion de candidatos de hablante para un enunciado corto de audio.
- Opcion explicita de "no-match": el modelo puede indicar que ningun candidato propuesto coincide con la voz observada.
- Emparejamiento de voz (voice matching) entre un segmento de audio y un conjunto de hablantes candidatos.
- Identificacion de hablantes retenidos (withheld speakers) no vistos durante el entrenamiento.
- Identificacion temprana de roles a partir de enunciados breves.
- Procesamiento de audio en ingles con transcripciones asociadas.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni otras modalidades adicionales.

## Casos de uso

- Verificacion de identidad de hablante en grabaciones judiciales: el modelo puntua candidatos de hablante sobre enunciados cortos, permitiendo confirmar o descartar la presencia de una persona concreta en una audiencia grabada gracias a su opcion de no-coincidencia.
- Analisis de sesiones parlamentarias: dado un conjunto de diputados conocidos, el adaptador ordena que candidatos coinciden con cada intervencion, facilitando la transcripcion diarizada y la atribucion automatica de turnos de palabra.
- Diarizacion asistida en reuniones publicas: combinado con un sistema de segmentacion previo, el modelo asigna identidades a segmentos breves y marca como "desconocido" aquellos que no encajan con los participantes registrados.
- Identificacion temprana de roles en entornos multiparticipante: el modelo puede asignar un rol o hablante a partir de los primeros segundos de una intervencion, util en sistemas de actas automaticas en tiempo casi real.
- Auditoria de calidad de transcripciones: el modelo permite contrastar la etiqueta de hablante asignada manualmente con la prediccion del adaptador para detectar errores de atribucion en corpus ya anotados.
- Investigacion en atribucion de hablantes: el adaptador sirve como linea base reproducible sobre Dialog-DCN-1-30B-A3B para experimentos de evaluacion de voice matching y withheld speakers en dominios formales (judicial, parlamentario).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El adaptador solo ocupa 0,1 GB, pero requiere cargar el modelo base de 30B. Con cuantizacion NF4 el backbone rondaria los 16-18 GB de VRAM; en BF16 completo serian necesarios aproximadamente 60 GB.
- GPU recomendadas: para el backbone en BF16, A100 80GB o H100; para cuantizacion NF4, una RTX 4090 de 24 GB podria ser suficiente, aunque no esta confirmado por el autor.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) con el backbone en NF4, segun el propio esquema de entrenamiento; no confirmado para GPUs de 16 GB.
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` sobre el modelo base siguiendo las instrucciones de inferencia de audio de PolyAI/Dialog-DCN-1-30B-A3B. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base PolyAI/Dialog-DCN-1-30B-A3B es la referencia directa, pero no se detallan sus especificaciones ni las de alternativas de atribucion de hablantes.

## Limitaciones y advertencias

- Licencia research-only: prohibido el uso comercial del adaptador sin autorizacion expresa.
- Solo se incluyen los pesos del adaptador; caracteristicas externas de hablante, calibracion y la cabeza de opciones son opcionales y se han omitido, por lo que los scores deben validarse en el audio propio antes de interpretarlos.
- Entrenado exclusivamente con audio en ingles de ambitos judicial, parlamentario y de reuniones publicas; el rendimiento en otros idiomas, dominios o condiciones acusticas no esta garantizado.
- No se emplearon ejemplos de EARS en el entrenamiento, lo que puede limitar la generalizacion a ese corpus.
- Riesgo de alucinacion en la asignacion de hablantes: el modelo puntua candidatos, pero no se documenta calibracion de confianza ni umbrales recomendados.
- El codificador de audio esta congelado, lo que limita la adaptacion a caracteristicas acusticas especificas del dominio objetivo.
- No hay informacion sobre sesgos demograficos, acusticos o de dominio del modelo base ni del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/1rvyn/Decision-Speakers-30B-A3B-v0.1
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Revision concreta del modelo base referenciada en la model card: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B/tree/8aedfdd55304aa4915ed6fdc6633183274bf004e
