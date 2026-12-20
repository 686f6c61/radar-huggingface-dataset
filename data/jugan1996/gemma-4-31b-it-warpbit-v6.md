# Jugan1996/Gemma-4-31B-it-WarpBit-v6

## Resumen

Gemma-4-31B-it-WarpBit-v6 es una version cuantizada del modelo denso google/gemma-4-31B-it (31B parametros, 60 capas, 58,3 GiB en BF16) publicada por el usuario Jugan1996. Aplica el esquema de cuantizacion WarpBit v0.6, un metodo 100% data-free que comprime los pesos a 2,50 bits por peso mediante un pipeline dual de 256 estados con codebook ligado a una clave de 384 bytes (VaultKey), reduciendo el peso en GPU a 9,63 GiB (factor de reduccion de 6,05x) sin calibracion ni destilacion.

El objetivo declarado es desplegar un modelo de 31B en una unica GPU de consumo de 12 GB (NVIDIA RTX 3060) en modo zero-offload dentro de vLLM 0.34+, con soporte adicional para ROCm/HIP en GPUs AMD. El checkpoint usa safetensors, conserva la licencia Gemma del modelo base y esta orientado a generacion de texto conversacional en ingles y chino.

Su relevancia actual reside en que demuestra que un modelo denso de 31B puede ejecutarse en hardware de gama media-consumo con cuantizacion agresiva de 2,50 bits, a costa de una fidelidad de cuantizacion limitada (SQNR ponderado de 13,994 dB en el cuerpo de 60 capas) y de un ecosistema de ejecucion muy especifico (vLLM con kernels CUDA/HIP propios de WarpBit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4, 60 capas, hidden=5376, intermediate=21504) |
| Parametros totales | 31B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona extension via WarpInf-F2 con compresion KV 2-bit, sin cifra concreta) |
| Tipos de cuantizacion | WarpBit v0.6 256S Dual-Pipeline a 2,50 b/w (cuerpo) + H4-Chirp a 4,125 b/w (lm_head) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas con dimension oculta de 5376 y dimension intermedia de 21504, entrenado y ajustado por instrucciones (variante -it) por Google con RLHF y delimitadores de turno propios (etiquetas turn) junto con final_logit_softcapping. Sobre esa base, este checkpoint aplica la cuantizacion WarpBit v0.6: un esquema de 256 estados con pipeline dual (fichero csrc/f2_256s_dualpipe.cu) que aprovecha que todas las proyecciones son multiplos exactos de 256, combinado con un lm_head cuantizado a 4,125 b/w y un embed_tokens en RAM fijada con copia cero (0,00 GiB de VRAM).

La cuantizacion es completamente data-free: no usa datos de calibracion, no emplea GPTQ ni destilacion. El codebook esta ligado a una clave nativa de 384 bytes (vault_key_384b.json). El resultado son 9,629 GiB de pesos en GPU (8,952 GiB del cuerpo de 60 capas y 0,677 GiB del lm_head). La fidelidad medida es de 13,994 dB de SQNR ponderado en el cuerpo y 19,918 dB en el lm_head. El autor indica que la perplejidad sobre WikiText-2 en texto sin formato no es una metrica representativa para checkpoints -it con RLHF, por lo que la evaluacion se realiza directamente sobre tareas.

## Capacidades

- Generacion de texto conversacional con plantilla de chat oficial de Gemma 4.
- Razonamiento y matematicas (evaluado en GSM8K con un 96,0% en una muestra de 25 preguntas).
- Generacion de codigo Python (90,0% de pass@1 en una suite de 10 pruebas con ejecucion real).
- Comprension lectora y respuesta a preguntas (ARC-Easy, ARC-Challenge, BoolQ).
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con vLLM 0.34+ con torch.compile y CUDA Graphs.
- Soporte de contexto extendido mediante acoplamiento opcional con WarpInf-F2 (compresion KV 2-bit y desbordamiento a NVMe), no incluido en el checkpoint.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue de un modelo de 31B en una GPU de consumo de 12 GB: el checkpoint ocupa 9,63 GiB de pesos, por lo que cabe en una RTX 3060 12 GB en modo zero-offload con vLLM 0.34+, algo inviable con el modelo en BF16 (58,3 GiB).
- Asistente conversacional en ingles o chino: el modelo conserva la plantilla de chat de Gemma 4 y el ajuste por instrucciones del modelo base, adecuado para dialogos multi-turno en esos dos idiomas.
- Generacion de codigo Python en entornos con VRAM limitada: el 90,0% de pass@1 en pruebas de ejecucion real indica utilidad para autocompletado y generacion de funciones en estaciones de trabajo con una sola GPU.
- Razonamiento matematico y resolucion de problemas: el 96,0% en GSM8K (muestra de 25) lo hace apto para tutoria o resolucion paso a paso de problemas aritmeticos.
- Investigacion sobre cuantizacion extrema sin calibracion: el checkpoint sirve como referencia reproducible de WarpBit v0.6 (2,50 b/w, SQNR de 13,994 dB) para estudiar el compromiso entre compresion y calidad.
- Evaluacion en hardware AMD ROCm/HIP: el mismo checkpoint se ejecuta en GPUs AMD (verificado en RX 7900 XTX/W7900D 48 GB gfx1100 y RX 9070 XT gfx1201), util para entornos sin NVIDIA.
- Contexto extendido con WarpInf-F2: combinado con la compresion KV 2-bit y el desbordamiento a NVMe, permite conversaciones de contexto largo con VRAM acotada (quedan aproximadamente 1,7 GiB libres en GPUs de 12 GB y unos 14 GiB en GPUs de 24 GB).

