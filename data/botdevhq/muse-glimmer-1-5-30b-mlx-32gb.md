# botdevhq/Muse-Glimmer-1.5-30B-MLX-32GB

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por Meta Superintelligence Labs, publicado en su version base como `meta-models/Muse-Glimmer-1.5-30B`. Esta ficha corresponde a un repack no oficial realizado por `botdevhq`, que convierte la cuantizacion INT4 oficial de Meta (entrenada con quantization-aware training) al formato MLX para su ejecucion en Macs con Apple Silicon, manteniendo las escalas en F16 de forma bit-exacta respecto al original.

El paquete incluye tanto los pesos del modelo (15,37 GiB, con un encoder de vision cuantizado de 1,59 GiB) como el drafter especulativo oficial de Meta en INT4 (1,67 GiB), con una descarga total de 17,07 GiB (18,32 GB) repartidos en 18 archivos. El objetivo es ofrecer inferencia local completa, incluyendo vision y decodificacion especulativa, dentro del limite de GPU de un Mac de 32 GB de memoria unificada.

Su relevancia radica en que demuestra que un modelo denso de 30B en 4 bits, con capacidad de vision y tool calling, puede ejecutarse en hardware de consumo Apple Silicon con velocidades de decodificacion de 31,6 a 34,2 tok/s gracias al drafter, aunque con un prefill lento de aproximadamente 100 tok/s por ser un modelo denso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + encoder de vision); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens medidos; 64K admitido en pruebas |
| Tipos de cuantizacion | INT4 (quantization-aware training, escalas F16 bit-exactas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repack del INT4 oficial de Meta) |
| Libreria | MLX |
| Tamano del repo | 18,3 GB (17,07 GiB, 18 archivos) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros con capacidad multimodal (entrada de imagen y texto), segun indica el pipeline `image-text-to-text` y la presencia de un encoder de vision cuantizado de 1,59 GiB. La cuantizacion INT4 fue realizada por Meta mediante quantization-aware training, lo que permite que los pesos de 4 bits mantengan calidad cercana al modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este repack es la preservacion bit-exacta de las escalas: Meta almacena las escalas INT4 en F16, y este repositorio mantiene las 275,4M escalas del modelo y las 20,0M del drafter identicas bit a bit al original. Los pesos reconstruidos difieren de la formula de Meta entre un 0,065% y un 0,168% de RMS relativo, frente al 0,76%-1,86% de un repack que redondea las escalas a BF16. Ademas, se incluye el drafter especulativo oficial de Meta (block size 5), que acelera la decodificacion con una tasa de aceptacion del 69% por token redactado y 2,76 tokens por ronda.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de tareas de codigo (12/12 en la bateria de pruebas del autor: 6/6 codigo, 3/3 razonamiento, 3/3 herramientas).
- Comprension de imagenes: 48/49 en las pruebas de imagen del autor, incluyendo la generacion de una llamada a herramienta a partir de una captura de pantalla.
- Tool calling / function calling, con soporte en los endpoints `/v1/chat/completions` y `/v1/messages`.
- Decodificacion especulativa mediante el drafter oficial incluido, con mayor ganancia en codigo y razonamiento.
- Procesamiento de prompts largos (hasta 32K tokens medidos con recuperacion de hecho plantado; 64K admitido).
- Soporte de entrada de imagen via partes `image_url` con URL base64 `data:` (formato OpenAI) o bloques de imagen Anthropic.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede integrarse en clientes como Claude Code, Cursor, Cline o `pi` mediante el servidor local `botdev-local`, aprovechando el drafter para acelerar la generacion de codigo (34,2 tok/s en modo raw completion) sin salir del equipo.
- Analisis de capturas de pantalla y documentos: con 48/49 en pruebas de imagen y soporte de tool calling desde imagenes, es adecuado para extraer informacion de capturas y disparar acciones estructuradas en flujos de automatizacion.
- Agente multi-paso con herramientas: la combinacion de tool calling y razonamiento (3/3 en pruebas de herramientas) permite construir agentes que encadenan llamadas a funciones sobre datos locales.
- Procesamiento de prompts largos con recuperacion de informacion: admite prompts de 32K tokens con recuperacion fiable de hechos plantados (100,5 tok/s de lectura), util para resumir o consultar documentos extensos, aunque el tiempo hasta el primer token es alto (unos 6 minutos para 32K).
- Chat de atencion al cliente en ingles: soporta conversaciones multi-turno con contexto de 32K, aunque la velocidad en modo chat es menor (21,0 tok/s) y solo cubre ingles.
- Desarrollo y evaluacion de tecnicas de cuantizacion: al mantener escalas F16 bit-exactas, sirve como referencia para comparar el impacto de redondeos de escalas en calidad y velocidad de decodificacion.
- Inferencia privada en local: al ejecutarse integramente en memoria unificada de un Mac de 32 GB, permite procesar datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

