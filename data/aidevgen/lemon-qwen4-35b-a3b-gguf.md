# aidevgen/Lemon-Qwen4-35B-A3B-GGUF

## Resumen

Lemon-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF de dos particiones derivada del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen. El modelo conserva la arquitectura Mixture-of-Experts del original (identificada como `qwen4exp` en los metadatos de llama.cpp) y reescala uniformemente los 413 tensores densos que se leen siempre (bloques 0-39, cabeza de salida y mezclador final, originalmente en Q8_0) a Q5_K, dejando intactos los expertos enrutados. El resultado pesa unos 34 GB repartidos en dos shards (22,82 GB + 11,52 GB) y esta pensado para inferencia en CPU con llama.cpp (b12969 o superior), ik_llama.cpp o el motor propio de aidevgen.

El propio autor marca esta variante como **superseded** y no recomendada para produccion: fue el fichero CPU publicado el 2026-12-06 y se sustituyo el mismo dia por Mango, una receta mixta Q4_K/Q5_K mas rapida con igual o mejor precision medida. Lemon se mantiene publico unicamente por transparencia de investigacion, para documentar el punto Q5_K de la familia de cuantizaciones de aidevgen.

Su relevancia actual es, por tanto, metodologica: sirve como referencia reproducible de un punto de la curva calidad/velocidad en un MoE de ~56 000 millones de parametros totales con cuantizacion selectiva de tensores densos y decodificacion especulativa MTP, no como opcion de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura GGUF `qwen4exp`); 413 tensores densos siempre leidos y expertos enrutados |
| Parametros totales | 56 376 690 560 (segun metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible de forma explicita; el sufijo A3B del nombre sugiere ~3B activos por token |
| Longitud de contexto | No disponible en la model card; los scripts de ejemplo arrancan el servidor con `-c 8192` |
| Tipos de cuantizacion | Q5_K uniforme en los 413 tensores densos; expertos enrutados sin recuantizar (shard 2 es un hardlink a los datos originales); receta hermana `dense_q6_k` descartada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | aidevgen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | GGUF, 2 shards (22,82 GB + 11,52 GB), tamano total del repo 34,3 GB |

## Arquitectura y entrenamiento

Lemon no es un modelo entrenado desde cero, sino una recuantizacion del checkpoint Qwen4-35B-A3B. La arquitectura subyacente es un transformer con capas Mixture-of-Experts: el modelo expone 56 376 690 560 parametros totales, de los cuales solo una fraccion se activa por token (el nombre A3B apunta a unos 3 000 millones activos). La intervencion de aidevgen se limita a los 413 tensores densos que se leen en cada paso (bloques 0-39, cabeza de salida y mezclador final), rebajados de Q8_0 a Q5_K; los expertos enrutados no se tocan, y el segundo shard es un enlace duro a los datos originales sin recuantizar.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, porque el autor no las documenta y el modelo base tampoco se describe en la informacion disponible. La innovacion tecnica destacable es el propio proceso de cuantizacion selectiva con matriz de importancia (etiqueta `imatrix`) y el soporte de decodificacion especulativa mediante cabezas MTP (`--spec-type draft-mtp`, con vocabulario borrador de 65 536 entradas), que en CPU aporta buena parte de la ganancia de velocidad medida.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat gestionada via `--jinja`.
- Razonamiento y respuesta a preguntas de proposito general, evaluado por el autor con un conjunto de 300 preguntas (95,7 % de acierto).
- Soporte de decodificacion especulativa MTP integrada en el runtime de aidevgen, orientada a acelerar la generacion en CPU.
- Ejecucion en CPU pura (`-dev none`) o con backends CUDA y Vulkan incluidos en el mismo paquete.
- Compatibilidad con el servidor HTTP de llama.cpp (`llama-server`) con interfaz web local y CORS configurable.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Referencia metodologica de cuantizacion**: usar Lemon como punto de control Q5_K para reproducir la curva de degradacion frente al fichero original (KLD medio 0,0690, 89,96 % de mismo token top-1, ratio de perplejidad 1,0063) en estudios de compresion de MoE.
- **Inferencia local en CPU sin GPU**: el modelo esta disenado para ejecutarse con `-ngl 0` y los kernels optimizados de aidevgen o ik_llama.cpp, de modo que un equipo de escritorio sin acelerador grafica puede servir un MoE de 56 000 millones de parametros a ~18,6 tok/s.
- **Banco de pruebas de decodificacion especulativa**: los scripts de ejemplo activan MTP con un vocabulario borrador de 65 536 entradas; sirve para medir el impacto de `--spec-draft-n-max 1` en latencia frente a generacion autoregresiva pura.
- **Validacion de pipelines de cuantizacion selectiva**: permite comprobar que una receta que solo toca tensores densos y deja los expertos enrutados intactos mantiene la puerta de calidad del 0,10 de presupuesto de perdida que usa aidevgen.
- **Reproduccion de resultados en investigacion abierta**: al estar marcado como superseded pero publico, es util para auditar por que Mango (19,51-20,34 tok/s, 96,0 % de acierto) y Cherry (66,3 tok/s en RTX 3060) acabaron sustituyendolo.
- **Despliegue experimental en servidor local**: `llama-server` con `-c 8192`, `-np 1` y `--cache-ram 0` en equipos con menos de 40 GB de RAM permite exponer una API compatible con endpoints en `127.0.0.1:8080` para pruebas internas, no para produccion.

## Benchmarks y rendimiento

| Metrica | Lemon (Q5_K denso) | Original (Q8_0 denso) | Mango (Q4_K/Q5_K) | Cherry (GPU) |
|---|---|---|---|---|
| KLD medio vs. original | 0,0690 | 0 (referencia) | No disponible | No disponible |
| Mismo token top-1 | 89,96 % | 100 % | No disponible | No disponible |
| Ratio de perplejidad | 1,0063 | 1,0000 | No disponible | No disponible |
| Precision en 300 preguntas | 95,7 % (-0,33 pts; IC 95 % [-1,67, +1,00]; McNemar p = 1,0) | 96,0 % | 96,0 % (+0,00 pts) | No disponible |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 18,55-18,6 tok/s (+27 %) | 14,62 tok/s | 19,51-20,34 tok/s | No disponible |
| Velocidad GPU (RTX 3060 12 GB, perfil `max-speed`) | 65,0 tok/s | No disponible | No disponible | 66,3 tok/s |
| Velocidad GPU (RTX 3060 12 GB, perfil `exact`) | 59,8 tok/s (solo informativo) | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son mediciones internas del autor.

## Requisitos de hardware

- **VRAM**: no aplica para el perfil CPU (`-dev none`, `-ngl 0`); en GPU el autor midio con una RTX 3060 de 12 GB usando el backend CUDA y perfiles de velocidad, sin detallar el reparto de capas.
- **RAM**: el paquete ocupa 34,3 GB en disco; el autor advierte que en equipos con menos de ~40 GB de RAM conviene anadir `--cache-ram 0` porque la cache de prompt por defecto de 8 GB compite con el modelo.
- **GPU recomendadas**: no se documentan modelos concretos mas alla de la RTX 3060 12 GB usada en las mediciones; el paquete incluye backends CUDA y Vulkan seleccionables con `-dev CUDA0` o `-dev Vulkan0`.
- **Consumer GPU**: si, cabe en una RTX 3060 de 12 GB segun las mediciones del autor, aunque el proposito principal del fichero es CPU.
- **Opciones de despliegue**: llama.cpp b12969 o superior, ik_llama.cpp, el motor aidevgen (con lanzador para Windows y Linux) y `llama-server` con API HTTP local.
- **Latencia y throughput**: 18,55-18,6 tok/s en CPU (Ryzen 9 5900X, 8 hilos, MTP 1 adelante) y 65,0 tok/s en GPU (RTX 3060 12 GB, perfil `max-speed`); el perfil `exact` da 59,8 tok/s pero no es aplicable a una cuantizacion con perdida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Estado |
|---|---|---|---|---|---|
| Lemon-Qwen4-35B-A3B-GGUF | 56 376 690 560 totales (~3B activos segun nombre) | No disponible (ejemplos con 8192) | 95,7 % en 300 preguntas; 18,55-18,6 tok/s CPU; 65,0 tok/s GPU | aidevgen-community-license-1.0 | Superseded, no recomendado |
| Mango-Qwen4-35B-A3B-GGUF | Mismo modelo base | No disponible | 96,0 % en 300 preguntas; 19,51-20,34 tok/s CPU | aidevgen-community-license-1.0 | Recomendado para CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | Mismo modelo base | No disponible | 66,3 tok/s en RTX 3060 12 GB | aidevgen-community-license-1.0 | Recomendado para GPU |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | Mismo modelo base | No disponible | No disponible | aidevgen-community-license-1.0 | Variante sin censura |

Las tres alternativas directas son variantes del mismo Qwen4-35B-A3B publicadas por el mismo autor; no hay en la informacion disponible comparacion con modelos de otros proveedores.

## Limitaciones y advertencias

- **Variante superseded**: el autor declara explicitamente que no se recomienda para produccion; Mango es mas rapido con igual o mejor precision, y Cherry gana en GPU.
- **Cuantizacion con perdida**: al rebajar 413 tensores densos de Q8_0 a Q5_K se pierde calidad medible (-0,33 puntos en 300 preguntas, KLD 0,0690); no cumple el perfil `exact` que exige salida identica byte a byte.
- **Solo ingles**: el campo de idioma declara unicamente `en`; el rendimiento en castellano u otros idiomas no esta documentado.
- **Licencia restrictiva**: aidevgen-community-license-1.0 no es una licencia open source estandar; hay que revisar el fichero LICENSE antes de cualquier uso comercial.
- **Riesgo de alucinacion**: no hay evaluacion publicada de tasas de alucinacion ni de sesgos; al ser una cuantizacion de un modelo base sin documentacion de entrenamiento, no se conocen los sesgos heredados.
- **Contexto no documentado**: la ventana real del modelo base no aparece en la model card; los 8192 tokens de los scripts son una configuracion de ejemplo, no una cota del modelo.
- **Dependencia de runtime**: requiere llama.cpp b12969 o superior, ik_llama.cpp o el motor de aidevgen; las variables `AIDEV_*` de los scripts solo tienen efecto en ese motor.
- **Hardlink en el shard 2**: el segundo fichero no es una recuantizacion independiente, sino un enlace a los datos originales de expertos enrutados; hay que descargar ambos shards en la misma carpeta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa CPU recomendada (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Alternativa GPU recomendada (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Ultima release del lanzador: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
