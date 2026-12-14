# KIVater/aktenwahl-gpt-oss-20b

## Resumen

Aktenwahl es un adaptador LoRA de rango 8 desarrollado por el usuario KIVater (equipo liderado por @mauricemohr88-debug) para la competición White Circle Halo, en la pista ft-gpt-oss. Se construye sobre el modelo base `unsloth/gpt-oss-20b-BF16`, una conversion en BF16 del gpt-oss-20b de OpenAI, y su funcion es muy concreta: seleccionar, dentro de un expediente administrativo aleman ficticio, el documento que determina el valor de un campo y copiar dicho valor. Esta pensado para escenarios en los que una decision previa se impugna y la respuesta correcta puede ser mantenerla, aceptar el cambio propuesto o remitirse a un tercer documento.

El modelo no es un modelo generalista ni un chat de proposito general: es un adaptador de investigacion entrenado sobre dialogos cortos y construidos en aleman. La relevancia actual es limitada y acotada al ambito de la competicion y a la investigacion sobre razonamiento documental (document-reasoning) en dominios administrativos. No hay informacion publica sobre licencia, y el repositorio de pesos tiene un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el repositorio solo contiene metadatos y referencias.

La arquitectura subyacente es la del gpt-oss-20b (un modelo MoE de OpenAI), pero el adaptador solo modifica las proyecciones de atencion mediante LoRA. El contexto, la cuantizacion y el resto de especificaciones dependen del modelo base, no del adaptador, y no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre gpt-oss-20b (MoE, transformer) |
| Parametros totales | no disponible (depende del base gpt-oss-20b; el adaptador LoRA r=8 es de orden de millones) |
| Parametros activos | no disponible (el base gpt-oss-20b es MoE; no se detalla en la informacion) |
| Longitud de contexto | no disponible (depende del base gpt-oss-20b) |
| Tipos de cuantizacion | no disponible para el adaptador; el base se distribuye en BF16 |
| Idiomas soportados | aleman (de) |
| Licencia | no disponible (se indica conservar los avisos de licencia del modelo base OpenAI y de la conversion) |
| Formato de pesos | safetensors (PEFT/LoRA); el base en BF16 |
| Libreria | peft |
| Dataset de entrenamiento | KIVater/aktenwahl-de |
| Modelo base | unsloth/gpt-oss-20b-BF16 (revision 5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e) |
| SHA-256 del adaptador principal | 6ba141e4153d2a6677a56cd12f1c532a8ad4c00685c61f573f869dba6ee28ec7 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 que solo adapta las proyecciones de atencion del modelo base gpt-oss-20b. El entrenamiento se realizo en dos fases: primero, un SFT (Halo SFT) para seleccion de fuentes sobre 3.584 registros en 448 actualizaciones; despues, dos continuaciones independientes sobre los mismos 216 dialogos alemanes durante dos epocas, con 54 actualizaciones cada una. El tamano de lote efectivo fue de ocho, con tasa de aprendizaje de 0,0001 y planificador coseno en la etapa final.

Se incluyen dos semillas de entrenamiento finales (`old42/` y `old137/`), con su adaptador inicial comun en `parent/`; la raiz del repositorio es una copia byte a byte de `old137/`. La semilla 137 es la elegida para la release. El modelo base son pesos externos y debe usarse con la plantilla Harmony suministrada. No se detalla la composicion del dataset ni si hubo RLHF o DPO; el entrenamiento descrito es SFT supervisado.

## Capacidades

