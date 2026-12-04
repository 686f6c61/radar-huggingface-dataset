# DuoNeural/CRSN-T-ReplaySFT-Stage2-ThanksgivingHackathon2026

## Resumen

CRSN-T (Clifford Resonant Sheaf Network — Thermodynamic) es un modelo de lenguaje de 9,54 millones de parámetros desarrollado por DuoNeural Research (Jesse Caldwell, junto con los asistentes Aura y Archon) en el marco del Thanksgiving Hackathon 2026. El modelo sustituye la autoatención cuadrática habitual por un sistema de osciladores armónicos físicos no lineales acoplados, gobernados por haces (sheaves) de bivectores geométricos en el álgebra de Clifford Cl(3,0), y entrenado íntegramente en hardware de consumo (APU AMD Ryzen 5 3550H) mediante un kernel C++ con AVX2 y OpenMP.

Este checkpoint concreto corresponde a la etapa 2 de un proceso de Replay-SFT (supervised fine-tuning con repetición de datos de preentrenamiento), diseñado para mejorar el razonamiento sin degradar la retención del corpus original. La relevancia del trabajo es fundamentalmente metodológica: propone una arquitectura alternativa a la atención transformer y un mecanismo de control termodinámico del entrenamiento (las "4 leyes de la neurodinámica") que regula el amortiguamiento y la rigidez efectivos de los osciladores por capa.

Con un contexto y vocabulario limitados (vocabulario BPE de 16.384 tokens), el modelo no está pensado como un asistente de propósito general, sino como una prueba de concepto de arquitectura y de protocolo de ajuste fino reproducible en CPU. Los resultados publicados se expresan en perplejidad sobre mezclas internas de datos, no en benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRSN-T (Clifford Resonant Sheaf Network — Thermodynamic), osciladores armónicos no lineales acoplados en Cl(3,0) en lugar de autoatención |
| Parametros totales | 9,54 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`crsn_t_stage2_step05000.pt`, `crsn_t_stage2_step00500.pt`, `crsn_t_stage1_step47500.pt`) |
| d_model | 384 |
| n_layers | 8 |
| d_state | 192 |
| Vocabulario | 16.384 tokens (BPE, `tokenizer_16k.json`) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

CRSN-T abandona la autoatención cuadrática y la reemplaza por osciladores armónicos físicos no lineales acoplados, cuyas interacciones se modelan mediante haces geométricos de bivectores en el álgebra de Clifford Cl(3,0). La estabilidad del entrenamiento se garantiza con dos mecanismos: una rigidez estrictamente positiva parametrizada como `softplus(alpha_raw)` y un adjunto normalizado por `1/T` implementado en C++ (`crsn_kernel.cpp`, con AVX2 y OpenMP), que elimina las explosiones de gradiente. El modelo tiene 9,54 M de parámetros con `d_model=384`, 8 capas y `d_state=192`.

El entrenamiento se realizó en tres fases: preentrenamiento (`PRETRAIN_BEST`, paso 37.700), Replay-SFT etapa 1 con mezcla 50/50 SFT/Golden y `alpha_floor=0.08`, y Replay-SFT etapa 2 con mezcla 75/25 y `alpha_floor=0.06`. El "ThermodynamicEngine" (4 leyes de la neurodinámica) regula el amortiguamiento efectivo `alpha_eff` por capa mediante temperatura EMA, un suelo de entropía de Nernst (`alpha_floor`) y blindaje estructural. La conservación cristalina reportada indica que `softplus(alpha_raw)` se mantuvo bit-exacto a lo largo de 15.000 pasos acumulados de SFT y replay, con medias por capa entre 0,1276 y 0,1324, mientras `alpha_eff` osciló dinámicamente entre 0,0600 y 0,0629. Todo el entrenamiento se ejecutó en CPU de consumo.

## Capacidades

- Generación de texto autorregresiva con un vocabulario BPE de 16.384 tokens.
- Razonamiento de dominio estrecho: la etapa 2 reporta una reducción de perplejidad de 24,0× en la mezcla de razonamiento (254,4 → 10,6).
- Generación de código dentro de la mezcla de entrenamiento (20 % del mix SFT), con perplejidad de 231,7 en el checkpoint equilibrado.
- Retención de conocimiento del preentrenamiento mediante el corpus "Golden" (perplejidad 24,3–28,4, mejor que el propio preentrenamiento en 33,6).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se documentan idiomas.
- Capacidades especiales: modo "thinking", visión o audio no disponibles; el rasgo diferencial es el control termodinámico del entrenamiento, no una capacidad de inferencia adicional.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el repositorio incluye `train_crsn_thermo.py` y `crsn_kernel.cpp`, lo que permite reproducir y auditar el reemplazo de la autoatención por osciladores acoplados en Cl(3,0) sobre CPU.
- Estudio de protocolos de replay-SFT: los tres checkpoints (etapa 1 en 47.500 pasos, etapa 2 en 500 y 5.000 pasos) permiten analizar el equilibrio entre especialización (razonamiento, código) y olvido catastrófico midiendo la perplejidad del corpus Golden.
- Experimentación con control termodinámico del entrenamiento: el `ThermodynamicEngine` y los registros de `alpha_eff` por capa sirven para validar técnicas de regulación de rigidez y amortiguamiento en redes pequeñas.
- Docencia y prototipado en hardware modesto: con 9,54 M de parámetros y pesos de 0,3 GB, el modelo se ejecuta en CPU sin GPU, lo que lo hace adecuado para laboratorios con recursos limitados.
- Pruebas de tokenización BPE de 16.384 tokens: el tokenizer incluido permite evaluar compresión y cobertura en corpus pequeños antes de escalar a modelos mayores.
- Referencia para hackathons y reproducibilidad: el paquete completo (arquitectura, kernel, tokenizer y checkpoints) constituye un caso de estudio de entrenamiento reproducible en una sola APU.
- Generación de texto y código de baja exigencia: únicamente en entornos experimentales, dado que no hay benchmarks estándar ni evaluación de calidad lingüística publicada.

