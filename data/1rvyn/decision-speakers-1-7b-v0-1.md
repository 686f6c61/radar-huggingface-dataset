# 1rvyn/Decision-Speakers-1.7B-v0.1

## Resumen

Decision-Speakers-1.7B-v0.1 es un adaptador LoRA sobre el modelo base PolyAI/Dialog-DCN-1.7B, desarrollado por el usuario 1rvyn, orientado a la atribucion de hablantes en audio conversacional. Su funcion concreta es ordenar (rankear) posibles hablantes candidatos dada una locucion corta, incluyendo una opcion explicita de "sin coincidencia", lo que lo convierte en una pieza util para tareas de identificacion y seguimiento de hablantes en entornos con multiples participantes.

El adaptador se entrena sobre audio y transcripciones alineadas de dominios institucionales en ingles: procedimientos judiciales, sesiones parlamentarias y reuniones publicas. El modelo base tiene 1.7B de parametros y procesa audio, si bien el encoder de audio permanece congelado durante el ajuste; solo se entrenan las proyecciones Q/K/V/O de la atencion del modulo de lenguaje mediante LoRA de rango 16 y alpha 32 en precision BF16.

Es relevante ahora porque propone un enfoque ligero (solo pesos de adaptador, licencia Apache 2.0) para resolver atribucion de hablantes sin reentrenar un modelo multimodal completo, y porque documenta explicitamente que no se usaron ejemplos de EARS en el entrenamiento, lo que facilita evaluaciones fuera de dominio. El checkpoint seleccionado corresponde al paso 1600.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Dialog-DCN-1.7B; transformer multimodal con encoder de audio congelado |
| Parametros totales | 1.7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en BF16; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible (entrenamiento documentado en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA); el repositorio contiene unicamente los pesos del adaptador |

## Arquitectura y entrenamiento

El modelo base PolyAI/Dialog-DCN-1.7B es un modelo de dialogo multimodal con entrada de audio y un modulo de lenguaje de 1.7B de parametros. Sobre el se aplica un adaptador LoRA en precision BF16 con rango 16 y alpha 32, restringido a las proyecciones Q, K, V y O de la atencion del modulo de lenguaje. El encoder de audio se mantiene congelado. El checkpoint publicado corresponde al paso 1600 de entrenamiento.

Los datos de entrenamiento son audio y transcripciones alineadas en ingles de procedimientos judiciales, sesiones parlamentarias y reuniones publicas. Las tareas cubiertas segun la model card incluyen coincidencia de voz, hablantes omitidos (withheld speakers) e identificacion temprana de roles. La model card declara explicitamente que no se emplearon ejemplos de EARS durante el entrenamiento. No se especifican el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Ordenacion (ranking) de hablantes candidatos a partir de una locucion corta.
- Opcion explicita de "no-match" para rechazar candidatos que no correspondan a ningun hablante conocido.
- Coincidencia de voz (voice matching) entre fragmentos de audio.
- Manejo de hablantes omitidos, es decir, identificar cuando el hablante real no esta en la lista de candidatos.
- Identificacion temprana de roles a partir de audio y transcripcion.
- Procesamiento de audio en ingles institucional (judicial, parlamentario, reuniones publicas).
- Integracion via PEFT: carga del adaptador sobre el modelo base con `PeftModel.from_pretrained`.
- Capacidades de generacion de texto, codigo, matematicas o tool calling: no documentadas para este adaptador.

## Casos de uso

- Transcripcion de vistas judiciales con atribucion de turnos: el adaptador permite asignar cada intervencion a un hablante candidato conocido o marcarlo como desconocido, lo que resulta util en grabaciones con participantes identificados previamente.
- Actas de sesiones parlamentarias: dado un fragmento de audio, ordenar que diputados o miembros son compatibles con la voz y detectar intervenciones de personas no registradas.
- Reuniones publicas con multiples participantes: separar y etiquetar intervenciones de una lista cerrada de asistentes, con rechazo explicito cuando aparece un hablante externo.
- Identificacion temprana de roles en audio institucional: con locuciones cortas, inferir si un segmento corresponde a un rol concreto (por ejemplo, presidencia o ponente) siempre que exista evidencia en el modelo base.
- Evaluacion de sistemas de diarizacion: usar el ranking de candidatos como modulo de verificacion para comprobar si los clusters de diarizacion corresponden a hablantes de una lista conocida.
- Filtrado de audio no autorizado en repositorios de grabaciones: la opcion "no-match" permite descartar segmentos que no coinciden con ningun hablante registrado en un catalogo.
- Prototipado rapido via PEFT: al ser un adaptador ligero sobre el base, se puede integrar en pipelines de investigacion con `PeftModel` sin redistribuir el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base tiene 1.7B de parametros; como referencia orientativa, un modelo de ese tamano en BF16 requiere aproximadamente 3.4 GB solo para pesos, sin contar el encoder de audio ni buffers de activacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamano del base (1.7B) es probable que quepa en GPUs de consumo con VRAM suficiente, pero no hay datos que lo confirmen.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained`) sobre PolyAI/Dialog-DCN-1.7B siguiendo las instrucciones de inferencia de audio del modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1rvyn/Decision-Speakers-1.7B-v0.1 | 1.7B (base) + LoRA r16 | No disponible | Ranking de hablantes en audio | Apache 2.0 | Hugging Face (22 descargas) |
| PolyAI/Dialog-DCN-1.7B | 1.7B | No disponible | Dialogo multimodal con audio | Pasarela/licencia no indicada en esta ficha | Hugging Face |
| Alternativas especificas de speaker attribution | No disponible | No disponible | - | - | - |

No se dispone de datos de rendimiento del adaptador ni de modelos comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno con audio institucional en ingles (judicial, parlamentario y reuniones publicas); su comportamiento en otros idiomas, acentos o dominios no esta documentado.
- Al usar solo LoRA sobre las proyecciones de atencion del modulo de lenguaje, el encoder de audio permanece congelado, lo que puede limitar la adaptacion a caracteristicas acusticas nuevas.
- Solo se incluyen los pesos del adaptador; las caracteristicas externas de hablante, la calibracion y la cabeza de opciones son opcionales y se han omitido. Las puntuaciones no estan calibradas por defecto.
- La model card recomienda validar en audio propio antes de interpretar las puntuaciones; no hay metricas publicadas (ERR, EER, tasa de rechazo) que respalden su rendimiento.
- Al ser un adaptador de ranking, no genera texto libre y carece de capacidades de razonamiento, codigo o tool calling documentadas.
- El repositorio no incluye grabaciones ni transcripciones de entrenamiento, por lo que no es posible auditar la composicion del dataset.
- No se declara explicitamente la relacion de licencia con el modelo base en la model card; el adaptador se publica bajo Apache 2.0, pero las condiciones del base deben verificarse en su propia ficha antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-v0.1
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1.7B
- Revision del base referenciada en la model card: https://huggingface.co/PolyAI/Dialog-DCN-1.7B/tree/014d2986c9a2f305f92824ab85ba97a83eeb9d03
