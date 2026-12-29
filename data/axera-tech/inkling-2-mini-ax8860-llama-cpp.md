# AXERA-TECH/Inkling-2-Mini-AX8860-llama.cpp

## Resumen

Inkling-2-Mini-AX8860-llama.cpp es un paquete listo para ejecutar preparado por AXERA-TECH que distribuye el modelo Inkling-2-Mini de Thinking Machines Lab (26.070 millones de parámetros totales, MoE disperso con transformer en bucle de tres pasadas) como pesos GGUF estándar en cuantización NVFP4 junto con binarios ARM64 precompilados de llama.cpp y el backend `ggml-axera` para NPU. El objetivo es ejecutar el modelo íntegramente sobre NPU (sin *fallback* a CPU) en una única placa de desarrollo AX8860P con 48 GiB de CMM, sin necesidad de compilación previa a `.axmodel`.

La relevancia inmediata es de despliegue en el borde: el repositorio permite lanzar un servidor compatible con la API de OpenAI en la placa con scripts de una orden, y publica medidas de rendimiento reproducibles (prefill de hasta 1.042,79 t/s en `pp2048` y decode de 25,69 t/s en `tg128`, con un pico de 28,7 t/s en régimen estable) además de una validación de precisión frente a una referencia FP32 en CPU x86 (perplejidad media 6,6729 frente a 6,5642; correlación del 99,38 %).

