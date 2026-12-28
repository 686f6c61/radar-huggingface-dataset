# harsh8001/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0 4B es un modelo de lenguaje de 4.116.202.816 parámetros desarrollado por NVIDIA Labs, construido sobre una arquitectura híbrida de Gated DeltaProduct (GDP) y atención. Su rasgo diferencial es que es un modelo "looped": en lugar de aumentar el número de parámetros para escalar la capacidad de razonamiento, hace pasar los tokens entre 1 y 4 veces por un bloque recurrente compartido de 24 capas, con un número de vueltas ajustable en tiempo de ejecución.

El repositorio analizado, `harsh8001/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`, es una conversión a GGUF del modelo base en BF16 (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`), generada con una matriz de importancia (imatrix) para uso con `llama.cpp`. Incluye cuatro cuantizaciones (Q4_K_M, Q6_K, Q8_0 y BF16) junto con el fichero de calibración imatrix, y publica evaluaciones de perplejidad, divergencia KL y velocidad en una GPU de 4 GB de VRAM.

Su relevancia ahora es práctica: con la cuantización Q4_K_M (2,50 GiB) el modelo cabe holgadamente en una GPU consumer de 4 GB de VRAM, manteniendo la perplejidad a un ~1,1 % del BF16, lo que lo sitúa como una opción viable para inferencia local en portátiles y equipos de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaProduct (GDP) + atención, con bloque recurrente compartido de 24 capas (looped LLM, 1 a 4 vueltas configurables en runtime) |
| Parametros totales | 4.116.202.816 (4,12 B) |
| Parametros activos | No es MoE; el número de parámetros activos varía con el número de vueltas del bloque recurrente |
| Longitud de contexto | No disponible (las pruebas de rendimiento se realizaron hasta 4.096 tokens de profundidad) |
| Tipos de cuantizacion | Q4_K_M (2,50 GiB), Q6_K (3,15 GiB), Q8_0 (4,08 GiB), BF16 (7,67 GiB); fichero imatrix de calibración |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub; enlace a la licencia del modelo base) |
| Formato de pesos | GGUF (compatible con llama.cpp); el modelo base está en BF16 |

## Arquitectura y entrenamiento

Dory2.0 4B emplea una arquitectura híbrida que combina Gated DeltaProduct (GDP), un mecanismo de estado lineal recurrente, con capas de atención convencionales. Sobre esa columna vertebral se define un bloque recurrente único de 24 capas por el que los tokens pueden pasar entre 1 y 4 veces por petición: el número de vueltas se selecciona en tiempo de ejecución, de modo que un mismo conjunto de pesos ofrece un modo rápido (menos vueltas) y un modo de mayor precisión de razonamiento (más vueltas) sin cargar parámetros adicionales.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio GGUF tampoco documenta los procedimientos de alineación del modelo base. La innovación técnica documentada se limita a la propia arquitectura looped-GDP y a la calibración con imatrix para preservar la precisión en cuantizaciones de baja profundidad de bits.

## Capacidades

- Generación de texto conversacional (tag "conversational" en el Hub).
- Razonamiento escalable mediante el ajuste del número de vueltas del bloque recurrente (entre 1 y 4) en tiempo de ejecución.
- Compatible con endpoints (`endpoints_compatible`), es decir, con la infraestructura de inferencia del Hub.
- Especificaciones de contexto largo hasta al menos 4.096 tokens verificadas en pruebas de rendimiento.
- Capacidades de codigo, matematicas, tool calling, agentes, multimodalidad o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles con GPU de 4 GB de VRAM: la cuantización Q4_K_M (2,50 GiB) permite cargar el modelo completo en una RTX 2050 con margen para contexto, generando a ~12 tokens/s; es adecuada para asistentes personales off-line.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF y la compatibilidad con `llama.cpp` permiten integrar el modelo en scripts y herramientas de desarrollo sin infraestructura de servidor dedicada.
- Evaluacion de arquitecturas looped en investigacion: al poder variar el numero de vueltas en runtime entre 1 y 4, permite medir el compromiso entre latencia y calidad de razonamiento con un unico checkpoint.
- Generacion de texto con restricciones de memoria estrictas: con Q6_K (3,15 GiB) se obtiene calidad casi sin perdida (KLD 0,0046) en equipos con 8 GB de RAM y offload parcial a CPU.
- Despliegue en entornos de borde o embebidos con GPU integrada: la combinacion de tamano reducido y bajo consumo de VRAM encaja en dispositivos con 4 GB compartidos.
- Servicios de generacion de bajo volumen en CPU/GPU mixta: el BF16 del modelo base sirve como referencia de calidad, mientras que las cuantizaciones permiten degradar el hardware sin reentrenar.
- Benchmarking y calibracion de cuantizaciones: el repositorio publica metricas reproducibles (perplejidad, KLD, `llama-bench`) utiles como plantilla para evaluar otras conversiones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de calidad de cuantización sobre `wiki.test.raw` (100 chunks, `n_ctx=512`) frente al BF16:

| Cuantizacion | Tamano | Perplejidad | KLD medio | RMS delta p | Mismo token top-1 |
|---|---|---|---|---|---|
| BF16 (base) | 7,67 GiB | 11,6989 ± 0,2172 | — | — | 100 % |
| Q8_0 | 4,08 GiB | 11,7069 ± 0,2172 | 0,00112 ± 0,00002 | 0,919 % | 98,13 % |
| Q6_K | 3,15 GiB | 11,6607 ± 0,2159 | 0,00460 ± 0,00007 | 1,886 % | 96,33 % |
| Q4_K_M | 2,50 GiB | 11,7912 ± 0,2182 | 0,03505 ± 0,00049 | 4,890 % | 90,97 % |

Rendimiento con `llama-bench` en RTX 2050 (4 GB VRAM, 8 GB RAM, CUDA, Flash Attention activado, `-ngl -1 -fitt 512 -fitc 4096`, 3 repeticiones):

| Cuantizacion | Tamano | pp512 (d=0) | pp2048 (d=0) | tg128 (d=0) | tg256 (d=2048) | tg256 (d=4096) |
|---|---|---|---|---|---|---|
| Q4_K_M | 2,50 GiB | 376,51 t/s | 396,61 t/s | 12,17 t/s | 12,08 t/s | 10,80 t/s |
| Q6_K | 3,15 GiB | 252,71 t/s | 254,49 t/s | 5,48 t/s | 5,85 t/s | 5,41 t/s |
| Q8_0 | 4,08 GiB | 164,60 t/s | 152,92 t/s | 2,77 t/s | 3,17 t/s | 2,93 t/s |
| BF16 | 7,67 GiB | 22,63 t/s | 29,98 t/s | 0,79 t/s | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,50 GiB (Q4_K_M), 3,15 GiB (Q6_K), 4,08 GiB (Q8_0), 7,67 GiB (BF16), sin contar el contexto.
- GPU recomendadas: RTX 2050 (4 GB) verificada con resultados publicados; para full GPU offload con Q8_0 o BF16 se requiere más de 4 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, A10, L4, A100 o H100 son adecuadas, sin cifras publicadas en la información disponible).
- Cabe en GPU consumer de gama de entrada con Q4_K_M; Q6_K cabe con offload parcial a CPU; Q8_0 desborda a RAM del sistema en 4 GB; BF16 provoca OOM con `-ngl 99`.
- Opciones de despliegue: `llama.cpp` (verificado con backend CUDA, build `957aeb2e5 (13459)`) y cualquier runtime compatible con GGUF; otros motores como vLLM, TGI u Ollama no están documentados en la información proporcionada.
- Latencia y throughput: Q4_K_M rinde 376,51 t/s en prefill de 512 tokens y 12,17 t/s en generación en RTX 2050; Q6_K baja a 252,71 t/s y 5,48 t/s respectivamente; Q8_0 a 164,60 t/s y 2,77 t/s; el throughput se degrada con la profundidad de contexto (Q4_K_M: 10,80 t/s a 4.096 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0 4B (GGUF) | 4,12 B | No disponible (verificado al menos 4.096) | PPL 11,79 (Q4_K_M) sobre wiki.test.raw; sin benchmarks estándar | openmdw-1.1 | Hugging Face (GGUF y BF16) |
| Modelos comparables de ~4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos concretos en la búsqueda proporcionada, por lo que no es posible realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de 4 B, el riesgo existe y no hay evaluaciones de fiabilidad publicadas.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe.
- Restricciones de licencia: licencia openmdw-1.1, etiquetada como "other" en el Hub; debe revisarse el texto de la licencia del modelo base para uso comercial.
- Conversión a GGUF realizada por un tercero (`harsh8001`), no por NVIDIA; la calidad depende del proceso de conversión y calibración.
- El número de vueltas del bloque recurrente afecta a la latencia y a la calidad de razonamiento; con más vueltas el coste computacional aumenta proporcionalmente.
- Q4_K_M reduce el acuerdo de token top-1 al 90,97 % frente al BF16; para aplicaciones sensibles a la precisión se recomienda Q6_K o Q8_0.
- La longitud de contexto máxima no está documentada; las pruebas solo verifican hasta 4.096 tokens.
- Despliegue limitado en 4 GB de VRAM a Q4_K_M con buen rendimiento; las cuantizaciones superiores pierden velocidad drásticamente por offload a RAM.

## Enlaces

- Hugging Face (conversión GGUF): https://huggingface.co/harsh8001/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/blob/main/LICENSE
