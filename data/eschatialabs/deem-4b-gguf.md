# eschatialabs/Deem-4B-GGUF

## Resumen

Deem-4B-GGUF es la distribucion cuantizada en formato GGUF de Deem-4B, un modelo de lenguaje pequeno (4.205.751.296 parametros) desarrollado por Eschatia Labs, un laboratorio independiente sin animo de lucro, y publicado por el usuario mertkayacs. A diferencia de los modelos generativos convencionales, Deem-4B esta disenado especificamente como modelo de decision: recibe un estado estructurado (JSON) con una pregunta de opcion multiple y devuelve probabilidades calibradas sobre cada opcion, lo que lo hace adecuado para tareas de clasificacion, enrutado y triaje sobre CPU.

El modelo resuelve el problema de tomar decisiones discretas y auditables en local, sin depender de APIs en la nube. Su caso de uso principal es el enrutado de tickets de soporte (facturacion, soporte tecnico, ventas, cuenta), pero el mismo esquema de pregunta con criterios se aplica a etiquetado y triaje. La version GGUF anade la ventaja de ejecucion en llama.cpp, Ollama y LM Studio, con un pico de RAM de 3,04 GB en Q4_K_M con contexto de 4k, lo que permite desplegarlo en hardware de consumo.

La relevancia actual reside en su enfoque: un modelo de 4B con calibracion explicita (`calibration.json`) y una API dedicada (`/v1/systemone`) que expone probabilidades de decision en lugar de texto generado. Frente a la generacion libre, esto reduce el riesgo de alucinacion en tareas de clasificacion y facilita umbrales de abandono (abstain). La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 4k (valor de referencia usado en las mediciones de RAM) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | en, tr, de |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo base es un transformer de 4B parametros. El modelo se ha entrenado con el pipeline JevAlt, orientado a modelos de decision pequenos para ingles, turco y aleman, y utiliza el dataset `mertkayacs/jevalt-data` (tambien publicado como `eschatialabs/jevalt-data`). El entrenamiento esta disenado para producir distribuciones de probabilidad calibradas sobre opciones discretas, no texto libre.

La innovacion tecnica destacable es el sistema de calibracion: el servidor JevAlt lee las probabilidades del siguiente token a traves de llama-cpp-python y aplica `calibration.json` para transformar esas probabilidades en decisiones calibradas. La model card advierte explicitamente que la calibracion debe reajustarse con datos propios antes de fijar umbrales. El modelo soporta un modo de razonamiento opcional (`reasoning: "off"` en el ejemplo) y un flag `abstain` para permitir que el modelo decline decidir.

## Capacidades

- Clasificacion de texto y toma de decisiones sobre opciones discretas con criterios definidos por el usuario.
- Enrutado y triaje: asignacion de tickets o casos a equipos o categorias (facturacion, soporte tecnico, ventas, cuenta).
- Etiquetado multietiqueta mediante preguntas de eleccion con puntuaciones por opcion.
- Salida de probabilidades calibradas por opcion (por ejemplo, 0,947664 para Billing en el ejemplo de la model card).
- Modo de razonamiento opcional y flag de abandono (`abstain`).
- Soporte multilingue limitado a ingles, turco y aleman.
- Compatibilidad con llama.cpp, Ollama, LM Studio, Docker Hub y ModelScope.
- API compatible con el servidor JevAlt (`/v1/systemone`) para decisiones calibradas.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de criterios por equipo y devuelve la opcion mas probable con su probabilidad; es adecuado porque la decision es discreta, calibrada y auditable.
- Triaje de incidencias en produccion: clasificar alertas en categorias (bug, outage, consulta de cuenta) antes de escalar a un humano, con umbral de abandono si la probabilidad maxima es baja.
- Etiquetado de datos para entrenamiento: usar el modelo como anotador automatico en ingles, turco o aleman, revisando manualmente los casos con baja confianza.
- Moderacion de contenido por categorias: definir criterios de politica y obtener una distribucion de probabilidad sobre las categorias permitidas.
- Clasificacion de correos entrantes: separar consultas de facturacion, ventas y soporte en un buzon compartido, ejecutando el modelo en CPU local.
- Despliegue en dispositivo: integracion en aplicaciones de escritorio o entornos sin GPU mediante Q4_K_M (2,71 GB de archivo, 3,04 GB de RAM pico a 4k de contexto).
- Filtrado previo en pipelines RAG: decidir si una consulta requiere recuperacion documental o puede responderse directamente, usando el flag `abstain`.

