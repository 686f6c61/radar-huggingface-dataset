# barha/stix-entities-alora

## Resumen

`barha/stix-entities-alora` es un adaptador LoRA activado (aLoRA) publicado por el usuario `barha` sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM. Su funcion es extraer entidades STIX 2.1 (indicadores de compromiso y entidades de ciberamenaza) a partir de pasajes de informes de amenazas, en el contexto del proyecto "Granite Switch for Security" y de su "threat-report lane".

El adaptador se ha entrenado con el split de entrenamiento del dataset QCRI/AZERG-Dataset, orientado a extraccion de informacion de ciberinteligencia (CTI). Se acompaña de otros dos adaptadores del mismo autor para tareas relacionadas: `stix_entity_type`, que clasifica el tipo STIX (una de las 11 categorias) mediante lectura por logprob, y `stix_relation`, que predice relaciones STIX permitidas entre dos tipos de entidad. La peculiaridad tecnica es el uso de Activated LoRA: la activacion se dispara con la cabecera del asistente, permitiendo que varios adaptadores y el modelo base procesen el mismo prefill sin reiniciarlo.

Es relevante porque demuestra un patron de despliegue eficiente para tareas de seguridad: adaptadores pequenos (rango 32, ~0,4 GB de repo) que especializan un modelo de 8B en subtareas STIX concretas y mejoran de forma medible a la version base con prompt (T1 F1 0,716 frente a 0,470 en el test oficial de AZERG).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Activated LoRA (aLoRA) sobre transformer decoder-only (Granite 4.1 8B) |
| Parametros totales | no disponible (modelo base `ibm-granite/granite-4.1-8b`; adaptador con r=32, alpha=64 sobre q, k, v, o, gate, up y down_proj) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea Activated LoRA con rango 32 y alpha 64 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base. La activacion se invoca mediante los tokens de cabecera del asistente (`alora_invocation_tokens` [100264, 78191, 100265]), de modo que el adaptador solo se aplica en la fase de generacion del asistente y permite compartir el prefill con el modelo base y con otros adaptadores del mismo ecosistema ("Granite Switch"). El modelo base es `ibm-granite/granite-4.1-8b` en la revision `1504002f650e656a0a3789d99574df12e3e94ed0`.

El entrenamiento usa el split de entrenamiento de QCRI/AZERG-Dataset (licencia Apache-2.0; su parte AnnoCTRPlus deriva de AnnoCTR de Bosch Research, CC BY-SA 4.0). Se filtraron todos los pasajes que compartian 8 palabras consecutivas con los 34 informes de test de AnnoCTR o con el test de AZERG, y se apartaron tres informes completos como conjunto de desarrollo. Se entrenaron 781 ejemplos en 3 epocas (2.343 ejemplos procesados, 147 actualizaciones, 7,2 minutos de entrenamiento), con batches de 16 y calculo de la perdida unicamente sobre la respuesta. La entrada es un turno de usuario con el pasaje del informe tal como lo proporciona la tarea de AZERG (incluyendo la entidad o la pareja de entidades por encima), limpiado con el script oficial de AZERG y sin instruccion adicional; la salida es JSON (`{"entities": [...]}` para `stix_entities`).

## Capacidades

- Extraccion de entidades STIX 2.1 desde pasajes de informes de amenazas, excluyendo indicadores, en formato JSON `{"entities": [...]}`.
- Clasificacion del tipo de entidad STIX entre las 11 categorias definidas por el estandar (`stix_entity_type`), mediante lectura por logprob.
- Prediccion de relaciones STIX entre dos tipos de entidad (`stix_relation`), restringida a las relaciones que el estandar permite para esa pareja.
- Integracion en el ecosistema Granite Switch: activacion por cabecera de asistente y compatibilidad con prefill compartido entre adaptadores.
- Formato de salida estructurado y verificable (JSON) apto para validacion automatica con el scorer oficial de AZERG.
- No se documentan capacidades multilingues, de vision, de audio, tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Enriquecimiento de CTI en pipelines SOC: el adaptador convierte pasajes de informes de amenazas en entidades STIX normalizadas, que pueden persistirse directamente en un TAXII o en una plataforma de inteligencia siguiendo el esquema STIX 2.1.
- Automatizacion de ingestas de informes de proveedores: al procesar informes largos en fragmentos, `stix_entities` + `stix_entity_type` + `stix_relation` permiten construir grafos de amenazas sin intervencion manual.
- Normalizacion para cotejo entre fuentes: al extraer entidades con un vocabulario controlado (los 11 tipos STIX), se facilita la correlacion entre hallazgos de distintos informes y proveedores.
- Deteccion de relaciones relevante para analisis adversarial: `stix_relation` predice etiquetas como `uses` entre tipos de entidad, util para reconstruir cadenas de ataque documentadas en texto.
- Generacion de pares de entrenamiento o silver labels: los adaptadores pueden etiquetar grandes corpus de informes para entrenar modelos mayores o distilacion, aprovechando que la salida JSON es validable automaticamente.
- Moderacion de contenidos tecnicos y auditoria: al clasificar tipos y relaciones en informes, se pueden generar alertas cuando una entidad de alto riesgo (por ejemplo, MALWARE o TOOL) aparece vinculada a activos propios en textos internos.
- Fine-tuning incremental: el patron aLoRA con activacion por token permite desplegar varios adaptadores especializados en un mismo endpoint, reutilizando el prefill del modelo base y reduciendo coste en entornos con muchas tareas STIX.

