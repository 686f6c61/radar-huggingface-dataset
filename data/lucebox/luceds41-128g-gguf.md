# Lucebox/LuceDS41-128G-GGUF

## Resumen

LuceDS41-128G-GGUF es una cuantización GGUF de terceros del modelo DeepSeek-V4.1-Flash-1214 (revisión `8108c1f4`), desarrollada por Lucebox con su formato propietario LuceQuant. El objetivo es empaquetar los 384 expertos enrutados de las 40 capas MoE del modelo base dentro de un presupuesto de 126,5 GiB (118,0 GiB solo para expertos), de modo que quepa íntegramente en estaciones de trabajo con 128 GB de memoria unificada sin recurrir a streaming de expertos desde SSD ni a poda de parámetros.

El modelo está pensado para hardware con memoria unificada de 128 GB y GPUs heterogéneas (AMD Radeon AI PRO R9700, Ryzen AI MAX+ / Strix Halo con ROCm, y NVIDIA CUDA), ejecutándose con el motor open source `luce_server`. La propuesta de valor es la fidelidad de distribución frente al profesor FP4 nativo: según la model card, supera a cuantizaciones más grandes en métricas de divergencia KL top-256 y acuerdo top-1.

Se publica como technical preview con licencia MIT. La model card advierte de que el checkpoint GGUF definitivo y la rama actualizada de `luce_server` están en validación final de hardware y se subirán al repositorio próximamente, por lo que la disponibilidad efectiva de los pesos puede no estar completa en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (40 capas MoE, 384 expertos enrutados por capa), basada en DeepSeek-V4.1-Flash-1214 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalúa long context a 4K en los benchmarks) |
| Tipos de cuantizacion | LuceQuant (formato propietario ultra-low-bit, sub-2-bit en expertos); GGUF |
| Idiomas soportados | en, zh (la model card reporta evaluación adicional en japonés e italiano) |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint único, sin adaptadores externos) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con arquitectura Mixture-of-Experts: 40 capas MoE con 384 expertos enrutados cada una, más capas densas compartidas y atención. LuceDS41 no reentrena el modelo, sino que aplica una cuantización LuceQuant de muy bajo bit (sub-2-bit) sobre los expertos enrutados, preservando los 384/384 expertos sin poda. El footprint total no-Engram es de 126,5 GiB, de los cuales 118,0 GiB corresponden a expertos enrutados.

La cuantización está diseñada específicamente para inferencia limitada por ancho de banda de memoria. El paquete es un único GGUF drop-in con kernels MoE nativos ROCm/HIP y CUDA en `luce_server`, sin ficheros sidecar ni LoRA en tiempo de ejecución, y es compatible con los drafters especulativos DSpark 1214 y con pesos de visión `mmproj-BF16`. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre el proceso de cuantización (calibración, número de tokens de calibración, etc.) en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino, con evaluación adicional en japonés e italiano.
- Razonamiento matemático con modo de pensamiento (la model card referencia el dominio "Math + etiquetas think").
- Generación de código (evaluado sobre `the-stack-smol-xl`).
- Tool calling / function calling, incluyendo formatos JSON alternativos (evaluado con Glaive v2 y Nous Hermes JSON Tools).
- Contexto largo (evaluado a 4K tokens).
- Capacidades de visión mediante pesos `mmproj-BF16` compatibles con el checkpoint.
- Decodificación especulativa mediante los drafters DSpark 1214.
- Ejecución 100% residente en memoria unificada de 128 GB sin streaming de expertos desde SSD.
- Soporte de motores ROCm/HIP y CUDA a través de `luce_server`.

## Casos de uso

