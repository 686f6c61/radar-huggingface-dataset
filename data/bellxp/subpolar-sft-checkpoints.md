# BellXP/SubPolar-SFT-Checkpoints

## Resumen

SubPolar SFT Checkpoints es una colección de 21 puntos de control (checkpoints) de ajuste fino supervisado (SFT) publicado por BellXP sobre tres modelos base: Qwen/Qwen3-4B-Base, Qwen/Qwen3-8B-Base y meta-llama/Llama-3.1-8B. El repositorio acompaña al trabajo "SubPolar: Moving-Subspace Polar Optimization Across Language Model Training" y su propósito es servir como material reproducible para comparar optimizadores de ajuste fino (SubPolar, APOLLO, AdamW, LoRA, Muon) en tareas de razonamiento de cadena de pensamiento larga y de instrucciones generales.

El interés técnico reside en el optimizador propuesto: SubPolar mantiene un estado de optimización de tan solo 53,51 MiB con rango r=8 (1.168 veces menos que AdamW) y consigue 41,72 ± 0,60 % en Math-5 sobre Qwen3-8B con OpenThoughts-114k, frente al 26,41 % de LoRA r=64 y el 23,17 % de Muon. Además, permite actualizaciones nativas de todos los parámetros en una sola GPU, con un pico de VRAM de 23,15–23,48 GB para el modelo de 8B.

