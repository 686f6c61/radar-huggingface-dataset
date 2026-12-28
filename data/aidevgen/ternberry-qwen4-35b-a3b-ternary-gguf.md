# aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF

## Resumen

Ternberry-Qwen4-35B-A3B-Ternary-GGUF es una cuantizacion ternaria del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 56.376.690.560 parametros totales segun los metadatos del Hub. Lo publica el usuario aidevgen el 21 de diciembre de 2026 y deriva del modelo cuantizado DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF. Su particularidad es que los expertos enrutados se almacenan en el formato ternario PTQ1_S de PrismML dentro de una base rotada de Hadamard, lo que reduce el peso a 17,3 GB.

El modelo esta pensado para inferencia local en CPU (tambien con aceleracion en GPU NVIDIA) mediante el motor propietario aidevgen engine, que anade un cabezal de decodificacion especulativa MTP integrado (bloque `blk.40`). Es relevante ahora porque demuestra que un MoE de 35B activos/3B puede ejecutarse en un PC de consumo: 24,6-28,7 tok/s en un Ryzen 9 5900X solo con CPU y 68-70 tok/s con una RTX 3060 de 12 GB.

La contrapartida es clara: Ternberry prioriza tamano sobre fidelidad. El propio autor reporta una divergencia KL de 0,586 frente al modelo base, tres veces mas que su hermana Durian (0,201). Ademas, su tipo de cuantizacion ternaria no lo lee llama.cpp estandar, ik_llama.cpp ni el resto de motores GGUF habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, con expertos enrutados en formato ternario PTQ1_S sobre base rotada de Hadamard; cabezal MTP de decodificacion especulativa integrado (bloque `blk.40`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | A3B (3.000 millones, segun la nomenclatura Qwen4-35B-A3B; no se da cifra exacta en la ficha) |
| Longitud de contexto | No disponible de forma nativa; el ejemplo de lanzamiento usa `-c 8192` |
| Tipos de cuantizacion | Ternaria PTQ1_S (PrismML) para expertos enrutados; MTP en Q4_K; memoria de chat a 4 bits por defecto en perfiles no `exact` (-ctk/-ctv f16 para 16 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `license: other` en el Hub) |
| Formato de pesos | GGUF, dividido en varios ficheros (tamano total del repo: 17,3 GB) |

## Arquitectura y entrenamiento

La arquitectura hereda de Qwen4-35B-A3B: un transformer con capas de mezcla de expertos, en el que solo una fraccion pequena de los parametros totales se activa por token. Ternberry es una cuantizacion post-entrenamiento (PTQ) de un modelo ya cuantizado: parte de DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF y aplica el esquema ternario PTQ1_S de PrismML con una rotacion de Hadamard, tecnica pensada para repartir la energia de las activaciones y permitir pesos de tres niveles (estilo -1/0/+1) con escalas, reduciendo drasticamente el coste de memoria de los expertos enrutados.

Adicionalmente, el repo incorpora un cabezal de decodificacion especulativa MTP (multi-token prediction) derivado de la version de Unsloth del cabezal Qwen4 de 7 de diciembre de 2026, en Q4_K, dentro del propio fichero `blk.40`; no requiere descargar nada aparte ni pasar `--mtp-override`. Tambien incluye un vocabulario de borrador (`draft_vocab_65536.txt`) para la especulacion. El autor declara haber validado calidad (KL), pruebas basicas en CPU y GPU, costes de `--dld-profile`, velocidad y memoria en un unico equipo de referencia (Ryzen 9 5900X, 64 GB de RAM, RTX 3060 12 GB). No se publican datos sobre tokens de entrenamiento, composicion del dataset ni ajuste por RLHF/DPO, porque no hubo entrenamiento: es una cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`, `text-generation`).
- Razonamiento multi-paso implícito en el modelo base, propio de la familia Qwen; no cuantificado ni validado por el autor en esta version.
- Decodificacion especulativa acelerada mediante cabezal MTP integrado, con trama de borrador compatible con llama-server (`--spec-type draft-mtp`, `--spec-draft-n-max 3`).
- Compatible con plantilla de chat Jinja (`--jinja`) y con API HTTP de llama-server (`endpoints_compatible` en las etiquetas).
- Ejecucion solo CPU, solo GPU o hibrida (offload parcial), decidida automaticamente por el motor aidevgen (`--where cpu|gpu|hybrid`).
- No se declaran capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- **Inferencia local en ordenador personal sin GPU**: el modelo arranca en CPU con 24,6-28,7 tok/s en un Ryzen 9 5900X consumiendo unos 13,5 GB de RAM del modelo (17-17,6 GB totales con el sistema). Es adecuado para pruebas rapidas, prototipos y uso en portatiles o torres sin GPU dedicada cuando se concede prioridad al tamano del fichero sobre la calidad.
- **Asistente de chat con aceleracion en GPU de consumo**: con una RTX 3060 de 12 GB se alcanzan 68-70 tok/s con decodificacion especulativa MTP activada. Encaja en un asistente conversacional llamado por llama-server con la plantilla Jinja activada, siempre que el usuario acepte la licencia comunitaria de aidevgen.
- **Evaluacion de tecnicas de cuantizacion ternaria**: la ficha publica la KL frente al modelo base (0,586), lo que convierte al modelo en una muestra comparativa util para investigar cuantizacion de MoE con base Hadamard y medir el compromiso tamano/calidad.
- **Despliegue offline y con requisitos de privacidad**: la ejecucion 100 % local con el motor aidevgen y llama-server permite procesar texto sin salida a la red, sin depender de un endpoint externo, dentro de las restricciones de la licencia comunitaria.
- **Smoke-testing de pipelines aiddevgen-engine**: el repo incluye comandos de referencia para CPU y GPU (`--dld-profile exact_fast`, variables `AIDEV_*`), utiles para configurar y verificar el motor en Windows y Linux antes de escalar a modelos mas grandes de la misma familia (Durian, Mango, Kiwi).
- **Benchmark de memoria y latencia en hardware modesto**: los datos publicados (13,5 GB de modelo, 17-17,6 GB totles con sistema, 8k de contexto) permiten modelar costes en equipos de 16-32 GB de RAM y decidir si el modelo cabe o si parte de los pesos se leera del disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son metricas del autor:

| Metrica | Ternberry | Referencia (Durian) |
|---|---|---|
| Divergencia KL frente al modelo base | 0,586 | 0,201 |
| Tamano de descarga | 17,3 GB | no disponible |
| RAM pico solo CPU | ~13,5 GB (modelo), ~17-17,6 GB con sistema | no disponible |
| Tokens/s solo CPU (Quick start) | 24,6-24,8 | no disponible |
| Tokens/s solo CPU (`--dld-profile balanced`) | 26,7-28,7 | no disponible |
| Tokens/s GPU RTX 3060 12 GB | 68-70 | no disponible |

Nota del autor: estas cifras se midieron con aidevgen engine v1.2.2 y v1.2.3, antes de los cambios de chat de v1.2.5; a partir de esa version la memoria de chat a 4 bits puede alterar ligeramente el redactado de las respuestas.

## Requisitos de hardware

- **VRAM/RAM estimada**: ~13,5 GB de pesos; 17-17,6 GB totales con sistema operativo. Con menos memoria corre igualmente, pero parte de los pesos se leen del disco y baja el rendimiento.
- **GPU recomendadas**: RTX 3060 12 GB verificada por el autor (68-70 tok/s). No hay cifras publicadas para A100, H100 ni RTX 4090; el motor menciona aceleracion especifica para NVIDIA y "otras tarjetas" desde v1.2.6, sin datos de rendimiento.
- **GPU de consumo**: cabe en tarjetas de 12 GB o mas; con 8-10 GB el offload parcial es posible segun `--where hybrid`, sin mediciones publicadas.
- **CPU**: Ryzen 9 5900X con 64 GB de RAM verificada; el motor incluye optimizaciones CPU (v1.2.4) y usa `--lazy-mode on`.
- **Motores de despliegue**: exclusivamente aidevgen engine >= v1.2.2 (recomendado v1.2.6) con llama-server. llama.cpp estandar, ik_llama.cpp y Ollama no reconocen el tipo de cuantizacion ternaria; no hay motor de reserva.
- **Throughput/latencia**: 24,6-28,7 tok/s en CPU y 68-70 tok/s con RTX 3060; no se dan latencias por token ni curvas de caudal con contexto largo.
- **Carga del modelo**: 17,3 GB de descarga repartidos en ficheros; primeros 8k de contexto en las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento/KL | Licencia | Ejecutable en |
|---|---|---|---|---|---|
| Ternberry (este) | 56,38B totales / A3B activos | 8192 en pruebas | KL 0,586; 24,6-70 tok/s | aidevgen-community-license-1.0 | aidevgen engine v1.2.2+ |
| Durian (misma familia) | no disponible | no disponible | KL 0,201 | aidevgen community (inferida) | aidevgen engine |
| Pack-of-Pups-PTQ1_S (base) | no disponible | no disponible | no disponible | no disponible | depende del formato PTQ1_S |
| Qwen4-35B-A3B (original) | ~35B segun nomenclatura | no disponible | no disponible | no disponible | llama.cpp et al. |

La comparativa con modelos ajenos a la familia Qwen4-35B-A3B (por ejemplo, alternativas MoE de ~30-40B cuantizadas en Q4_K_M) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Calidad degradada por cuantizacion ternaria**: KL de 0,586 frente al base, casi el triple que Durian (0,201). Puede producir respuestas menos fieles o incoherencias, especialmente en tareas complejas.
- **Cierre de proveedor**: solo carga en aidevgen engine >= v1.2.2; llama.cpp, ik_llama.cpp, Ollama y aplicaciones similares fallan al no reconocer el tipo ternario. No hay motor alternativo.
- **Cambio de comportamiento desde v1.2.5**: la memoria de chat pasa a 4 bits en todos los perfiles salvo `exact`, lo que cambia el redactado de las respuestas; `-ctk f16 -ctv f16` o `--chat-bits 16` lo revierten.
- **Idioma**: solo ingles declarado; no se garantiza calidad en castellano.
- **Licencia comunitaria**: aidevgen-community-license-1.0, no estandar ni revisada por una organizacion de software libre; debe leerse antes de uso comercial o redistribucion.
- **Contexto**: 8192 tokens en la configuracion de ejemplo; no consta contexto mayor validado para este fichero.
- **Riesgo de alucinacion**: no se ofrecen evaluaciones de veracidad; con una cuantizacion agresiva conviene supervision humana en tareas criticas.
- **Requisitos de memoria reales**: "13,5 GB" no implica que quepa completo en un PC de 16 GB; con menos RAM parte se lee del disco y el caudal cae.
- **MTP**: no pasar `--mtp-override` ni colocar otro drafter al lado; el cabezal ya esta en `blk.40` y hacerlo puede degradar la especulacion.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Modelo base (cuantizado): https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Motor y releases: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
- Licencia: fichero LICENSE dentro del repositorio de Hugging Face
- Articulo o paper de PTQ1_S (PrismML): no disponible en la informacion proporcionada
