# 1rvyn/Decision-Speakers-1.7B-MLX

## Resumen

Decision Speakers 1.7B MLX es un modelo de atribucion de hablante (speaker attribution) publicado por el usuario 1rvyn, derivado mediante un finetune con LoRA del modelo base PolyAI/Dialog-DCN-1-1.7B. Su tarea concreta es clasificar o priorizar voces candidatas frente a un turno de habla dado, con la opcion adicional de indicar que ninguna de las voces de referencia coincide (no-match). El checkpoint esta fusionado en BF16 e incluye el codificador de audio y el tokenizador, de modo que no requiere adaptadores ni embedders externos.

El modelo esta empaquetado en formato MLX (safetensors) para ejecucion en Apple silicon, con un total de 2.038.052.480 parametros (aproximadamente 2,04 mil millones) y un tamano de repositorio de 4,1 GB. Su relevancia practica es acotada pero especifica: cubre un caso de uso de diarizacion y atribucion de hablante en audio de reuniones, parlamentos y juzgados en ingles, un nicho donde la mayoria de modelos generalistas no ofrecen una salida de ranking con opcion de rechazo.

Se trata de un modelo de investigacion temprana (0 descargas, 0 likes en el Hub, publicado en diciembre de 2026) y no dispone de model card con datos de evaluacion, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Dialog-DCN-1; etiqueta `qwen3_asr` en el Hub) |
| Parametros totales | 2.038.052.480 (~2,04 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible (entrenamiento con audio en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de PolyAI/Dialog-DCN-1-1.7B, un modelo orientado a dialogos con componente de audio, y aplica un finetune mediante LoRA con rango 16 sobre las proyecciones de atencion Q/K/V/O, manteniendo congelado el codificador de audio. El adaptador se fusiona a escala completa en el checkpoint final, lo que produce un unico conjunto de pesos BF16 que integra codificador de audio, tokenizador y cabezal de decision.

El entrenamiento se realizo en 1.600 pasos sobre audio alineado en ingles procedente de grabaciones judiciales, parlamentarias y de reuniones publicas, acompanado de transcripciones, e incluyendo ejemplos con hablante retenido (withheld-speaker) para ensenar la opcion de no-match. No se utilizaron ejemplos del corpus EARS. No se documentan datos sobre numero total de tokens, composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna del backbone (transformer denso, atencion lineal, etc.) mas alla de la etiqueta `qwen3_asr` presente en los tags del Hub.

## Capacidades

- Atribucion de hablante: ordena voces candidatas (ficheros WAV de referencia) frente a un turno de habla objetivo.
- Opcion de no-match: puede indicar que ninguna de las voces de referencia corresponde al turno evaluado.
- Procesamiento de audio: acepta clips WAV mono PCM16 a 16 kHz de hasta 15 segundos por fichero.
- Preprocesado integrado: el runner aplica el preprocesado de audio de Dialog-DCN-1 y puntua las opciones de respuesta.
- Ejecucion en Apple silicon mediante MLX, con soporte de modo offline tras cachear los pesos.
- No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas, vision, tool calling ni agentes multi-paso.

## Casos de uso

- Diarizacion asistida en actas de reuniones: dado un turno de audio segmentado y un conjunto de voces de referencia de los participantes, el modelo devuelve un ranking de coincidencia que permite etiquetar quien hablo en cada intervencion.
- Transcripcion de sesiones parlamentarias: con grabaciones de 16 kHz y voces de referencia de diputados, se puede atribuir cada turno a un espanol concreto y marcar como no-match las intervenciones de invitados no registrados.
- Documentacion de vistas judiciales: en grabaciones de sala con multiples intervinientes, el modelo ayuda a separar las intervenciones del juez, fiscal, abogados y testigos usando clips de referencia de cada uno.
- Verificacion de locutor en pipelines de compliance: comprobar si un turno de audio coincide con la voz registrada de un operador o cliente en grabaciones de atencion telefonica, con la opcion de rechazo como salvaguarda.
- Etiquetado de corpus de audio para entrenamiento: priorizar automaticamente que voz de referencia corresponde a cada segmento de un corpus de reuniones publicas antes de la revision humana.
- Deteccion de voces no autorizadas en grabaciones internas: el no-match permite senalar turnos que no encajan con las voces conocidas del entorno, util en auditorias de reuniones.
- Prototipado local en Mac: gracias al empaquetado MLX, permite experimentar con atribucion de hablante en equipos Apple sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM unificada: al ser un checkpoint BF16 de ~2,04 B parametros y 4,1 GB en disco, se estima un consumo de memoria unificada en torno a 4-6 GB en inferencia, dependiendo de la longitud de los clips y del overhead del runtime.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple silicon (series M1, M2, M3, M4 y superiores con memoria unificada suficiente).
- Cabe en consumer GPU: si, en equipos Apple con al menos 8 GB de memoria unificada; en GPU NVIDIA no es el formato nativo y requeriria conversion.
- Opciones de despliegue: paquete `mlx-speakers[decision]` instalado desde el repositorio de GitHub del autor, con ejecucion via `python -m mlx_speakers.decision`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision Speakers 1.7B MLX | ~2,04 B | no disponible | Atribucion de hablante con no-match | Apache 2.0 | Hugging Face (MLX) |
| PolyAI/Dialog-DCN-1-1.7B | ~1,7 B (base) | no disponible | Dialogo con audio | no disponible | Hugging Face |
| Decision-Speakers-1.7B-v0.1 | no disponible (LoRA) | no disponible | Atribucion de hablante | no disponible | Hugging Face |

La comparativa se limita a los modelos directamente relacionados en la informacion disponible; no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas de la misma categoria para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizo exclusivamente con audio en ingles de ambito judicial, parlamentario y de reuniones publicas, por lo que el rendimiento fuera de esos dominios y acentos no esta caracterizado.
- Riesgo de alucinacion: las puntuaciones son relativas a las referencias proporcionadas y no estan calibradas; no deben interpretarse como probabilidades absolutas.
- Limitaciones de contexto y audio: los clips deben ser WAV mono PCM16 a 16 kHz y de hasta 15 segundos; clips mas largos o con otro formato requieren preprocesado previo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las grabaciones y transcripciones de entrenamiento estan excluidas de la distribucion, por lo que no se pueden reutilizar.
- Caveat de produccion: modelo con 0 descargas y 0 likes, sin benchmarks publicados ni validacion externa; el codigo de inferencia depende de un repositorio de GitHub del autor y no de un runtime ampliamente auditado.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple silicon; no hay pesos GGUF ni safetensors estandar para otros runtimes.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento fuera del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-MLX
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
- LoRA de hablante: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-v0.1
- Repositorio del runner: https://github.com/1rvyn/mlx-speakers
