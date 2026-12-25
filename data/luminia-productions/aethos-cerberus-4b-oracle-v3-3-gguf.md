# Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF

## Resumen

AETHOS Cerberus-4B Oracle v3.3 es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 B) especializado en tareas auxiliares de triaje, compresion de trazas y enrutamiento de herramientas. Lo desarrolla Luminia Privacy Labs (Luminia Productions) y se distribuye como GGUF cuantizado en Q8_0, con un peso de 4,48 GB. Su funcion principal es actuar como "sidecar" de baja latencia junto a un modelo de razonamiento mayor, monitorizando trazas de ejecucion multi-paso, detectando bucles y comprimiendo salidas de compiladores, CI y volcados de depuracion.

El modelo esta orientado a ciberseguridad, higiene frente a inyeccion de prompts y enrutamiento canonico de herramientas, con soporte para espanol no declarado y si para ingles, neerlandes y frances. La ficha y los repositorios del autor lo presentan como una Research Preview de pesos abiertos: las variantes de produccion (AETHOS PALAMEDES) y el pipeline de verificacion determinista no se publican. Su relevancia actual radica en que propone un patron de arquitectura "modelo grande + sidecar pequeno" para agentes autonomos, con cuantizacion Q8_0 pura (0 % Q4) y ejecucion en GPUs de 6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas del repo: gguf, aethos, cerberus, oracle; no se especifica tipo de transformer ni mezcla de expertos) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de `llama-server` de la model card; la card menciona 1M nativo para otros modelos de la suite, no para este) |
| Tipos de cuantizacion | Q8_0, con cuantizacion de cache KV q8_0 (`-ctk q8_0 -ctv q8_0`) segun el ejemplo de despliegue |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna: no se indica si es un transformer denso, una mezcla de expertos o un modelo hibrido, ni el numero de capas, cabezas de atencion o dimension del estado oculto. Los metadatos del Hub cifran los parametros en 4.205.751.296, coherente con un modelo de ~4,2 B, y el paquete se distribuye en formato GGUF con cuantizacion Q8_0 pura (segun la model card, 0 % Q4). El nombre del fichero de pesos incluye el sufijo "neuro-oracle", pero no se especifica que implica tecnicamente.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones multilingues), ni si hubo fase de RLHF, DPO o ajuste por instrucciones. La model card declara evaluaciones deterministas con `temp=0.0` y `pass@1` sobre 40 tareas (esquema JSON de seguridad, matematicas criptograficas, verificacion con Z3/SMT y algebra lineal cuantica), pero sin describir el harness ni el metodo de entrenamiento. Las innovaciones citadas por el autor son de diseno operativo (deteccion de bucles, flagging de frontera no explorada, handoff con anclaje de hash) mas que de arquitectura de red.

## Capacidades

- Generacion de texto con perfil conversacional y de triaje auxiliar.
- Deteccion autonoma de bucles en trazas de herramientas multi-paso y senalizacion de archivos, endpoints o hipotesis no exploradas (lateral-pivot signals).
- Compresion de registro: destilacion de salidas de compilador, trazas de CI y volcados multiarchivo en handoffs estructurados con anclas de hash.
- Higiene frente a inyeccion de prompts presente en registros, diffs u otros contenidos no confiables.
- Enrutamiento canonico de herramientas: mapeo de peticiones ambiguas con multiples herramientas a esquemas canonicos.
- Cumplimiento de esquemas JSON estrictos (la model card reporta 3/3 en un test de esquema de seguridad con `temp=0.0`).
- Razonamiento matematico y de verificacion (matematicas criptograficas, Z3/SMT, algebra lineal cuantica) segun los tests declarados.
- Capacidades multilingues en ingles, neerlandes y frances; no se declara espanol.
- Integracion con `llama.cpp`, `llama-server`, Ollama y LM Studio, con soporte de plantilla Jinja (`--jinja`), lo que permite tool calling si la plantilla lo expone (no detallado).
- Uso como sidecar concurrente de un modelo principal (Shogun-20B-Apex v2.0 o Shogun-35B v3.3), segun el propio autor.

## Casos de uso

- Monitorizacion de agentes en ejecucion: se ejecuta en paralelo a un modelo principal de razonamiento para escanear las trazas de llamadas a herramientas en tiempo real y emitir alertas de bucle o de frontera no explorada, evitando razonamientos largos sin progreso.
- Compresion de salidas de compilacion y CI: convierte logs extensos de compiladores y pipelines de integracion continua en resumenes estructurados anclados por hash, de modo que el modelo principal reciba solo la senal relevante y no sature su contexto.
- Enrutamiento de herramientas en asistentes con muchas funciones: normaliza peticiones ambiguas de usuario hacia esquemas canonicos de funciones, reduciendo errores de seleccion de herramienta en sistemas con decenas de API.
- Triaje de seguridad en pipelines de revision: procesa diffs y registros no confiables con higiene frente a inyeccion de prompts y devuelve un resumen de nivel ejecutivo con hallazgos priorizados.
- Despliegue en equipos de 6 GB de VRAM: su tamano (4,48 GB en Q8_0) permite ejecutarlo en GPUs modestas como una RTX 3060 Laptop, lo que encaja en portatiles de desarrollo o entornos de borde con baja latencia.
- Validacion de salidas estructuradas JSON: su cumplimiento de esquemas estrictos lo hace util como capa de verificacion para extractores de datos donde el formato de salida es critico.
- Evaluacion de tareas criptograficas y de verificacion formal: el autor lo valida en tareas de matematicas criptograficas y Z3/SMT, por lo que puede servir como asistente en revisiones de contratos o demostraciones formales sencillas.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor, con evaluacion determinista (`pass@1`, `temp=0.0`) sobre 40 tareas. No se comparan con modelos externos.

