# debdut/paxa-poopeyasr-50m-fp16

## Resumen

Paxa PoopeyASR-50M (MLX FP16) es una conversion a FP16 sin cuantizar del modelo de reconocimiento automatico del habla (ASR) paxalabs/paxa-poopeyasr-50m, publicada por el usuario debdut en Hugging Face. El modelo tiene 50.531.787 parametros (unos 50,5 millones) y ocupa 101,09 MB en un unico fichero `model.safetensors`, lo que lo situa en la categoria de modelos ASR muy ligeros, aptos para ejecucion local y en dispositivos con recursos limitados.

Su rasgo diferencial es que cubre tailandes, ingles, cambio de codigo (code-switching) tailandes-ingles e isan, con soporte tanto de transcripcion de clip completo como de streaming por bloques de 640 ms con latencia acotada, y devuelve marcas de tiempo a nivel de silaba con resolucion de 20 ms. La libreria declarada es MLX (el framework de Apple para silicio propio), por lo que el formato esta pensado para ejecucion en Mac con chip Apple.

La relevancia actual radica en que los modelos ASR multilingues de menos de 100 MB con streaming y timestamps siguen siendo escasos para lenguas del sudeste asiatico, y este modelo ofrece una alternativa abierta (CC-BY-SA-4.0) con metricas publicadas sobre FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; la model card no detalla el tipo de red) |
| Parametros totales | 50.531.787 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por clip o en bloques de 640 ms en streaming) |
| Tipos de cuantizacion | FP16 sin cuantizar (conversion MLX); no se listan otras cuantizaciones |
| Idiomas soportados | tailandes (th), ingles (en), code-switching th-en, isan |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (MLX, FP16) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (tipo de encoder/decoder, atencion, etc.), solo que se trata de una conversion a MLX en FP16 del modelo original `paxalabs/paxa-poopeyasr-50m`. Los detalles disponibles apuntan a un diseno orientado a streaming: el modelo mantiene un estado acotado con `BACK=12` chunks y `SLOTS=8`, y emplea dos cabezas `cut` distintas, una para transcripcion de clip completo y otra para streaming, lo que permite alternar entre ambos modos sin cambiar de pesos.

El modelo trabaja con una resolucion de trama de 20 ms para las marcas de tiempo de silaba y procesa audio en bloques de 640 ms en modo streaming. No se han publicado en la informacion disponible datos sobre el numero de tokens de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO (poco habituales en ASR). Tampoco hay informacion sobre innovaciones tecnicas adicionales mas alla del esquema de streaming y las cabezas duales.

## Capacidades

- Reconocimiento automatico del habla en tailandes (escritura tailandesa) e ingles (minusculas en alfabeto latino, con espacios y apostrofes).
- Soporte de cambio de codigo (code-switching) tailandes-ingles dentro de una misma locucion.
- Reconocimiento de isan (variedad linguistica del nordeste de Tailandia).
- Transcripcion de clip completo y transcripcion en streaming con latencia acotada (bloques de 640 ms).
- Marcas de tiempo a nivel de silaba con resolucion de 20 ms, devueltas en segundos en el campo `syllables`.
- Interfaz de linea de comandos (`infer_mlx.py`) con flag `--stream` y API de Python (`Model.load`, `transcribe`, `stream().feed`, `stream().finish`).
- No se mencionan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso (no aplican a un modelo ASR).

## Casos de uso

- Subtitulado y transcripcion de contenido en tailandes e ingles: el modelo devuelve marcas de tiempo por silaba con resolucion de 20 ms, lo que permite generar subtitulos sincronizados sin un alineador externo.
- Asistentes de voz en tiempo real en tailandes: el modo streaming con bloques de 640 ms y latencia acotada lo hace adecuado para dictado o comandos de voz en aplicaciones locales.
- Transcripcion de reuniones o llamadas con code-switching th-en: el modelo esta entrenado para alternar entre ambos idiomas en una misma frase, escenario comun en entornos profesionales tailandeses.
- Procesamiento de audio en dispositivos Apple con recursos limitados: al ser un modelo MLX de 50,5 M de parametros y 101 MB, puede ejecutarse en Mac con chip Apple sin GPU dedicada.
- Archivado y busqueda de audio en isan: cubre una variedad linguistica poco representada en modelos ASR comerciales, util para digitalizar contenido regional.
- Pipelines de transcripcion por lotes: con un RTFx publicado de 242,46x en el benchmark, es viable procesar grandes volumenes de audio en poco tiempo en hardware modesto.
- Integracion en aplicaciones de atencion al cliente en tailandes: la API de streaming permite alimentar respuestas parciales mientras el usuario habla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 8 muestras `en` y 8 muestras `th` de FLEURS:

| Metrica | Global | Ingles (en) | Tailandes (th) |
|---|---|---|---|
| Tiempo de carga | 0,040 s | no disponible | no disponible |
| RTFx | 242,46x | 156,37x | 505,08x |
| WER | 28,96% | 16,67% | no disponible |
| CER | 7,45% | 7,10% | 7,80% |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc., no aplicables a un modelo ASR) ni comparaciones con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser FP16 con 50,5 M de parametros, el peso ocupa unos 101 MB; el consumo total de memoria es muy bajo (del orden de cientos de MB incluyendo buffers de streaming), aunque no se da una cifra oficial.
- GPU recomendadas: el modelo esta en formato MLX, por lo que el objetivo principal es Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se indica compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: si, en cualquier Mac con chip Apple; en el ecosistema NVIDIA requeriria conversion previa, no documentada en la model card.
- Opciones de despliegue: libreria MLX con el script `infer_mlx.py` (CLI y API Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 242,46x global (156,37x en ingles, 505,08x en tailandes) y tiempo de carga de 0,040 s segun el benchmark del autor; latencia de streaming acotada por bloques de 640 ms.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (ASR ligero para tailandes/ingles). No disponible.

## Limitaciones y advertencias

- El benchmark se realizo sobre solo 16 muestras (8 en ingles y 8 en tailandes) de FLEURS, por lo que las metricas tienen alta varianza y no deben extrapolarse a dominios generales.
- El WER global de 28,96% y el WER en ingles de 16,67% indican una tasa de error apreciable; no es un modelo de precision de nivel produccion para transcripcion critica sin revision humana.
- El modelo esta en formato MLX, lo que restringe su uso directo a entornos Apple; no se documenta una ruta de despliegue para GPU NVIDIA o CPU generica.
- La licencia CC-BY-SA-4.0 es copyleft: obliga a atribucion y a compartir derivados bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- No se han publicado detalles sobre sesgos, composicion del dataset de entrenamiento ni comportamiento fuera de los idiomas declarados (th, en, isan).
- El soporte de ingles se limita a minusculas en alfabeto latino con espacios y apostrofes, lo que puede afectar a la normalizacion de texto en produccion.
- No se documentan mecanismos de mitigacion de alucinacion en ASR (inserciones o sustituciones de texto no presentes en el audio), un riesgo conocido en modelos de este tipo.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/paxa-poopeyasr-50m-fp16
- Modelo original: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
