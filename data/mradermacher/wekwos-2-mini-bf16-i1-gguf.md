# mradermacher/wekwos-2-mini-bf16-i1-GGUF

## Resumen

Wekwos-2-mini es un modelo de lenguaje de 26.070.385.152 parámetros (aproximadamente 26 mil millones) publicado originalmente por el usuario `disinfozone` bajo el identificador `disinfozone/wekwos-2-mini-bf16`. La ficha que nos ocupa es la cuantización GGUF realizada por `mradermacher` con la técnica imatrix (I-quants), que ofrece el modelo en múltiples niveles de compresión para su despliegue en `llama.cpp` y entornos compatibles.

El modelo está etiquetado como especializado en protoindoeuropeo (PIE), lenguas reconstruidas e lingüística histórica, además de conversación general en inglés. Incorpora etiquetas que sugieren un ajuste con GRPO (Group Relative Policy Optimization) y una arquitectura interna denominada `inkling2_loop`. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización completa (desde IQ1_S hasta Q6_K) de un modelo de 26B con licencia permisiva; por otro, expone un caso poco habitual de modelo orientado a lenguas reconstruidas, un nicho con pocos recursos públicos. La información disponible es limitada: no se detallan datos de entrenamiento, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `inkling2_loop`; detalles no disponibles) |
| Parametros totales | 26.070.385.152 (aprox. 26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | `ine` (protoindoeuropeo / lenguas indoeuropeas reconstruidas), `en` (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en bf16 safetensors |
| Tamano del repo | 311,6 GB |
| Cuantizacion imatrix incluida | si (archivo `.imatrix.gguf` de 0,2 GB) |
| Modelo base | `disinfozone/wekwos-2-mini-bf16` |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de la etiqueta `inkling2_loop`, que sugiere un diseño de transformer con algún tipo de mecanismo recurrente o de bucle (loop). El modelo base está en bf16 y tiene 26.070.385.152 parámetros según los safetensors publicados. La etiqueta `grpo` indica que se aplicó Group Relative Policy Optimization, una variante de RLHF/RL que optimiza directamente la política frente a una recompensa, habitualmente usada para mejorar razonamiento o alineación.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT o DPO. Las etiquetas `proto-indo-European`, `reconstructed-language` e `historical-linguistics` apuntan a un corpus especializado en lenguas indoeuropeas y formas reconstruidas, pero no se aportan cifras. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización de `mradermacher` emplea pesos imatrix (importancia matricial) para mejorar la calidad de los cuantos de baja precisión.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Modelado y generación de formas en protoindoeuropeo y lenguas indoeuropeas reconstruidas (etiquetas `proto-indo-european`, `reconstructed-language`, `historical-linguistics`).
- Capacidad multimodal potencial: la model card indica "This is a vision model", aunque los archivos `mmproj` (proyector visual) se alojan en el repositorio estático `mradermacher/wekwos-2-mini-bf16-GGUF`, no en esta cuantización.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la etiqueta `grpo` sugiere entrenamiento con recompensas, pero no se confirma comportamiento agéntico.
- Capacidades multilingües: limitadas a `ine` y `en` según los metadatos.
- Modo "thinking" o razonamiento explícito: no disponible.

## Casos de uso

- Investigación en lingüística histórica: el modelo puede generar y completar formas reconstruidas del protoindoeuropeo, útil para contrastar hipótesis sobre raíces y evolución fonética en trabajos académicos.
- Docencia de lingüística indoeuropea: generar ejemplos de correspondencias entre lenguas (sánscrito, griego, latín, germánico) a partir de formas PIE, con fines ilustrativos en el aula.
- Asistente conversacional en inglés: al estar etiquetado como `conversational`, puede desplegarse como chatbot general en inglés sobre `llama.cpp`, con cuantizaciones Q4_K_M (17,6 GB) que caben en GPU de consumo alto.
- Análisis etimológico asistido: dado un término en una lengua indoeuropea moderna, el modelo puede proponer una raíz PIE plausible y cadenas de derivación, siempre con verificación humana.
- Generación de datasets sintéticos para NLP histórico: producir pares de formas reconstruidas y sus reflejos en lenguas hijas para aumentar corpus de entrenamiento de otros modelos filológicos.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2/IQ3 (9,7–13,8 GB) permiten ejecutar un modelo de 26B en GPUs de 12–16 GB VRAM, algo inviable con el bf16 original (aprox. 52 GB).
- Experimentación con cuantización imatrix: el archivo `.imatrix.gguf` incluido permite a investigadores generar sus propios cuantos personalizados y comparar curvas de perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~9 GB (i1-IQ1_S, calidad muy baja) hasta ~24 GB (i1-Q6_K, calidad casi equivalente a Q6_K estático). La cuantización recomendada i1-Q4_K_M ocupa 17,6 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M–Q6_K; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para bf16 original (~52 GB de pesos) y para servir múltiples peticiones concurrentes.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o superiores; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) con IQ3_M o IQ4_XS; en GPUs de 12 GB con IQ2_M o IQ3_XXS (calidad reducida).
- Opciones de despliegue: `llama.cpp`, `Ollama`, `LM Studio` y cualquier runtime compatible con GGUF. Para el modelo base en bf16, `transformers` + `vLLM` o `TGI`.
- Latencia y throughput: no disponible en la información proporcionada. Como referencia orientativa, un modelo denso de 26B en Q4_K_M sobre una RTX 4090 suele situarse en el orden de decenas de tokens por segundo, pero no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wekwos-2-mini-bf16-i1-GGUF | 26B | no disponible | Apache 2.0 | GGUF (i1/imatrix) | Especializado en PIE y lingüística histórica |
| wekwos-2-mini-bf16-GGUF (estatico) | 26B | no disponible | Apache 2.0 | GGUF (Q2–Q6) | Misma base, cuantización estática; aloja `mmproj` |
| disinfozone/wekwos-2-mini-bf16 | 26B | no disponible | Apache 2.0 | safetensors bf16 | Modelo base sin cuantizar |
| Alternativas generalistas de ~27B | no disponible | no disponible | varía | varía | No se dispone de datos comparativos verificables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento (benchmarks) con alternativas de la misma categoría. La comparativa se limita a aspectos de formato, licencia y especialización.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse con corpus de lenguas indoeuropeas históricas, puede reproducir sesgos de las fuentes académicas empleadas.
- Riesgo de alucinación: alto en dominios especializados como el protoindoeuropeo, donde las formas "reconstruidas" no son verificables de forma empírica; las salidas deben tratarse como hipótesis, no como hechos.
- Limitaciones de contexto: la longitud de contexto no está documentada; no debe asumirse una ventana larga sin verificarla empíricamente.
- Limitaciones de idioma: los metadatos solo declaran `ine` y `en`; el rendimiento en castellano u otras lenguas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base es de un autor no verificado (`disinfozone`) y conviene auditar su procedencia.
- Caveat de producción: las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior. La etiqueta "vision model" no está respaldada por archivos `mmproj` en este repositorio, por lo que la capacidad multimodal no debe asumirse en esta cuantización.
- El repositorio tiene un único "like" y 6.579 descargas, lo que indica adopción limitada y escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/wekwos-2-mini-bf16-i1-GGUF
- Modelo base: https://huggingface.co/disinfozone/wekwos-2-mini-bf16
- Cuantizaciones estáticas (incluye `mmproj` si existe): https://huggingface.co/mradermacher/wekwos-2-mini-bf16-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#wekwos-2-mini-bf16-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfico de perplejidad por tipo de cuanto (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