Se trata, por tanto, de un artefacto de despliegue y no de una nueva versión de pesos del modelo base: la arquitectura, el entrenamiento y las capacidades lingüísticas provienen de `thinkingmachines/Inkling-2-Mini`, del que este repositorio es una cuantización derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con transformer en bucle (looped transformer) de 3 pasadas; atención híbrida local/global con RelBias y attention sink |
| Parametros totales | 26.070.390.272 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens por defecto en el servidor de ejemplo; 32.768 tokens configurables mediante la variable `CTX` (contexto máximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 (peso único distribuido, `Inkling-2-Mini-NVFP4.gguf`, 21,34 GiB); otras cuantizaciones no disponibles en este repositorio |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy del modelo base |
| Formato de pesos | GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer en bucle: un bloque de capas se recorre tres pasadas en lugar de apilar una única secuencia de capas, lo que aumenta la profundidad efectiva sin multiplicar el número de parámetros. Combina capas de mezcla de expertos dispersas (MoE) con un mecanismo de atención híbrido que alterna atención local y global, complementado con sesgo relativo (RelBias) y attention sink.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, las técnicas de alineación (RLHF, DPO u otras) ni la cifra exacta de parámetros activos por token. La adaptación de AXERA-TECH se limita a la cuantización del modelo base a NVFP4, su empaquetado en GGUF y la generación de un grafo de cálculo NPU único de 10.466 nodos para la fase de decode, que se ejecuta en un solo segmento sobre la NPU.

## Capacidades

- Generación de texto conversacional en chino e inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código y matemáticas: no documentado de forma explícita en la información disponible, aunque el uso como `llama-server` compatible con OpenAI habilita este tipo de tareas.
- Servido mediante API compatible con OpenAI (`run.sh -s 8080`), lo que permite integrarlo en aplicaciones que ya consumen el esquema de `/v1/completions` y `/v1/chat/completions`.
- Ejecución multijuego en terminal (`run.sh -c`) y generación de un solo turno con control de longitud.
- Ejecución íntegra en NPU, sin *fallback* a CPU, para todos los grafos evaluados (prefill y decode).
- Capacidades multimodales (visión, audio) y soporte de *tool calling* o modos de razonamiento de etiquetas think: no disponibles en la información del repositorio.

## Casos de uso

- Despliegue de un asistente conversacional local en placa AX8860P: el servidor compatible con OpenAI que arranca `run.sh -s 8080` permite exponer un endpoint de chat en un entorno embebido con 16K tokens de contexto, sin GPU ni CPU de apoyo.
- Atención al cliente multilingüe zh/en en el borde: el modelo cubre los dos idiomas declarados y procesa conversaciones multi-turno con hasta 16.384 tokens por defecto, ampliables a 32.768 con `CTX=32768`.
- Procesamiento de documentos largos con presupuesto de memoria acotado: el prefill de `pp4096` a 751,44 t/s y de `pp2048` a 1.042,79 t/s permite tragar prompts extensos dentro de un pico de CMM de 21–24 GiB en los 48 GiB de la placa.
- Generación de código asistida en un entorno aislado: la licencia Apache 2.0 y la ejecución local sin salida a red permiten usar el modelo en estaciones de desarrollo sin conexión, aunque la calidad en generación de código no está medida en este repositorio.
- Procesos por lotes de resumen y transformación de texto en inglés o chino: el repo incluye `llama-completion` en `bin/` y un modo de generación de una sola pasada (`run.sh "<prompt>" 256`) adecuado para ejecuciones desatendidas o cron.
- Validación y benchmarking de backends NPU: con `bench.sh` se reproducen `pp512`, `pp2048`, `pp4096` y `tg128`, y con `llama-perplexity` se comprueba la deriva numérica de la cuantización NVFP4 frente a una referencia FP32 (perplejidad media 6,6729, KLD medio 0,02451), útil para decidir si la degradación es aceptable antes de producción.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una placa AX8860P (4 núcleos NPU a 1,0 GHz, 48 GiB CMM), con `Inkling-2-Mini-NVFP4.gguf` (21,34 GiB), ejecución 100 % NPU y `llama-bench -ngl 99 -fa 1 -b 2048 -ub 2048 -r 3` en régimen estacionario:

| Metrica | AX8860P | Notas |
|---|---|---|
| Prefill `pp512` | 768,28 ± 46,72 t/s | Con `-b 2048 -ub 2048` |
| Prefill `pp2048` | 1.042,79 ± 19,71 t/s | Lote completo en NPU |
| Prefill `pp4096` | 751,44 ± 10,69 t/s | Prompt largo en NPU |
| Decode `tg128` | 25,69 ± 2,43 t/s | Régimen estable ~28,7 t/s |
| Preparación en frío de pesos | ~91–95 s | Carga y disposición de pesos en NPU |
| Pico de CMM en ejecución | ~21–24 GiB | Sobre 48 GiB de CMM |
| Perplejidad media (NVFP4) | 6,6729 | Referencia FP32/CPU x86: 6,5642 |

| Metrica de fidelidad | Valor |
|---|---|
| Correlación con referencia x86 | 99,38 % |
| KLD medio | 0,02451 |
| KLD mediano | 0,01179 |
| Coincidencia Top-1 | 91,47 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Placa y memoria: AX8860P con 48 GiB de CMM como configuración mínima recomendada (pico de ~21–24 GiB en ejecución); versión de 112 GiB también compatible. El procesador NPU dispone de 4 núcleos a 1,0 GHz.
- Almacenamiento: al menos 21,34 GiB para el GGUF más margen para la caché de compilación (`AXERA_CACHE_DIR`), con ≥ 25 GiB libres recomendados; se sugiere NVMe u otro almacenamiento rápido por la caché de compilación del grafo NPU.
- GPU de consumo (RTX 4090, etc.): no disponibles en la documentación; el binario distribuido es ARM64 para AX8860P.
- Otras GPU (A100, H100, RTX): no disponible; los binarios incluidos no están compilados para esas plataformas.
- Opciones de despliegue: los binarios incluidos son `llama-server`, `llama-cli`, `llama-bench`, `llama-completion` y `llama-perplexity` sobre `ggml-axera` (rama `axera` de `AXERA-TECH/llama.cpp-axera`, commit `f06227061`). No se documentan vLLM, Ollama ni TGI para esta placa.
- Latencia y rendimiento: ver la tabla de benchmarks. El arranque en frío exige compilar el grafo NPU, con tiempos de preparación de pesos de ~91–95 s; las ejecuciones posteriores reutilizan la caché.
- Dependencias de sistema: únicamente las bibliotecas estándar de la placa (`/opt/lib`, `/soc/lib`); no requiere configurar variables de entorno de NPU.

## Comparativa con modelos similares

No se dispone de datos comparables de modelos de la misma categoría (MoE disperso en el rango de 20–30 B con contexto de 16K–32K) en la información suministrada.

| Campo | Inkling-2-Mini (pack AX8860, NVFP4) | Alternativas comparables |
|---|---|---|
| Parametros totales | ~26,07 B (MoE) | no disponible |
| Parametros activos | no disponible | no disponible |
| Longitud de contexto | 16.384 por defecto / 32.768 configurable | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Disponibilidad | GGUF NVFP4 + binarios ARM64 para AX8860P | no disponible |

## Limitaciones y advertencias

- Idiomas: solo chino e inglés; cualquier uso con otros idiomas no está respaldado por la ficha del modelo.
- Precisión numérica: la cuantización NVFP4 introduce una deriva medible frente a FP32 (perplejidad media 6,6729 frente a 6,5642; coincidencia Top-1 del 91,47 %). Para tareas muy sensibles conviene validar con el conjunto propio mediante `llama-perplexity`.
- Alucinación: el repositorio no documenta tasas ni mitigaciones; no hay datos de evaluación de tareas que permitan acotar el riesgo.
- Licencia: Apache 2.0 permite uso comercial, pero queda supeditada a la Model Acceptable Use Policy del modelo base `thinkingmachines/Inkling-2-Mini`.
- Portabilidad: el paquete está atado a la NPU AX8860P y a los binarios ARM64 del commit `f06227061`; no sirve directamente para otras arquitecturas ni para GPUs de consumo.
- Rendimiento: la cifra de decode (~25,69 t/s en `tg128`, ~28,7 t/s estables) puede resultar lenta para chat interactivo de alta frecuencia; el coste de arranque en frío (~91–95 s) y la compilación inicial del grafo complican los despliegues con reinicios frecuentes.
- Contexto: el servidor arranca en 16K por defecto; superarlo requiere configurar `CTX`, y el máximo nativo no está documentado.
- Metadatos: el repositorio registra 0 descargas y 0 «likes» en el momento de la consulta, y la información disponible es un documento de despliegue del autor, sin publicación de benchmarks de tareas.
- Herramientas: no se documenta soporte de *tool calling*, agentes ni modo de razonamiento; no debe asumirse en diseño de integraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Inkling-2-Mini-AX8860-llama.cpp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Backend llama.cpp de AXERA: https://github.com/AXERA-TECH/llama.cpp-axera (rama `axera`, commit `f06227061`)
