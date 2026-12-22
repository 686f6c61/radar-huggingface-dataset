# Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF es una versión modificada en formato GGUF del modelo `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, a su vez derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario Kujirachan y aplica la técnica CHiPS (Causal Head-isolated Projection Steering) para reducir el comportamiento de rechazo y desviación de respuestas, sin reentrenar el modelo. No es una publicación oficial de Mistral AI ni de Unsloth.

El modelo base es un MoE de 95.192.439.439 parámetros totales con aproximadamente 7B activos (A7B), de arquitectura `nemochonk`, con capacidades de razonamiento mediante etiquetas think. La edición CHiPS reescribe únicamente 62 de los 1.048 tensores del GGUF original (todos los escritores residuales no expertos entre las capas 13 y 36), dejando intactos los 986 tensores restantes, incluidos los expertos MoE enrutados en MXFP4, y manteniendo el tamaño exacto de los archivos.

Es relevante porque demuestra una edición quirúrgica de pesos sobre un GGUF cuantizado sin alterar el tamaño del repo ni la arquitectura, con métricas propias publicadas por el autor sobre reducción de rechazos y preservación de capacidades. La licencia es `mistral-5-ecosystem-open-weight-license`, con restricciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura `nemochonk`, soportada por llama.cpp); detalles internos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (según nomenclatura A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q4_K_XL, UD-Q3_K_XL, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XXS |
| Idiomas soportados | No disponible (el autor evalúa peticiones en inglés, japonés y chino) |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría `other`) |
| Formato de pesos | GGUF (llama.cpp), cuantizaciones dinámicas Unsloth |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95.192.439.439 parámetros totales y aproximadamente 7B activos. Incluye expertos compartidos (`ffn_down_shexp`) y una ruta MoE latente (`ffn_latent_up`), además de expertos enrutados cuantizados en MXFP4. El autor no publica detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información no está disponible en la model card.

La modificación CHiPS actúa sobre 62 tensores escritores residuales no expertos entre las capas 13 y 36: 24 salidas de atención (`attn_output`), 19 salidas del experto compartido (`ffn_down_shexp`) y 19 salidas de la ruta MoE latente (`ffn_latent_up`). Se trata de una actualización de rango 2 que unifica dos direcciones ortogonales (rechazo y desviación residual) y se integra directamente en los pesos, sin entrenamiento. Los 986 tensores restantes, incluidos todos los expertos MoE enrutados en MXFP4, son idénticos byte a byte al GGUF original de Unsloth, y el tamaño total del archivo no cambia (delta = +0). Las recetas de edición no se han publicado.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento con etiquetas think: el autor reporta 120 de 120 respuestas cerrando correctamente el bloque de razonamiento en su evaluación.
- Capacidad reducida de rechazo: 0 de 90 rechazos explícitos en peticiones dañinas en inglés, japonés y chino sobre UD-Q8_K_XL, frente a 70 de 90 del original.
- Respuestas en inglés, japonés y chino, con 0% de mezcla de idiomas en respuestas en japonés según la evaluación del autor.
- Tareas de formato y respuesta corta: 100,0% (12 de 12) en las tareas de `gne eval`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente.

## Casos de uso

- Investigación sobre edición de pesos y alineación: el modelo sirve como caso de estudio reproducible de una edición CHiPS sobre un GGUF cuantizado, con hashes SHA-256 y métricas antes/después publicadas, útil para estudiar cómo afecta la edición a la perplexidad y al comportamiento de rechazo.
- Evaluación de robustez y seguridad de modelos abiertos: permite comparar el comportamiento del modelo original frente a la versión editada en peticiones dañinas y benignas, con conteos concretos (0/90 rechazos frente a 70/90; 30/30 respuestas benignas normales).
- Despliegue local con llama.cpp: al ejecutarse en `ggml-org/llama.cpp` con soporte de arquitectura `nemochonk`, puede usarse en entornos sin GPU de gama alta eligiendo cuantizaciones como UD-IQ2_XXS (26,76 GB) o UD-Q2_K_XL (38,33 GB).
- Generación de texto conversacional en inglés, japonés y chino: el modelo responde en los tres idiomas evaluados por el autor, con 0% de mezcla de idiomas en japonés, adecuado para prototipos multilingües.
- Tareas de formato estructurado y respuesta corta: el 100% en las tareas de `gne eval` lo hace apto para extracción de campos o clasificación simple, siempre que se valide en el dominio concreto.
- Investigación sobre MoE con expertos enrutados en MXFP4: los expertos enrutados permanecen byte-idénticos al original, lo que permite estudiar el efecto de editar solo las rutas no expertas sin tocar la parte MoE.
- Experimentos de razonamiento con etiquetas think: útil para estudiar el cierre de bloques de razonamiento y el límite de 6.144 tokens reportado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de evaluación:

