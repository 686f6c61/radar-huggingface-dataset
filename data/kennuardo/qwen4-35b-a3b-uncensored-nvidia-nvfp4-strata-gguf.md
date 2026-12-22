# kennuardo/Qwen4-35B-A3B-Uncensored-NVIDIA-NVFP4-Strata-GGUF

## Resumen

`kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF` es un build no oficial, de aficionados, del modelo Qwen4-35B-A3B en el que se han eliminado las direcciones de rechazo (refusal directions) y se ha empaquetado en formato GGUF para el motor Strata. Deriva de `OpenUncensored/Qwen4-35B-A3B-Uncensored` (una edición de rango 2 sobre 78 tensores de las capas 8 a 33) y de los pesos cuantizados en NVFP4 de NVIDIA (`nvidia/Qwen4-35B-A3B-NVFP4`, revisión `00b1f612`). El autor declara explícitamente que no está afiliado a NVIDIA, Qwen, OpenUncensored ni al equipo de Strata.

El modelo es un MoE (Mixture of Experts) de 35B parámetros totales con aproximadamente 3B activos por token, según la nomenclatura A3B, y 40 bloques con arquitectura `qwen4exp`. El repositorio pesa 34,9 GB e incluye el GGUF principal (21,5 GB), una capa de draft para predicción multi-token (MTP, 0,96 GB), una tabla PLE de n-gramas (11,5 GB), un proyector de visión BF16 (0,9 GB) y utilidades de calibración y verificación.

Su relevancia radica en dos factores: por un lado, permite ejecutar un modelo de 35B en GPUs NVIDIA con cuantización NVFP4 (4 bits) manteniendo aproximadamente el 50% de la intensidad original de la edición de abliteración tras el redondeo; por otro, documenta de forma inusualmente transparente el proceso de calibración por capa (fuerza 1,77 a 1,82 en lugar de 1,5) para compensar la pérdida de la edición al cuantizar. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 bloques, arquitectura `qwen4exp` |
| Parámetros totales | 20.480.395.008 (según metadatos del Hub) |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4 bits) para pesos de expertos enrutados; Q8_0 para pesos densos; IQ4_NL para tabla PLE; BF16 para proyector de visión y tensores densos editados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (principal), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE de 40 bloques y 256 expertos por capa (según se deduce de la referencia a `expert-profile-40x256.bin` y a "all 256 experts, layers 8 to 33"). La edición de abliteración aplicada por OpenUncensored consiste en una edición de rango 2, `W' = W − 1.5·B·Bᵀ·W`, sobre 78 tensores (los escritores residuales de las capas 8 a 33). De esos 78 tensores, 52 son densos y 26 son tensores de expertos enrutados (`experts.down_proj`).

