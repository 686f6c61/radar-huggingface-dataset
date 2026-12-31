# I-am-pakistani/Auden-v1-Release

## Resumen

Auden-v1-Release es un modelo de lenguaje de arquitectura decoder-only personalizada, entrenado desde cero por el desarrollador Abubakar (usuario de Hugging Face I-am-pakistani) en Pakistan. El modelo se presenta con aproximadamente 346,1 millones de parametros activos y esta orientado a la generacion de texto en ingles y urdu, dos idiomas que la model card declara explicitamente como soportados.

El checkpoint publicado corresponde a la fase final de un entrenamiento identificado como "final_2h_l4" con 727 pasos y una perdida de 1,2999, lo que sugiere un entrenamiento de duracion corta sobre hardware modesto (la denominacion "l4" apunta a GPUs NVIDIA L4). El repositorio ocupa 2,9 GB y el modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

Su relevancia radica en ser un ejemplo de entrenamiento desde cero de un modelo de escala media en un contexto con recursos limitados, con soporte bilingue ingles-urdu poco frecuente en modelos abiertos de este tamano. No obstante, la informacion publicada es escasa: no se detallan la arquitectura interna, el dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only personalizada (custom-architecture), detalles internos no disponibles |
| Parametros totales | no disponible (la model card indica ~346,1M parametros activos) |
| Parametros activos | ~346,1M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint `auden_v1_2h_l4_final.pt`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe a Auden como un modelo decoder-only de arquitectura personalizada ("custom-architecture") entrenado desde cero. El checkpoint publicado corresponde a la etapa "final_2h_l4" en el paso 727, con una perdida registrada de 1,2999971210956573. La etiqueta "2h_l4" sugiere un entrenamiento de aproximadamente dos horas sobre GPU NVIDIA L4, aunque el autor no lo confirma explicitamente. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion, funcion de activacion ni si emplea tecnicas como RoPE, GQA o atencion lineal.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste fino con RLHF, DPO o instruccion supervisada. La model card incluye un formato de prompt explicito (`<|user|>` / `<|assistant|>`) y ajustes de decodificacion recomendados (temperatura 0,55, top-p 0,88, top-k 40, penalizacion de repeticion 1,1 y maximo de 220 tokens nuevos), lo que indica que el modelo fue preparado para uso conversacional basico.

## Capacidades

- Generacion de texto conversacional en formato de chat con etiquetas `<|user|>` y `<|assistant|>`.
- Soporte bilingue declarado para ingles y urdu.
- Ajustes de decodificacion recomendados que favorecen respuestas cortas (maximo 220 tokens nuevos) y de baja temperatura.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta capacidad de generacion de codigo ni matematicas de forma explicita.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles y urdu: el modelo ofrece un formato de prompt documentado y ajustes de decodificacion sugeridos, lo que permite integrarlo rapidamente en demos de chat bilingue.
- Investigacion sobre modelos entrenados desde cero a escala media: con ~346,1M de parametros activos y licencia Apache 2.0, sirve como punto de partida reproducible para estudiar dinamicas de entrenamiento en entornos de recursos limitados.
- Experimentos academicos de bajo coste: su tamano reducido permite ejecutar inferencia en GPU de consumo, facilitando pruebas de fine-tuning y ablaciones en laboratorios con presupuesto limitado.
- Generacion de texto en urdu como caso minoritario: los modelos abiertos con soporte declarado de urdu de este tamano son poco frecuentes, por lo que puede usarse en tareas basicas de redaccion o traduccion asistida en ese idioma.
- Base para fine-tuning especifico de dominio: al estar bajo Apache 2.0 y en formato PyTorch, puede adaptarse a tareas concretas como clasificacion, resumen o generacion de respuestas breves en un dominio acotado.
- Evaluacion comparativa de arquitecturas personalizadas: su etiqueta "custom-architecture" lo convierte en un candidato para estudios que comparen arquitecturas no estandar frente a transformers clasicos de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen titulada "Auden-v1 vs Peers Benchmark Matrix", pero no se proporcionan cifras textuales ni verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~346,1M de parametros activos en precision completa (fp32) se situaria en torno a 1,4 GB de pesos, y en fp16/bf16 alrededor de 0,7 GB, mas overhead de activaciones y contexto (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; el nombre del checkpoint ("l4") apunta a que el entrenamiento se realizo en NVIDIA L4.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, dado el tamano de parametros (no confirmado).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al distribuirse solo en formato .pt con arquitectura personalizada, requeriria codigo de inferencia propio o del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Auden-v1-Release | ~346,1M activos | no disponible | Apache 2.0 | Hugging Face (formato .pt) | Arquitectura personalizada, en/ur |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | Hugging Face (safetensors, GGUF) | Ecosistema amplio, multilingue |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | Hugging Face (safetensors, GGUF) | Entrenamiento documentado, solo ingles |
| Gemma 2 2B | 2B | 8K | Gemma Terms | Hugging Face | Mayor escala, licencia con restricciones |

Nota: los datos de los modelos comparables son de referencia general; para Auden no se dispone de contexto ni benchmarks verificables, por lo que la comparacion en rendimiento no puede realizarse con rigor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento bilingue en/ur con datos no especificados puede arrastrar sesgos culturales y de dominio desconocidos.
- Riesgo de alucinacion: alto presumiblemente, dado el entrenamiento corto (727 pasos, perdida de 1,2999) y la ausencia de fases documentadas de alineamiento como RLHF o DPO.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Limitaciones de idioma: solo se declaran ingles y urdu; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye solo como checkpoint .pt de arquitectura personalizada, sin garantias de compatibilidad con herramientas estandar.
- Caveats para produccion: la model card no documenta evaluaciones de seguridad, filtrado de contenido ni rendimiento medido; el limite recomendado de 220 tokens nuevos y la temperatura baja (0,55) sugieren un uso orientado a respuestas breves y controladas.

## Enlaces

- Hugging Face: https://huggingface.co/I-am-pakistani/Auden-v1-Release
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