## Benchmarks y rendimiento

Evaluacion zero-shot en vLLM 0.34+ con plantilla de chat oficial de Gemma 4, torch.compile con grafo completo y CUDA Graphs, sobre una unica NVIDIA RTX 3060 12 GB:

| Benchmark | Resultado | Protocolo |
|---|---|---|
| ARC-Easy | 100,0% (50/50) | Split de test oficial, n=50 |
| ARC-Challenge | 96,0% (48/50) | Split de test oficial, n=50 |
| GSM8K | 96,0% (24/25) | Split principal de test oficial, n=25 |
| BoolQ | 84,0% (42/50) | Split de validacion oficial, n=50 |
| Pass@1 en Python (ejecucion real) | 90,0% (9/10) | Suite de pruebas unitarias con exec() |
| Velocidad de decodificacion B=1 | 18,15 tok/s | Explicacion de fisica en chino de 128 tokens |
| SQNR de cuantizacion | 13,994 dB (cuerpo) / 19,918 dB (lm_head) | SQNR ponderado de 60 capas / H4-Chirp |

Advertencia: las muestras son pequenas (n entre 10 y 50), por lo que los porcentajes tienen alta incertidumbre estadistica. No se han publicado resultados comparativos con el modelo base en BF16 en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 9,629 GiB en GPU (8,952 GiB del cuerpo de 60 capas + 0,677 GiB del lm_head); el embed_tokens reside en RAM fijada con copia cero (0,00 GiB de VRAM).
- VRAM total estimada: aproximadamente 10,3 GiB en GPUs de 12 GB, con unos 1,7 GiB libres en Linux headless; unos 14 GiB libres en GPUs de 24 GB.
- GPU minima: NVIDIA con 12 GB o mas y compute capability sm_80, sm_86, sm_89 o sm_90 (Ampere, Ada, Hopper, Blackwell hasta sm_120). Verificado en RTX 3060 12 GB.
- GPUs AMD compatibles: ROCm/HIP via compilacion single-source (warpbit build o csrc/build_hip.sh), verificado en RX 7900 XTX/W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201).
- Opciones de despliegue: vLLM 0.34+ con torch.compile y CUDA Graphs; kernels CUDA/HIP propios de WarpBit. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Requisitos de software: Linux o WSL2 y CUDA Toolkit (nvcc).
- Latencia y throughput: 18,15 tok/s en decodificacion B=1 sobre RTX 3060 12 GB.
- Contexto extendido: opcional con WarpInf-F2 (compresion KV 2-bit de 7,11x y desbordamiento a NVMe), no incluido en el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Precision / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-WarpBit-v6 | 31B densos | 2,50 b/w, 9,63 GiB en GPU | No disponible | Gemma | Hugging Face y ModelScope |
| google/gemma-4-31B-it (base) | 31B densos | BF16, 58,3 GiB | No disponible | Gemma | Hugging Face |
| WarpBit v0.6 (runtime) | No aplica | Runtime CUDA/HIP con licencia AGPL-3.0 o comercial | No aplica | AGPL-3.0 / comercial | GitHub Lishu-Technologies |

La comparativa se limita al modelo base y al runtime, ya que la informacion disponible no incluye otros modelos cuantizados de 31B comparables. Frente al base en BF16, este checkpoint reduce el peso en GPU un 6,05x (de 58,3 GiB a 9,63 GiB) a cambio de una cuantizacion a 2,50 b/w con SQNR de 13,994 dB; no se dispone de datos que cuantifiquen la perdida de calidad respecto al BF16 en los benchmarks.

## Limitaciones y advertencias

- Cuantizacion muy agresiva (2,50 b/w) con SQNR de 13,994 dB en el cuerpo: es esperable degradacion de calidad frente al modelo en BF16, aunque no se aporta comparativa directa.
- Las evaluaciones se basan en muestras muy pequenas (n=10 a n=50), insuficientes para estimaciones fiables de rendimiento.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico; no asumirlo en produccion.
- La licencia Gemma del modelo base impone restricciones de uso comercial que deben revisarse antes de desplegar.
- El runtime WarpBit se distribuye bajo AGPL-3.0 o licencia comercial; el uso en produccion puede requerir la licencia comercial.
- Dependencia fuerte de un ecosistema especifico: vLLM 0.34+, kernels CUDA/HIP propios, Linux/WSL2 y CUDA Toolkit; no hay soporte documentado para llama.cpp, Ollama o TGI.
- El autor advierte que la perplejidad sobre WikiText-2 no es una metrica valida para checkpoints -it con RLHF; no hay datos de perplejidad comparativos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual.
- La longitud de contexto efectiva no se especifica; la extension con WarpInf-F2 es un componente separado no incluido en el checkpoint.
- Repositorio con 93 descargas y 0 likes: ecosistema de validacion muy reducido, lo que limita la confianza en la reproducibilidad por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Gemma-4-31B-it-WarpBit-v6
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Runtime WarpBit (GitHub): https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria y resultados v0.6 (JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Gemma-4-31B-it-WarpBit-v6
