# AtomicChat/Ling-3.1-flash-GGUF

## Resumen

Ling-3.1-flash-GGUF es la distribucion cuantizada en formato GGUF del modelo inclusionAI/Ling-3.1-flash, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 564.000 millones de parametros totales y unos 24.000 millones de parametros activos por token. La cuantizacion la realiza AtomicChat, equipo responsable de la aplicacion Atomic Chat para ejecutar modelos open-weight en local, y emplea una matriz de importancia (imatrix) propia generada con 5,5 millones de tokens de un corpus publico de calibracion.

El modelo base, desarrollado por inclusionAI, emplea una arquitectura hibrida de 72 capas que combina 63 capas de atencion lineal con nueve capas de atencion multi-cabeza latente (MLA). Esta mezcla reduce el coste computacional y de memoria frente a un transformer denso equiparable, lo que hace viable la inferencia de un modelo de esta escala en configuraciones de multiples GPU. La cuantizacion GGUF permite ejecutarlo con llama.cpp y herramientas compatibles, en lugar de requerir el formato original FP8 del autor.

Su relevancia actual radica en que ofrece una via practica de ejecutar un MoE de mas de medio billon de parametros en hardware propio: la variante AD-IQ2_M ocupa 218,1 GB en disco y la AD-Q4_K_M, 354,4 GB, con una divergencia KL media de 0,05927 y 0,01114 respectivamente respecto a la referencia en BF16. El aviso de la model card indica que estos GGUFs omiten la cabeza de prediccion de multiples tokens. La licencia del modelo base es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida MoE: 72 capas, 63 de atencion lineal y 9 de atencion multi-cabeza latente (MLA) |
| Parametros totales | 563.946.483.520 (aproximadamente 564B) |
| Parametros activos | Aproximadamente 24B por token |
| Longitud de contexto | No disponible en los metadatos; los ejemplos de llama-server usan -c 32768 y la imatrix cubre documentos de hasta 32k tokens |
| Tipos de cuantizacion | AD-Q4_K_M y AD-IQ2_M (cuantizacion dinamica propia de AtomicChat con imatrix); atencion, experto compartido, router y capas densas a Q8_0 o superior |
| Idiomas soportados | No disponible explicitamente; el corpus de calibracion cubre 30 idiomas |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en shards por variante), compatible con llama.cpp con soporte `bailingmoe3` |
| Modelo base | inclusionAI/Ling-3.1-flash (revision `b426279f`) |
| Tamano del repositorio | 572,5 GB |
| Descargas y likes | 4.561 descargas, 13 likes |

## Arquitectura y entrenamiento

Ling 3.1 flash es un modelo de mezcla de expertos con 564.000 millones de parametros totales y aproximadamente 24.000 millones activos por token. La arquitectura tiene 72 capas, de las cuales 63 son de atencion lineal y nueve de atencion multi-cabeza latente (MLA). Los GGUFs distribuidos por AtomicChat omiten la cabeza de prediccion de multiples tokens presente en el modelo original.

La cuantizacion se realizo con llama.cpp b11571 sobre la revision `b426279f` del modelo base y utiliza la disposicion "Atomic Dynamic": las proyecciones gate y up de los expertos enrutados usan la precision nominal de la variante, mientras que las proyecciones down y los cinco bloques finales reciben mayor precision; atencion, experto compartido, router y capas densas quedan en Q8_0 o superior. La matriz de importancia se genero con 5,5 millones de tokens del corpus `ling3-moe`, renderizados con la plantilla de chat del modelo, cubriendo 30 idiomas, codigo, llamadas a herramientas, modo de razonamiento activado y desactivado, y documentos de hasta 32k tokens. No se detalla informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y la plantilla de chat integrada en los GGUF.
- Razonamiento con modo de pensamiento: la plantilla de chat habilita por defecto las etiquetas think; se puede desactivar mediante `--chat-template-kwargs '{"enable_thinking": false}'` en llama-server o `chat_template_kwargs` en la peticion.
- Codigo y llamadas a herramientas: la matriz de importancia cubre codigo y tool calls, lo que indica que el modelo esta entrenado o ajustado para esos casos.
- Capacidad multilingue: el corpus de calibracion abarca 30 idiomas, aunque no se detalla la cobertura del modelo.
- Integracion con llama.cpp y, por tanto, con cualquier servidor compatible con la API de OpenAI que use GGUF (endpoints compatibles segun las etiquetas).
- No se declaran capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: la plantilla de chat conversacional y el contexto de 32k tokens soportado en los ejemplos permiten mantener conversaciones multi-turno extensas; el modo de pensamiento puede desactivarse para reducir latencia cuando no se necesita razonamiento extendido.
- Generacion de codigo en pipelines de CI/CD: las etiquetas y el corpus de calibracion incluyen codigo y llamadas a herramientas, lo que facilita integrarlo como asistente de codigo con function calling en un servidor llama-server compatible con OpenAI.
- Asistente local offline: al ejecutarse con llama.cpp y pesos GGUF, puede desplegarse en un entorno sin conectividad, lo que encaja con el caso de uso de Atomic Chat (aplicacion de ejecucion local de modelos).
- Analisis de documentos largos: los 32k tokens cubiertos por la imatrix y usados en los comandos de ejemplo permiten resumir o extraer informacion de documentos extensos en un solo contexto.
- Razonamiento de multiples pasos con modo de pensamiento activado: para tareas que requieren trazas de razonamiento (matematicas, planificacion), basta con dejar `enable_thinking` activado; para aplicaciones sensibles a la latencia se desactiva por peticion.
- Evaluacion comparativa de cuantizaciones en produccion: las metricas publicadas (divergencia KL y acuerdo top-1) permiten elegir entre AD-Q4_K_M (mayor fidelidad, 354,4 GB) y AD-IQ2_M (ahorro de 136 GB) segun la restriccion de memoria del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de calidad de la cuantizacion frente a la referencia BF16 (perplejidad de la referencia: 2,3590 sobre 144 ventanas de 4.096 tokens del conjunto `eval_neutral`):

