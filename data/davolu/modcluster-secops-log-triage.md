# davolu/modcluster-secops-log-triage

## Resumen

ModCluster On-Prem SecOps and Log Triage v1 es un conjunto de cuatro especialistas de inferencia en CPU orientados al triaje offline de registros de seguridad (SIEM, deteccion de intrusiones y filtrado de falsos positivos). Lo publica el usuario davolu bajo licencia Apache 2.0 y se distribuye en formato ONNX y LightGBM, con variantes fp32 e int8. No es un modelo de lenguaje generativo: no tiene parametros de miles de millones ni ventana de contexto conversacional, sino que combina un clasificador LightGBM para deduplicacion de alertas y tres redes neuronales temporales convolucionales (TCN) a nivel de byte para filtrar ruido, clasificar intrusiones y puntuar severidad.

La propuesta es relevante para equipos de SecOps que necesitan procesar grandes volumenes de logs sin GPU ni servicios en la nube: los cuatro modelos juntos ocupan unos 35 MB en disco y pueden ejecutarse en CPU en un entorno on-premise. El repositorio incluye `SUMMARY.json` con metricas, advertencias y el contrato de API, aunque el codigo fuente reside en un repositorio privado de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 4 modelos: LightGBM (17 caracteristicas de pares + clustering por lider) y 3 TCN a nivel de byte (0,99 M y 3,89 M parametros) |
| Parametros totales | No disponible como cifra unica; por componente: 0,99 M (false-positive-filter) y 3,89 M x 2 (intrusion-classifier, severity-scorer); LightGBM sin detallar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de clasificacion sobre ventanas de bytes, no modelos de contexto) |
| Tipos de cuantizacion | fp32 ONNX y dynamic-int8 ONNX (variantes int8 mas lentas en x86 segun la model card) |
| Idiomas soportados | No disponible (procesamiento a nivel de byte, no dependiente de idioma natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y LightGBM; tamano total del repo 0,0 GB segun metadatos de Hugging Face |

## Arquitectura y entrenamiento

El conjunto se compone de cuatro modelos especializados. `secops-alert-deduplicator` es un LightGBM entrenado sobre 17 caracteristicas de pares, con clustering por lider para agrupar alertas duplicadas; ocupa 0,45 MB. `secops-false-positive-filter` es una TCN a nivel de byte de 0,99 M parametros (4,0 MB ONNX). `secops-intrusion-classifier` es una TCN a nivel de byte de 3,89 M parametros con 12 clases (15,6 MB ONNX). `secops-severity-scorer` es otra TCN de 3,89 M parametros (15,6 MB ONNX) para puntuar severidad.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO (poco habituales en este tipo de modelos de clasificacion). La model card menciona capturas EVTX no vistas y familias de firmas ET como conjuntos de evaluacion held-out.

## Capacidades

- Deduplicacion y agrupacion de alertas de seguridad mediante LightGBM y clustering por lider.
- Filtrado de falsos positivos y ruido benigno sobre logs en bruto (procesamiento a nivel de byte).
- Clasificacion de intrusiones en 12 clases.
- Puntuacion de severidad de eventos y alertas.
- Inferencia exclusivamente en CPU, sin requisitos de GPU.
- Ejecucion offline y on-premise, sin dependencia de servicios en la nube.
- Variantes cuantizadas int8 para reducir huella.
- No dispone de generacion de texto, razonamiento conversacional, tool calling ni capacidades multimodales.

## Casos de uso

- Triaje previo en un SIEM: el `false-positive-filter` descarta hasta el 99,5 % del ruido benigno antes de que las alertas lleguen a analistas humanos, reduciendo la carga de la cola de investigacion.
- Deduplicacion de alertas en un SOC: el `alert-deduplicator` agrupa alertas repetidas de una misma captura EVTX para evitar que un mismo incidente genere decenas de tickets.
- Clasificacion de incidentes en pipelines de deteccion: el `intrusion-classifier` asigna una de 12 clases a eventos sospechosos, util para enrutar automaticamente a playbooks de respuesta.
- Priorizacion por severidad: el `severity-scorer` ordena alertas para que los analistas atiendan primero los eventos de mayor impacto.
- Despliegue en entornos air-gapped: al ejecutarse en CPU y ocupar unos 35 MB, el conjunto puede instalarse en estaciones de trabajo o servidores sin GPU ni salida a Internet.
- Analisis forense de capturas EVTX: procesamiento offline de volcados de eventos de Windows para clasificar y agrupar actividad sospechosa.
- Filtrado en el borde de la red o en colectores de logs: el modelo pequeno de filtrado (4 MB) puede integrarse en un colector para descartar ruido antes de reenviar eventos al SIEM central.

## Benchmarks y rendimiento

| Componente | Metrica | Resultado |
|---|---|---|
| secops-alert-deduplicator | Pair F1 (held-out) | 0,991 |
| secops-alert-deduplicator | ARI en capturas EVTX no vistas | 0,939 |
| secops-alert-deduplicator | Pairwise F1 en capturas EVTX no vistas | 0,940 |
| secops-false-positive-filter | Precision / Recall / F1 | 0,994 / 0,965 / 0,979 |
| secops-false-positive-filter | ROC-AUC | 0,9975 |
| secops-false-positive-filter | Ruido benigno filtrado | 99,5 % |
| secops-intrusion-classifier | Accuracy | 0,950 |
| secops-intrusion-classifier | Macro F1 | 0,663 (debil en eventos de host Windows) |
| secops-severity-scorer | Accuracy | 0,938 |
| secops-severity-scorer | Macro F1 en familias de firmas ET held-out | 0,883 |

Los tiempos de CPU se midieron en una maquina compartida con carga alta; la model card remite a `SUMMARY.json` para el detalle.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere GPU.
- Huella en disco del conjunto completo: aproximadamente 35 MB en fp32 (0,45 MB LightGBM + 4,0 MB + 15,6 MB + 15,6 MB ONNX).
- Variantes int8 disponibles para reducir tamano, aunque la model card indica que son mas lentas en x86.
- Cabe en cualquier equipo convencional, incluidos portatiles y servidores sin acelerador.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) para las TCN y LightGBM para el deduplicador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelos).
- Latencia y throughput: no disponibles; la model card remite a `SUMMARY.json` para los tiempos medidos en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El conjunto es una solucion muy especifica (cuatro clasificadores pequenos para triaje de logs de seguridad) sin alternativas equivalentes documentadas en la model card.

## Limitaciones y advertencias

- El `intrusion-classifier` tiene un macro F1 de 0,663, con rendimiento debil en eventos de host Windows; su accuracy de 0,950 puede enmascarar clases minoritarias mal clasificadas.
- Las metricas de tiempos de CPU se obtuvieron en una maquina compartida con carga alta, por lo que no son representativas de un entorno dedicado.
- El codigo fuente esta en un repositorio privado de GitHub, lo que limita la reproducibilidad y la auditoria del entrenamiento.
- No se documentan sesgos, composicion del dataset de entrenamiento ni procedencia de los datos.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni generacion de texto; requiere integracion con el contrato de API descrito en `SUMMARY.json`.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio privado de codigo.
- No hay informacion sobre idiomas soportados ni sobre el tratamiento de logs en idiomas distintos del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-secops-log-triage
- Repositorio de codigo (privado, segun la model card): https://github.com/davolu/modcluster-secops-log-triage
