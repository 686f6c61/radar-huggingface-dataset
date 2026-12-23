# Lucebox/LuceDS41-128G-GGUF

## Resumen

LuceDS41-128G-GGUF es una cuantización GGUF de tercera parte del modelo DeepSeek-V4.1-Flash-1214, publicada por Lucebox el 20 de diciembre de 2026. El objetivo declarado es meter los 384/384 expertos enrutados del modelo MoE original dentro de una estación de trabajo con 128 GB de memoria unificada (Ryzen AI MAX+ / Strix Halo y GPUs AMD Radeon AI PRO R9700 o NVIDIA CUDA), sin poda de expertos y sin streaming de expertos desde SSD. El autor afirma que el footprint no-Engram es de 126,5 GiB, con 118,0 GiB correspondientes a los expertos enrutados.

La relevancia radica en que permite ejecutar localmente un MoE frontier de 877.023.169.920 parámetros totales (según metadatos del Hub) en hardware de escritorio de 128 GB, manteniendo todos los expertos residentes. Se apoya en el formato propietario LuceQuant y en el motor open source `luce_server` (ROCm/HIP y CUDA), e incluye un drafter especulativo DSpark y un codificador visual opcional en BF16. La licencia es MIT y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE, 384 expertos enrutados por capa) |
| Parametros totales | 877.023.169.920 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `--max-ctx 204800` |
| Tipos de cuantizacion | LuceQuant en expertos enrutados; Q8_0 en capas densas y head; drafter DSpark en Q2_K/Q4_K; mmproj en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214 (revisión `8108c1f4`), un transformer MoE con 40 capas MoE y 384 expertos enrutados por capa. LuceDS41 es una cuantización, no un reentrenamiento: no se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la información disponible.

La innovación técnica destacable es LuceQuant, un formato de cuantización de muy bajo bit diseñado para inferencia local limitada por ancho de banda de memoria. Preserva los 384 expertos de las 40 capas sin poda y se entrega como un único GGUF sin adaptadores externos. Se complementa con kernels MoE nativos ROCm/HIP y CUDA en `luce_server`, con un drafter especulativo DSpark (1214 `mtp.*`, 4,6 GiB) para decodificación especulativa y con tablas Engram de 189,6 GiB que se leen fila a fila desde disco. El repo incluye además un `mmproj-BF16` opcional de 0,90 GiB con un ViT de 32 capas y aligner para visión.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento matemático con modo de pensamiento (etiquetas think).
- Generación de código.
- Tool calling / function calling (evaluado en Glaive v2).
- Contexto largo (la model card reporta métricas de Long Context 4K; el ejemplo de servidor configura 204800 tokens de contexto máximo).
- Visión opcional mediante el `mmproj-BF16` (ViT de 32 capas + aligner).
- Decodificación especulativa con drafter DSpark.
- Ejecución local con todos los expertos residentes en 128 GB, sin streaming de expertos desde SSD.

## Casos de uso

- Asistente de código en local: el modelo obtiene 0,1029 de KL y 92,6 % de acuerdo top-1 frente al profesor nativo FP4 en el dominio Code (`the-stack-smol-xl`), por lo que es adecuado para autocompletado y generación de funciones en un entorno sin conexión con 128 GB de memoria unificada.
- Agentes con tool calling: 0,0237 de KL y 97,3 % de acuerdo top-1 en Glaive v2 lo hacen apto para pipelines de agentes que encadenan llamadas a funciones, con el drafter DSpark reduciendo la latencia de generación.
- Razonamiento matemático con modo de pensamiento: 0,0364 de KL y 93,7 % de acuerdo top-1 en OpenR1-Math, útil para resolución paso a paso de problemas en cuadernos de investigación locales.
- Chat general multilingüe (en/zh): 0,0464 de KL y 91,3 % de acuerdo top-1 en UltraChat test, adecuado para asistentes conversacionales en inglés y chino desplegados en estaciones de trabajo.
- Procesamiento de documentos largos: con contexto configurable hasta 204800 tokens en el ejemplo de arranque, sirve para resumir y consultar repositorios o contratos extensos sin fragmentar en exceso.
- Análisis de imágenes con el codificador visual opcional: el `mmproj-BF16` de 0,90 GiB permite añadir entrada visual a un flujo de texto ya existente sin cambiar el GGUF principal.
- Evaluación comparativa de cuantizaciones: el propio autor lo usa como referencia de fidelidad distribucional frente al profesor FP4 nativo, útil para investigadores que miden el impacto de la cuantización en MoE.

## Benchmarks y rendimiento

Los datos publicados comparan la divergencia KL top-256 frente al profesor nativo FP4 (menor es mejor) y el acuerdo top-1 (mayor es mejor), sobre las mismas secuencias pre-tokenizadas. Suite de 7 dominios (36.834 tokens):

