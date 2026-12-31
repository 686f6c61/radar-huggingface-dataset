# luisagreda-aidev/cytocortex-v12-1.3b-fineweb-poc

## Resumen

CytoCortex-1.3B v1.2 es un checkpoint de 1.299B parámetros publicado por luisagreda-aidev como muestra abierta de prueba de entrenabilidad (Proof-of-Trainability) de una arquitectura experimental denominada CytoCortex, descrita como microcircuito cortical polineuronal de 6 celdas. El modelo no pretende ser competitivo en calidad de lenguaje: se ha entrenado durante solo 32,24M tokens (123 pasos, 75 minutos en una H100 NVL de 94 GB), aproximadamente el 0,12% del presupuesto óptimo de Chinchilla, con el objetivo de demostrar que la arquitectura converge de forma estable por encima de mil millones de parámetros sin NaNs.

La propuesta técnica combina columnas recurrentes fusionadas con pointers globales dispersos, atención SDPA con normalización QK, un módulo episódico sin retropropagación (0-BP LoRAEpisodicBank) y una cabeza de calibración epistémica de una sola pasada. Según la model card, la arquitectura reduce el KV-cache 6,0 veces respecto a un transformer de 24 capas equivalente, extrapola sin degradación hasta 8K tokens de contexto partiendo de entrenamiento a 2K y permite adquisición de dominios sin olvido catastrófico.

