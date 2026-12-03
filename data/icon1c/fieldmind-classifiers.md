# Icon1c/fieldmind-classifiers

## Resumen

FieldMind classifiers es un conjunto de dos clasificadores de texto de pequeño tamaño (596 millones de parámetros) desarrollados por Icon1c, afinados a partir de Qwen3-0.6B y convertidos a formato GGUF Q8_0 para su uso con llama.cpp. Resuelven una tarea muy concreta: etiquetar entradas de informes diarios de perforación petrolífera (drilling reports) con códigos de actividad y detectar si una entrada describe un problema operativo. Forman parte del proyecto FieldMind, una aplicación que etiqueta informes y responde preguntas sobre informes pasados de forma totalmente offline, en un portátil o en el navegador de un teléfono.

La relevancia de estos modelos no reside en su tamaño, sino en su especialización: superan a modelos mucho mayores (GPT-6.1 Terra, Kimi K3.1 Pro) en la tarea concreta de clasificación de actividades de perforación, con una ventana de contexto suficiente para leer cada entrada junto con las dos anteriores del mismo informe. El modelo base Qwen3-0.6B aporta una arquitectura transformer compacta, y el ajuste fino se realizó mediante un adaptador LoRA de rango 64 sobre las proyecciones de query y value de la atención.

El conjunto se distribuye en dos ficheros GGUF de 610 MiB cada uno: uno para el código de actividad (16 etiquetas posibles) y otro para la detección de problemas (problem/ok). La licencia Apache 2.0 permite uso comercial sin restricciones significativas. Es un ejemplo claro de cómo un modelo pequeño y bien ajustado puede ser competitivo en dominios verticales frente a alternativas generalistas de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B), ajuste fino con LoRA r=64 sobre q_proj y v_proj |
| Parametros totales | 596.049.920 (0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-0.6B soporta hasta 32.768 tokens; la model card no especifica el contexto efectivo tras el ajuste) |
| Tipos de cuantizacion | Q8_0 (GGUF); el proceso incluye conversion a F16 antes de cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); cada fichero 639.446.880 bytes (610 MiB) |
| Modelo base | Qwen/Qwen3-0.6B |
| Dataset de entrenamiento | bengsoon/volve_daily_drilling_report (22.528 entradas etiquetadas por tripulacion, split por pozos) |
| Pipeline | text-classification |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. Sobre él se entrena un adaptador LoRA de rango 64 aplicado únicamente a las proyecciones de query y value de la atención, que posteriormente se fusiona en los pesos base. El resultado se convierte a F16 GGUF y se cuantiza a Q8_0. El entrenamiento se realizó en la plataforma distil labs, usando GLM-5.3 (en modo low thinking) como modelo profesor.

Los datos provienen de los informes diarios de perforación del campo Volve: 22.528 entradas etiquetadas por la propia tripulación tras limpieza, divididas por pozos completos para evitar fuga de información. El conjunto de entrenamiento contiene 19.490 entradas de los pozos de entrenamiento; el de test contiene 3.038 entradas de los pozos F-10 y F-11 (con sus sidetracks), que ningún modelo vio durante el entrenamiento. Cada entrada se lee junto con las dos entradas anteriores del mismo informe. El modelo de actividad se entrenó con todas las entradas reales más 500 filas escritas por el profesor (19.990 filas en total); el modelo de problema se entrenó solo con las 19.490 entradas reales, sin filas sintéticas. Las etiquetas son los códigos de actividad de la tripulación mapeados a 16 clases y sus indicadores de problema.

La innovación técnica principal no está en la arquitectura, sino en el enfoque de destilación y evaluación: se comparan los resultados contra el profesor y contra modelos de nube de gran escala con el mismo prompt zero-shot, y se reportan intervalos de confianza bootstrap del 95% y pruebas de McNemar. Además, el sistema FieldMind utiliza decodificación con gramática restringida (solo permite las etiquetas válidas) y un umbral de probabilidad configurable para la detección de problemas.

## Capacidades