- Inferencia local de un MoE fronterizo en estación de trabajo de 128 GB: el modelo cabe completo en memoria unificada (126,5 GiB) sin streaming de SSD, lo que permite ejecutar un modelo de escala fronteriza en hardware de escritorio con Strix Halo o Radeon AI PRO R9700.
- Asistentes de código en local: el dominio de código obtiene 0,1029 de KL y 92,6% de acuerdo top-1 frente al profesor FP4, adecuado para autocompletado y generación en entornos con requisitos de privacidad donde no se puede usar API en la nube.
- Agentes con tool calling: el dominio de tool calling alcanza 0,0237 de KL y 97,3% de acuerdo top-1, lo que lo hace apto para pipelines de agentes que invocan funciones y APIs estructuradas.
- Razonamiento matemático con modo de pensamiento: el dominio Math + etiquetas think obtiene 0,0364 de KL y 93,7% de acuerdo top-1, útil para resolución de problemas paso a paso en local.
- Procesamiento de contexto largo: con 0,0543 de KL y 96,1% de acuerdo top-1 a 4K tokens, sirve para resumen y análisis de documentos extensos.
- Atención multilingüe inglés-chino: el dominio Chinese Wiki obtiene 0,2537 de KL y 83,0% de acuerdo top-1, adecuado para aplicaciones bilingües en, zh.
- Despliegue con visión: combinado con `mmproj-BF16`, permite tareas multimodal en el mismo entorno de memoria unificada.
- Evaluación de cuantizaciones: el propio repositorio sirve como referencia de metodología de auditoría de fidelidad de distribución (KL top-256 y acuerdo top-1) frente a un profesor FP4.

## Benchmarks y rendimiento

Los benchmarks de la model card no son benchmarks de tarea estándar (MMLU, HumanEval, GSM8K), sino métricas de fidelidad de distribución frente al profesor FP4 nativo (DeepSeek-V4.1-Flash-1214, rev `8108c1f4`): divergencia KL top-256 (menor es mejor) y acuerdo top-1 (mayor es mejor), sobre secuencias pre-tokenizadas idénticas.

Suite principal de 7 dominios (36.834 tokens):

| Dominio | LuceDS41 (126,5 GiB) | Unsloth UD-IQ1_M (130,2 GiB) | antirez/ds4 Q2 (151,8 GiB) | joaosump EXL3 v3 (150,2 GiB) |
|---|---:|---:|---:|---:|
| English Prose | 0,0984 (85,8%) | 0,1915 (80,4%) | 0,1878 (80,5%) | 0,0757 (88,1%) |
| Code | 0,1029 (92,6%) | 0,1272 (91,9%) | 0,1160 (92,1%) | 0,0810 (93,2%) |
| Math + etiquetas think | 0,0364 (93,7%) | 0,0564 (92,7%) | 0,0613 (91,7%) | 0,0433 (93,3%) |
| General Chat | 0,0464 (91,3%) | 0,0805 (88,7%) | 0,0887 (88,2%) | 0,0616 (89,7%) |
| Tool Calling | 0,0237 (97,3%) | 0,0712 (94,7%) | 0,0694 (95,1%) | 0,0311 (96,4%) |
| Long Context 4K | 0,0543 (96,1%) | 0,1467 (92,8%) | 0,1357 (92,7%) | 0,0645 (95,3%) |
| Chinese Wiki | 0,2537 (83,0%) | 0,3622 (79,6%) | 0,3471 (80,1%) | 0,2729 (82,7%) |
| Media 7 dominios KL (Top-1) | 0,0880 (91,4%) | 0,1480 (88,7%) | 0,1437 (88,7%) | 0,0900 (91,2%) |

Auditoría de generalización OOD (20.460 tokens, dominios estrictamente fuera de distribución):

