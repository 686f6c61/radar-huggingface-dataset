# melser/es-en-translate-tiny-en-es-v67

## Resumen

`melser/es-en-translate-tiny-en-es-v67` es un modelo de traduccion automatica neuronal encoder-decoder de la familia Marian/OPUS, desarrollado por el usuario melser como ajuste fino de `Helsinki-NLP/opus-mt-en-es`. Traduce del ingles al espanol y esta disenado explicitamente para escenarios de baja latencia y alta concurrencia, donde una cierta perdida de calidad es aceptable a cambio de velocidad.

Con 69,5 millones de parametros, es un modelo compacto que puede ejecutarse en CPU o en GPU modestas, lo que lo hace adecuado para despliegues de traduccion masiva o en tiempo real. Esta es la version v67 de la familia de estudiantes `es-en-translate`, construida con datos de longitud mixta (lengthmix) y adaptacion al dominio social. El modelo se distribuye bajo licencia Apache 2.0 e incluye una exportacion a CTranslate2 en int8 para despliegue optimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian encoder-decoder (transformer seq2seq) |
| Parametros totales | 69.075.945 (69,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (exportacion CTranslate2 incluida en `ctranslate2/tiny-en-es-int8`) |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); CTranslate2 int8 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian/OPUS, un transformer encoder-decoder estandar para traduccion automatica neuronal, heredado de `Helsinki-NLP/opus-mt-en-es`. El entrenamiento se realizo en dos fases: primero una fase de "lengthmix" con 20.000 pares originales mas 5.000 pares concatenados de 3 a 5 frases (300 pasos), y despues una adaptacion al dominio social en la que texto social monolingue fue traducido por `hy-mt3-1.8b`, filtrado con comet-qe permisivo y mezclado con los datos de lengthmix (800 pasos totales de adaptacion social para el modelo base).

El checkpoint v67 mantiene la seleccion de v66: la continuacion social escalada no aporto una mejora clara y fue descartada. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Traduccion de texto del ingles al espanol, unica direccion declarada en el pipeline (`translation`, en→es).
- Generacion de texto seq2seq con decodificacion por haz (beam search); se recomienda beam 2 por defecto.
- Procesamiento por lotes (batch) eficiente, con soporte para `max_len` de 256 en evaluacion.
- Ejecucion en CPU y GPU mediante Transformers o CTranslate2.
- No se declaran capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingue mas alla de en/es.

## Casos de uso

- Traduccion masiva de contenido en servidor CPU: con 17,76 frases/s en un Xeon (batch 32, intra_threads 4) y 69,5 M de parametros, es viable traducir grandes volumenes de texto en infraestructura sin GPU.
- Traduccion de alta concurrencia en GPU: los 106,56 frases/s en una Tesla T4 (CTranslate2 int8, batch 96) permiten atender peticiones simultaneas en servicios de traduccion en tiempo real.
- Localizacion de interfaces y documentacion tecnica en ingles a espanol: el modelo esta orientado a frases cortas y medias (max_len=256), adecuado para cadenas de UI, correos y documentacion.
- Traduccion de contenido social y conversacional: la adaptacion al dominio social (texto social filtrado con comet-qe) lo hace apropiado para comentarios, publicaciones y mensajes informales.
- Preprocesado en pipelines de datos para LLM: traducir corpus en ingles a espanol antes de alimentar un modelo mayor, con el coste computacional minimo de un modelo tiny.
- Servicios edge o embebidos: el tamano de 0,3 GB del repositorio y la exportacion int8 permiten desplegarlo en entornos con recursos limitados donde modelos mayores no caben.
- Traduccion por lotes en CI/CD o tareas programadas: su bajo coste permite integrarlo en pipelines de generacion de documentacion o informes bilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor con la exportacion CTranslate2 int8 y beam 2 (en→es):

| Benchmark | Frases | BLEU |
|---|---|---|
| WMT24++ es-MX | 959 | 34,19 |
| FLORES-200 devtest | 1012 | 23,57 |
| OPUS test | 300 | 36,21 |

Rendimiento medido (en→es):

| Entorno | Velocidad |
|---|---|
| Tesla T4, CTranslate2 int8, batch 96 | 106,56 frases/s |
| Xeon CPU, batch 32, intra_threads 4 | 17,76 frases/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 69,5 M de parametros, el modelo en fp32 ocupa aproximadamente 0,28 GB de pesos y en int8 alrededor de 0,07 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: el autor aporta mediciones en Tesla T4; por tamano, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con amplio margen.
- CPU: viable y medido (17,76 frases/s en Xeon con 4 hilos).
- Opciones de despliegue: Transformers (`MarianMTModel`/`MarianTokenizer`) y CTranslate2 (exportacion int8 incluida en el repositorio).
- Latencia y throughput: 106,56 frases/s en T4 (batch 96) y 17,76 frases/s en Xeon (batch 32); beam 1 es mas rapido que beam 2 pero con calidad ligeramente inferior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `melser/es-en-translate-tiny-en-es-v67` | 69,5 M | no disponible | Apache 2.0 | Ajuste fino de OPUS-MT con adaptacion social; exportacion CTranslate2 int8 |
| `Helsinki-NLP/opus-mt-en-es` | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base del que deriva |
| `hy-mt3-1.8b` | 1,8 B (segun nombre) | no disponible | no disponible en la informacion | Usado por el autor para generar datos sociales de entrenamiento |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo traduce en direccion en→es; no se declara soporte para es→en.
- Calidad inferior a modelos mayores: el propio autor lo orienta a escenarios donde "cierta perdida de calidad es aceptable".
- Riesgo de alucinacion y errores de traduccion inherente a modelos seq2seq pequenos, especialmente en frases largas o dominios especializados.
- Longitud de contexto no documentada; las evaluaciones usan max_len=256, por lo que textos mas largos deben dividirse.
- Los datos de entrenamiento provienen de corpus OPUS y de traducciones generadas por `hy-mt3-1.8b`; el autor recomienda revisar las licencias de los corpus OPUS subyacentes antes de redistribuir.
- El filtrado de datos sociales con comet-qe es permisivo, lo que puede introducir ruido en el dominio social.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta; sin validacion externa de la comunidad.
- La licencia Apache 2.0 cubre el modelo, pero no necesariamente los datos de entrenamiento subyacentes.

## Enlaces

- Hugging Face: https://huggingface.co/melser/es-en-translate-tiny-en-es-v67
- Repositorio de scripts de entrenamiento y evaluacion: https://github.com/nglmercer/es-en-translate
- Notas de version y metricas completas: https://github.com/nglmercer/es-en-translate/blob/main/release/README.md
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
