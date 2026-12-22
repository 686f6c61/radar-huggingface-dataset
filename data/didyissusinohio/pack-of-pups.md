# didyissusinohio/Pack-of-Pups

## Resumen

Pack of Pups es un modelo de lenguaje de tipo mixture of experts (MoE) con pesos ternarios, desarrollado por didyissusinohio (marca LoyalAI) y publicado en Hugging Face. Se trata de un fine-tune del modelo base Qwen/Qwen4-35B-A3B, del que hereda la arquitectura de 35.000 millones de parametros totales con unos 3.000 millones activos por token, pero cuyos pesos de expertos se almacenan en formato ternario (-1, 0, +1), lo que reduce el peso en disco a 11,6 GB (16,05 GB incluyendo tokenizer, plantilla de chat y la tabla de busqueda "Engram").

El modelo esta orientado a asistentes personales y despliegue local: sigue instrucciones, ejecuta llamadas a herramientas, razona antes de responder mediante un modo "thinking" y soporta conversaciones multi-turno. La revision publicada incorpora una actualizacion de 22 proyecciones de atencion para corregir rechazos en preguntas de historia factual, manteniendo los mismos expertos ternarios, tabla Engram y layout de archivos.

Su relevancia radica en la compression extrema: frente a los 111,04 GB que ocuparia el mismo modelo en 16 bits, Pack of Pups ocupa 16,05 GB, unas 6,9 veces menos, lo que facilita su ejecucion en hardware de gama alta de consumo o en servidores con VRAM limitada, a costa de una perdida media de rendimiento del 8 % respecto al modelo base en los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pesos ternarios y tabla de busqueda Engram |
| Parametros totales | 35.000 millones (aprox.) |
| Parametros activos | 3.000 millones (aprox.) por token |
| Longitud de contexto | 131.072 tokens (max-model-len configurado en vLLM) |
| Tipos de cuantizacion | Ternaria (-1, 0, +1) en expertos y Engram; 8 bits en atencion y capas compartidas; requiere desempaquetado a bf16 para vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados con script unpack.py que genera carpeta bf16 estandar |

## Arquitectura y entrenamiento

Pack of Pups es un modelo MoE de 40 capas. Cada capa contiene 256 expertos pequenos ("pups") y un experto compartido que procesa todos los tokens. El router activa 8 expertos por token en cada capa, pudiendo seleccionar un conjunto distinto para el token siguiente. Todos los pesos de los expertos se almacenan en ternario (-1, 0, +1), mientras que las proyecciones de atencion y las capas compartidas se guardan mayoritariamente en 8 bits. Ademas, el modelo incorpora una tabla de busqueda denominada Engram con 20.500 millones de entradas ternarias (4,42 GB), que puede residir en SSD y suma capacidad de memoria sin incrementar el conteo de parametros del transformer.

El modelo deriva de Qwen4-35B-A3B, tambien bajo Apache 2.0, del que se modificaron los pesos y se eliminaron las partes de vision. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La revision publicada actualiza 22 proyecciones de atencion para mitigar rechazos en preguntas de historia factual; los benchmarks reportados corresponden al primer checkpoint y no se han vuelto a ejecutar tras esa actualizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento ("thinking") activado por defecto y desactivable mediante `enable_thinking: false`.
- Soporte de tool calling / function calling, con parser de herramientas `qwen3_coder` y parser de razonamiento `qwen3` en vLLM.
- Ejecucion de tareas de varios pasos con memoria y uso de herramientas (evaluado en BFCL v4).
- Razonamiento sobre historias largas (MuSR) y resolucion de problemas de usuario (tau2-bench, tau3-bench).
- Generacion de codigo (evaluado en MBPP+).
- Seguimiento de instrucciones (IFEval, IFBench).
- Capacidades multilingues: no disponible.
- Capacidades de vision: eliminadas respecto al modelo base.

## Casos de uso

- Asistente personal local: el modelo cabe en 16,05 GB en disco y puede servirse con vLLM en una unica GPU, gestionando conversaciones multi-turno con contexto de hasta 131.072 tokens y modo thinking para tareas de planificacion.
- Automatizacion de atencion al cliente con herramientas: gracias al soporte de function calling y al parser `qwen3_coder`, puede invocar APIs de consulta de pedidos, clima o estado de cuentas dentro de flujos conversacionales.
- Agentes de multiples pasos en entornos de banca o comercio: los resultados en tau2-bench (78,8) y tau3-bench (71,9) indican que el modelo mantiene el 92-99 % del rendimiento del Qwen 4 35B en tareas de resolucion de problemas con herramientas.
- Generacion de codigo asistida en pipelines de desarrollo: con MBPP+ de 65,3, puede integrarse en tareas de autocompletado o generacion de pruebas donde el ahorro de VRAM sea prioritario frente al maximo rendimiento.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 11,6 GB de pesos ternarios, es viable en GPUs de 24 GB tras desempaquetado a bf16 o mediante cuantizacion adicional, aunque el proceso de unpack necesita unos 112 GB de disco libre.
- Investigacion sobre cuantizacion ternaria y MoE: el modelo sirve como referencia reproducible para estudiar el impacto de pesos ternarios en tareas de razonamiento, herramientas e instrucciones, con benchmarks comparativos frente al modelo base en 16 bits.
- Asistente con memoria externa en SSD: la tabla Engram de 4,42 GB puede mantenerse fuera de la VRAM, lo que permite ampliar la memoria del modelo en equipos con almacenamiento rapido y VRAM limitada.

