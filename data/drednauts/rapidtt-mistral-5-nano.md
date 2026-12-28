# Drednauts/rapidtt-mistral-5-nano

## Resumen

RapidTT Mistral 5 Nano es un paquete de pesos cuantizados y reordenados para **RapidTT**, un motor de inferencia para aceleradores Tenstorrent Blackhole (tarjetas P150A). Lo publica Drednauts y deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión `001e8a39c5a0559a4da5683056bcc5547f0a2a18`), un modelo Mixture-of-Experts de 95.000 millones de parámetros totales y 7.000 millones activos (A7B), con atención lineal en parte de sus capas y un codificador de imagen (`vision-5/`).

El objetivo del repositorio no es ofrecer un modelo independiente, sino pesos listos para consumir con `bin/rapidtt get mistral-5-nano:standard` sin conversión previa y sin necesidad del release oficial. Se distribuyen dos niveles: `standard` (47,6 GB de descarga, 60,7 GB en un host) y `compact` (47,6 GB, redistribuido en 27,2 GB por host en configuraciones de dos nodos). Solo RapidTT puede leer estos ficheros.

Su relevancia es acotada pero muy concreta: permite ejecutar un modelo MoE de 95B en hardware Tenstorrent, con 147 tok/s para un usuario y 333 tok/s agregados de ocho usuarios sobre una sola tarjeta P150A en nivel `standard`, y 532 / 1.474 tok/s con dos hosts de dos tarjetas cada uno. Está en estado alfa (RapidTT `v0.1.0-alpha.1`), el formato puede cambiar sin aviso y las pruebas se limitaron a un único tipo de máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion lineal (q, k, v, z) y codificador de imagen; el modelo base es NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (segun el identificador del modelo base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible (se reportan lecturas de 16k tokens en las pruebas de rendimiento) |
| Tipos de cuantizacion | `standard`: expertos con 4 bits oficiales reordenados, q/k/v/z de atencion lineal en 4 bits, matrices grandes en 8 bits (block floating point), calibrado con 47 textos (32.005 tokens); `compact`: matriz `up` de cada experto en 2 bits, `down` en 4 bits oficiales, atencion lineal, experto compartido, FFN denso y head de salida en 4 bits, calibrado con 8.192 filas de documentos y codigo; codificador de imagen en 8 bits con algunas matrices en 5 bits efectivos |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | Propietario de RapidTT (binario propio, exclusivo del motor RapidTT; no GGUF ni safetensors). Repo de 109,8 GB, SHA-256 por fichero |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 95B con 7B de parametros activos por token. La model card describe una atencion lineal parcial (matrices q, k, v, z), expertos densos por capa con un experto compartido, un FFN denso adicional y un codificador de imagen (`vision-5/`) para entradas visuales. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO; esos datos pertenecen al autor original (`mistralai`) y no se reproducen aqui.

Lo que sí es técnicamente relevante de este repositorio es el proceso de cuantizacion y reempaquetado propio: en `standard`, los valores 4-bit oficiales de los expertos se reordenan para RapidTT, mientras que las matrices grandes se pasan a 8 bits en formato block floating point y la atencion lineal (q, k, v, z) a 4 bits, con calibracion estadistica sobre 47 textos de conversacion (32.005 tokens, no publicados) en la que el error de cada valor se ajusta frente al resto. En `compact`, la matriz `up` de cada experto baja a 2 bits y `down` permanece en el 4-bit oficial, con calibracion de 8.192 filas de documentos y codigo del proyecto. El codificador de imagen se cuantiza a 8 bits con algunas matrices redondeadas a 5 bits efectivos sobre imagenes de muestra.

Los niveles difieren notablemente en fidelidad frente a los pesos oficiales sin redondeo: `compact` obtiene KL 0,1282 y 85,5 % de coincidencia de primera opcion, frente a KL 0,0058 y 96,3 % de `standard`. La diferencia de descarga entre ambos niveles se gestiona con huecos reservados en el fichero: descargar `compact` deja libre el espacio del `up` oficial de 4 bits y añadir `standard` después rellena solo el resto en los mismos archivos.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el modelo base MoE de 95B/A7B.
- Procesamiento de imagenes mediante el codificador `vision-5/` incluido en el repositorio.
- Atencion lineal en parte de las capas, lo que aligera el coste de contexto largo (se miden lecturas de 16k tokens a entre 8.880 y 23.893 tok/s segun configuracion).
- Ejecucion distribuida en 1, 2 o 4 tarjetas Tenstorrent Blackhole P150A, y en 2 hosts con 4 tarjetas en total.
- Servicio tipo servidor HTTP con `bin/rapidtt serve mistral-5-nano`, con verificacion SHA-256 y descarga reanudable.
- Descarga selectiva de solo tokenizer (`tools/get_weights.py --front`) para el nodo que aloja el servidor sin tarjeta.
- No se documentan tool calling, function calling, modo thinking, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Inferencia on-premise sobre Tenstorrent: ejecutar un MoE de 95B sin GPU NVIDIA en bancos de pruebas con tarjetas Blackhole P150A, usando `standard` para maxima fidelidad (KL 0,0058) y `compact` solo cuando la RAM del host es insuficiente.
- Servicio multiusuario de generacion de texto: la configuracion 1 host × 1 tarjeta en `standard` sostiene 147 tok/s para un usuario y 333 tok/s agregados de ocho usuarios; con 2 hosts × 2 tarjetas llega a 532 y 1.474 tok/s, adecuado para un chat interno con decenas de sesiones concurrentes.
- Procesamiento de documentos largos: el throughput de lectura de 16k tokens (8.880 a 23.893 tok/s) permite resumir o extraer informacion de contratos, informes o expedientes completos en pocos segundos de prefill.
- Flujos con entrada de imagen: clasificacion de capturas, lectura de formularios o transcripcion de diagramas mediante `vision-5/`, integrable en una cola de trabajo que alimente el servidor RapidTT local.
- Entornos con restricciones de exportacion de datos: al ejecutarse en hardware y PCs propios sin dependencias de nube, encaja en casos de datos clinicos, legales o financieros donde la salida del dato al exterior no es aceptable.
- Evaluacion comparativa de cuantizaciones: el par `standard`/`compact` permite medir el coste real de bajar a 2-bit la matriz `up` de los expertos (caida de 96,3 % a 85,5 % en coincidencia de primera opcion) antes de decidir el nivel de despliegue.
- Prototipado en investigacion de arquitecturas MoE: el repositorio ofrece pesos reordenados con un formato documentado y verificable por SHA-256, util para reproducir experimentos sobre atencion lineal y routing de expertos en aceleradores no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los únicos datos cuantitativos proporcionados son las metricas de distorsion frente a los pesos oficiales y los datos de velocidad medidos el 2026-12-26:

| Nivel | GB (1 host) | GB (2 hosts, cada uno) | KL | Coincidencia 1.a opcion |
|---|---:|---:|---:|---:|
| `compact` | 47,6 | 27,2 / 47,6 | 0,1282 | 85,5 % |
| `standard` | 60,7 | 34,4 / 60,7 | 0,0058 | 96,3 % |

| Hosts × tarjetas | Nivel | 1 usuario (tok/s) | 8 usuarios (tok/s) | Lectura 16k (tok/s) |
|---|---|---:|---:|---:|
| 1 × 1 | `compact` | 167 | 526 | 9.691 |
| 1 × 1 | `standard` | 147 | 333 | 8.880 |
| 1 × 2 | `compact` | 344 | 687 | 13.990 |
| 1 × 2 | `standard` | 224 | 746 | 12.653 |
| 2 × 2 | `compact` | 456 | 1.686 | 23.893 |
| 2 × 2 | `standard` | 532 | 1.474 | 22.906 |

Las mediciones se hicieron contra el servidor en ejecucion sobre tarjetas Blackhole P150A, en equipos con Ryzen 5 7600X y 128 GB de RAM, dos tarjetas por equipo (PCIe Gen5 x16 y Gen4 x4) y dos equipos unidos por enlaces de 800 Gb/s. No hay mediciones en otras maquinas.

## Requisitos de hardware

- Hardware obligatorio: tarjetas Tenstorrent Blackhole P150A, en configuraciones de 1, 2 o 4 tarjetas por host, o 4 tarjetas repartidas en 2 hosts. No se documenta ejecucion en GPU NVIDIA/AMD ni en CPU.
- RAM del host: 128 GB en las maquinas de prueba; el nivel `compact` existe precisamente para hosts sin RAM suficiente para `standard` (27,2 GB por host en 2 hosts frente a 34,4 GB en `standard`).
- Almacenamiento y descarga: el repositorio ocupa 109,8 GB, pero cada nivel descarga 47,6 GB (`compact`) o 60,7 GB (`standard`) en un host, con huecos reservados en fichero que no consumen disco adicional.
- Interconexion: enlaces de 800 Gb/s entre hosts para la configuracion 2 × 2; dentro del host, PCIe Gen5 x16 y Gen4 x4.
- Motores de despliegue: exclusivamente RapidTT `v0.1.0-alpha.1` o posterior. No hay soporte para vLLM, llama.cpp, Ollama, TGI ni transformers con estos ficheros.
- Pasos de despliegue: `bin/rapidtt setup` una vez, luego `bin/rapidtt get mistral-5-nano:standard --cards N` (o `--cards 4 --host 0/1` en dos hosts) y `bin/rapidtt serve mistral-5-nano`. Para el nodo de servidor sin tarjeta, `tools/py tools/get_weights.py mistral-5-nano:standard --front`.
- Latencia y throughput: ver la tabla de la seccion anterior; no se publican latencias por peticion ni TTFT.

## Comparativa con modelos similares

Los pesos solo son legibles por RapidTT, de modo que la comparacion relevante es entre niveles y frente al modelo base oficial, no frente a otros motores.

| Opcion | Parametros | Descarga por host | Fidelidad vs. oficial | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `standard` (este repo) | 95B totales / 7B activos | 60,7 GB (34,4 GB en 2 hosts) | KL 0,0058, 96,3 % 1.a opcion | Mistral 5 Ecosystem Open-Weight | Hugging Face, solo RapidTT |
| `compact` (este repo) | 95B totales / 7B activos | 47,6 GB (27,2 GB en 2 hosts) | KL 0,1282, 85,5 % 1.a opcion | Mistral 5 Ecosystem Open-Weight | Hugging Face, solo RapidTT |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (oficial) | 95B totales / 7B activos | no disponible | Referencia | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Otros modelos de 95B/A7B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado alfa: RapidTT esta en `v0.1.0-alpha.1`; el formato de los ficheros puede cambiar sin aviso y obligar a descargar de nuevo los pesos con una version posterior del motor.
- Dependencia total del motor: los pesos solo los lee RapidTT; no hay ruta de ejecucion en vLLM, llama.cpp, Ollama ni transformers.
- Ambito de pruebas limitado a Blackhole P150A; no hay validacion en otras tarjetas Tenstorrent ni en otros sistemas.
- El nivel `compact` degrada la fidelidad de forma apreciable (KL 0,1282, coincidencia de primera opcion 85,5 %); la propia model card recomienda `standard` y reserva `compact` para hosts con poca RAM.
- Los textos de calibracion de `standard` son conversaciones no publicadas, por lo que el sesgo de la cuantizacion no es auditable; en `compact`, los pesos publicados se calibraron con textos ajenos al codigo de RapidTT, de modo que una conversion propia da resultados ligeramente distintos.
- Los datos de velocidad corresponden a un unico tipo de maquina (Ryzen 5 7600X, 128 GB, enlaces de 800 Gb/s) medidos el 2026-12-26.
- Licencia: requiere incluir el aviso de copyright (2026 - Mistral) y la nota de permisos en cada copia; ademas, una empresa que opere un negocio de "Model as a Service" o que supere 1.000 millones de USD de ingresos con sus afiliados en 12 meses consecutivos necesita una licencia comercial separada de Mistral (excepto evaluacion interna temporal y uso a traves de productos oficiales de Mistral).
- Riesgo de alucinacion: no se proporciona ninguna evaluacion de calidad generativa; las metricas publicadas miden unicamente la divergencia respecto a los pesos oficiales, no la correccion factual.
- Idiomas soportados: no declarados en el repositorio; la model card solo esta en ingles y japones.
- Longitud de contexto maxima: no declarada, pese a que se muestran pruebas de lectura de 16k tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Drednauts/rapidtt-mistral-5-nano
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (revision `001e8a39c5a0559a4da5683056bcc5547f0a2a18`)
- Repositorio RapidTT: https://github.com/Drednauts-Engineering/RapidTT
- Licencia (en el repo): `LICENSE.md` del modelo base-mistral-5-ecosystem-open-weight-license