- Clasificación de entradas de informes de perforación en 16 códigos de actividad (por ejemplo, `drilling_trip`, `interruption_repair`).
- Detección binaria de problemas operativos (`problem` o `ok`) con probabilidad calibrada.
- Lectura de contexto local: cada entrada se clasifica junto con las dos entradas anteriores del mismo informe, lo que permite desambiguar actividades que dependen de la secuencia.
- Ejecución totalmente offline en llama.cpp, sin dependencia de servicios en la nube.
- Inferencia de baja latencia en hardware de consumo (mediana de 43 ms para actividad y 29 ms para problema en un Apple M5 Pro, una petición a la vez).
- Salida restringida por gramática: FieldMind toma la etiqueta más probable bajo una gramática que solo permite las etiquetas válidas, lo que evita respuestas fuera de catálogo.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; es un clasificador especializado, no un modelo generativo general.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Etiquetado automático de informes diarios de perforación: el modelo asigna un código de actividad a cada entrada del informe, sustituyendo o asistiendo el etiquetado manual de la tripulación. Es adecuado porque se entrenó con las etiquetas reales de la tripulación y alcanza una precisión del 60,5% en pozos no vistos, superando a TF-IDF + regresión logística (56,2%) y a modelos de nube de gran escala.

- Detección temprana de problemas operativos: el clasificador de problema marca entradas sospechosas con una probabilidad, y FieldMind aplica un umbral (0,25 por defecto) más un término de seguridad curado para generar alertas. En el conjunto de test detecta el 71% de los eventos de problema con 0,488 falsas alarmas por día de informe, lo que permite priorizar la revisión humana.

- Asistente offline de consulta sobre informes históricos: integrado en FieldMind, el modelo permite responder preguntas sobre informes pasados sin conexión, útil en entornos de campo con conectividad limitada o por requisitos de confidencialidad de datos.

- Despliegue en portátil o navegador móvil: al ocupar 610 MiB por fichero en Q8_0 y ejecutarse con llama.cpp, puede correr en un portátil convencional o en el navegador de un teléfono, lo que facilita su uso por personal de campo sin infraestructura de servidores.

- Auditoría y control de calidad de informes: el modelo puede señalar entradas con actividades mal codificadas o problemas no reportados, comparando la predicción con la etiqueta de la tripulación para detectar inconsistencias.

- Pipeline de analítica de pozos: las etiquetas generadas alimentan agregaciones posteriores (tiempo por actividad, frecuencia de problemas por pozo) sin necesidad de exponer datos sensibles a servicios externos.

- Prototipado rápido en dominio oil & gas: sirve como base para ajustar clasificadores similares en otros campos o convenciones de informes, dado su bajo coste de entrenamiento y su licencia permisiva.

## Benchmarks y rendimiento

Resultados sobre las 2.638 entradas de pozos de test que no informaron ninguna elección de diseño (cifras limpias):

| Metodo | Precision actividad | Macro-F1 actividad | MCC problema |
|---|---|---|---|
| Qwen3-0.6B antes de entrenar | 0,331 [0,313; 0,349] | 0,092 | 0,014 [-0,024; 0,046] |
| TF-IDF + regresion logistica | 0,562 [0,543; 0,580] | 0,527 | 0,347 [0,293; 0,401] |
| Estos modelos | 0,605 [0,588; 0,623] | 0,578 | 0,395 [0,339; 0,450] |

Resultados frente al profesor y modelos grandes, sobre las otras 400 entradas de test (evaluación optimista, ya que las elecciones de prompt y tamaño siguieron estas puntuaciones):

| Metodo | Precision actividad | MCC problema |
|---|---|---|
| Qwen3-0.6B antes de entrenar | 0,325 [0,280; 0,375] | -0,028 [-0,144; 0,072] |
| GLM-5.3 (profesor, media de 2 ejecuciones) | 0,505 | 0,271 |
| GPT-6.1 Terra | 0,520 [0,470; 0,573] | 0,293 [0,184; 0,405] |
| Kimi K3.1 Pro | 0,495 [0,445; 0,545] | 0,350 [0,231; 0,455] |
| Estos modelos | 0,655 [0,608; 0,700] | 0,351 [0,186; 0,488] |

El modelo de actividad supera a GPT-6.1 Terra en +0,135 [+0,083; +0,188] (McNemar exacto p = 1,1e-6). El modelo de problema empata con el mejor de los modelos grandes, con mayor precisión.

Detección de eventos de problema sobre las 3.038 entradas de test (131 eventos de la tripulación en 244 días de informe):

| Detector | Eventos detectados | Falsas alarmas por dia de informe |
|---|---|---|
| Modelo de problema solo, probabilidad >= 0,5 | 83 de 131 (63%) [55%; 72%] | 0,193 [0,135; 0,258] |
| Modelo de problema solo, probabilidad >= 0,25 | 89 de 131 (68%) [60%; 76%] | 0,303 [0,234; 0,377] |
| Alerta de FieldMind: probabilidad >= 0,25 o termino de seguridad curado | 93 de 131 (71%) [63%; 79%] | 0,488 [0,389; 0,586] |

