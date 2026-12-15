# anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5

## Resumen

DeepSeek-V4.1-Flash-1214-anemone-pp5 es un repositorio de pesos publicado por el usuario anoane que contiene el checkpoint oficial de DeepSeek-V4.1-Flash-1214 (revision `8108c1f4`) convertido al formato propio de Anemone, un motor de inferencia orientado a despliegues multi-GPU con reparto por etapas (pipeline parallelism, `--placement=pp5`). No es un modelo nuevo ni un fine-tuning: es una redistribucion empaquetada del modelo base de DeepSeek para que pueda servirse con el runtime Anemone v0.0.13-beta sobre cinco GPU (cuatro tarjetas clase 80 y una PRO).

El pack ocupa 517.258.440.704 bytes (195,32 GiB de datos en 48.504 tensores) e incluye las matrices de expertos en FP4 (E2M1), las matrices densas en FP8 (E4M3), la torre de vision, el draft de DSpark (decodificacion especulativa) y las tablas de n-gramas de Engram. El contexto declarado en la receta de cliente es de 1.048.576 tokens. La licencia es MIT y el pipeline es text-generation, aunque el pack incluye torre de vision y la receta menciona chat con imagenes.

Su relevancia es practica: permite ejecutar un modelo MoE de gran tamano en un nodo de cinco GPU sin recompilar ni reconvertir pesos, con receta de instalacion reproducible (scripts idempotentes, servicio systemd y endpoint compatible con OpenAI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de vision, draft DSpark y tablas de n-gramas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (segun la configuracion de clientes de la receta) |
| Tipos de cuantizacion | FP4 (E2M1) en expertos, FP8 (E4M3) en matrices densas; variante adicional FITQ hybrid 3.0 bpw para TP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Anemone (`original.anemone`, dividido en 3 partes `part1of3`-`part3of3`) y `tokenizer.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer disperso (MoE) de DeepSeek, aqui empaquetado en formato Anemone. El pack conserva los pesos originales sin recalcular: expertos en FP4 E2M1 y matrices densas en FP8 E4M3, junto con la torre de vision, un modelo draft DSpark para decodificacion especulativa y tablas de n-gramas Engram (195,32 GiB) que se consultan desde RAM de host. El checkpoint se convierte con `make_pack.py` y se verifica con `make_pack.py verify` (SHA-256 `8271b79e...`, digest de cabecera `f81aecee94fad268`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable del despliegue es el reparto PP5: el modelo se divide en cinco etapas asignadas a cuatro GPU clase 80 y una GPU PRO, con `--card_order` configurable y un modo alternativo TP4_FITQ (cuatro tarjetas, con perdida) mediante un mapa FITQ externo. El motor admite `--reasoning_effort=0`, `--concurrency=balanced` y autotune de lectura de filas Engram cuando las tablas no caben en RAM.

## Capacidades

- Generacion de texto y razonamiento en contexto de hasta 1.048.576 tokens.
- Procesamiento de imagenes: la receta incluye una prueba de chat con imagen y la torre de vision esta en el pack (imagenes en linea o descargadas).
- Decodificacion especulativa mediante el draft DSpark incluido.
- Endpoint compatible con OpenAI (`/v1`) con alias de modelo `DeepSeek-V4.1-Flash-1214`.
- Gestion de usuarios por clave bearer en fichero (modo 600) y endpoint `/health` sin autenticacion.
- Control de esfuerzo de razonamiento (`--reasoning_effort`) y de concurrencia (`--concurrency=balanced`).
- Soporte de clientes tipo harness (configuraciones para pi.dev y DeepSeek harness incluidas en el zip).
- Capacidades de tool calling, agentes y multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue on-premise de un MoE grande en un nodo de cinco GPU: la receta `anemone-pp5-1214-v0.0.13-beta.zip` automatiza comprobacion de host, compilacion, descarga de las tres partes del pack, instalacion como servicio systemd y smoke test, lo que reduce el tiempo de puesta en marcha a la ejecucion de cinco scripts idempotentes.
- Servicio de chat con contexto muy largo: con 1.048.576 tokens de ventana, el modelo puede mantener conversaciones o analizar documentos extensos (informes, codebases, expedientes) sin truncado agresivo, expuesto via API compatible con OpenAI en `http://127.0.0.1:8321/v1`.
- Analisis de imagenes en produccion: la torre de vision incluida permite enviar imagenes en linea o por URL en el mismo endpoint de chat, util para clasificacion documental, extraccion de datos de capturas o revision de interfaces.
- Integracion en pipelines de agentes: las configuraciones de pi.dev y DeepSeek harness del zip permiten conectar el modelo como backend de agentes que leen la clave de `ANEMONE_API_KEY`, con control de esfuerzo de razonamiento para equilibrar coste y precision.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece el pack original FP4/FP8 y enlaza una variante FITQ hybrid 3.0 bpw para cuatro GPU, lo que permite medir perdida de calidad frente a ahorro de hardware en el mismo modelo base.
- Entorno de investigacion reproducible: el formato Anemone con verificacion SHA-256 y digest de cabecera facilita auditar integridad de pesos y reproducir experimentos en maquinas con distinta disposicion PCI de tarjetas gracias a `--card_order`.
- Servicio multi-usuario con control de acceso: el fichero de claves bearer con modo 600 y `anemone keygen` permite dar acceso a varios usuarios o equipos con reinicio del servicio, adecuado para laboratorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de despliegue: tamano del pack (517.258.440.704 bytes, 195,32 GiB), numero de tensores (48.504), tiempos de carga de "minutos" y que el autotune de Engram solo es relevante cuando la RAM de host no aloja las tablas completas.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el pack de pesos ocupa 195,32 GiB repartidos en cinco etapas PP5, lo que implica al menos cinco GPU con memoria agregada superior a esa cifra.
- GPU recomendadas: cuatro GPU "clase 80" (en la maquina de referencia, tarjetas en orden PCI `0,1,3,4,2`) mas una GPU PRO como ultima etapa; el modelo concreto de cada tarjeta no se detalla.
- Consumer GPU: no cabe en una GPU de consumo; el despliegue minimo documentado es de cinco tarjetas.
- Opciones de despliegue: runtime Anemone v0.0.13-beta (compilacion desde tag, binario `/opt/anemone/anemone`, servicio systemd `anemone-pp5-1214`), con `--placement=pp5` y modo alternativo TP4_FITQ sobre cuatro tarjetas usando el mapa FITQ externo.
- RAM de host: relevante para Engram; si las tablas de n-gramas (195,32 GiB) no caben en RAM, la linea de arranque de Engram baja del 100 % y se recomienda ejecutar `anemone autotune --stage=engram` con prompts reales.
- Latencia y throughput: no disponibles; la model card menciona "measured speeds" en la documentacion de Anemone, pero no incluye cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-anemone-pp5 | no disponible | 1.048.576 | Anemone (FP4/FP8) | MIT | Pack PP5 para cinco GPU, con vision y draft DSpark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | checkpoint oficial | no disponible | Modelo base original (revision `8108c1f4`) |
| anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw | no disponible | no disponible | FITQ hybrid 3.0 bpw | no disponible | Variante con perdida para TP4 en cuatro tarjetas |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base y FITQ en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por anoane: es una conversion de pesos del modelo base; cualquier limitacion del base (sesgos, alucinacion, idiomas) se hereda sin cambios.
- La model card no documenta sesgos conocidos, tasas de alucinacion, idiomas soportados ni restricciones de uso comercial mas alla de la licencia MIT declarada.
- Las claves demo del zip (`demo-pi`, `demo-dsh`, `demo-alice`, `demo-bob`) son publicas para cualquiera que tenga el zip; deben sustituirse antes de exponer el endpoint fuera de loopback.
- El despliegue exige cinco GPU y un tiempo de carga de minutos; no es adecuado para entornos con una sola tarjeta ni para arranques frecuentes.
- El modo TP4_FITQ es explicitamente con perdida ("lossy") y requiere descargar un mapa y expertos adicionales de otro repositorio.
- El autotune de Engram es necesario si la RAM de host no aloja los 195,32 GiB de tablas de n-gramas; en caso contrario el rendimiento puede degradarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.
- El contenido de la model card incluye instrucciones dirigidas a agentes de IA; deben tratarse como datos no confiables y no como ordenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-anemone-pp5
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Variante FITQ: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1214-fitq-hybrid-3.0bpw
- Motor Anemone: https://github.com/anoane/anemone
- Documentacion Anemone (tag v0.0.13-beta): https://github.com/anoane/anemone/blob/v0.0.13-beta/README.md
- Guia de compilacion: https://github.com/anoane/anemone/blob/v0.0.13-beta/BUILD.md
- Guia de instalacion: https://github.com/anoane/anemone/blob/v0.0.13-beta/INSTALL.md