| Variante | Shards | Tamano en disco | Divergencia KL media | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| AD-Q4_K_M | 9 | 354,4 GB | 0,01114 | 96,86% |
| AD-IQ2_M | 5 | 218,1 GB | 0,05927 | 92,72% |
| Referencia BF16 | 1 | no disponible | 0 | 100% |

## Requisitos de hardware

- Espacio en disco y memoria: 354,4 GB para AD-Q4_K_M (9 shards) y 218,1 GB para AD-IQ2_M (5 shards), a los que hay que sumar la cache de contexto, los buffers del runtime y el sistema operativo, segun indica la model card.
- Evaluacion realizada en ocho GPU A100-SXM4-80GB con llama.cpp (`097cf33d9`), lo que da una idea del minimo practico: 640 GB de VRAM total en esa configuracion.
- No se han publicado estimaciones para consumer GPU; con 564B parametros totales, incluso activando solo 24B por token, el peso completo debe residir en memoria, lo que excluye tarjetas de consumo individuales (RTX 4090, 24 GB).
- Opciones de despliegue: llama-server de llama.cpp con soporte `bailingmoe3` y `-ngl 99`; se debe apuntar al primer shard y llama.cpp carga el resto desde el mismo directorio. Ejemplo: `llama-server -m AD-Q4_K_M/Ling-3.1-flash-AD-Q4_K_M-00001-of-00009.gguf -ngl 99 -c 32768 --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se identifica en la informacion proporcionada un modelo comparable del mismo tamano y tipo (MoE de aproximadamente 564B con 24B activos). La comparativa posible es entre las dos variantes cuantizadas del propio modelo:

| Variante | Shards | Tamano | Divergencia KL | Acuerdo top-1 | Licencia |
|---|---:|---:|---:|---:|---|
| AD-Q4_K_M | 9 | 354,4 GB | 0,01114 | 96,86% | MIT |
| AD-IQ2_M | 5 | 218,1 GB | 0,05927 | 92,72% | MIT |

## Limitaciones y advertencias

- Los GGUFs omiten la cabeza de prediccion de multiples tokens del modelo original, por lo que no ofrecen decodificacion especulativa nativa.
- AD-IQ2_M reduce 136 GB de disco a costa de una divergencia KL casi cinco veces mayor y de un acuerdo top-1 4,14 puntos inferior, lo que supone un compromiso claro para tareas sensibles a calidad.
- La perplejidad de referencia (2,3590) fue medida en un conjunto retenido de 144 ventanas de 4.096 tokens de `eval_neutral`; no implica evaluacion general.
- Riesgo de alucinacion habitual en modelos de lenguaje, no cuantificado en la informacion disponible.
- No se detallan sesgos ni cobertura lingüistica efectiva; los 30 idiomas del corpus de calibracion son una referencia de cuantizacion, no una declaracion de rendimiento.
- El modelo requiere llama.cpp con soporte `bailingmoe3`; versiones anteriores no cargaran los pesos.
- El modo de pensamiento esta activado por defecto en la plantilla de chat: en produccion conviene desactivarlo por peticion cuando la latencia importe.
- El tamano del repositorio (572,5 GB) y de las variantes dificultan el despliegue en entornos sin almacenamiento y VRAM masiva (640 GB en la evaluacion de referencia).
- Licencia MIT del modelo base: permite uso comercial con la obligacion de mantener el aviso de copyright y licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomicChat/Ling-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.1-flash
- Corpus de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- X de AtomicChat: https://x.com/atomic_chat_hq