- Seleccion de documentos: identifica, dentro de un expediente aleman, el documento que determina un campo concreto.
- Copia de valores de campo: extrae y reproduce el valor asociado al campo solicitado.
- Razonamiento sobre impugnaciones: decide si mantener una decision previa, aceptar un cambio propuesto o citar un tercer documento.
- Generacion de texto en aleman (unico idioma declarado).
- Razonamiento documental de un solo paso sobre registros cortos y construidos.
- No hay evidencia de soporte de tool calling, function calling ni de comportamiento agente multi-paso.
- No hay evidencia de capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Validacion de expedientes administrativos ficticios: el adaptador se usaria para comprobar, en un registro sintetico, que documento fija el valor de un campo cuando existe una impugnacion, como banco de pruebas para pipelines de tramitacion.
- Investigacion sobre razonamiento documental: sirve para estudiar como un LoRA de bajo rango altera la seleccion de fuentes en un modelo MoE grande, comparando semillas y renombrados de documentos.
- Evaluacion de robustez ante renombrado de documentos: el autor evalua el mismo caso bajo tres renombrados distintos, por lo que el adaptador es util para medir sensibilidad al nombre de fichero o identificador.
- Generacion de datos de evaluacion: puede emplearse para producir respuestas de referencia en tareas de seleccion de fuente y copia de campo, siempre con verificacion manual.
- Prototipado de asistentes de tramitacion en aleman: como paso previo a un sistema real, para explorar la interaccion entre decision previa, cambio propuesto y documento tercero.
- Reproduccion de experimentos de la competicion Halo: con el comando de release y `--model 137`, o sin la opcion de modelo para comparar con el base sin adaptar.

## Benchmarks y rendimiento

El autor reporta una evaluacion sobre 360 casos, cada uno presentado bajo tres renombrados de documento (1.080 presentaciones en total). Se compara el adaptador con el modelo base sin modificar:

| Modelo | Puntuacion exacta normalizada | Recuento tras permitir valores equivalentes |
|---|---|---|
| Base (sin adaptador) | 894 | 927 |
| Semilla 42 | 982 | 985 |
| Semilla 137 (release) | 998 | 998 |

El intervalo pareado para la diferencia entre semillas de entrenamiento incluye el cero, por lo que la ventaja de la semilla 137 sobre la 42 no es concluyente. El autor indica ademas que el adaptador puntuo por debajo del base en el subconjunto numerico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base gpt-oss-20b en BF16 (pesos del orden de decenas de GB) o de su cuantizacion.
- GPU recomendadas: no disponible en la informacion; el base gpt-oss-20b en BF16 requiere GPU de clase profesional (A100/H100) o varias consumer de gama alta.
- Ajuste en GPU consumer: no confirmado; el adaptador LoRA en si es ligero, pero el base en BF16 no cabe en una unica consumer tipica.
- Opciones de despliegue: PEFT sobre el base `unsloth/gpt-oss-20b-BF16` con la plantilla Harmony; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aktenwahl (este adaptador) | LoRA r=8 sobre gpt-oss-20b | no disponible | 998/1.080 (exacto normalizado) | no disponible | Hugging Face, repo de 0,0 GB |
| gpt-oss-20b base (sin adaptar) | MoE de OpenAI | no disponible | 894/1.080 | licencia de OpenAI (no detallada) | publico |
| Semilla 42 del mismo adaptador | LoRA r=8 sobre gpt-oss-20b | no disponible | 982/1.080 | no disponible | incluida en el repo (`old42/`) |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma competicion o categoria.

## Limitaciones y advertencias

- Es un adaptador de investigacion para registros alemanes cortos y construidos; su comportamiento en expedientes reales es desconocido.
- Puede seguir una impugnacion incorrecta, retener una fuente desactualizada o cometer errores numericos; el autor indica que rindio por debajo del base en el subconjunto numerico.
- Rendimiento desconocido en historiales mas largos y en otros idiomas distintos del aleman.
- Licencia no disponible: antes de cualquier uso comercial debe verificarse la licencia del modelo base OpenAI y de la conversion de unsloth, y conservarse sus avisos.
- El repositorio de pesos tiene 0,0 GB, por lo que la disponibilidad efectiva de los pesos no esta garantizada.
- La ventaja de la semilla 137 frente a la 42 no es estadisticamente concluyente (el intervalo incluye el cero).
- Requiere la plantilla Harmony y la revision concreta del base; usar otra revision puede invalidar los resultados.
- Verificar siempre las decisiones contra los documentos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KIVater/aktenwahl-gpt-oss-20b
- Dataset y archivo de evaluacion: https://huggingface.co/datasets/KIVater/aktenwahl-de
- Modelo base (conversion BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16/tree/5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Guia de reproduccion: https://github.com/mauricemohr88-debug/halo/tree/codex/halo-ft-aktenwahl/competition/aktenwahl
