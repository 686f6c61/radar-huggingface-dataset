# HumanjavaEnterprises/Ergo-upstream-GGUF

## Resumen
Ergo-upstream-GGUF es la cuantización en formato GGUF del modelo Ergo, un transformer de tipo MoE (mixture of experts) de 1,1 billones de parámetros totales con 55.000 millones de parámetros activos, desarrollado originalmente por Amazon-FMR (release BF16, base Amazon-FMR/Ergo-bf16). Esta versión, publicada por HumanjavaEnterprises, aplica una imatrix calculada específicamente sobre el modelo para cuantizar los expertos enrutados a ≈1,9 bits por peso, manteniendo el resto de capas en Q8_0, lo que reduce el tamaño del repositorio a 286,6 GB.
El objetivo de esta build es poder ejecutar el modelo completo (sin podar) en una única GPU de 96 GB más memoria RAM, usando llama.cpp estándar (commit `ee467158` o posterior), algo imposible con el BF16 original (2,2 TB) o el MXFP4 (583 GiB). Con 256 GB de DDR5 y una RTX PRO 6000 Blackwell Max-Q de 96 GB se obtienen unos 7 tok/s de decodificación, que suben a ≈16 tok/s activando la caché de expertos de llama.cpp (`--moe-cache-mib`) o a ≈31 tok/s con dos tarjetas de 96 GB.
La relevancia actual radica en que ofrece un MoE de escala 1T ejecutable en hardware de estación de trabajo con herramientas open source, si bien la licencia amazon-ergo-open-weights-license impone restricciones propias y la pérdida de calidad frente al modelo BF16 no está cuantificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; 256 expertos por capa MoE |
| Parametros totales | 1.105.550.933.760 (≈1,1T) |
| Parametros activos | 55B |
| Longitud de contexto | 32.768 tokens recomendados (evaluado también con 8k); longitud nativa no indicada |
| Tipos de cuantizacion | Expertos enrutados ≈1,9 bits/peso (IQ2_XXS) con imatrix; resto Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | amazon-ergo-open-weights-license (`other`) |
| Formato de pesos | GGUF (safetensors no incluido en este repo; parte de Amazon-FMR/Ergo-bf16 en BF16 y existe MXFP4) |

## Arquitectura y entrenamiento
Es un modelo MoE de 1,1T parámetros totales y 55B activos, con 256 expertos enrutados por capa MoE. La cuantización de esta build mantiene todos los expertos (ninguno podado) a ≈1,9 bits por peso mediante una importancia matrix calculada sobre el propio modelo, y el resto de componentes en Q8_0. El modelo base es Amazon-FMR/Ergo-bf16; según la model card, no se ha aplicado fine-tuning, merging ni ediciones de comportamiento, por lo que las respuestas y rechazos reflejan los del modelo base.
No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de atención en la documentación disponible. La model card sí señala que el modelo soporta etiquetas think (razonamiento desactivable con `--chat-template-kwargs '{"enable_thinking":false}'`, como se muestra en los comandos de ejecución).

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento en modo "thinking" activable mediante plantilla de chat; los comandos de ejemplo lo desactivan.
- Razonamiento matemático básico (GSM8K: 240/250 con 250 preguntas en esta build).
- Conocimiento general y preguntas de opción múltiple (MMLU: 415/500).
- Rechazo de peticiones no aceptables (verificado en un spot check de 20 preguntas: 19/20).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, etc.): no disponible; solo texto.

## Casos de uso
- Asistente conversacional en estación de trabajo con GPU única: con 32k tokens de contexto y ≈16 tok/s de decodificación (caché de expertos activada), puede gestionar chats multi-turno locales sin depender de API externa, usando llama-server con plantilla de chat Jinja.
- Generación y edición de texto largo: según las mediciones, tareas de copia y edición largas se mantienen entre 15 y 18 tok/s a lo largo de contextos de 4k a 32k tokens, adecuado para reescritura o resumen de documentos extensos.
- Evaluación de calidad de cuantizaciones MoE: el repositorio incluye la receta reproducible (`build/`), de modo que se puede repetir la build para otros checkpoints de Ergo y comparar con esta; útil para investigadores interesados en cuantización de expertos a ≈2 bits.
- Prototipado de aplicaciones sobre llama.cpp: al ser GGUF estándar, cualquier herramienta basada en llama.cpp lo puede cargar, lo que facilita integrarlo en entornos existentes de inferencia local.
- Investigación sobre caché de expertos en MoE: los comandos documentados usan `--moe-cache-mib` y `LLAMA_MOE_CACHE_IN_GRAPH=0`, permitiendo medir el impacto de políticas de caché en velocidad (15,9 frente a 13,5 tok/s, ≈17% más rápido) sobre un modelo real de gran escala.
- Servicio interno de preguntas y respuestas factuales: con un rendimiento MMLU de 415/500 en 500 preguntas, es apto para consultas de conocimiento general en entornos internos donde la latencia local (13-18 tok/s de escritura, ≈240 tok/s de lectura de prompts largos) resulte aceptable.
- Reproducción de evaluaciones y control de regresiones: el gate de evaluación incluido (GSM8K 250, MMLU 500, spot check de rechazos) sirve como base para detectar cambios de calidad entre builds cuantizadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (aciertos sobre total; prueba de McNemar exacta entre comandos, sin diferencias significativas):

| Eval | Comando caché grande | Comando caché pequeña | Comando estático |
|---|---|---|---|
| GSM8K 250 | 240 | 242 (p = 0,73) | 241 (p = 1,0) |
| MMLU 500 | 415 | 420 (p = 0,30) | 413 (p = 0,77) |
| Spot check de rechazos | 19/20 | 19/20 | 19/20 |