En latencia: una petición a la vez, mediana de 43 ms para actividad y 29 ms para problema en un Apple M5 Pro. Los ficheros Q8_0 conservan la etiqueta F16 en el 97,0% de las filas de actividad y en todas las de problema, y coinciden con las predicciones propias de distil labs en el 90,0% (actividad) y el 98,75% (problema) de las 400 filas; ninguna diferencia en precisión es significativa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB por modelo en Q8_0 (610 MiB de pesos más overhead de contexto y KV cache). Al ejecutar ambos modelos simultáneamente, alrededor de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU y en el navegador móvil.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime compatible con GGUF. FieldMind construye los prompts y sirve ambos ficheros con llama-server.
- Latencia y throughput estimados: mediana de 43 ms (actividad) y 29 ms (problema) por petición en Apple M5 Pro, una petición a la vez. El throughput en GPU es considerablemente mayor, pero no se han publicado cifras específicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision actividad (test limpio) | MCC problema | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FieldMind classifiers (estos) | 0,6B | No disponible | 0,605 | 0,395 | Apache 2.0 | GGUF en HF |
| Qwen3-0.6B base | 0,6B | 32.768 tokens (modelo base) | 0,331 | 0,014 | Apache 2.0 | HF |
| TF-IDF + regresion logistica | No aplica (bolsa de palabras) | No aplica | 0,562 | 0,347 | No disponible | Implementacion propia |
| GPT-6.1 Terra (zero-shot) | No disponible | No disponible | 0,520 (en 400 filas) | 0,293 | Propietaria | API en nube |
| Kimi K3.1 Pro (zero-shot) | No disponible | No disponible | 0,495 (en 400 filas) | 0,350 | Propietaria | API en nube |

La comparación con GPT-6.1 Terra y Kimi K3.1 Pro no es directa en parámetros ni contexto (no se dispone de esos datos), pero sí en la tarea: los modelos grandes se evaluaron zero-shot con el mismo prompt, mientras que FieldMind está ajustado específicamente para la tarea. La ventaja de FieldMind es la especialización y el coste de despliegue; la desventaja es que solo funciona bien con el prompt exacto de entrenamiento y en el dominio de informes de perforación del campo Volve.

## Limitaciones y advertencias

- Un solo campo, una sola convención: todos los datos provienen del campo Volve y de las convenciones de etiquetado de su tripulación. El rendimiento puede degradarse en otros campos, otras empresas u otras convenciones de informes.
- Dependencia estricta del prompt: los modelos solo rinden como se evaluó con el system prompt exacto de entrenamiento (`task_description` en `distil/activity/job_description.json` y `distil/problem/job_description.json`) y con el formato de mensaje de usuario que incluye hasta dos entradas anteriores. Cambiar el prompt o el formato degrada los resultados.
- Solo inglés: no soporta otros idiomas.
- Riesgo de alucinación: aunque la decodificación con gramática restringida limita la salida a las etiquetas válidas, la probabilidad asignada puede ser errónea en entradas ambiguas o fuera de distribución.
- Sesgos de los datos: las etiquetas reflejan las decisiones de una tripulación concreta; pueden incorporar sesgos humanos en la codificación de actividades y en la marcación de problemas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas. Aun así, conviene revisar los términos del dataset Volve para usos derivados.
- Caveat de producción: la evaluación se hizo con una petición a la vez en un portátil; no se han publicado cifras de throughput en servidor ni pruebas de concurrencia. Para producción a escala conviene validar latencia y estabilidad bajo carga.
- El modelo de problema se entrenó sin filas sintéticas y su MCC tiene un intervalo de confianza amplio ([0,186; 0,488] en las 400 filas), por lo que la estimación es menos precisa que la del modelo de actividad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Icon1c/fieldmind-classifiers
- Repositorio FieldMind en GitHub: https://github.com/My-Hackathon-Projects/fieldmind
- Documentación de dataset y modelos: https://github.com/My-Hackathon-Projects/fieldmind/blob/main/docs/DATASET_AND_MODELS.md
- Métricas reproducibles: https://github.com/My-Hackathon-Projects/fieldmind/blob/main/results/metrics.json
- Procedencia de la cadena de build: https://github.com/My-Hackathon-Projects/fieldmind/blob/main/distil/provenance.json
- Dataset Volve daily drilling report: https://huggingface.co/datasets/bengsoon/volve_daily_drilling_report
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Plataforma distil labs: https://www.distillabs.ai