Los checkpoints se distribuyen como carpetas independientes en formato bfloat16 safetensors, listas para cargar con transformers o vLLM. El repositorio ocupa 268,28 GB (126 archivos) y está liberado bajo Apache-2.0, salvo los tres checkpoints derivados de Llama-3.1-8B, sujetos a la Meta Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitecturas base Qwen3-4B, Qwen3-8B y Llama-3.1-8B); el método SubPolar es un optimizador, no una arquitectura nueva |
| Parametros totales | 4B (Qwen3-4B-Base), 8B (Qwen3-8B-Base) y 8B (Llama-3.1-8B) según el checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Protocolo de entrenamiento con L=2048; la ventana nativa de inferencia depende del modelo base (no disponible en la información proporcionada) |
| Tipos de cuantizacion | No se publican pesos cuantizados; los checkpoints se distribuyen en bfloat16 safetensors (convertibles a GGUF/AWQ/GPTQ con herramientas externas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 para los 18 checkpoints Qwen3; Meta Llama 3.1 Community License para los 3 checkpoints Llama-3.1-8B |
| Formato de pesos | safetensors (bfloat16), carpetas CausalLM completas con 6 archivos por subcarpeta |

## Arquitectura y entrenamiento

Cada subcarpeta es un modelo CausalLM estándar de transformers obtenido tras 1.000 pasos de SFT con batch global de 64 y longitud de secuencia 2048. Los datos de ajuste son dos mezclas públicas: open-thoughts/OpenThoughts-114k (razonamiento de cadena de pensamiento larga) y allenai/tulu-3-sft-mixture (instrucciones generales). No se menciona RLHF ni DPO; el entrenamiento es SFT puro con learning rates en el rango 5e-5 a 2e-4 según optimizador.

La innovación es el optimizador SubPolar, que actualiza los parámetros en subespacios móviles de rango bajo y proyecta la señal sobre la norma polar. Los experimentos reportados muestran que SubPolar con r=8 alcanza 270,4 bi-ULP y 1,15 veces los modos de señal de MP (33,8 veces r) frente al techo estático de 64,0 de LoRA r=64. En las auditorías de retención General-3 sobre Qwen3-8B-Base (línea base 68,09 % en el paso 0), SubPolar r=64 retiene 69,68 %, con 50,46 % en IFEval frente al 37,89 % de AdamW, 34,75 % de Muon y 19,22 % de LoRA. El estado del optimizador es de 53,51 MiB con r=8 y 373,51 MiB con r=64, y el pico de VRAM para el modelo de 8B se sitúa entre 23,14 y 23,48 GB, sin envoltorios de adaptadores.

## Capacidades

- Generación de texto e instrucciones en inglés con checkpoints ajustados sobre mezclas SFT.
- Razonamiento de cadena de pensamiento larga (suite Math-5 sobre OpenThoughts-114k).
- Razonamiento matemático en el conjunto de evaluación Math-5.
- Seguimiento de instrucciones evaluado con IFEval (50,46 % en el checkpoint SubPolar r=64 de 8B).
- Retención de capacidades generales (suite General-3) con olvido general nulo en los experimentos reportados.
- Compatibilidad con vLLM para despliegue en servidor (evaluado con T=0,6, top_p=0,95 y max_tokens=3072).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Reproducción de investigación en optimizadores eficientes: cargar los checkpoints SubPolar, LoRA, AdamW, Muon y APOLLO con la misma receta (1.000 pasos, batch 64, L=2048) para comparar curvas de Math-5 y NLL de manera controlada.
- Auditoría de olvido catastrófico: usar los checkpoints General-3 e IFEval para medir cuánto retiene un ajuste SFT respecto al modelo base en el paso 0.
- Ajuste fino en una sola GPU de 24 GB: el modelo de 8B cabe en 23,15–23,48 GB de pico de VRAM, lo que permite entrenar en RTX 4090, L4 o A10G sin adaptadores ni envoltorios PEFT.
- Evaluación de estrategias de bajo rango: comparar r=8 frente a r=64 y frente al techo estático de LoRA r=64 usando los checkpoints ya publicados, sin necesidad de reentrenar.
- Despliegue como modelo de razonamiento matemático en inglés: servir el checkpoint qwen3-8b/openthoughts-114k/subpolar/r8 en vLLM (42,33 % en Math-5 con la semilla 1337) para tareas de resolución de problemas.
- Generación de instrucciones generales: usar qwen3-8b/tulu-3/subpolar/r64 (64,46 % en General-3) como base de asistentes textuales en inglés.
- Estudio de reproducibilidad entre semillas: los checkpoints de Qwen3-4B con semillas 1337, 1338 y 1339 permiten analizar la varianza del ajuste (33,67 %, 26,46 % y 33,79 % en Math-5).
- Referencia para integrar optimizadores en marcos de entrenamiento propios: el código y el preprint están disponibles en GitHub y en el PDF adjunto al repositorio.

## Benchmarks y rendimiento

Los datos disponibles provienen de la tabla A del repositorio (OpenThoughts-114k, evaluación con vLLM a T=0,6, top_p=0,95, max_tokens=3072).

| Checkpoint | Modelo base | Optimizador | Math-5 (%) | Gen NLL | Estado opt. (MiB) | VRAM pico (GB) |
|---|---|---|---:|---:|---:|---:|
| qwen3-8b/openthoughts-114k/subpolar/r8 | Qwen3-8B-Base | SubPolar r=8 | 42,33 | 1,3391 | 53,51 | 23,15 |
| qwen3-8b/openthoughts-114k/subpolar/r64 | Qwen3-8B-Base | SubPolar r=64 | 41,59 | 1,4110 | 373,51 | 23,48 |
| qwen3-8b/openthoughts-114k/apollo/r64 | Qwen3-8B-Base | APOLLO r=64 | 42,37 | 1,4250 | 10.632,35 | 51,45 |
| qwen3-8b/openthoughts-114k/adamw | Qwen3-8B-Base | AdamW | 36,60 | 1,6532 | 62.490,35 | 105,83 |
| qwen3-8b/openthoughts-114k/lora/r64 | Qwen3-8B-Base | LoRA r=64 (fusionado) | 26,41 | 1,5860 | 1.332,00 | 25,05 |
| qwen3-8b/openthoughts-114k/muon/bf16 | Qwen3-8B-Base | Muon | 23,17 | 2,0026 | 22.746,35 | 64,15 |
| qwen3-4b/openthoughts-114k/subpolar/r64/seed-1337 | Qwen3-4B-Base | SubPolar r=64 | 33,67 | 1,4492 | 272,42 | 16,14 |
| qwen3-4b/openthoughts-114k/subpolar/r64/seed-1338 | Qwen3-4B-Base | SubPolar r=64 | 26,46 | 1,4466 | 272,42 | 16,14 |
| qwen3-4b/openthoughts-114k/subpolar/r64/seed-1339 | Qwen3-4B-Base | SubPolar r=64 | 33,79 | 1,4467 | 272,42 | 16,14 |

Agregados entre semillas (artículo complementario, según el repositorio): SubPolar r=8 obtiene 41,72 ± 0,60 % y SubPolar r=64 obtiene 41,12 ± 0,40 % en Math-5 sobre Qwen3-8B. En retención General-3 con Tulu-3, el checkpoint qwen3-8b/tulu-3/subpolar/r64 reporta 64,46 %. No hay resultados de benchmarks en la información disponible para los checkpoints de Llama-3.1-8B ni para MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada en inferencia: bfloat16 de 8B requiere del orden de 16–18 GB en GPU más activaciones variable; en 4B, alrededor de 8–10 GB (estimación basada en tamaño de pesos, no reportada explícitamente).
- VRAM reportada en entrenamiento SFT: 23,15–23,48 GB de pico para Qwen3-8B con SubPolar, 16,14 GB para Qwen3-4B; AdamW exige 105,83 GB, Muon 64,15 GB y APOLLO r=64 51,45 GB.
- GPU recomendadas: una sola GPU de 24 GB (RTX 4090, L4, A10G) para el flujo SubPolar en 8B; para AdamW se necesitan varias A100/H100 (o H100 con 80/96 GB). Un 4B cabe en una consumer de 24 GB y, en inferencia, en tarjetas de 16 GB.
- Opciones de despliegue: transformers con subfolder, vLLM (requiere descargar la subcarpeta y apuntar vllm_model_path a ella porque el repositorio no tiene config.json raíz), llama.cpp/Ollama mediante conversión a GGUF (no documentado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Math-5 (%) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SubPolar SFT (Qwen3-8B, r=8) | 8B | Protocolo L=2048 | 42,33 (semilla 1337) | Apache-2.0 | Hugging Face, vLLM |
| LoRA r=64 fusionado (Qwen3-8B) | 8B | Protocolo L=2048 | 26,41 | Apache-2.0 | Mismo repositorio |
| AdamW (Qwen3-8B) | 8B | Protocolo L=2048 | 36,60 | Apache-2.0 | Mismo repositorio |
| Muon (Qwen3-8B) | 8B | Protocolo L=2048 | 23,17 | Apache-2.0 | Mismo repositorio |
| APOLLO r=64 (Qwen3-8B) | 8B | Protocolo L=2048 | 42,37 | Apache-2.0 | Mismo repositorio |

No hay comparación pública frente a otros checkpoints SFT de terceros (por ejemplo, los modelos instructivos oficiales de Qwen o Llama) en la información disponible. En contexto de inferencia, la ventana nativa de cada base no aparece documentada en el repositorio.

## Limitaciones y advertencias

- Idioma: solo inglés; no se documenta soporte multilingüe y los datos de SFT son en inglés.
- Longitud de contexto: el entrenamiento usa L=2048; el comportamiento más allá de esa longitud no está documentado.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de seguridad, sesgo o alucinación para estos checkpoints.
- Licencia mixta: los 18 checkpoints Qwen3 son Apache-2.0, pero los 3 checkpoints de Llama-3.1-8B están sujetos a la Meta Llama 3.1 Community License, con restricciones de uso comercial propias de Meta que hay que revisar antes de producción.
- Repositorio de gran tamaño: 268,28 GB en total; no hay filtro por subcarpeta en el repo, por lo que conviene descargar solo la carpeta necesaria con allow_patterns (se indica en el Quickstart para vLLM).
- Ausencia de config.json raíz: no se puede cargar el repo como modelo único; es obligatorio usar subfolder o snapshot_download con patrón.
- Naturaleza experimental: no se reportan evaluaciones de tool calling, agentes, razonamiento multi-paso fuera de Math-5 ni despliegue en producción; los checkpoints son material de investigación.
- Varianza entre semillas: en Qwen3-4B, la semilla 1338 obtiene 26,46 % frente a 33,67 % y 33,79 % en 1337 y 1339, lo que advierte sobre la sensibilidad al punto de partida.
- Los resultados se obtuvieron con ajustes concretos de decodificación (T=0,6, top_p=0,95, max_tokens=3072); con otros valores el rendimiento puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Colección HF SubPolar: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- GitHub: https://github.com/BellXP/subpolar
- Preprint (PDF): https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Dataset de registros de campaña: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints de preentrenamiento: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Checkpoints RLVR: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Dataset de SFT: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset de SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