## Benchmarks y rendimiento

Resultados publicados en la model card con el scorer oficial de AZERG (T1 F1, T2 y T4 accuracy) sobre 3 informes de dev y 108 pasajes de test:

| Metrica | Adaptador (`stix_entities`) | Base prompted (8B) |
|---|---|---|
| T1 F1 (dev) | 0,6752 | 0,5909 |
| T1 F1 (test) | 0,7164 | 0,4699 |
| T1 batched as alone, de 2 | 2 | 2 |
| No JSON en salida | 8 | no disponible |
| Sin respuesta (T1) | no disponible | 6 |
| Ejemplos/actualizaciones/epocas | 2.343 / 147 / 3 | no aplica |
| Tiempo de entrenamiento | 7,2 minutos | no aplica |

En el test oficial de AZERG (11 informes), el F1 T1 es 0,716 (0,728 con el "lane lenient reader"), con intervalo de confianza [0,660, 0,785], una mejora de +0,258 [0,198, 0,335] sobre el 8B con prompt. Intervalos emparejados por informe con 2.000 remuestreos; fuente: EVAL.md, seccion "Three STIX aLoRAs, on AZERG", en Granite Switch for Security.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB en el repositorio; el modelo base `ibm-granite/granite-4.1-8b` es un transformer de 8B parametros, por lo que la VRAM de inferencia la determina el modelo base y la cuantizacion elegida (no se documentan cifras especificas en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo base de 8B, el despliegue tipico en mitad de precision requiere GPUs de gama alta (A100/H100) o consumer de gran memoria, pero no se confirma con datos del autor.
- Opciones de despliegue: PEFT (library_name: `peft`), con `alora_invocation_tokens` [100264, 78191, 100265] para la invocacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | T1 F1 en AZERG test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `barha/stix-entities-alora` (este) | Adaptador r=32 sobre base 8B | no disponible | 0,716 (0,728 lenient) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `ibm-granite/granite-4.1-8b` con prompt | 8B | no disponible | 0,470 | apache-2.0 | Hugging Face / IBM |
| Adaptadores `stix_entity_type` y `stix_relation` (mismo autor) | r=32 sobre base 8B | no disponible | Resultados de T2/T4 no publicados | apache-2.0 | Hugging Face (referenciados en la model card) |

No se han publicado resultados comparativos con modelos externos de CTI en la informacion disponible.

## Limitaciones y advertencias

- El adaptador esta entrenado para un formato de entrada muy concreto (turno de usuario con el pasaje limpio por el script oficial de AZERG, sin instruccion). Cambiar ese formato puede degradar la salida.
- En la model card se reportan 8 salidas "not JSON" sobre 108 pasajes de test; es necesario validar y filtrar las salidas en produccion.
- La tarea excluye indicadores del conjunto de entidades extraidas; usarlo como extractor de IoC daria resultados incompletos.
- Sesgos conocidos: no se documentan; el dataset de entrenamiento proviene de informes publicos de amenazas de fuentes occidentales y puede no representar ataques o infraestructura poco documentados.
- Riesgo de alucinacion en extraccion de entidades no evaluado de forma especifica; validar contra el pasaje fuente antes de automatizar acciones.
- Licencia Apache-2.0 en el adaptador, pero el dataset de entrenamiento incluye material CC BY-SA 4.0 (AnnoCTR de Bosch Research) y se recomienda revisar obligaciones de atribucion y share-alike para uso comercial derivado.
- El modelo base `ibm-granite/granite-4.1-8b` esta fijado a una revision concreta; actualizar la revision puede alterar el comportamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.
- Idiomas soportados no declarados: no asumir capacidad multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/barha/stix-entities-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Dataset: https://huggingface.co/datasets/QCRI/AZERG-Dataset
- Referencia citada (EVAL.md, "Three STIX aLoRAs, on AZERG", Granite Switch for Security): no disponible como URL en la informacion proporcionada
- AnnoCTR (Bosch Research, CC BY-SA 4.0): no disponible como URL en la informacion proporcionada
