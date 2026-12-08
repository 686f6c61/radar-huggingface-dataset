# aaaalex111/Qwen3-4B-DFlux

## Resumen

Qwen3-4B-DFlux es un modelo borrador (draft model) de decodificacion especulativa disenado para acelerar la inferencia de Qwen/Qwen3-4B. Lo publica el usuario aaaalex111 en Hugging Face y se entrena con el framework LEGOSpec, presentado en el paper "LEGOSpec: A Composable and Efficient Framework for Speculative Draft Design and Training" (arXiv:2611.33004). No es un modelo de lenguaje autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo Qwen3-4B verifica mediante muestreo por rechazo, preservando la distribucion exacta del modelo grande.

La arquitectura DFlux combina un backbone hibrido SWA-GQA con convolucion local por bloques, un modulo R-Corrector que aplica correcciones residuales paralelas sobre los 16 candidatos mas probables manteniendo los logits completos del vocabulario base, y una supervision jerarquica que optimiza directamente la longitud de aceptacion por bloque mediante la perdida D-PAL. El checkpoint pesa 2,5 GB y contiene 632 millones de parametros, muy por debajo de los 4.000 millones del modelo objetivo.

Su relevancia practica esta en que mejora la longitud media de aceptacion (tau) frente a borradores anteriores como DFlash, DFlash2, DSpark y DLite en todos los benchmarks evaluados, con incrementos especialmente marcados en contextos largos (SWE-bench pasa de 2,96 a 4,08 y MD-QA de 3,12 a 3,60). Esto se traduce en menos pasos de verificacion por token generado y, por tanto, en mayor throughput al servir Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (4 capas de sliding-window attention + 1 capa GQA de atencion completa) con convolucion local por bloques, mas R-Corrector |
| Parametros totales | 632.360.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlux es un borrador de decodificacion especulativa construido sobre el tokenizador y el embedding compartido de Qwen3-4B. El backbone alterna cuatro capas de sliding-window attention con una capa densa de group-query attention, y cada una incorpora una convolucion agrupada local por bloque para preservar dependencias dentro del bloque sin que crezca indefinidamente la cache KV historica. Sobre esa base, el R-Corrector calcula correcciones residuales predecesor-sucesor en paralelo sobre los 16 candidatos con mayor probabilidad, manteniendo los logits completos del vocabulario base para que el muestreo por rechazo reproduzca exactamente la distribucion del modelo objetivo. La supervision es jerarquica: KL forward sobre el backbone para cobertura de candidatos y perdida D-PAL sobre la salida final para optimizar la longitud de aceptacion a nivel de bloque.

El entrenamiento usa 1,4 millones de muestras: 900.000 de Open-PerfectBlend, 300.000 de Nemotron-Post-Training-Dataset-v2 y 200.000 de WildChat. Los prompts se conservan y las respuestas se regeneran con Qwen/Qwen3-4B a temperatura 1. Se entreno durante 6 epocas en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0,01).

## Capacidades

- Generacion especulativa de tokens candidatos para Qwen3-4B: propone bloques de tokens que el modelo objetivo verifica, acelerando la inferencia sin alterar la distribucion de salida.
- Muestreo por rechazo exacto: al conservar los logits completos del vocabulario base, la correccion garantiza que la salida final coincide con la del modelo objetivo.
- Manejo de contextos largos: la combinacion de SWA, GQA y convolucion local acota el crecimiento de la cache KV y mantiene la tasa de aceptacion en entradas de 32K-64K tokens.
- Optimizacion directa de la longitud de aceptacion por bloque mediante la perdida D-PAL.
- Integracion con SGLang para servicio y evaluacion, segun el repositorio LEGOSpec.
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades residen en el modelo objetivo Qwen3-4B.

## Casos de uso

- Servicio de Qwen3-4B con mayor throughput: desplegar el borrador junto al modelo objetivo en SGLang para reducir el numero de pasos de verificacion por token generado, aprovechando longitudes de aceptacion de hasta 6,47 en GSM8K.
- Generacion de codigo asistida: en tareas tipo MBPP y LiveCodeBench el borrador alcanza tasas de aceptacion de 5,74 y 4,95 respectivamente, lo que lo hace adecuado para autocompletado y generacion de codigo en IDE con latencia reducida.
- Razonamiento matematico interactivo: con MATH-500 en 6,35 y GSM8K en 6,47, resulta util en asistentes de resolucion de problemas paso a paso donde la latencia percibida importa.
- Analisis de repositorios y tareas de ingenieria de software: la aceptacion de 4,08 en SWE-bench con entradas de 32K-64K tokens lo hace apropiado para agentes que navegan codebases extensos.
- Procesamiento de documentos largos: los resultados en MD-QA (3,60), L-ICL (3,81) y SD-QA (3,63) con contextos de 32K-64K indican utilidad en pipelines de pregunta-respuesta sobre documentacion extensa.
- Chat multi-turno de proposito general: con 4,03 en Alpaca y 4,39 en MT-Bench, es adecuado para asistentes conversacionales desplegados sobre Qwen3-4B donde el coste por token es critico.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para investigar arquitecturas de borradores, dado que el framework LEGOSpec y los scripts de evaluacion son publicos.