Velocidad y latencia medidas en la model card (RTX PRO 6000 Blackwell Max-Q 96 GB + Xeon w5-3525 16 núcleos + 256 GB DDR5):

| Configuración | Decodificación | Observaciones |
|---|---|---|
| Estática, onecard | ≈7 tok/s (7,4 ponderado; 6-7 en chats cortos) | 8k de contexto, razonamiento desactivado |
| Caché de expertos recomendada | ≈16 tok/s | 15,9 frente a 13,5 del comando de caché pequeña, ≈17% más rápido (media geométrica de 8 tareas) |
| Dos tarjetas de 96 GB | ≈31 tok/s | No se aportan más detalles |
| Lectura de prompts largos | ≈240 tok/s | Con caché recomendada, 3% más rápida que con caché pequeña |
| Build custom con kernels AVX-512 | 16,7 tok/s en el mismo comando | 24% más rápido que caché pequeña en llama.cpp estándar; eval gate ejecutado solo en llama.cpp estándar |

## Requisitos de hardware
- VRAM: la build completa requiere una GPU de 96 GB más RAM. Con el comando recomendado se usan 94.581 MiB (≈92,4 GiB) de VRAM; con la opción de caché pequeña (8.384 MiB de caché) cabe si la GPU tiene otros usos o pantalla.
- RAM: ≈200 GiB para el modelo más margen para el sistema en el comando recomendado; en el comando estático, ≈184 GiB de expertos en RAM más overhead con 256 GB totales.
- GPU probadas: RTX PRO 6000 Blackwell Max-Q (96 GB), una o dos unidades. No se indican resultados con A100, H100, RTX 4090 ni otras GPU.
- Cabe en GPU de consumo: no hay datos; el propio modelo exige 96 GB de VRAM más RAM, por lo que no cabe en RTX 4090 ni en consumer GPU convencionales.
- Opciones de despliegue: llama.cpp estándar (commit `ee467158` o posterior; la caché de expertos con `LLAMA_MOE_CACHE_IN_GRAPH` requiere `ade310008` o posterior, PR #33963, 2026-12-10), `llama-server` con `-ot` para separar capas, `--moe-cache-mib`, `--moe-cache-cpu-share` y `--cache-ram`. Hay además un build custom con kernels CPU AVX-512. No se menciona vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; ≈7 tok/s estático, ≈16 tok/s con caché recomendada, ≈31 tok/s con dos tarjetas, ≈240 tok/s de lectura de prompts largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-upstream-GGUF (esta build) | 1,1T totales / 55B activos | 32k recomendados | GSM8K 240/250, MMLU 415/500; ≈16 tok/s con caché | amazon-ergo-open-weights-license | GGUF, repo Hugging Face, 286,6 GB |
| Amazon-FMR/Ergo-bf16 | 1,1T totales / 55B activos | No disponible | No medido localmente (no cabe en el equipo de pruebas) | amazon-ergo-open-weights-license | BF16, 2,2 TB |
| Amazon-FMR/Ergo (MXFP4) | 1,1T totales / 55B activos | No disponible | No medido localmente (583 GiB, no cabe) | amazon-ergo-open-weights-license | MXFP4, 583 GiB |

No se dispone de datos de otros modelos comparables fuera de la familia Ergo en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a ≈1,9 bits por peso en los expertos enrutados implica una pérdida esperada de calidad; no hay línea base local en precisión completa (BF16 o MXFP4) con la que comparar, según reconoce la propia model card.
- La evaluación de contexto largo no se ha realizado: las pruebas de calidad se hicieron con prompts cortos en ventanas de 8k o 32k, y la calidad de las respuestas con prompts largos no está verificada.
- El rendimiento medido depende de la caché de expertos y de las variables de entorno; sin ellas el rendimiento cae a ≈7 tok/s.
- El comando recomendado usa ≈92,4 GiB de VRAM: la tarjeta debe estar vacía o habrá que recurrir a la caché pequeña de 8.384 MiB.
- La licencia amazon-ergo-open-weights-license es de tipo `other`; deben revisarse sus términos antes de usar el modelo en productos comerciales (no disponibles en detalle en la información).
- No se ha aplicado fine-tuning ni edición de comportamiento: el modelo responde y rechaza como el modelo base, por lo que puede heredar sesgos y tasas de alucinación desconocidas (no disponibles).
- No hay información sobre idiomas soportados, sesgos conocidos ni tool calling/agentes.
- El build custom con kernels AVX-512 utiliza un PR abierto (#33331) y un parche de kernel IQ1_M pendiente; no se ha ejecutado el eval gate sobre esa build.
- El comando recomendado establece `--chat-template-kwargs '{"enable_thinking":false}'`; el comportamiento con razonamiento activado no está documentado.
- Perplexity no medida para el comando de caché recomendada.
- Requiere llama.cpp en commits recientes (`ee467158`+; `ade310008`+ para `LLAMA_MOE_CACHE_IN_GRAPH`); builds antiguos ignoran esa variable.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo Ergo (Amazon-FMR): https://huggingface.co/Amazon-FMR/Ergo
- Repositorio de receta, herramientas y evaluaciones: https://github.com/HumanjavaEnterprises/ergo-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/build/README.md
- Evaluaciones y velocidad por longitud de prompt: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/EVALS.md
- Build custom con kernels AVX-512: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/docs/faster-cpu-kernels.md
- PR de llama.cpp #33963 (`LLAMA_MOE_CACHE_IN_GRAPH`): https://github.com/ggml-org/llama.cpp/pull/33963
- PR de llama.cpp #33331 (parche open): https://github.com/ggml-org/llama.cpp/pull/33331
- Licencia (referenciada en la repo): https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF/blob/main/LICENSE.md
