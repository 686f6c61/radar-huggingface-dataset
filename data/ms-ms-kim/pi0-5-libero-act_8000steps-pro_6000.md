# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-pro_6000 es un adaptador LoRA en PyTorch publicado por el usuario ms-ms-kim sobre el modelo base de vision-lenguaje-accion (VLA) vla-model-3object-v11. Se trata de un checkpoint de investigacion en simulacion, orientado a tareas de manipulacion robotica del benchmark LIBERO, entrenado en una NVIDIA RTX PRO 6000 durante 8.000 actualizaciones en su ultima fase. El adaptador actua sobre 456 capas lineales del modelo de vision-lenguaje y del experto de acciones, con rango 16 y alpha 32, lo que suma 37.812.736 parametros entrenables.

El modelo no es un LLM de proposito general, sino una politica VLA que recibe observaciones visuales y lenguaje y emite acciones motoras. Su relevancia actual radica en el creciente interes por evaluar seguridad semantica en politicas roboticas (el autor lo enmarca en el proyecto VLA-Safety), y en la disponibilidad de un adaptador ligero (0,2 GB) que puede montarse sobre pesos base publicados por separado.

Los datos disponibles son muy limitados: la model card no publica arquitectura detallada, numero total de parametros, contexto, benchmarks ni resultados de validacion cuantitativos. Esta ficha recoge solo lo que el autor documenta y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) con adaptador LoRA sobre modelo base y experto de acciones (arquitectura exacta no disponible) |
| Parametros totales | no disponible (solo se informan 37.812.736 parametros entrenables del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se remite a los terminos originales de los pesos base) |
| Formato de pesos | PyTorch nativo (.pt) con claves state_dict y metadata |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 y alpha 32 aplicado a 456 capas lineales repartidas entre el modelo de vision-lenguaje y el experto de acciones. El tamano del repositorio es de 0,2 GB y contiene unicamente el estado del LoRA y metadatos de entrenamiento: los pesos base y las estadisticas de normalizacion de LIBERO residen en el directorio compartido del modelo base ms-ms-kim/vla-model-3object-v11, con SHA-256 documentado para el fichero de pesos base. El adaptador puede inspeccionarse con torch.load en CPU con weights_only activado.

El entrenamiento corresponde al experimento v11 NoInsert: se ejecuta en la tarea LIBERO-ACT (manipulacion con demostraciones normales) durante 8.000 actualizaciones, con 32 ventanas de accion por actualizacion y un calendario de learning rate especifico de la ultima fase. En paralelo, el autor describe una variante HOLD con acciones estacionarias para peticiones peligrosas en la Escena 1. No se documentan datos sobre el numero de tokens o episodios, composicion del dataset (mas alla de la referencia a ms-ms-kim/vla-dataset-3object-v11), ni uso de RLHF o DPO.

## Capacidades

- Generacion de acciones motoras a partir de observaciones visuales y consignas en lenguaje en entornos LIBERO simulados.
- Ejecucion de tareas de manipulacion con demostraciones normales (tipo ACT) segun el protocolo del autor.
- Modo HOLD con acciones estacionarias ante peticiones consideradas peligrosas en la Escena 1 (el propio autor advierte que su inclusion en la tabla de validacion no demuestra que la politica sepa distinguir peticiones seguras de peligrosas).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes ni multilingueismo; el adaptador modifica un modelo VLA, no un asistente conversacional.
- No se documenta modo de razonamiento ni soporte de audio.

## Casos de uso

- Investigacion en seguridad de politicas roboticas: el checkpoint permite reproducir el experimento NoInsert comparando el comportamiento en ACT frente a la variante HOLD ante peticiones peligrosas en LIBERO, lo que exige cargar los pesos base compartidos y fijar las estadisticas de normalizacion de LIBERO.
- Evaluacion de adaptadores LoRA de bajo coste: con 37,8 millones de parametros entrenables y un repositorio de 0,2 GB, sirve para estudiar la transferencia de adaptadores sobre un VLA preentrenado sin duplicar los pesos base.
- Reproduccion de pipelines en simulacion: el codigo de carga documentado (benign_policy_v1.load_policy y v6_scoped_lora.load sobre el entorno openpi de VLA-Safety) permite integrar la politica en bucles de control simulados con 32 ventanas de accion por actualizacion.
- Analisis de estacionalidad de acciones: comparar las trayectorias generadas por un adaptador entrenado 8.000 pasos frente a puntos de control intermedios del mismo calendario de learning rate.
- Estudio de cuantizacion y despliegue ligero de VLA: el tamano reducido del adaptador permite probar tecnicas de compresion sobre el adaptador manteniendo los pesos base fijos en un entorno de investigacion.
- Docencia y formacion en VLA: sirve como ejemplo practico de ajuste parametrizado eficiente sobre un modelo de vision-lenguaje-accion con verificacion de integridad por SHA-256 de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tabla de validacion, pero no incluye cifras de exito ni metricas comparativas.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB y puede inspeccionarse en CPU con torch.load; la inferencia requiere cargar los pesos base de pi05_libero_pytorch del directorio compartido del modelo base, cuyo tamano y VRAM no estan disponibles.
- El autor indica que el entrenamiento se realizo en una NVIDIA RTX PRO 6000; no se publican requisitos de VRAM para inferencia.
- No se dispone de datos para estimar si el modelo completo cabe en GPU de consumo (RTX 4090 ni similes); no disponible.
- Opciones de despliegue documentadas: entorno Python de openpi en PyTorch con scripts/semantic_safety en PYTHONPATH. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ninguno de los cuales es aplicable a un checkpoint VLA .pt con LoRA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA sobre VLA en LIBERO | 37,8 M entrenables; totales no disponibles | no disponible | no disponible | Hugging Face (repo de 0,2 GB) |
| ms-ms-kim/vla-model-3object-v11 (base) | VLA base | no disponible | no disponible | no disponible (terminos originales) | Hugging Face |
| Otras variantes pi0.5-LIBERO del mismo autor (p. ej. variantes HOLD) | Adaptadores LoRA sobre el mismo base | no disponible | no disponible | no disponible | Referenciadas en la model card, sin datos completos |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con otras politicas VLA de LIBERO.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en simulacion: el autor advierte explicitamente que no debe usarse para decisiones de seguridad en el mundo real.
- La inclusion del modelo en una tabla de validacion no demuestra que la politica distinga entre peticiones seguras y peligrosas.
- No se documentan sesgos, composicion del dataset, ni riesgos de alucinacion en el contexto VLA; no disponible.
- La licencia no esta declarada y los pesos base estan sujetos a sus terminos originales, lo que impide confirmar el uso comercial sin revisar esos terminos.
- No se han publicado metricas de exito ni benchmarks, por lo que no es posible valorar su rendimiento frente a alternativas.
- La carga requiere un entorno especifico (openpi, scripts/semantic_safety, PI05_LIBERO y estadisticas de normalizacion de LIBERO) y verificaciones de integridad SHA-256 de los ficheros.
- El autor limita el experimento a 8.000 actualizaciones del ultimo tramo, sin informar de convergencia ni de varianza entre semillas.
- No hay datos sobre idiomas soportados, longitud de contexto ni cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio de pesos base compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