## Benchmarks y rendimiento

Los únicos datos publicados son perplejidades sobre mezclas internas de datos (no benchmarks estándar como MMLU, HumanEval o GSM8K, que no se han publicado).

| Checkpoint y regimen | Full SFT Mix PPL | Reasoning (60 %) | Code (20 %) | WikiText (20 %) | Golden (retencion) |
|---|---|---|---|---|---|
| `PRETRAIN_BEST` (paso 37.700) | 3368,9 | 254,4 | 16888,0 | 1,39 M | 33,6 |
| Replay-SFT etapa 1 @ 47.000 (50/50, `alpha_floor=0.08`) | 84,8 | 14,3 | 246,4 | 5,57 k | 24,3 |
| Replay-SFT etapa 1 @ 47.500 (50/50, `alpha_floor=0.08`) | 85,5 | 14,2 | 250,9 | 5,83 k | 24,3 |
| Replay etapa 2 @ 500 (balanceado, 75/25, `alpha_floor=0.06`) | 77,8 | 12,8 | 231,7 | 5,47 k | 26,8 |
| Replay etapa 2 @ 5.000 (pico de razonamiento, 75/25, `alpha_floor=0.06`) | 108,0 | 10,6 | 439,0 | 25,18 k | 28,4 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado; el modelo se ejecuta en CPU. Con 9,54 M de parámetros en fp32, los pesos ocupan aproximadamente 38 MB, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: no se documentan; el autor entrena y ejecuta en una APU AMD Ryzen 5 3550H.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin aceleración dedicada.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) usando `CRSNThermoLM` de `train_crsn_thermo.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura no es un transformer estándar.
- Latencia y throughput: no disponibles. El kernel C++ con AVX2 y OpenMP está orientado a CPU, pero no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

No hay modelos comparables directos en la información proporcionada: CRSN-T no es un transformer y sus resultados se expresan en perplejidad sobre mezclas internas, no en benchmarks estándar. Como referencia de escala, se incluyen modelos pequeños de propósito general, aunque la comparación de rendimiento no es posible.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento comparable |
|---|---|---|---|---|---|
| CRSN-T Replay-SFT Stage-2 | 9,54 M | no disponible | MIT | PyTorch `.pt` | PPL interna (ver tabla) |
| Modelos tipo GPT-2 small | 124 M | 1.024 tokens | MIT | safetensors, GGUF | no comparable (arquitectura distinta) |
| Modelos tipo TinyLlama | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | no comparable (escala distinta) |

La comparativa de rendimiento con alternativas: no disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no es posible estimar su calidad lingüística o de razonamiento frente a modelos convencionales.
- Las perplejidades de WikiText son extremadamente altas (del orden de 5.000 a 25.000), lo que sugiere una generalización muy limitada fuera de las mezclas de entrenamiento.
- El checkpoint de "pico de razonamiento" (paso 5.000) empeora notablemente en código (439,0 frente a 231,7) y en WikiText (25,18 k frente a 5,47 k): existe un compromiso claro entre especialización y retención.
- No se documentan idiomas soportados ni evaluación multilingüe; se desconoce el comportamiento en castellano.
- No hay información sobre sesgos, alucinación o seguridad; al ser un modelo de 9,54 M de parámetros, la coherencia a largo plazo es previsiblemente baja.
- La licencia MIT permite uso comercial, pero el modelo no incluye garantías ni evaluación de producción; no se recomienda su despliegue en aplicaciones reales sin una validación adicional exhaustiva.
- La arquitectura no es compatible con el ecosistema estándar de inferencia (vLLM, llama.cpp, TGI), lo que limita su integración en pipelines existentes.
- El contexto máximo no está documentado, lo que impide planificar cargas con ventanas largas.
- El modelo está vinculado a un hackathon y a un equipo concreto; no hay historial de mantenimiento ni versiones posteriores publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/CRSN-T-ReplaySFT-Stage2-ThanksgivingHackathon2026
- Repositorio del modelo (archivos `train_crsn_thermo.py`, `crsn_kernel.cpp`, `tokenizer_16k.json`): incluido en la misma página de Hugging Face
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
