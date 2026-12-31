# luisagreda-aidev/cytocortex-v12-50m-fineweb

## Resumen

CytoCortex v1.2 (variante de 50M) es un modelo de lenguaje experimental desarrollado por Luis Eduardo Agreda Gonzalez (luisagreda-aidev) que implementa una arquitectura hibrida denominada "microcircuito cortical polyneuronal de 6 celdas", combinando DeltaNet, atencion dispersa con QK-Norm y modulos auxiliares inspirados en biologia (Astrocyte SwiGLU, Epistemic Calibron y LoRAEpisodicBank). Se publica junto a dos lineas base de parametros equivalentes (Transformer Flash-SDPA y DeltaNet Triton WY) entrenadas sobre exactamente los mismos 250,1M de tokens de FineWeb-Edu (`sample-10BT`, contexto 2048) en una RTX 4090.

El objetivo no es competir en capacidad bruta, sino servir como suite de comparacion controlada: los tres modelos rondan los 54,5-54,6M de parametros (diferencia <= 0,30%) y se evaluan en perplejidad a 2K, 4K y 8K, velocidad de entrenamiento y capacidades que las lineas base no ofrecen, como aprendizaje continuo sin retropropagacion con olvido catastrofico nulo y calibracion OOD de una sola pasada.

Es relevante ahora por su propuesta metodologica (comparativa iso-parametrica reproducible, kernels Triton en BF16, licencia MIT y publicacion asociada en Zenodo), aunque su utilidad practica como modelo de produccion es muy limitada: 50M de parametros, solo ingles, entrenado con 250M de tokens y sin benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: microcircuito cortical polyneuronal de 6 celdas con Flash-Metaplastic-DeltaNet, QK-Norm Flash-SDPA con punteros dispersos, Astrocyte SwiGLU, Epistemic Calibron y LoRAEpisodicBank de bajo rango |
| Parametros totales | 54,61M (CytoCortex v1.2); lineas base: 54,45M (DeltaNet) y 54,60M (Transformer) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2048 tokens durante entrenamiento; extrapolacion zero-shot evaluada a 4K y 8K |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_bf16.pt` de 163 MB y checkpoint reanudable `ckpt_best.pt` de 658 MB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

CytoCortex v1.2 es una arquitectura hibrida que sustituye parte del mecanismo de atencion clasico por capas DeltaNet implementadas en kernels Triton BF16 ("Flash-Metaplastic-DeltaNet"), complementadas con atencion Flash-SDPA con QK-Norm y punteros dispersos. Sobre esa columna se anaden tres modulos propios: Astrocyte SwiGLU como bloque de mezcla, un modulo Epistemic Calibron desconectado del grafo de gradientes para calibracion OOD, y un LoRAEpisodicBank de rango 24 que permite adquirir dominios nuevos sin actualizar `W_base` ni ejecutar pasos de gradiente (aprendizaje continuo "0-BP"). La cache KV declarada es de 4096 B/token, cuatro veces menor que la del Transformer de referencia (16384 B/token), mientras que DeltaNet no usa cache KV (0 B/token).

El entrenamiento se realizo sobre 250,1M tokens de `HuggingFaceFW/fineweb-edu` (`sample-10BT`) con contexto de 2048, batch global de 262.144, optimizador DecoupledMuonAdamW y tasa de aprendizaje 6e-4, ejecutado en una RTX 4090. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo de lenguaje preentrenado sobre texto educativo en ingles. Las cifras de velocidad de entrenamiento reportadas son 70.554 tok/s (CytoCortex), 89.739 tok/s (DeltaNet) y 146.667 tok/s (Transformer). El autor reporta que la inmutabilidad SHA-256 de `W_base` se mantiene durante tres dominios secuenciales (aerospace, clinical, corporate) con olvido nulo sobre FineWeb-Edu (4,60158 -> 4,60158, delta 0,00000).

## Capacidades

- Generacion y modelado de lenguaje en ingles sobre dominio educativo (FineWeb-Edu).
- Extrapolacion de longitud zero-shot hasta 8K con perplejidad practicamente estable (89,27 a 2K frente a 89,28 a 8K, delta +0,01).
- Aprendizaje continuo sin retropropagacion mediante `LoRAEpisodicBank`: adquisicion de dominios nuevos con caida de entropia cruzada de aproximadamente 2 nats y desactivacion reversible del delta.
- Calibracion OOD de una sola pasada con `FinalEpistemicCalibronHead`: AUROC de 1,0000 en tokens aleatorios y 0,9549 en bucles de repeticion de tokens raros.
- Memoria de contexto reducida (4096 B/token) compatible con despliegues con presupuesto de cache limitado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento ni etiquetas think.
- No se documenta capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion en arquitecturas hibridas: el paquete permite reproducir una comparacion iso-parametrica controlada entre tres arquitecturas (CytoCortex, DeltaNet, Transformer) con metricas comunes y kernels Triton, ideal para validar hipotesis de scaling a 50M antes de escalar a modelos mayores.
- Estudio de eficiencia de cache KV: el modelo reduce la memoria por token de 16384 B a 4096 B frente al Transformer, por lo que sirve para medir el impacto en la latencia y el throughput en escenarios de contexto largo con presupuesto de VRAM ajustado.
- Experimentos de aprendizaje continuo sin gradiente: el `LoRAEpisodicBank` permite simular la incorporacion de dominios nuevos (por ejemplo, textos aerospaciales o clinicos sinteticos) sin reentrenar y verificando olvido cero sobre FineWeb-Edu.
- Deteccion de OOD y bucles degenerados: el `Epistemic Calibron` reporta AUROC de 1,0000 y 0,9549 respectivamente, util como modulo de guardarrail en pipelines de evaluacion de modelos de investigacion.
- Validacion de kernels Triton BF16: el repositorio incluye benchmarks de paridad y velocidad en RTX 4090 para 50M@2K, 150M@2K y 50M@8K, aplicables a la optimizacion de infraestructura de entrenamiento propia.
- Docencia y prototipado educativo: al ser un modelo de 50M con licencia MIT y pesos BF16 de 163 MB, es viable ejecutarlo en una GPU de consumo para demostrar los conceptos de perplejidad, extrapolacion de contexto y ajuste delta sin infraestructura de cluster.

## Benchmarks y rendimiento

| Arquitectura | Parametros | KV-Cache | val_ce @2K | PPL @2K | PPL @4K (OOD 2x) | PPL @8K (OOD 4x) | Velocidad (RTX 4090) |
|---|---:|---:|---:|---:|---:|---:|---:|
| CytoCortex v1.2 | 54,61M | 4096 B/tok | 4,5246 (4,4916) | 89,27 | 89,15 | 89,28 | 70.554 tok/s |
| DeltaNet (Triton WY) | 54,45M | 0 B/tok | 4,4538 (4,4208) | 83,17 | 82,84 | 82,59 | 89.739 tok/s |
| Transformer (Flash-SDPA) | 54,60M | 16384 B/tok | 4,7313 (4,7041) | 110,40 | 113,55 | 124,43 | 146.667 tok/s |

Los valores sin parentesis corresponden al `best_val_ce` del bucle de entrenamiento y los parenteticos a la evaluacion determinista con 16 secuencias reservadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. En calibracion OOD, el modelo reporta AUROC de 1,0000 en tokens aleatorios y 0,9549 en bucles de repeticion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 pesa 163 MB, por lo que la huella en VRAM es inferior a 1 GB con contexto 2048 y batch pequeño; no se publican mediciones exactas de pico de memoria.
- GPU recomendadas: RTX 4090 (plataforma usada para entrenamiento e inferencia en los benchmarks publicados). No hay datos para A100 o H100.
- GPU de consumo: cabe en cualquier GPU con 2 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4070, o incluso Apple Silicon y CPU con PyTorch, aunque no se documentan estas configuraciones).
- Opciones de despliegue: los pesos son `model_bf16.pt` y checkpoints PyTorch con codigo propio en https://github.com/luisagreda-aidev/cytocortex; no se distribuyen formatos GGUF, safetensors, ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se publican tasas de entrenamiento (70.554 tok/s para CytoCortex, 89.739 tok/s para DeltaNet y 146.667 tok/s para Transformer en RTX 4090); no se informa de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| CytoCortex v1.2 (este modelo) | 54,61M | 2048 (extrapolacion a 8K) | MIT | Hugging Face y GitHub | 6 celdas, aprendizaje continuo 0-BP, PPL 89,27 @2K |
| DeltaNet 50M (referencia del autor) | 54,45M | 2048 | MIT (segun el repositorio) | En el mismo repo | 0 B/tok de cache KV, PPL 83,17 @2K, 89.739 tok/s |
| Transformer 50M (referencia del autor) | 54,60M | 2048 | MIT (segun el repositorio) | En el mismo repo | 16384 B/tok, PPL 110,40 @2K, 146.667 tok/s |
| Modelos de 50M del ecosistema publico | No disponible | No disponible | No disponible | No disponible | No se ha incluido informacion sobre alternativas externas en la fuente proporcionada |

## Limitaciones y advertencias

- Tamano y corpus muy reducidos: 54,61M de parametros y 250,1M de tokens de entrenamiento; el conocimiento del mundo y la calidad generativa son muy limitados para uso real.
- Sin instrucciones: no se documenta ajuste SFT, RLHF ni DPO, por lo que el comportamiento es de modelo preentrenado, no de asistente.
- Solo ingles: la model card declara `en` como unico idioma; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion alto por capacidad limitada y ausencia de evaluaciones factuales; el propio autor reporta un detector de bucles OOD con AUROC 0,9549, lo que implica que estos degeneran en algunos casos.
- Licencia MIT, por lo que no hay restricciones para uso comercial segun la model card; aun asi, la ausencia de benchmarks estandar recomienda no usar el modelo en produccion sin evaluacion propia.
- No se publican formatos de despliegue estandar (GGUF, safetensors) ni integraciones con frameworks de inferencia populares; el uso depende del codigo del repositorio.
- Los datos de rendimiento proceden de un unico entorno (RTX 4090) y un unico autor, sin reproduccion independiente publicada en la informacion disponible.
- La fecha de creacion en Hugging Face (31 de diciembre de 2026) indica un modelo muy reciente, con 0 descargas y 0 likes; puede carecer de soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/cytocortex-v12-50m-fineweb
- Repositorio GitHub: https://github.com/luisagreda-aidev/cytocortex
- Paper III (Zenodo DOI): https://doi.org/10.5281/zenodo.25764814
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