| Dominio | LuceDS41 (126,5 GiB) | Unsloth UD-IQ1_M (130,2 GiB) | antirez/ds4 Q2 (151,8 GiB) | joaosump EXL3 v3 (150,2 GiB) |
|---|---:|---:|---:|---:|
| English Prose (held-out) | 0,0984 (85,8 %) | 0,1915 (80,4 %) | 0,1878 (80,5 %) | 0,0757 (88,1 %) |
| Code (`the-stack-smol-xl`) | 0,1029 (92,6 %) | 0,1272 (91,9 %) | 0,1160 (92,1 %) | 0,0810 (93,2 %) |
| Math + think (`OpenR1-Math`) | 0,0364 (93,7 %) | 0,0564 (92,7 %) | 0,0613 (91,7 %) | 0,0433 (93,3 %) |
| General Chat (`UltraChat test`) | 0,0464 (91,3 %) | 0,0805 (88,7 %) | 0,0887 (88,2 %) | 0,0616 (89,7 %) |
| Tool Calling (`Glaive v2`) | 0,0237 (97,3 %) | 0,0712 (94,7 %) | 0,0694 (95,1 %) | 0,0311 (96,4 %) |
| Long Context 4K | 0,0543 (96,1 %) | 0,1467 (92,8 %) | 0,1... (truncado en la model card) | no disponible |

La model card menciona una suite ampliada de 12 dominios y 57.294 tokens, pero los resultados completos de esos dominios no aparecen en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 126,5 GiB de footprint no-Engram (118,0 GiB de expertos enrutados) más headroom para KV cache, buffers del runtime y sistema operativo. Las tablas Engram (189,6 GiB) se leen fila a fila desde disco, por lo que se requiere almacenamiento rápido.
- Tamaño en disco del GGUF principal: 316,15 GiB; drafter DSpark: 4,6 GiB; mmproj BF16: 0,90 GiB. Tamaño total del repo: 339,5 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 junto con Ryzen AI MAX+ / Strix Halo (128 GB de memoria unificada); también soporta NVIDIA CUDA según la model card.
- No cabe en GPUs de consumo convencionales (24 GB o menos); está pensado para estaciones de trabajo de 128 GB.
- Despliegue: `luce_server` (PR #1263 de Luce-Org/lucebox) con soporte ROCm/HIP y CUDA. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Se recomienda usar el drafter DSpark para decodificación especulativa y maximizar el VRAM libre de la R9700 para expertos calientes y KV.

## Comparativa con modelos similares

| Aspecto | LuceDS41-128G | Unsloth UD-IQ1_M | antirez/ds4 Q2 | joaosump EXL3 v3 |
|---|---|---|---|---|
| Tamaño | 126,5 GiB (no-Engram) | 130,2 GiB | 151,8 GiB | 150,2 GiB |
| Poda de expertos | 384/384 sin poda | no disponible | no disponible | no disponible |
| Residencia en 128 GB | Sí, sin streaming de expertos | No (excede el presupuesto) | No (excede el presupuesto) | No (excede el presupuesto) |
| Licencia | MIT | no disponible | no disponible | no disponible |
| Calidad relativa (KL top-256) | Mejor en Math, Chat y Tool Calling; peor en English Prose y Code frente a EXL3 v3 | Peor en todos los dominios reportados | Peor en todos los dominios reportados | Mejor en English Prose y Code |

## Limitaciones y advertencias

- Es una cuantización de muy bajo bit: la fidelidad frente al profesor FP4 es inferior a la de cuantizaciones más grandes (por ejemplo, EXL3 v3 en English Prose y Code), por lo que puede degradar matices en prosa y código.
- Solo se declaran inglés y chino; el rendimiento en otros idiomas no está documentado.
- Requiere el motor `luce_server` con kernels MoE ROCm/HIP o CUDA; no se documenta compatibilidad con runtimes GGUF estándar como llama.cpp u Ollama.
- Las tablas Engram (189,6 GiB) se leen desde disco fila a fila, lo que introduce dependencia de la velocidad del almacenamiento y puede afectar la latencia.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados miden fidelidad distribucional, no veracidad.
- Es una cuantización independiente de terceros no afiliada a DeepSeek; la licencia MIT aplica al artefacto publicado, pero conviene verificar las condiciones del modelo base.
- La model card está truncada en la tabla de benchmarks de Long Context 4K para la columna de antirez/ds4 Q2, por lo que ese dato no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Lucebox/LuceDS41-128G-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor: https://github.com/Luce-Org/lucebox
- Pull request con soporte ROCm/HIP y CUDA: https://github.com/Luce-Org/lucebox/pull/1263
- Web del autor: https://www.lucebox.com/
- GGUF principal: https://huggingface.co/Lucebox/LuceDS41-128G-GGUF/blob/main/DeepSeek-V4.1-Flash-1214-LuceDS41-128G.gguf
- Drafter DSpark: https://huggingface.co/Lucebox/DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF/blob/main/DeepSeek-V4.1-Flash-1214-DSpark-draft-Q2K-Q4K.gguf
- Codificador visual mmproj: https://huggingface.co/Lucebox/DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF/blob/main/DeepSeek-V4.1-Flash-1214-mmproj-BF16.gguf
