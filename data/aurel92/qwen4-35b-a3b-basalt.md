# aurel92/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. El pack lo publica el usuario aurel92 para su fork de Basalt llamado anaelith, una herramienta de inferencia local orientada a GPU de consumo. El problema que resuelve es la distribucion de un modelo MoE multimodal de 35B parametros totales con cuantizacion NVFP4, junto con sus drafters de decodificacion especulativa y la torre de vision, todo en un unico fichero de 44,3 GiB.

La relevancia del pack esta en que integra en un solo artefacto el modelo base, un drafter MTP con su vocabulario propio, el block drafter DFlash 2 de RadixArk y la torre de vision, ademas de una copia int8 de las proyecciones densas para acelerar la ruta de prompt en tensor cores. Segun las mediciones del autor en una RTX 5090 Laptop (24 GB), la revision actual alcanza 14.850 tok/s de lectura de prompt a 16K tokens y 301-646 tok/s en decodificacion segun el tipo de salida.

El modelo es de tipo MoE con 35B parametros totales y 3B activos (segun el nombre), soporta entrada imagen-texto y se distribuye bajo licencia Apache 2.0. La libreria necesaria es `basalt` y el pack requiere una version concreta de anaelith (`v0.6.2-anaelith.15`, rama `one-079`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion del modelo) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context 1048576` en las pruebas del autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (cabecera de salida, embedding, tabla n-gram, fc y convoluciones del drafter), Q6_K / Q8_0 (proyecciones densas), int8 con escala FP32 por fila (copia `dense_i8`), BF16 (drafter opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero unico de 44,3 GiB); el modelo base subyacente esta en NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con capacidad multimodal de entrada imagen-texto. El pack anade tres componentes: un drafter MTP (multi-token prediction) con su propio vocabulario de borrador, el block drafter DFlash 2 de RadixArk y la torre de vision. Los expertos enrutados conservan los codigos y escalas NVFP4 calibrados de RadixArk (revision `7d83fac3`); la tabla n-gram de 20,3 GiB, la cabecera de salida y el embedding estan en Q8_0.

La innovacion tecnica principal del pack es la doble representacion de las proyecciones densas: junto a los bloques Q6_K / Q8_0 existe una copia int8 (`dense_i8`, una escala FP32 por fila) que la ruta de prompt lee en tensor cores, mientras que la decodificacion puede mantener los bloques Q6_K con `BASALT_I8_DECODE=0` (mas rapido en tarjetas de portatil con 896 GB/s). El drafter DFlash 2 se almacena redondeado para sus ventanas de decodificacion (proyecciones q, k, v, o y MLP como planos NVFP4; fc y convoluciones en Q8_0), lo que segun el autor ahorra unos 0,4 ms por ventana frente a un drafter en BF16. La tabla n-gram puede leerse desde SSD bajo demanda o mantenerse en RAM con `--ple-io ram`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo conversacion, salida estructurada y prosa.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida en el pack.
- Decodificacion especulativa mediante drafter MTP y block drafter DFlash 2, con vocabulario de borrador propio.
- Contexto largo: las pruebas del autor alcanzan 1.048.576 tokens de ventana maxima, con decodificacion medida tras 64K y 200K tokens.
- Generacion de codigo: el autor reporta pruebas con ocho prompts de codigo en modo greedy.
- Soporte de cuantizacion mixta NVFP4 / Q8_0 / Q6_K / int8 para ajustar velocidad y calidad.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el pack cabe en una RTX 5090 Laptop de 24 GB segun las mediciones del autor, lo que permite ejecutar un MoE de 35B en un portatil con 301-646 tok/s de decodificacion.
- Procesamiento de documentos largos: con contexto de hasta 1.048.576 tokens y una lectura de 64K a 200K tokens en 15 s, es adecuado para analizar contratos, informes o bases de codigo extensas en una sola pasada.
- Asistentes conversacionales de baja latencia: los 307 tok/s en modo conversacion y 630 tok/s en salida estructurada permiten respuestas interactivas con formato JSON validado.
- Generacion de codigo asistida: los 436-445 tok/s en prompts de codigo greedy lo hacen viable para autocompletado y generacion de funciones en entornos de desarrollo locales.
- Analisis de imagenes con descripcion textual: la torre de vision integrada permite tareas image-text-to-text como captioning, extraccion de datos de capturas o respuesta a preguntas sobre imagenes.
- Despliegue con decodificacion especulativa: los drafters MTP y DFlash 2 incluidos en el pack aceleran la generacion sin necesidad de configurar componentes externos.
- Experimentacion con cuantizacion mixta: la copia int8 de proyecciones densas y los bloques Q6_K permiten comparar rutas de prompt y decode en la misma maquina para optimizar el rendimiento.

## Benchmarks y rendimiento

Mediciones del autor en un Olares One (RTX 5090 Laptop GPU, 24 GB, 175 W), anaelith `one-076` con la revision anterior frente a `one-079` con la actual (`BASALT_I8_DECODE=0`, `--kv int8 --ple-io ram`, ejecuciones alternas con enfriamiento):

| Metrica | one-076 | one-079 |
|---|---:|---:|
| Lectura de prompt, 16K / 64K tokens (`basalt-bench`) | 8.760 / 8.430 tok/s | 14.850 / 14.410 tok/s |
| Decodificacion, conversacion / estructurada / prosa | 307 / 630 / 259 tok/s | 301 / 646 / 263 tok/s |
| Ocho prompts de codigo, greedy, media | 445 tok/s | 436 tok/s |
| `--max-context 1048576`: decodificacion tras 64K / 200K tokens | 222 / 185 tok/s | 220 / 198 tok/s |
| Lectura de 64K a 200K tokens | 27 s | 15 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 44,3 GiB en disco; con `--ple-io ram` la tabla n-gram de 20,3 GiB se carga en RAM del sistema, no en VRAM. El autor lo ejecuta en una GPU de 24 GB con cuantizacion NVFP4 de expertos y KV en int8.
- GPU recomendadas: RTX 5090 Laptop (24 GB, 175 W) verificada por el autor; por capacidad, cabria esperar RTX 4090 / 5090 de escritorio, A100 y H100, aunque no hay mediciones publicadas para estas.
- Cabe en GPU de consumo: si, en RTX 5090 Laptop con 24 GB segun las pruebas del autor; requiere ademas RAM suficiente para la tabla n-gram si se usa `--ple-io ram`.
- Opciones de despliegue: anaelith `v0.6.2-anaelith.15` (rama `one-079`) o una build de Basalt de esa rama; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 14.850 tok/s de lectura de prompt a 16K tokens, 301-646 tok/s de decodificacion segun tipo de salida, 436 tok/s en codigo greedy y 15 s para leer de 64K a 200K tokens.
- Almacenamiento: el fichero `.basalt` requiere 44,3 GiB; la tabla n-gram puede residir en SSD y leerse bajo demanda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | hasta 1.048.576 tokens | Apache 2.0 | `.basalt` (NVFP4 mixto) | Hugging Face, libreria `basalt` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (BF16 presumiblemente) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | NVFP4 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

Las tres alternativas son modelos fuente o componentes del mismo modelo base, no modelos independientes; no se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- El pack requiere una version concreta de anaelith (`v0.6.2-anaelith.15`, rama `one-079`); builds anteriores deben usar la revision `3b7fc176`.
- El formato `.basalt` es propietario de la herramienta Basalt y no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La tabla n-gram de 20,3 GiB debe residir en SSD o RAM; en equipos con poca memoria del sistema puede degradar el rendimiento.
- Las mediciones de rendimiento provienen de una unica configuracion (RTX 5090 Laptop, 24 GB, 175 W) y no se han verificado en otros hardware.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- No se especifican los idiomas soportados; el soporte multilingue no esta confirmado.
- La licencia Apache 2.0 permite uso comercial, pero el autor del pack no ofrece garantias sobre la calidad del empaquetado ni sobre la calibracion NVFP4 de RadixArk.
- El modelo base es de diciembre de 2026 segun la fecha de creacion del repo; verificar la vigencia de la version de anaelith recomendada antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aurel92/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio anaelith: https://github.com/aamsellem/anaelith
- Repositorio Basalt: https://github.com/jesdga95/basalt