## Benchmarks y rendimiento

Los datos disponibles son comprobaciones de cuantizacion y una comparacion de precision completa, no benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estandar en la informacion disponible.

| Metrica | Valor |
|---|---|
| Precision de Deem-4B a precision completa (decisiones en ingles retenidas) | 94,7% |
| Precision de Kev-4B (comparacion) | 84,7% |
| Acuerdo de opcion seleccionada Q4_K_M vs precision completa | 95,2% |
| Acuerdo de opcion seleccionada Q5_K_M vs precision completa | 100,0% |
| Acuerdo de opcion seleccionada Q8_0 vs precision completa | 100,0% |
| Brecha maxima de probabilidad Q4_K_M | 0,1463 |
| Brecha maxima de probabilidad Q5_K_M | 0,1397 |
| Brecha maxima de probabilidad Q8_0 | 0,0236 |
| Muestra de validacion por cuantizacion | 62 decisiones |

| Archivo | Tamano | Segundos por peticion | RAM pico |
|---|---|---|---|
| Q4_K_M | 2,71 GB | 7,33 | 3,04 GB |
| Q5_K_M | 3,08 GB | 12,89 | 3,39 GB |
| Q8_0 | 4,48 GB | 8,36 | 4,77 GB |

Las mediciones de RAM se realizaron en una maquina HF de 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado.

## Requisitos de hardware

- VRAM/RAM estimada: 3,04 GB pico en Q4_K_M, 3,39 GB en Q5_K_M y 4,77 GB en Q8_0, con contexto de 4k.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU. Cualquier GPU consumer con al menos 4 GB de VRAM podria alojar las cuantizaciones, pero no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: si, en cualquier GPU con 4-5 GB de VRAM libres (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque la model card no documenta pruebas en GPU.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub, ModelScope, servidor JevAlt (`jevalt serve`).
- Latencia: 7,33 s por peticion en Q4_K_M, 12,89 s en Q5_K_M y 8,36 s en Q8_0, medidos en una maquina de 8 vCPU con 4 hilos. El throughput no se documenta.

## Comparativa con modelos similares

La informacion proporcionada solo menciona Kev-4B como comparacion directa de precision (84,7% frente a 94,7% de Deem-4B a precision completa). No se dispone de datos de parametros, contexto, licencia ni disponibilidad de Kev-4B, ni de otras alternativas comparables.

| Modelo | Parametros | Contexto | Precision (decisiones en ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B | 4,2B | 4k | 94,7% | Apache-2.0 | Hugging Face, Ollama, LM Studio |
| Kev-4B | no disponible | no disponible | 84,7% | no disponible | no disponible |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La calibracion debe reajustarse con datos propios antes de fijar umbrales; los valores por defecto pueden no transferirse a otros dominios.
- Casos de fallo documentados: instrucciones plantadas (prompt injection), texto largo irrelevante y aritmetica de fechas.
- La autorizacion debe mantenerse fuera del modelo; no debe usarse como unico mecanismo de control de acceso.
- El soporte de idiomas se limita a ingles, turco y aleman; no se garantiza calidad en castellano.
- El modelo esta disenado para clasificacion y decision, no para generacion libre; los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado sin calibracion.
- El acuerdo de cuantizacion se midio sobre solo 62 decisiones de validacion, una muestra pequena; la model card advierte que mas precision no garantiza mayor acuerdo en esa muestra.
- Riesgo de alucinacion en tareas fuera del esquema de decision disenado; no se documentan sesgos especificos.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar los avisos de atribucion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Modelo base a precision completa: https://huggingface.co/eschatialabs/Deem-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/deem-4b/
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Eschatia Labs: https://eschatialabs.com
- Sitio del autor: https://mertkayacs.com
- Informe de exportacion: https://huggingface.co/eschatialabs/Deem-4B-GGUF/blob/main/export-report.json