Resultados medidos por el autor del repack en un Apple M4 Pro de 64 GB emulando el limite de GPU de un Mac de 32 GB (`--gpu-ceiling-gib 24`):

| Prueba | Resultado |
|---|---|
| Tiempo de arranque | 4,7 s |
| Pesos en preflight (modelo / drafter) | 15,37 GB / 1,67 GB |
| Pico de memoria wired del sistema | 23,83 GiB |
| Decodificacion con drafter (Python / raw / chat / razonamiento) | 31,6 / 34,2 / 21,0 / 33,5 tok/s |
| Hecho plantado en prompt de 4.448 tokens | Aprobado, 100,5 tok/s de lectura |
| Bateria de 12 tareas (codigo, razonamiento, herramientas) | 12 / 12 |
| Pruebas de imagen | 48 / 49 |
| Swapouts / errores Metal | 0 / 0 |

Resultados de una ejecucion anterior con escalas redondeadas a BF16 (`botdev.9`):

| Prueba | Resultado |
|---|---|
| Decodificacion sin drafter (Python / raw) | 16,9 / 16,5 tok/s |
| 2 peticiones concurrentes con drafter (total) | 23,5 tok/s |
| Hecho plantado en prompt de 32K | Aprobado, 96,0 tok/s, 354,6 s hasta el primer token |
| Contexto de 64K | Admitido |
| Pico de memoria wired (32K / 64K / suite de imagen) | 18,27 / 20,01 / 23,27 GiB |
| Aceptacion del drafter | 69% por token redactado, 2,76 tokens por ronda |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores corresponden a pruebas internas del autor del repack.

## Requisitos de hardware

- Memoria: pico de 23,83 GiB de memoria wired del sistema con limite de GPU de 24 GiB, dentro de un Mac de 32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con macOS 26.2 o superior; las mediciones se realizaron en un Apple M4 Pro de 64 GB, no en un Mac fisico de 32 GB (el tier de 32 GB es emulado).
- No es compatible con GPU NVIDIA ni con el ecosistema CUDA; el formato es exclusivamente MLX.
- Despliegue: runtime `botdevhq/mlx-serve` `v26.12.4-botdev.11` o superior, gestionado por `botdev-local` `0.2.2` o posterior, que sirve una API compatible con OpenAI en `http://127.0.0.1:8080/v1` y Anthropic en `/v1/messages`.
- Instalacion sin dependencias externas: script `install.sh` de bot.dev que descarga el runtime precompilado y verifica los pesos con SHA-256.
- Latencia y throughput: decodificacion de 31,6-34,2 tok/s con drafter; prefill de aproximadamente 100 tok/s, lo que implica unos 354,6 s hasta el primer token con un prompt de 32K.
- Consumo adicional: el drafter incrementa la velocidad pero anade 1,67 GB de pesos; sin el, la decodificacion baja a unos 16,5-16,9 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-32GB (este) | 30B (no verificado) | 32K medido / 64K admitido | INT4 QAT, escalas F16 | Apache 2.0 | Apple Silicon (MLX) |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (no verificado) | No disponible | INT4 QAT | Apache 2.0 | Formato original de Meta |
| meta-models/Muse-Glimmer-1.5-30B-INT4-assistant | Drafter (20,0M escalas) | No disponible | INT4 | Apache 2.0 | Formato original de Meta |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | No disponible | Sin cuantizar | Apache 2.0 | Base oficial de Meta |

No se dispone de datos de rendimiento de los modelos de Meta fuera de este repack ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para tareas en castellano u otros idiomas.
- Prefill lento (aproximadamente 100 tok/s) por ser un modelo denso de 30B: un prompt de 32K tarda unos 6 minutos hasta el primer token.
- El rendimiento en modo chat es notablemente inferior (21,0 tok/s) que en codigo o razonamiento.
- Las mediciones del tier de 32 GB se hicieron en un Mac de 64 GB con limite de GPU emulado; no hay pruebas en un Mac fisico de 32 GB, por lo que los resultados son evidencia y no prueba definitiva.
- Este repositorio no es una publicacion oficial de Meta y no esta afiliado ni respaldado por Meta; es un repack de terceros.
- El recuento de parametros de 30B procede del nombre del modelo base y no esta verificado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de lenguaje, puede generar contenido incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base de Meta.
- Requiere macOS 26.2 o superior y hardware Apple Silicon; no hay soporte para CUDA ni otros aceleradores.
- Las tasas de exito (12/12 y 48/49) provienen de baterias de pruebas internas del autor, no de benchmarks estandarizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botdevhq/Muse-Glimmer-1.5-30B-MLX-32GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version INT4 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Guia de instalacion y configuracion: https://bot.dev/local
- Configuracion de clientes: https://bot.dev/local#connect
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