## Benchmarks y rendimiento

Longitud media de aceptacion (tau) a temperatura 1, tamano de bloque 8 (DFlash2 mantiene su tamano nativo de 9), longitud maxima de generacion de 1.024 tokens, muestreo por rechazo y media sobre 5 semillas aleatorias. Los benchmarks de contexto largo usan entradas de 32K-64K tokens.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,23 | 3,75 | 5,63 | 5,32 | 4,77 | 3,97 | 2,14 | 2,52 | 2,50 | 1,58 |
| DFlash2 | 3,25 | 3,88 | 5,87 | 5,64 | 4,83 | 3,89 | 3,12 | 3,45 | 3,17 | 2,96 |
| DSpark | 3,57 | 3,89 | 6,04 | 5,61 | 5,12 | 4,30 | 2,42 | 2,75 | 2,67 | 2,24 |
| DLite | 3,56 | 3,88 | 6,12 | 5,98 | 5,14 | 4,04 | 2,74 | 3,11 | 2,98 | 3,03 |
| DFlux | 4,03 | 4,39 | 6,47 | 6,35 | 5,74 | 4,95 | 3,60 | 3,81 | 3,63 | 4,08 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval y similares) en la informacion disponible, ya que estos corresponden a Qwen3-4B y no al borrador.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 2,5 GB en safetensors, presumiblemente en bfloat16. Hay que sumar la memoria del modelo objetivo Qwen3-4B (unos 8 GB en bfloat16) y la cache KV de ambos.
- GPU recomendadas: el entrenamiento se realizo en 16 NVIDIA H800. Para inferencia basta con una GPU con al menos 16-24 GB de VRAM para alojar borrador y objetivo simultaneamente en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) para el par borrador-objetivo en precision bfloat16; con cuantizacion del objetivo podria reducirse el requisito.
- Opciones de despliegue: el repositorio LEGOSpec incluye scripts de servicio en SGLang. El uso directo mediante la API `spec_generate` de LEGOSpec requiere PyTorch y Transformers. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no se han publicado cifras absolutas de latencia o tokens por segundo en la informacion disponible. La mejora de aceptacion de DFlux frente a DLite (por ejemplo, de 3,03 a 4,08 en SWE-bench) implica una reduccion proporcional del numero de pasos de verificacion.

## Comparativa con modelos similares

Comparacion de borradores especulativos para Qwen3-4B segun la tabla de evaluacion del autor. Todos comparten modelo objetivo y licencia no especificada en la informacion disponible salvo DFlux (apache-2.0).

| Modelo | Parametros | Contexto | Tau SWE | Tau GSM8K | Tau MT-Bench | Licencia |
|---|---|---|---|---|---|---|
| DFlux | 632 M | 32K-64K (evaluado) | 4,08 | 6,47 | 4,39 | apache-2.0 |
| DLite | no disponible | no disponible | 3,03 | 6,12 | 3,88 | no disponible |
| DFlash2 | no disponible | no disponible | 2,96 | 5,87 | 3,88 | no disponible |
| DSpark | no disponible | no disponible | 2,24 | 6,04 | 3,89 | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3-4B para embeddings compartidos, cabeza de salida y verificacion. Sin el modelo objetivo no puede generar texto por si mismo.
- Dependencia de LEGOSpec: el uso requiere instalar el framework del repositorio SJTU-DAI-Sys/LEGOSpec; no hay integracion documentada con llama.cpp, Ollama o TGI.
- Riesgo de alucinacion: heredado del modelo objetivo Qwen3-4B, ya que la verificacion preserva su distribucion exacta. El borrador no mitiga ni agrava las alucinaciones del objetivo.
- Idiomas: no se declaran idiomas soportados en la model card; la cobertura linguistica depende del modelo objetivo y de los datasets de entrenamiento (predominantemente en ingles).
- Sesgos: los datasets de entrenamiento (Open-PerfectBlend, Nemotron-Post-Training-Dataset-v2, WildChat) pueden introducir sesgos de dominio y estilo; no se documenta ninguna evaluacion de sesgo.
- Licencia: apache-2.0 para el borrador, pero el uso combinado con Qwen3-4B queda sujeto tambien a la licencia del modelo objetivo.
- Datos incompletos: no se especifican tipos de cuantizacion, longitud de contexto oficial ni cifras absolutas de latencia o throughput.
- Adopcion limitada: 208 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion externa disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaalex111/Qwen3-4B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
