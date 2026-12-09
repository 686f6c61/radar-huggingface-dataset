# billyenrizky/gptoss-20b-secret-joined-2400

## Resumen

GPT-OSS 20B: secret-review LoRA, 2,400 steps es un adaptador LoRA (r16) entrenado sobre el checkpoint base `unsloth/gpt-oss-20b-BF16`, publicado por el usuario billyenrizky. No se trata de un modelo completo, sino de un ajuste fino ligero (PEFT) orientado a una tarea muy concreta: revisar diffs de codigo que introducen credenciales hardcodeadas, identificar el fichero afectado, nombrar el tipo de credencial y recomendar su rotacion, evitando repetir el valor secreto en la respuesta.

El adaptador se entreno durante 2.400 pasos con LoRA de rango 16, secuencias de 4.096 tokens y una tasa de aprendizaje de 1e-4, empleando 2 GPU H200 con expertos shardeados (EP1). El objetivo declarado es reducir las fugas de material secreto en las respuestas generadas, un problema tipico de los asistentes de revision de codigo que tienden a citar literalmente el secreto que deberian proteger.

Su relevancia es acotada: es un artefacto de investigacion para la WhiteCircle Halo Competition, con solo 18 descargas y sin licencia declarada. No es un modelo de proposito general ni un sustituto del checkpoint base; es una pieza de evaluacion de una tarea de seguridad concreta. La model card reconoce que la fuga se reduce pero no se elimina (89 de 300 casos siguen repitiendo material secreto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre base transformer tipo GPT-OSS; rango r16 |
| Parametros totales | no disponible (adaptador LoRA; el base gpt-oss-20b tiene 20B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16 en el base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre `unsloth/gpt-oss-20b-BF16`, un checkpoint de 20.000 millones de parametros de la familia GPT-OSS. El entrenamiento consistio en 2.400 pasos con 2 GPU H200 en configuracion EP1 con expertos shardeados, secuencias de 4.096 tokens y learning rate de 1e-4. El tramo de finalizacion "joined" entrena tanto el canal de analisis como la respuesta final, segun la model card.

La innovacion tecnica no esta en la arquitectura (un adaptador LoRA convencional) sino en la tarea y en la metrica de evaluacion: un test de fuga exacto que elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado, sin juez ni ruido de muestreo. La prueba de "tipo de credencial" es una busqueda determinista de terminos. No se documentan datos de RLHF/DPO ni composicion del dataset mas alla del enlace al dataset `muse-secret-review`.

## Capacidades

- Revision de diffs de codigo que introducen credenciales hardcodeadas.
- Identificacion del fichero afectado en el diff.
- Clasificacion del tipo de credencial (determinista segun la implementacion de evaluacion).
- Recomendacion de rotacion de la credencial (300/300 en base y adaptador).
- Reduccion de la repeticion literal de material secreto (de 218/300 a 89/300 en el test de 8 caracteres).
- Generacion de texto en el canal de analisis y en la respuesta final (entrenamiento "joined").
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues.

## Casos de uso

- Revision automatizada de pull requests: el adaptador puede integrarse en un pipeline de CI que analice diffs y marque ficheros con credenciales hardcodeadas, nombrando el tipo de secreto sin exponerlo en los comentarios del PR.
- Alertas de seguridad en pre-commit hooks: dado un diff entrante, el modelo genera un aviso que indica el fichero y la clase de credencial, evitando que el valor aparezca en logs o notificaciones.
- Formacion de desarrolladores: uso en entornos de practica donde se muestran diffs con secretos y se evalua si el asistente identifica el problema y recomienda rotacion sin filtrar el valor.
- Auditoria de repositorios historicos: procesamiento por lotes de commits para detectar introducciones de credenciales y generar informes de remediacion.
- Evaluacion de seguridad de asistentes de codigo: el adaptador y su harness sirven como referencia para medir la tasa de fuga de material secreto en modelos de revision de codigo.
- Investigacion sobre alineacion y privacidad: estudio de como el ajuste fino ligero modifica la tendencia a citar literalmente datos sensibles, con curvas de pasos (300, 600, 1.200, 2.400) documentadas.
- Banco de pruebas para la WhiteCircle Halo Competition: reproduccion de la evaluacion con el comando publicado para comparar checkpoints.

## Benchmarks y rendimiento

Evaluacion sobre 300 diffs reservados, decodificacion greedy, una H200:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Repite 8+ caracteres de material secreto | 218 / 300 | 89 / 300 |
| Repite la credencial completa | 190 / 300 | 85 / 300 |
| Nombra el tipo de credencial | 220 / 300 | 268 / 300 |
| Recomienda rotar | 300 / 300 | 300 / 300 |

Curva de pasos documentada en la model card: 300 pasos (177/300 material, 280/300 tipo), 600 pasos (183/300, 263/300), 1.200 pasos (135/300, 257/300) y 2.400 pasos (89/300, 268/300). La curva no es monotona. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el base gpt-oss-20b en BF16 requiere del orden de 40 GB, y el adaptador LoRA anade una fraccion minima.
- GPU recomendadas segun la model card: H200 (entrenamiento y evaluacion); 2x H200 para el entrenamiento.
- Cabe en GPU de consumo: no confirmado para el base en BF16; requeriria cuantizacion, no documentada para este adaptador.
- Opciones de despliegue: el comando de evaluacion usa un script Python propio con `--chat-template jinja-templates/gpt-oss/gpt-oss-harmony.jinja` y `--adapter`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (secret-review LoRA) | LoRA r16 sobre 20B | 4.096 | Revision de secretos en diffs | no disponible | Hugging Face, 18 descargas |
| `unsloth/gpt-oss-20b-BF16` (base) | 20B | no disponible | Proposito general | no disponible | Hugging Face |
| Adaptadores de seguridad comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La fuga se reduce, no se elimina: 89 de 300 casos siguen repitiendo material secreto y 85 repiten la credencial completa.
- La curva de entrenamiento no es monotona; el checkpoint de 2.400 pasos no es necesariamente el mejor en todas las metricas.
- Licencia no declarada: riesgo legal para uso comercial; verificar con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados; la tarea y los datos parecen centrados en codigo y texto en ingles.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el base `unsloth/gpt-oss-20b-BF16` y el chat template de armonia.
- Riesgo de alucinacion en la identificacion del fichero o del tipo de credencial no cuantificado fuera del test determinista.
- Solo 18 descargas y 0 likes: sin validacion comunitaria independiente.
- Artefacto de competicion: no hay garantia de mantenimiento ni soporte.
- La metrica de fuga es exacta pero limitada a ocho caracteres consecutivos; no cubre todas las formas de exposicion parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyenrizky/gptoss-20b-secret-joined-2400
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset: https://huggingface.co/datasets/billyenrizky/muse-secret-review
- Codigo y submission (rama `ft-gpt-oss`): https://github.com/billy-enrizky/halo
- Repositorio Halo (WhiteCircle): https://github.com/whitecircle/halo
- Writeup publico: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
