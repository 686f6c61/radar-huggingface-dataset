# kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4

## Resumen

ERNIE-5.5-Flash-Preview-WHT128-HLUT4 es una cuantizacion de 4 bits del modelo base baidu/ERNIE-5.5-Flash-Preview, un transformer de tipo mezcla de expertos (MoE) con 300.000 millones de parametros totales y 14.000 millones activos. La cuantizacion la publica el usuario kapitoshkina-ai bajo licencia Apache-2.0, derivada directamente del checkpoint maestro BF16 de Baidu en una sola pasada, sin doble cuantizacion FP4/FP8. El resultado ocupa 169,3 GB en el repositorio, con pesos de 4,125 bits por parametro y una columna vertebral (spine) no experta conservada en BF16/FP32.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware modesto: reduce el peso de los 42 capitulos MoE del backbone y de los 3 capitulos DSpark de borrador especulativo, manteniendo intactos el indexador disperso DSA y la cache KV de 1.048.576 tokens. La relevancia actual radica en que permite ejecutar un modelo de 300B en configuraciones que van desde una TPU v6e-1 en la nube hasta un puesto de trabajo local con GPUs AMD MI50 (gfx906) y aceleradores Tenstorrent Blackhole, sin necesidad de un appliance de gama alta.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. Muchos detalles de arquitectura y entrenamiento del modelo base no se detallan en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con indexador disperso DSA y borradores paralelos DSpark; cuantizacion WHT128-HLUT4 sobre spine BF16/FP32 |
| Parametros totales | 300.000 millones (300B) |
| Parametros activos | 14.000 millones (14B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16/FP32 con maestro BF16, 4,125 bits por parametro (WHT128-HLUT4, LDLQ en FP64) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos propios de la libreria bespokeontology-hlut4; checkpoint de 169,3 GB; runtime sin dividir de 157,65 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 42 capas de backbone y 3 capas nativas DSpark de borrador paralelo (model.mtp.{0,1,2}), que suman 23.040 expertos enrutados en 139,22 GiB. Incorpora un indexador disperso DSA y una cache KV de 1.048.576 tokens. La cuantizacion WHT128-HLUT4 se aplica en una sola pasada desde el checkpoint BF16 de 600 GB, cubriendo todos los expertos MoE del backbone y de DSpark, mientras que el spine no experto, el indexador DSA y la KV se mantienen en BF16/FP32 sin cuantizar. El autor declara verificacion SHA-256 y ausencia de doble cuantizacion FP4/FP8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card no documenta innovaciones de decodificacion mas alla de la decodificacion especulativa con arbol de 2 ramas (M=8, 2-branch speculative tree) y la atencion Flash-MLA dispersa sin scratch. Tampoco se detalla el proceso de destilacion o alineamiento del modelo original de Baidu.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento multi-paso y decodificacion especulativa con arbol de 2 ramas (M=8), con 57 de 176 victorias de la rama B segun la model card.
- Soporte de contexto largo de hasta 1.048.576 tokens, con prefill verificado a 276,5K tokens y contexto sin compactar de 1,02M.
- Capacidad de borrador paralelo DSpark (3 capas MTP) para acelerar la decodificacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidad de agentes y razonamiento multi-paso: no documentada explicitamente.
- Capacidad de vision o audio: no disponible.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, apoyandose en el indexador DSA para atencion dispersa.
- Generacion de codigo en pipelines: el modelo base ERNIE-5.5-Flash esta orientado a text-generation; puede integrarse en flujos de autocompletado o revision, aunque el soporte de tool calling no esta documentado.
- Atencion al cliente multilingue en ingles y chino: conversaciones multi-turno con contexto largo y latencia de decodificacion de 39-76 tok/s en TPU v6e-8 segun la model card.
- Investigacion sobre cuantizacion: sirve como caso de estudio de cuantizacion W4A16 con maestro BF16 y spine sin cuantizar, util para evaluar perdida de calidad en MoE de 300B.
- Despliegue en hardware heterogeneo: permite ejecutar un 300B en un puesto local con 5x AMD MI50 y 2x Tenstorrent Blackhole, o en una TPU v6e-1 en Colab, sin appliance dedicado.
- Prototipado en la nube con bajo coste: la model card documenta ejecuciones de ~0,13 USD en TPU v6e-1 Spot y ~1,05 USD en TPU v6e-8 Flex-Start, utiles para pruebas de concepto.
- Servicio de inferencia con cache KV persistente: el formato .kvblk de 2048 slots permite reutilizar contexto caliente (5,4-5,5M tok/s en la model card) en cargas de trabajo repetitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de rendimiento de sistema:

| Metrica | Hardware | Valor |
|---|---|---|
| Prefill M=2048 (INT8 Pallas) | TPU v6e-8 | 11.086,4 tok/s |
| Prefill M=2048 (INT8) | TPU v6e-1 | 423,03 tok/s |
| Decodificacion M=1/4/8 | TPU v6e-8 | 39,14 / 65,88 / 76,54 tok/s |
| Decodificacion DSpark | TPU v6e-8 | 45,26 tok/s |
| Decodificacion M=1/4/8 (AVX-512F, 44 hilos) | TPU v6e-1 | 4,088 / 13,539 / 15,427 tok/s |
| Prefill frio | 5x MI50 + 2x Blackhole | 1.047,2 tok/s |
| Prefill a 276,5K | 5x MI50 + 2x Blackhole | 756,2 tok/s |
| Decodificacion a 243,9K + arbol M=8 | 5x MI50 + 2x Blackhole | 55,71 tok/s |
| FlashIndexer 1M | TPU v6e-8 | 1,465 ms |
| Arranque en caliente | 5x MI50 + 2x Blackhole | 22,6 s |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 169,3 GB y el runtime sin dividir 157,65 GiB; con cuantizacion de 4,125 bpw el peso de los expertos es de 139,22 GiB y el spine BF16/FP32 anade el resto.
- GPU recomendadas: 5x AMD Instinct MI50 (gfx906, 128 GiB HBM2) combinadas con 2x Tenstorrent Blackhole P150A (64 GiB GDDR6) y 512 GiB DDR4 en la configuracion local documentada.
- TPU: TPU v6e-8 Trillium (249,94 GiB HBM) para All-HBM; TPU v6e-1 (31,25 GiB HBM) o TPU v5e-1 (15,75 GiB HBM) para ejecuciones reducidas.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) segun la informacion disponible; el modelo esta pensado para MI50, Blackhole y TPU.
- Opciones de despliegue: runtime propio en C++17 con HIP para gfx906 y TT-Metal para Blackhole; runtime Pallas/Mosaic en JAX 0.12.1 para TPU; notebook de Colab para TPU v6e-1 y v5e-1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el arranque en caliente es de 22,6 s y el prefill frio alcanza 1.047,2 tok/s en la configuracion local.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con alternativas. La comparacion se limita a caracteristicas estructurales frente al modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WHT128-HLUT4 | 300B totales / 14B activos | 1.048.576 | 4,125 bpw WHT128-HLUT4 | Apache-2.0 | Hugging Face, 1.595 descargas |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | 300B totales / 14B activos | 1.048.576 | BF16 (600 GB) | Apache-2.0 | Hugging Face |
| baidu/ERNIE-5.5-Flash-Preview | 300B totales / 14B activos | 1.048.576 | Original | Apache-2.0 | Hugging Face |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Calidad tras cuantizacion: no se aportan benchmarks que midan la perdida de calidad respecto al maestro BF16; la afirmacion de cuantizacion "sin perdida" en el spine no cubre los expertos.
- Alucinacion: no hay evaluaciones de fiabilidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no documentados.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y la cuantizacion deben verificarse por separado; el autor declara verificacion SHA-256.
- Hardware: no es desplegable en GPUs de consumo; requiere MI50, Blackhole o TPU, y el runtime propio (bespokeontology-hlut4, C++17/HIP/TT-Metal) no es estandar.
- Madurez: el repositorio se creo el 2026-11-25 y se actualizo el 2026-12-01; la model card incluye afirmaciones de rendimiento muy especificas que no se han verificado de forma independiente.
- Soporte de tool calling, agentes y modo thinking: no documentado, lo que limita su uso en pipelines de agentes sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Repositorio local C++17/HIP/TT-Metal: https://github.com/bespokeontology/ernie55-flash-preview-wht128-hlut4
- Runtime TPU: https://github.com/bespokeontology/ernie55-flash-preview-tpu
- Notebook de Colab: https://colab.research.google.com/github/bespokeontology/ernie55-flash-preview-tpu/blob/main/notebooks/ernie55_tpu_colab.ipynb
- Descarga del notebook: https://github.com/bespokeontology/ernie55-flash-preview-tpu/releases/download/v1.2.0-tpu-v6e8-all-hbm/ernie55_tpu_colab.ipynb
- Creditos de Google Cloud: https://developers.google.com/program/my-benefits
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