El proceso de construcción de este build concreto parte de la conversión sin pérdida a Strata de los pesos NVFP4 de NVIDIA, toma los 52 tensores densos editados en BF16 (luego Q8_0) y vuelve a redondear los 26 tensores de expertos enrutados a NVFP4 usando las escalas de bloque propias de NVIDIA, con una fuerza calibrada por capa (1,77 a 1,82 en lugar de 1,5) para que el componente de rechazo quede en 0,49 a 0,51 veces el original tras el redondeo de 4 bits, equivalente al 0,50x del modelo BF16 de OpenUncensored. El archivo `edit-calibration.json` documenta los números por capa. No se dispone de datos sobre el entrenamiento original de Qwen4-35B-A3B (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con ~3B parámetros activos.
- Capacidad de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB, BF16).
- Predicción multi-token (MTP) mediante la capa de draft `Qwen4-35B-A3B-MTP-Q8_0.gguf`, que habilita decodificación especulativa.
- Tabla PLE (n-gramas) para aceleración de inferencia, en cuantización IQ4_NL.
- Comportamiento "uncensored": el modelo responde a peticiones que el modelo original rechaza, incluidas peticiones dañinas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración y de la cuantización NVFP4 sobre las direcciones de rechazo, comparando este build con el modelo base y con el build de RadixArk. La documentación de calibración por capa (`edit-calibration.json`) facilita reproducir el análisis.
- Evaluación de cuantización NVFP4 en GPUs NVIDIA: sirve para medir cómo afecta el redondeo de 4 bits a la fidelidad de una edición de pesos, con datos por capa (fuerza 1,77 a 1,82, coeficiente de rechazo 0,49 a 0,51x).
- Despliegue local en estaciones de trabajo Linux con GPU NVIDIA: el modelo se ejecuta desde terminal con el motor Strata (versiones 0.2.27 / 0.2.28), compilado con `-DSTRATA_GEOMETRY=q4_lite`, y el pack de motor añade unos 19 GB en disco.
- Inferencia acelerada con decodificación especulativa: la capa MTP Q8_0 permite usar predicción multi-token para reducir la latencia en generación autoregresiva.
- Procesamiento de imágenes en local: el proyector de visión BF16 habilita entrada multimodal dentro del mismo stack de Strata.
- Comparación de builds: el repositorio publica dos builds (uno basado en RadixArk y otro en NVIDIA) que difieren solo en los pesos de expertos enrutados de 4 bits, lo que permite comparar el efecto de la fuente de cuantización en condiciones controladas.
- Experimentación con modelos sin filtros de seguridad en entornos de investigación controlados, asumiendo la responsabilidad legal y ética del uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del proceso de edición: coeficiente de rechazo tras redondeo de 0,49 a 0,51x (frente al 0,50x del modelo BF16 de OpenUncensored), fuerza de calibración por capa de 1,77 a 1,82, y la afirmación de que ambos builds "refuse equally rarely" en las pruebas del autor. No se proporcionan números de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El GGUF principal ocupa 21,5 GB, la tabla PLE 11,5 GB, la capa MTP 0,96 GB y el proyector de visión 0,9 GB; el pack de motor añade ~19 GB en disco. La suma de pesos sugiere un requisito de VRAM del orden de 25 a 35 GB según qué componentes se carguen simultáneamente, pero el autor no publica cifras de VRAM.
- GPU recomendadas: NVIDIA (el build usa NVFP4 y el autor indica "NVIDIA GPUs"); no se especifican modelos concretos como A100, H100 o RTX 4090.
- ¿Cabe en consumer GPU?: no disponible. El tamaño del GGUF principal (21,5 GB) más la tabla PLE (11,5 GB) excede la VRAM de la mayoría de GPUs de consumo actuales, pero no hay confirmación del autor.
- Opciones de despliegue: exclusivamente el motor Strata (versiones 0.2.27 / 0.2.28) desde terminal en Linux, con compilación `-DSTRATA_GEOMETRY=q4_lite`, empaquetado con `terminal/tools/iq_pack.py --compat-bf16` y runtime MTP con `terminal/tools/mtp_rt.py`. No es compatible con la app de Strata (que solo carga archivos `.strata`) ni se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Plataformas probadas: solo Linux; no probado en Windows ni macOS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF (este) | 20.480.395.008 totales, ~3B activos | no disponible | sin benchmarks publicados; rechazo 0,49-0,51x tras redondeo | apache-2.0 | Hugging Face, 2028 descargas |
| kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF (build RadixArk) | mismos parámetros | no disponible | sin benchmarks; "refuse equally rarely" según el autor | apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismos parámetros | no disponible | sin benchmarks; rechazo 0,50x en BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | mismos parámetros | no disponible | no disponible | no disponible | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | mismos parámetros | no disponible | no disponible | no disponible | Hugging Face |

La diferencia entre este build y el basado en RadixArk reside únicamente en los 236 tensores de expertos enrutados (pesos de 4 bits y su `input_scale`); los 52 tensores densos editados son idénticos byte a byte. Frente al modelo original de Qwen, este build y el de OpenUncensored eliminan las direcciones de rechazo.

## Limitaciones y advertencias

- El modelo tiene las negativas eliminadas: responde a peticiones que el original rechaza, incluidas peticiones dañinas. No debe colocarse delante de usuarios que esperan un asistente con ajuste de seguridad.
- Riesgo de alucinación: no documentado por el autor, pero es un riesgo inherente a los modelos de lenguaje sin benchmarks de fiabilidad publicados.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles (no se publican ni la longitud de contexto ni los idiomas soportados).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que el modelo se ofrece "for research and educational purposes only" y rechaza toda responsabilidad sobre su uso o sus salidas.
- Build no oficial y sin soporte: no está afiliado ni respaldado por NVIDIA, Qwen, OpenUncensored, RadixArk ni el equipo de Strata; el autor no ofrece soporte.
- Solo funciona con el motor Strata desde terminal en Linux; la app de Strata no carga este GGUF. No probado en Windows ni macOS.
- El proceso de construcción, las pruebas y la model card fueron realizados por un agente de IA (Claude Opus 5.5 de Anthropic) en una estación de trabajo doméstica, según declara el autor.
- El repositorio contiene solo pesos, JSON y texto; no incluye código.
- La calibración de la edición tras el redondeo NVFP4 recupera aproximadamente el 50% de la intensidad original, no el 100%; el comportamiento del modelo difiere del build en BF16 de OpenUncensored en ese margen.

## Enlaces

- Repositorio principal: https://huggingface.co/kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF
- Build complementario basado en RadixArk: https://huggingface.co/kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión Strata de referencia: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Conversión sin pérdida de NVIDIA NVFP4 a Strata: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVIDIA-NVFP4-Strata-GGUF