| Benchmark declarado | Resultado |
|---|---|
| Esquema JSON estricto de seguridad | 100 % (3/3) |
| Matematicas criptograficas | 80 % (4/5) |
| Verificacion criptografica con Z3 / SMT | 67 % (2/3) |
| Algebra lineal cuantica | 60 % (6/10) |
| Salidas vacias o filtradas en 40 tareas | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,48 GB para el fichero GGUF en Q8_0, mas consumo de cache KV; con `-c 16384` y cache KV en q8_0 (`-ctk q8_0 -ctv q8_0`) se necesita margen adicional, pero el autor afirma que cabe en cualquier GPU de 6 GB.
- GPU recomendadas: RTX 3060 Laptop 6 GB (el autor cita mas de 100 tok/s), y por encima cualquier GPU de 6 GB o mas.
- Cabe en GPUs consumer: si, en modelos con 6 GB o mas de VRAM.
- Opciones de despliegue: `llama.cpp` y `llama-server` (ejemplo del autor con `-ngl 99 -c 16384 -np 1 -ctk q8_0 -ctv q8_0 -fa on --jinja`), Ollama y LM Studio (etiquetados en el repo), con endpoints compatibles.
- Latencia y throughput: segun el autor, mas de 100 tok/s en una RTX 3060 Laptop 6 GB y latencia por debajo del segundo como sidecar; no se aportan mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETHOS Cerberus-4B Oracle v3.3 (GGUF Q8_0) | 4,2 B | 16.384 (segun config de ejemplo) | 100 % esquema JSON de seguridad; 80 % matematicas criptograficas; 60 % algebra lineal (tests propios) | Apache-2.0 | Hugging Face (pesos abiertos, Research Preview) |
| AETHOS Shogun-20B-Apex v2.0 | ~20 B | 1M (declarado por el autor) | No disponible en esta busqueda | No disponible | Hugging Face, en la misma organizacion |
| AETHOS Shogun-35B v3.3 | ~35 B | 1M (declarado para la familia) | No disponible en esta busqueda | No disponible | Hugging Face, en la misma organizacion |
| AETHOS PALAMEDES (hosted) | No disponible | No disponible | No disponible | Propietaria | Solo plataforma del autor |

No se dispone de datos de terceros comparables con el mismo enfoque de sidecar de triaje; los modelos de la misma organizacion aparecen solo como contexto de familia.

## Limitaciones y advertencias

- Los benchmarks son propios y limitados (40 tareas), sin ediciones estandar ni evaluacion independiente; los porcentajes deben tratarse como indicativos.
- La arquitectura no se describe: se desconoce si es densa o de mezcla de expertos, y no hay datos de entrenamiento ni de alineacion.
- Idiomas declarados: ingles, neerlandes y frances; el espanol no esta listado, por lo que su calidad en castellano no esta garantizada.
- El contexto de ejemplo es 16.384 tokens; no se documenta un limite maximo verificado ni comportamiento en contextos mas largos.
- Riesgo de alucinacion no cuantificado; en tareas de criptografia y verificacion formal los resultados del propio autor son del 60-80 %, lo que implica errores frecuentes en casos complejos.
- Etiqueta "Research Preview" en la model card: el autor advierte de que las variantes de produccion y el pipeline de verificacion no son publicos.
- Licencia Apache-2.0, permisiva para uso comercial, pero sin garantias de soporte ni mantenimiento; el repositorio tiene solo 1 like y 1.126 descargas, por lo que la comunidad de usuarios es muy reducida.
- Las afirmaciones comerciales de la model card (por ejemplo, reduccion de modelos de 30-70 B a 24 GB sin degradacion Q4) no estan respaldadas por datos publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Cerberus-4B-Oracle-v3.3-GGUF
- Modelo relacionado (Shogun-20B-Apex): https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo relacionado (Shogun-35B v3.3): https://huggingface.co/Luminia-productions/AETHOS-Shogun-35B-v3.3-GGUF
- Plataforma del autor: https://platform.luminiaproductions.com
- Web del autor: https://luminiaproductions.com
- Pagina de contacto: https://luminiaproductions.com/contact/
- SDK de Python: https://github.com/luminiaproductions-ai/luminia-sdk-python
- Harness de evaluacion: https://github.com/luminiaproductions-ai/aethos-eval-harness