| Dominio OOD | LuceDS41 (126,5 GiB) | Unsloth UD-IQ1_M (130,2 GiB) | joaosump EXL3 v3 (150,2 GiB) |
|---|---:|---:|---:|
| Japanese Wiki | 0,2462 (79,4%) | 0,2059 (83,0%) | 0,1742 (84,2%) |
| Italian Wiki | 0,2133 (83,0%) | 0,2145 (84,3%) | 0,1588 (85,6%) |
| Chinese Chat (BelleGroup) | 0,1148 (85,1%) | 0,1477 (83,4%) | 0,1458 (82,8%) |
| Hermes JSON Tools (Nous) | 0,0333 (95,3%) | 0,0793 (93,1%) | 0,0298 (no disponible) |

Resumen de la comparación declarada por el autor: frente a Unsloth UD-IQ1_M gana 7/7 dominios con un 40,5% menos de KL medio siendo 3,7 GiB más pequeño; frente a antirez/ds4 Q2 gana 7/7 con un 38,8% menos de KL medio siendo 25,3 GiB más pequeño; frente a joaosump EXL3 v3 gana 5/7 dominios y lidera la media de 7 dominios pese a ser 23,7 GiB más pequeño. En OOD, pierde en japonés e italiano frente a EXL3 v3 y frente a Unsloth en japonés.

## Requisitos de hardware

- VRAM/RAM estimada: 126,5 GiB de footprint total no-Engram, de los cuales 118,0 GiB son expertos enrutados; requiere estación de trabajo de 128 GB de memoria unificada para residencia completa.
- GPUs objetivo: AMD Radeon AI PRO R9700, Ryzen AI MAX+ / Strix Halo (ROCm), y NVIDIA CUDA.
- No cabe en GPU de consumo convencional (24 GB o menos); está diseñado para memoria unificada de 128 GB o GPUs de datacenter con suficiente VRAM.
- Motores de despliegue: `luce_server` (kernels MoE nativos ROCm/HIP y CUDA). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Decodificación especulativa: compatible con drafters DSpark 1214.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Footprint | Expertos | Licencia | Disponibilidad |
|---|---|---:|---|---|
| LuceDS41-128G | 126,5 GiB (118,0 GiB expertos) | 384/384 sin poda | MIT | Technical preview en validación |
| Unsloth UD-IQ1_M | 130,2 GiB | no disponible | no disponible | no disponible |
| antirez/ds4 Q2 | 151,8 GiB | no disponible | no disponible | no disponible |
| joaosump EXL3 v3 | 150,2 GiB | no disponible | no disponible | no disponible |

Todos los comparables son cuantizaciones del mismo modelo base DeepSeek-V4.1-Flash-1214. La ventaja de LuceDS41 es el tamaño (3,7 GiB menor que Unsloth, 23,7 GiB menor que EXL3 v3, 25,3 GiB menor que ds4 Q2) manteniendo o mejorando la fidelidad KL media de 7 dominios.

## Limitaciones y advertencias

- Estado technical preview: el checkpoint GGUF definitivo y la rama actualizada de `luce_server` están en validación final de hardware y se subirán "próximamente"; la disponibilidad completa de los pesos no está garantizada en el momento de la consulta.
- Es una cuantización de terceros no afiliada a DeepSeek; la calidad depende del formato LuceQuant y de la calibración, no del modelo base original.
- En dominios OOD, el modelo rinde peor que alternativas más grandes en japonés (0,2462 KL frente a 0,1742 de EXL3 v3) e italiano (0,2133 frente a 0,1588), lo que sugiere degradación en idiomas no cubiertos por la calibración.
- El chino Wiki obtiene la KL más alta de la suite principal (0,2537), indicando mayor pérdida de fidelidad en chino que en inglés.
- Requiere hardware específico (128 GB memoria unificada, ROCm/CUDA) y el motor `luce_server`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de parámetros totales/activos ni de longitud de contexto del modelo base en la información disponible.
- No hay datos de sesgos, alucinación o evaluación de seguridad en la información proporcionada.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica adopción mínima y poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Lucebox/LuceDS41-128G-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor `luce_server`: https://github.com/Luce-Org/lucebox
- Web de Lucebox: https://www.lucebox.com/
