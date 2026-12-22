# aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF

## Resumen

Ternberry es una cuantizacion ternaria del modelo Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos) publicada por aidevgen sobre el modelo intermedio `DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF`. El modelo emplea el formato ternario PTQ1_S de PrismML dentro de una base rotada mediante transformada de Hadamard, lo que reduce el peso del repositorio a 17,3 GB y permite inferencia en CPU con unos 13,5 GB de RAM en pico.

La relevancia de esta ficha reside en que es la variante mas pequena de la familia Qwen4-35B-A3B de aidevgen, orientada a equipos sin GPU dedicada o con VRAM limitada (RTX 3060 12 GB). El coste de esa reduccion es una divergencia KL de 0,586 frente al modelo base, notablemente superior a la de la variante Durian (0,201).

Requiere obligatoriamente el motor aidevgen engine v1.2.2: ni llama.cpp estandar ni ik_llama.cpp reconocen el tipo de cuantizacion ternaria de este archivo, por lo que no existe motor alternativo de respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) con expertos enrutados en formato ternario PTQ1_S y base rotada por Hadamard |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia (`-c 8192`) |
| Tipos de cuantizacion | Ternaria PTQ1_S (expertos enrutados) + Q4_K (cabeza MTP) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 56,4 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Ternberry aplica una cuantizacion post-entrenamiento (PTQ) ternaria a los expertos enrutados usando el formato PTQ1_S de PrismML, combinada con una rotacion de Hadamard sobre la base de activaciones para mejorar la fidelidad de la cuantizacion. El resultado se empaqueta en GGUF con el prefijo de fichero `ternberry`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; el modelo es una cuantizacion del base, no un reentrenamiento, por lo que hereda las caracteristicas del Qwen4-35B-A3B original. Incluye una cabeza de decodificacion especulativa MTP (capa `blk.40`, actualizada el 2026-12-07 por Unsloth en Q4_K) ya integrada en la parte 1 del archivo, sin necesidad de descargar un drafter-head aparte ni de pasar `--mtp-override`. La cuantizacion se evaluo con una divergencia KL de 0,586 respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, atenuados por la cuantizacion ternaria.
- Decodificacion especulativa mediante cabeza MTP integrada (`--spec-type draft-mtp`), con vocabulario de borrador de 65.536 tokens.
- Inferencia en CPU con motor dedicado (aidevgen engine v1.2.2) y aceleracion parcial en GPU NVIDIA mediante cache de expertos.
- Soporte de plantilla de chat Jinja (`--jinja`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en CPU sin GPU: el modelo cabe en unos 13,5 GB de RAM en pico y alcanza 24,6-24,8 tok/s en un Ryzen 9 5900X, lo que lo hace viable para estaciones de trabajo sin acelerador dedicado.
- Despliegue en equipos con GPU consumer de 12 GB: con la configuracion CUDA y 7,3 GB de VRAM dedicados a cache de expertos se obtienen 56,3-56,9 tok/s en una RTX 3060, adecuado para asistentes locales interactivos.
- Servidor HTTP local de chat: el binario `llama-server` expone un endpoint compatible con OpenAI en `127.0.0.1:8080` con CORS restringido a localhost, util para integrar el modelo en herramientas de desarrollo internas.
- Prototipado y evaluacion de cuantizacion ternaria: investigadores que estudien el impacto de PTQ1_S con rotacion de Hadamard pueden comparar directamente la divergencia KL (0,586) frente a variantes como Durian (0,201).
- Generacion de texto en ingles de proposito general en entornos air-gapped: al ser un unico archivo GGUF de 17,3 GB con motor de un solo binario, se distribuye y ejecuta sin dependencias de red.
- Experimentacion con decodificacion especulativa MTP: la cabeza integrada permite medir el efecto de `--spec-draft-n-max` y `--spec-draft-p-min` sobre el throughput sin gestionar ficheros de drafter externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de calidad de cuantizacion y velocidad:

| Metrica | Ternberry | Durian (referencia de la familia) |
|---|---|---|
| Divergencia KL vs. modelo base | 0,586 | 0,201 |
| Tamano de descarga | 17,3 GB | no disponible |
| CPU only (Ryzen 9 5900X) | 24,6-24,8 tok/s | no disponible |
| CPU + `--dld-profile balanced` | 26,7-28,7 tok/s | no disponible |
| GPU (RTX 3060 12 GB) | 56,3-56,9 tok/s | no disponible |
| RAM en pico (CPU only) | ~13,5 GB | no disponible |

## Requisitos de hardware

- VRAM estimada: 7,3 GB de cache de expertos en GPU con la configuracion CUDA de referencia; el resto de capas se ejecuta en CPU o en memoria del sistema.
- RAM en pico en modo CPU: aproximadamente 13,5 GB.
- GPU recomendadas: NVIDIA con soporte CUDA; el autor solo ha medido y validado una RTX 3060 de 12 GB. No hay datos para A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, en una RTX 3060 12 GB con cache de expertos de 7,3 GB. No se documenta comportamiento en GPU con menos VRAM.
- Opciones de despliegue: exclusivamente aidevgen engine v1.2.2 (Windows y Linux, binario `llama-server`). llama.cpp estandar, ik_llama.cpp y aplicaciones basadas en ellos no cargan el tipo de cuantizacion ternaria.
- Latencia y throughput: 24,6-24,8 tok/s en CPU (Ryzen 9 5900X, 64 GB RAM, `-t 8 -tb 12`), hasta 28,7 tok/s con perfil `balanced`, y 56,3-56,9 tok/s con RTX 3060. Otras CPU no han sido optimizadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs. base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternberry (esta ficha) | 56,4B totales / 3B activos | 8192 | 0,586 | aidevgen-community-license-1.0 | GGUF, solo aidevgen engine v1.2.2 |
| Durian (familia aidevgen) | no disponible | no disponible | 0,201 | no disponible | GGUF, aidevgen engine |
| Mango (familia aidevgen) | no disponible | no disponible | no disponible | no disponible | GGUF, aidevgen engine |
| Kiwi (familia aidevgen) | no disponible | no disponible | no disponible | no disponible | GGUF, aidevgen engine |

No se dispone de datos suficientes para comparar con modelos fuera de la familia aidevgen. Ternberry es la variante mas pequena de la familia (17,3 GB) a cambio de una mayor divergencia KL.

## Limitaciones y advertencias

- Dependencia total del motor: solo aidevgen engine v1.2.2 carga el archivo. Versiones anteriores (v1.2.1 y previas) y llama.cpp estandar no reconocen el tipo ternario; no hay motor de respaldo.
- Calidad degradada: la divergencia KL de 0,586 es casi tres veces la de Durian (0,201), con el consiguiente riesgo de mayor incoherencia y alucinacion en tareas complejas.
- Solo ingles: la model card declara unicamente `en`; no hay soporte multilingue documentado.
- Contexto limitado a 8192 tokens en la configuracion de referencia.
- Licencia `aidevgen-community-license-1.0` (etiquetada como `other`): no se detallan en la informacion disponible las condiciones de uso comercial; es necesario revisar el fichero LICENSE del repositorio.
- Ajustes de rendimiento especificos: las variables `AIDEV_*` y los parametros `-t 8 -tb 12` estan optimizados para un Ryzen 9 5900X de 12 nucleos; en otras CPU hay que reajustar `-tb` al numero de nucleos fisicos.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse en produccion.
- El modelo tiene 0 likes y 812 descargas en el momento de la consulta, con fecha de creacion 2026-12-21: es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Modelo base: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
