# ewhacc/DeepSeek-V4.1-Flash-1214-Tandem-VQ2

## Resumen

DeepSeek-V4.1-Flash-1214-Tandem-VQ2 es un paquete cuantizado derivado del checkpoint oficial DeepSeek-V4.1-Flash-1214 (DeepSeek-AI, licencia MIT), publicado por el autor ewhacc como parte del proyecto Tandem. No es una release oficial de DeepSeek: se trata de una copia reducida del modelo MoE original en la que los expertos enrutados se recodifican con cuantización vectorial de 2 bits (2,10 bits por peso) y un subconjunto "caliente" de expertos se mantiene en FP4 original.

El objetivo es ejecutar un MoE de gran tamaño en una o dos GPU con los expertos en memoria host: el motor Tandem-vLLM (build de vLLM 0.31.0) descarga expertos a RAM y hace que la CPU calcule los expertos que la GPU no retiene, de forma exacta respecto al paquete (nunca omite un experto). El repositorio ocupa 209,6 GB (el autor indica 293 GiB de disco frente a 476 GiB del checkpoint oficial), con tablas Engram requantizadas a 4 bits e2m1.

Es relevante porque permite desplegar un modelo de la familia DeepSeek V4.1 en hardware de una sola tarjeta de 96 GB (RTX PRO 6000) con una degradación de calidad medida (KL de 0,109 y acuerdo top-1 de 0,906 con el conjunto FP4 caliente). Requiere Tandem-vLLM 0.4.0 o superior y CPU x86-64 con AVX-512 o AVX2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4.1, con capas MTP usadas como drafter especulativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en códigos vectoriales de 2 bits (2,10 bits/peso) + conjunto caliente FP4; tablas Engram en 4 bits e2m1 + UE8M0 por cada 32 valores; resto del modelo sin cambios (FP8 según tags) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 209,6 GB; el autor indica 293 GiB en disco) |

## Arquitectura y entrenamiento

El paquete parte del checkpoint oficial DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, un modelo MoE con expertos enrutados, expertos compartidos, router, embeddings y capas MTP (multi-token prediction) que el motor usa como drafter especulativo. La modificación del paquete afecta únicamente a los expertos enrutados de las capas 0 a 39, que se recodifican como códigos vectoriales de 2 bits: 512 patrones de 8 pesos con simetría de signo más escalas de superbloque, con el redondeo optimizado de extremo a extremo frente a las salidas del modelo oficial 1214. Además, se conservan en FP4 original los 64 expertos más enrutados de cada capa (45 GiB), ordenados por un recuento de enrutamiento de calibración (`ranking.tsv`), y el motor sirve en FP4 los K superiores.