## Benchmarks y rendimiento

Resultados publicados por el autor (primer checkpoint, comparados con Qwen 4 35B en 16 bits):

| Capacidad | Benchmark | Pack of Pups | Qwen 4 35B | Porcentaje conservado |
|---|---|---:|---:|---:|
| Resolucion de problemas de usuario | tau2-bench | 78,8 | 79,9 | 99 % |
| Completado de tareas | tau3-bench (incluye banca) | 71,9 | 77,8 | 92 % |
| Herramientas y memoria | BFCL v4 (overall) | 67,2 | 70,4 | 96 % |
| Seguimiento de instrucciones | IFEval | 80,0 | 87,1 | 92 % |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 41,0 | 53,0 | 77 % |
| Razonamiento sobre historias largas | MuSR | 63,3 | 66,4 | 95 % |
| Escritura de codigo | MBPP+ | 65,3 | 70,9 | 92 % |
| Media conservada | | | | 92 % |

La media se calcula sobre estos siete tests y excluye matematicas. Los resultados no se han vuelto a medir tras la actualizacion de factuality.

## Requisitos de hardware

- Peso en disco: 16,05 GB descargados (11,6 GB de pesos ternarios mas 4,42 GB de Engram mas tokenizer y plantilla).
- Desempaquetado: requiere unos 112 GB de espacio libre adicional para generar la carpeta bf16 que carga vLLM; puede ejecutarse en CPU o en GPU con `--device cuda`.
- VRAM estimada para inferencia con vLLM: no disponible de forma explicita; el autor indica que sirvio el modelo en una unica H200 con `--max-model-len 131072`.
- GPUs recomendadas: H200 segun el autor; por tamano de pesos, GPUs de 24 GB o superiores podrian ser suficientes para contextos reducidos, aunque no se confirma en la documentacion.
- Opciones de despliegue: vLLM 0.35.0 con `--hf-overrides '{"architectures":["Qwen4ExpForConditionalGeneration"]}'`, `--language-model-only`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 20, min-p 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack of Pups | 35B totales / 3B activos, ternario | 131.072 | Media del 92 % respecto a Qwen 4 35B en 7 benchmarks | Apache 2.0 | Hugging Face (143 descargas, 0 likes) |
| Qwen 4 35B A3B | 35B totales / 3B activos, 16 bits | no disponible | Referencia (100 %) | Apache 2.0 | Hugging Face, modelo base |
| Otros MoE ternarios | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo documentado es el modelo base Qwen4-35B-A3B, del que Pack of Pups conserva el 92 % medio de rendimiento con una reduccion de tamano de 6,9 veces. No se dispone de datos de otros modelos ternarios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede dar fechas, cifras y atribuciones incorrectas; las afirmaciones concretas deben verificarse contra fuentes fiables.
- La actualizacion de factuality no se ha validado con nuevos benchmarks; las puntuaciones publicadas corresponden al primer checkpoint.
- Perdida de rendimiento respecto al modelo base: 8 % de media, con caidas mas pronunciadas en IFBench (77 % conservado) y tau3-bench (92 %).
- No se documentan sesgos conocidos, pero al derivar de Qwen4-35B-A3B puede heredar los del modelo base.
- Idiomas soportados no disponibles; no hay garantia documentada de rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion respecto al modelo base Qwen4-35B-A3B.
- El proceso de despliegue no es directo: requiere descargar, desempaquetar a bf16 con unos 112 GB de disco libre y configurar overrides especificos en vLLM.
- No se documentan opciones de cuantizacion adicional (GGUF, AWQ, GPTQ) ni soporte en llama.cpp u Ollama, lo que limita su uso fuera de vLLM.
- El modelo tiene muy poca adopcion (143 descargas, 0 likes) y una unica revision publicada, lo que reduce la evidencia comunitaria sobre su estabilidad en produccion.
- Las capacidades de vision del modelo base fueron eliminadas, por lo que no procesa imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/didyissusinohio/Pack-of-Pups
- Pagina del proyecto: https://loyal.ai/packofpups
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- tau2-bench: https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- tau3-bench: https://github.com/sierra-research/tau2-bench/tree/v1.0.1
- BFCL leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