Su relevancia actual es principalmente de investigación: es un artefacto reproducible de código y pesos cuyo propósito declarado es atraer financiación y cómputo para escalar la arquitectura a corpus de miles de millones o billones de tokens. Los pesos se distribuyen bajo licencia MIT y el repositorio ocupa 2,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 20 columnas corticales recurrentes fusionadas (Flash-Metaplastic-DeltaNet Triton BF16 + Shunt-Gate + Oscillon + Astrocyte SwiGLU) + 4 pointers globales dispersos QK-Norm Flash-SDPA (capas 5, 11, 17 y 23); d_model = 2048, 24 capas, 16 cabezas (d_head = 128), d_complex = 128, ffn_hidden = 3840 |
| Parametros totales | 1.299.429.544 (1,299B) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento; evaluado con extrapolacion zero-shot a 4096 y 8192 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16 con Master Weights en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_bf16.pt`, ~2.6 GB) |

## Arquitectura y entrenamiento

La arquitectura CytoCortex se presenta como un microcircuito cortical polineuronal de 6 celdas: Pyramidal Dendron, Metaplastic Shunt-Gate, Complex Phasor Oscillon, Tripartite Astrocyte, Sparse QK-SDPA Pointers y Epistemic Calibron, junto con un LoRAEpisodicBank de rango 32 que opera sin retropropagación. El vocabulario es de 50.304 tokens con tokenizador BPE estilo GPT-2. El KV-cache declarado es de 32.768 B/token frente a 196.608 B/token de un transformer de 24 capas, es decir, 6,0 veces menor. Las capas 5, 11, 17 y 23 actúan como pointers globales dispersos con Flash-SDPA y normalización QK.

El entrenamiento se realizó con el dataset HuggingFaceFW/fineweb-edu, 123 pasos de 262.144 tokens cada uno (contexto de 2048), optimizador DecoupledMuonAdamW con lr = 3.5e-4, gradient checkpointing activado y 52,5 GB de VRAM pico en una única NVIDIA H100 NVL de 94 GB, a 7.298 tok/s durante 75 minutos. La entropía cruzada de validación descendió de 8.5301 en el paso 30 a 6.5719 en el paso 120, con grad_norm de 1.74. No se documenta RLHF ni DPO; la model card menciona aprendizaje continuo 0-BP y una cabeza de calibración epistémica como innovaciones destacables.

## Capacidades

- Generacion de texto en ingles con calidad propia de un modelo entrenado con solo 32,24M tokens (entropia cruzada de validacion de 6,57 nats), no de un modelo de produccion.
- Extrapolacion zero-shot de longitud de contexto a 4096 (2x) y 8192 (4x) tokens con degradacion despreciable segun la model card: val_ce de 6,50162 a 2048, 6,50214 a 4096 y 6,50242 a 8192.
- Aprendizaje continuo sin retropropagacion mediante LoRAEpisodicBank: consolidacion de dominios nuevos con ranuras de rango 32 y pesos base inmutables (SHA-256 constante en los tres dominios documentados).
- Deteccion de distribucion fuera de dominio (OOD) en una sola pasada mediante FinalEpistemicCalibronHead: AUROC de 1,0000 para bucles degenerativos de repeticion de tokens raros y 0,9670 para tokens aleatorios uniformes.
- Reduccion de huella de KV-cache (6,0x frente a un transformer equivalente de 24 capas) pensada para servir contextos largos con menos memoria.
- Tool calling, function calling, modo thinking y capacidades multimodales: no disponibles en la informacion proporcionada.
- Multilingue: no disponible; el modelo solo declara soporte en ingles.

## Casos de uso

- Validacion de una arquitectura experimental de investigación: replicar el entrenamiento de 123 pasos en una H100 para comprobar la convergencia sin NaNs y medir la caida de val_ce de 8,53 a 6,57 nats, antes de escalar la arquitectura a corpus mayores.
- Estudio de extrapolacion de contexto: usar los pesos para reproducir la evaluacion en held-out a 2048, 4096 y 8192 tokens y caracterizar si la extrapolacion funcionar con otros datos y no solo con FineWeb-Edu.
- Investigacion en aprendizaje continuo sin olvido: cargar el LoRAEpisodicBank y consolidar secuencialmente dominios tecnologicos en ingles (aeroespacial, clinico, corporativo en la model card) verificando que la entropia cruzada sobre FineWeb-Edu permanece en 6,74068 sin degradacion.
- Experimentos de deteccion OOD: integrar la cabeza de calibracion epistémica en un pipeline de generacion para marcar salidas patologicas (bucles de repeticion, tokens fuera de distribucion) con el umbral de AUROC reportado.
- Pruebas de eficiencia de memoria: medir el coste real de infraestructura con KV-cache de 32.768 B/token en escenarios de contexto largo comparando contra un transformer de 24 capas para justificar futuros desarrollos.
- Benchmarking de arquitecturas alternativas: utilizarlo como punto de comparacion isoparameterico frente a transformers y DeltaNet, como ya han hecho en el repositorio con el modelo hermano de 50M.
- Prototipos de FineWeb-Edu: analisis exploratorio del dataset con un modelo que ha visto 32,24M tokens del mismo, por ejemplo para inspeccionar representaciones o estudiar la dinamica de entropia por dominio.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---|
| Entropia cruzada de validacion (paso 120, 31,46M tokens) | 6,5719 |
| Entropia cruzada de validacion, contexto 2048 | 6,50162 (PPL 666,22) |
| Entropia cruzada de validacion, contexto 4096 (2x OOD) | 6,50214 (PPL 666,56) |
| Entropia cruzada de validacion, contexto 8192 (4x OOD) | 6,50242 (PPL 666,75) |
| Olvido en FineWeb-Edu tras 3 dominios 0-BP | 6,74068 -> 6,74068 (delta 0,00000) |
| Adquisicion de dominio D1_aerospace (0-BP) | 9,1729 -> 7,0918 (-2,0811 nats) |
| Adquisicion de dominio D2_clinical (0-BP) | 8,9281 -> 6,6167 (-2,3114 nats) |
| Adquisicion de dominio D3_corporate (0-BP) | 9,6720 -> 7,4701 (-2,2019 nats) |
| OOD AUROC, bucle degenerado | 1,0000 |
| OOD AUROC, tokens aleatorios uniformes | 0,9670 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: 1x NVIDIA H100 NVL con 94 GB HBM3, BF16 más Master Weights en FP32 y gradient checkpointing, 52,5 GB de VRAM pico.
- Inferencia: no se documenta la VRAM necesaria; el checkpoint BF16 ocupa ~2,6 GB en disco, por lo que es previsible que quepa en GPUs consumer de 8-24 GB en BF16 o FP16, aunque no se ha verificado.
- GPU recomendadas: H100 NVL para reproduccion del entrenamiento; para inferencia no hay recomendacion explicita en la informacion disponible.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El repositorio publica un `model_bf16.pt` de PyTorch, lo que exige cargarlo con codigo propio; no se distribuye GGUF.
- Latencia y throughput: 7.298 tok/s durante el entrenamiento (paso de 262.144 tokens); no se da throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CytoCortex-1.3B v1.2 | 1,299B | 2048 (extrapolado a 8192) | 32,24M tokens | MIT | Hugging Face |
| CytoCortex v1.2 50M (mismo autor) | ~50M | no disponible | 250M tokens | MIT (según la model card del 1.3B) | Hugging Face |
| Transformer 24 capas de referencia | no disponible | no disponible | no disponible | no disponible | solo mencionado en la model card |
| DeltaNet (referencia de la carrera 50M) | ~50M en la comparativa | no disponible | 250M tokens | no disponible | no disponible |

La unica comparacion directa publicada por el autor es la "50M Iso-Parameter 3-Way Race" frente a Transformer y DeltaNet a 250M tokens, enlazada en la model card, pero no se aportan resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Presupuesto de entrenamiento minimo: 32,24M tokens equivalen al ~0,12% de Chinchilla; la perplejidad de ~666 y una entropia cruzada de 6,57 nats indican un modelo muy lejos de la utilidad practica para generacion de texto de calidad.
- Solo ingles y sin datos multilingues.
- El checkpoint es una prueba de concepto orientada a captar financiacion; la model card lo declara explicitamente. No debe presentarse como modelo listo para produccion.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K); las metricas reportadas provienen del propio autor y no han sido verificadas de forma independiente.
- Riesgo alto de alucinacion y de generacion incoherente por el escaso entrenamiento, no cuantificado.
- El repositorio publica un unico fichero PyTorch (`model_bf16.pt`) sin formatos estandar de despliegue (GGUF, safetensors) ni integracion con motores de inferencia conocidos.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset FineWeb-Edu para cualquier redistribucion derivada.
- La arquitectura es propietaria del autor y no existe una implementacion de referencia ampliamente auditada; la reproducibilidad depende del codigo del repositorio GitHub.
- Los datos de entrenamiento en la model card indican 123 pasos x 262.144 tokens = 32.243.712 tokens, pero la carga por paso (262.144 tokens) es superior a lo que permite un contexto de 2048 en un solo ejemplo, lo que sugiere agregacion de 128 secuencias por paso; la model card no lo detalla.

## Enlaces

- Hugging Face: https://huggingface.co/luisagreda-aidev/cytocortex-v12-1.3b-fineweb-poc
- Modelo hermano 50M (carrera isoparametrica): https://huggingface.co/luisagreda-aidev/cytocortex-v12-50m-fineweb
- Codigo y suite de verificacion en GitHub: https://github.com/luisagreda-aidev/cytocortex
- Paper III en Zenodo: https://doi.org/10.5281/zenodo.25764814
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