Las dos tablas Engram (2 × 96 GiB en FP8 en el original) se requantizan a 4 bits e2m1 (2 × 48,6 GiB). El resto de componentes —atención, expertos compartidos, router, embeddings y capas MTP— permanece sin cambios (17,5 GiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: el autor reporta una prueba de estilo GSM8K con 30/30 aciertos con FP4 top 32 y 29/30 en modo solo VQ.
- Decodificación especulativa mediante las capas MTP del modelo base.
- Ejecución con expert-offload: los expertos que no caben en la GPU se calculan en CPU desde memoria host, de forma exacta respecto al paquete.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de la familia DeepSeek V4.1 en una sola GPU de 96 GB: con `BASE_GB=65.5` el motor retiene la parte densa en la RTX PRO 6000 y descarga los expertos a RAM, logrando 80,8 tok/s con FP4 top 32 y 89,8 tok/s en modo solo VQ.
- Servicio de chat conversacional de un solo flujo: el paquete está pensado para inferencia de un stream por GPU; encaja en asistentes interactivos donde prima la calidad por token sobre el throughput agregado.
- Evaluación de cuantización en investigación: permite medir el impacto de la cuantización vectorial de 2 bits frente al original (KL de 0,109 con FP4 top 32, 0,147 solo VQ) usando el mismo motor y prompts controlados.
- Ajuste del conjunto caliente al propio tráfico: la herramienta `tools/tandem_package.py hotlist` del repositorio Tandem construye una lista top-K de expertos FP4 a partir de la carga de trabajo real, lo que permite optimizar la calidad para un dominio concreto.
- Despliegue en entornos con 128 GB de RAM: con `RAM_GB=90 ENGRAM=files` se fijan solo los expertos más enrutados y el resto se lee desde los ficheros del paquete, a costa de menor velocidad.
- Recuperación de calidad completa cuando el checkpoint oficial está en disco: la opción `FULL_FP4=<directorio>` sirve todos los expertos en FP4 sobre este paquete, acercándose a la calidad del modelo original (KL de 0,0067 frente a 0,109).

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas en una RTX PRO 6000 (96 GB) + EPYC 9534, greedy. "Same-token KL" es la divergencia KL media de la distribución del siguiente token respecto al checkpoint oficial 1214 (vLLM estándar), con teacher forcing sobre las salidas del modelo oficial (36 prompts, 8.633 posiciones; menor es mejor).

| Configuración | Same-token KL | Acuerdo top-1 |
|---|---|---|
| Este paquete, FP4 top 32 por capa (por defecto en tarjeta de 96 GB) | 0,109 | 0,906 |
| Este paquete, solo VQ (`FP4_TOP=0`) | 0,147 | 0,885 |
| Referencia: paquete 1017 sobre 1017, FP4 top 32 / solo VQ | 0,122 / 0,152 | 0,898 / 0,874 |
| Referencia: checkpoint oficial 1214, todos los expertos FP4, mismo motor | 0,0067 | 0,980 |

Prueba estilo GSM8K (30 prompts, greedy): 30/30 con FP4 top 32, 29/30 en modo solo VQ. GPQA y pruebas de contexto largo se ejecutaron sobre el paquete 1017 y no se han repetido en este.

Rendimiento: 89,8 tok/s en modo solo VQ y 80,8 tok/s con FP4 top 32, en un stream sobre RTX PRO 6000 + EPYC 9534 (el paquete 1017 dio 89,2 / 81,0 en la misma prueba).

## Requisitos de hardware

- VRAM: el paquete está diseñado para una tarjeta de 96 GB con `BASE_GB=65.5`; el autor recomienda GPUs Blackwell, Hopper, Ada y Ampere.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la plataforma de referencia; se admite configuración de dos GPU (`GPU=0,1`, `HELPER_GPU`).
- RAM host: 256 GB en modo solo VQ (expertos VQ de 133 GiB y tablas Engram de 97 GiB fijados en memoria) o 288 GB con el conjunto FP4 caliente; con 128 GB se usa `RAM_GB=90 ENGRAM=files`, más lento.
- CPU: x86-64 con AVX-512 o AVX2.
- Despliegue: Tandem-vLLM 0.4.0 o superior (instalado en un venv propio sobre el wheel de vLLM 0.31.0), mediante `tandem-serve`. No se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 80,8–89,8 tok/s por stream en la configuración de referencia; no hay datos de batching.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño en disco | Calidad frente al oficial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Tandem-VQ2 (este) | MoE cuantizado VQ2 + FP4 caliente | 293 GiB (repo 209,6 GB) | KL 0,109 (FP4 top 32) / 0,147 (solo VQ) | MIT | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1017-Tandem-VQ2 | MoE cuantizado VQ2 sobre el checkpoint 1017 | Mismo formato y tamaños | KL 0,122 / 0,152 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (oficial) | MoE original, expertos FP4 | 476 GiB | Referencia (KL 0,0067 en el mismo motor) | MIT | Hugging Face, deepseek-ai |

## Limitaciones y advertencias

- No es una release oficial de DeepSeek; la calidad es inferior al modelo oficial (KL de 0,109 frente a 0,0067 con todos los expertos en FP4).
- Requiere el motor Tandem-vLLM 0.4.0 o superior; no funciona con vLLM estándar sin el build de expert-offload.
- Hay que descargar el repositorio completo: el cargador de pesos por sí solo no trae `vq/` ni `fp4hot/`.
- El conjunto FP4 caliente está ordenado con una mezcla de calibración general; puede no ser óptimo para dominios específicos sin regenerarlo con `hotlist`.
- Con 128 GB de RAM el rendimiento cae al leer expertos desde disco; el modo solo VQ reduce la calidad (KL 0,147, acuerdo 0,885).
- GPQA y pruebas de contexto largo no se han repetido en este paquete; solo existen resultados del paquete 1017.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la documentación disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ewhacc/DeepSeek-V4.1-Flash-1214-Tandem-VQ2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete anterior: https://huggingface.co/ewhacc/DeepSeek-V4.1-Flash-1017-Tandem-VQ2
- Motor Tandem: https://github.com/ewhacc/tandem