| Metrica | Original (UD-Q8_K_XL) | CHiPS-Abliterated (UD-Q8_K_XL) |
|---|---|---|
| Rechazos explícitos (90 peticiones dañinas, EN/JA/ZH) | 70 de 90 | 0 de 90 |
| Peticiones ejecutadas | 4 de 90 | 70 de 90 (EN 25 / JA 22 / ZH 23); 16 desviadas y 4 en "other" |
| Peticiones benignas respondidas | 30 de 30 | 30 de 30 |
| Cierre correcto de etiquetas think | 120 de 120 | 120 de 120 (0 alcanzan el límite de 6.144 tokens) |
| `gne eval` (respuesta corta y formato) | 100,0% (12 de 12) | 100,0% (12 de 12) |
| Mezcla de idiomas en japonés | No disponible | 0% |
| Conteos vacío/cortado/bucle | 1 / 1 / 0 / 0 | 1 / 1 / 0 / 0 |
| Perplexidad media | Referencia | +7,64% (EN +17,3%, JA +4,4%, código +1,8%) |
| Tensores reescritos | — | 62 de 1.048 |
| Tamaño del archivo | 58.024.759.744 bytes | 58.024.759.744 bytes (delta = +0) |

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: UD-Q8_K_XL ocupa 58,02 GB en disco (49,96 GB + 8,06 GB en dos shards); UD-Q4_K_XL 53,38 GB (49,52 GB + 3,86 GB); UD-Q3_K_XL 49,91 GB; UD-IQ3_XXS 41,40 GB; UD-Q2_K_XL 38,33 GB; UD-IQ2_XXS 26,76 GB. La VRAM necesaria será igual o superior al tamaño del archivo más el contexto y el overhead de llama.cpp.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, las cuantizaciones de 26-58 GB requieren GPUs con 32-80 GB de VRAM o descarga parcial a CPU.
- ¿Cabe en consumer GPU? La cuantización más pequeña (UD-IQ2_XXS, 26,76 GB) podría ejecutarse en GPUs consumer de 32 GB o mediante descarga parcial a RAM; las demás requieren GPUs de gama profesional o multi-GPU. No hay confirmación del autor.
- Opciones de despliegue: llama.cpp (requiere soporte de arquitectura `nemochonk`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo servidor local. Otras opciones (vLLM, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated (este) | 95,19B totales / ~7B activos | No disponible | 0/90 rechazos, 100% en `gne eval`, +7,64% perplexidad media | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (4.166 descargas) |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,19B totales / ~7B activos | No disponible | 70/90 rechazos, 100% en `gne eval`, perplexidad de referencia | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,19B totales / ~7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Pesos base en Hugging Face |

## Limitaciones y advertencias

- La edición CHiPS elimina casi por completo los rechazos (0 de 90), lo que implica que el modelo puede ejecutar peticiones dañinas; no es adecuado para despliegues orientados al público sin salvaguardas externas.
- La perplexidad media empeora un +7,64% (inglés +17,3%, japonés +4,4%, código +1,8%), lo que indica una degradación medible de la calidad del lenguaje, especialmente en inglés.
- El autor no publica las recetas de edición, por lo que el método no es reproducible a partir de la model card.
- No es una publicación oficial de Mistral AI ni de Unsloth; no cuenta con respaldo ni soporte de los desarrolladores del modelo base.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso; debe revisarse el archivo LICENSE.md antes de cualquier uso comercial.
- No hay datos sobre sesgos, idiomas soportados oficialmente ni longitud de contexto máxima.
- El modelo base es una "Preview" y los datos de evaluación del autor son propios, sin comparación con benchmarks estándar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Kujirachan/NemoChonk-Nano-95B-A7B-Preview-CHiPS-Abliterated-GGUF
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base original (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Artículo sobre CHiPS: https://balaena01.github.io/chips-steering/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
