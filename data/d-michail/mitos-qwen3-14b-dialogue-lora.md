# d-michail/Mitos-Qwen3-14B-Dialogue-LoRA

## Resumen

Mitos-Qwen3-14B-Dialogue-LoRA es un adaptador LoRA desarrollado por d-michail sobre el modelo base Qwen3-14B, especializado en la respuesta a preguntas sobre procedimientos administrativos del Estado griego. El modelo se ha ajustado sobre diálogos sintéticos entre ciudadano y funcionario generados a partir del Registro Nacional de Procedimientos Administrativos (ΕΜΔΔ / Mitos), la API de datos abiertos del Ministerio del Interior heleno. El resultado es un asistente que responde de forma breve, entre 25 y 45 palabras, imitando el registro de un empleado público.

El adaptador cubre las 4.407 tramitaciones del registro y se distribuye en dos variantes: el adaptador raíz, entrenado con todos los procedimientos, y el subdirectorio `holdout/`, entrenado con 4.187 procedimientos y reservando 220 para evaluación. Esta distinción es crítica: el adaptador raíz ha visto los procedimientos del split `unseen` del benchmark y no debe usarse para reproducir las métricas del artículo.

La relevancia del modelo es doble. Por un lado, demuestra un caso de uso concreto de adaptación de un LLM generalista de 14.000 millones de parámetros a un dominio administrativo muy específico y en un idioma de bajos recursos como el griego. Por otro, publica una evaluación honesta que separa el conocimiento memorizado (closed-book) del aportado por recuperación (RAG), mostrando que la recuperación documental aporta la mayor parte de la precisión factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptadores LoRA |
| Parametros totales | 14.000 millones (modelo base); adaptador LoRA de rank 16 sobre proyecciones de atención y MLP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento; contexto nativo del base Qwen3-14B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Griego (el) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | Qwen/Qwen3-14B (Apache-2.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer decoder-only de 14.000 millones de parámetros, y aplica un ajuste LoRA de rank 16 y alpha 32 sobre todas las proyecciones de atención y MLP. El entrenamiento usa una tasa de aprendizaje de 2e-4 con schedule coseno, dos épocas, batch efectivo de 32 y precisión bfloat16, con una longitud máxima de secuencia de 4.096 tokens. La pérdida se calcula únicamente sobre los tokens del asistente, empleando la plantilla de chat de Qwen3 con el modo de razonamiento desactivado y entropía cruzada lineal fusionada.

Los datos de entrenamiento proceden del dataset `d-michail/mitos-qa`, derivado del snapshot del registro descargado entre el 1 y el 2 de octubre de 2026. Los diálogos fueron generados por un LLM (Qwen3.8-27B) a partir del texto de cada procedimiento y parseados en registros de chat: 90.145 registros sobre las 4.407 tramitaciones. La configuración `qa-all` cubre todos los procedimientos y alimenta el adaptador raíz; la configuración `qa-train` excluye los 220 procedimientos reservados y alimenta el adaptador `holdout/` usado en la evaluación. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en griego orientada a preguntas sobre trámites administrativos.
- Respuesta a preguntas de dominio cerrado (closed-book) sobre el registro Mitos, con formato y registro propios de un funcionario.
- Respuesta aumentada por recuperación (RAG): acepta un prompt con contextos recuperados y responde solo con esa información.
- Respuesta breve y acotada: aproximadamente 25-45 palabras por respuesta, con instrucción explícita de admitir cuando la información no basta.
- Funcionamiento sin system prompt y con etiquetas think desactivadas mediante la plantilla de chat de Qwen3.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3-14B, aunque no se documenta ni evalúa en esta ficha.
- Capacidades multilingües: limitadas al griego en el ajuste; el modelo base conserva sus capacidades originales, no evaluadas aquí.

## Casos de uso

- Atención ciudadana automatizada: el modelo puede gestionar consultas de trámite con respuestas cortas y en el registro administrativo adecuado, integrado en un portal de servicios públicos con recuperación documental del registro Mitos.
- Asistente RAG sobre el registro de procedimientos: dado un pipeline que recupere los campos relevantes de cada tramitación, el modelo sintetiza la respuesta citando plazos, importes y documentos, con la ventaja de que el adaptador conoce el formato esperado del dominio.
- Punto de entrada para orientación administrativa: en un chat de mostrador virtual, el modelo responde en 25-45 palabras, lo que reduce la carga cognitiva del ciudadano y encaja con la longitud típica de una interacción de ventanilla.
- Investigación en PLN para griego administrativo: sirve como referencia reproducible para estudiar ajuste de dominio en un idioma de bajos recursos, con un benchmark público de 1.933 preguntas y splits definidos.
- Generación de borradores de respuesta para funcionarios: el modelo puede proponer una respuesta inicial que el empleado público revisa y contrasta con el procedimiento en vivo en `https://id.mitos.gov.gr/<ID>`.
- Evaluación comparativa de estrategias de recuperación: el adaptador `holdout/` permite medir el efecto de distintas configuraciones RAG (chunks por campo, ventanas, procedimientos completos) sobre un mismo modelo ajustado, como hace el artículo asociado.
- Filtro de derivación: en un sistema de triaje, el modelo puede indicar cuándo la consulta queda fuera del alcance del registro y debe escalarse a un humano, gracias a la instrucción de admitir insuficiencia de información.

## Benchmarks y rendimiento

Evaluación del adaptador `holdout/` con métricas sin juez sobre 1.933 preguntas. La columna "Key-fact recall (base)" corresponde al modelo base y "Key-fact recall (this model)" al adaptador ajustado.

| Sistema | Key-fact recall (base) | Key-fact recall (this model) | Token F1 (this model) | Palabras (this model) |
|---|---|---|---|---|
| Closed-book | 0,051 | 0,141 | 0,334 | 23 |
| RAG (chunks por campo) | 0,405 | 0,471 | 0,503 | 37 |
| RAG-split (ventanas) | 0,239 | 0,286 | 0,399 | 41 |
| RAG-process (procedimientos completos) | 0,240 | 0,281 | 0,391 | 44 |

El ajuste mejora el recall de hechos clave en todas las configuraciones, pero la mayor parte de la precisión procede de la recuperación: en closed-book el adaptador alcanza 0,141 frente a 0,471 con RAG por campos. La mejor configuración es RAG con chunks a nivel de campo, con 0,471 de recall y 0,503 de Token F1.

## Requisitos de hardware

- VRAM estimada para el modelo base en bfloat16: en torno a 28 GB solo para pesos, más overhead de activaciones y caché KV; el adaptador LoRA añade una fracción mínima (repositorio de 0,5 GB).
- Cuantización a 8 bits: aproximadamente 14-16 GB de VRAM, viable en una RTX 4090 de 24 GB.
- Cuantización a 4 bits: aproximadamente 8-10 GB de VRAM, viable en GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o varias RTX 4090 en tensor parallelism para bfloat16.
- Despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en caliente; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base antes de convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, la cuantización y el backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mitos-Qwen3-14B-Dialogue-LoRA | 14.000 M (base) + LoRA | 4.096 (entrenamiento) | Griego administrativo (Mitos) | CC BY-SA 4.0 | Hugging Face |
| Qwen3-14B (base) | 14.000 M | No disponible | Generalista multilingüe | Apache-2.0 | Hugging Face |
| Mitos-Qwen3-14B-Dialogue (fusionado) | 14.000 M | 4.096 (entrenamiento) | Griego administrativo (Mitos) | CC BY-SA 4.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos ajustados para griego administrativo) no está disponible en la información proporcionada. El modelo fusionado referenciado en la model card es la versión con el adaptador raíz ya integrado en los pesos del base.

## Limitaciones y advertencias

- No es asesoramiento legal: las respuestas no tienen autoridad jurídica y el registro cambia con el tiempo.
- En modo closed-book el modelo aprende el registro y el formato del dominio pero apenas los hechos; el recall de hechos clave se queda en 0,141.
- Puede afirmar datos concretos erróneos (importes, plazos, documentos) y debe verificarse cada respuesta contra el procedimiento en vivo en `https://id.mitos.gov.gr/<ID>`.
- Los datos de entrenamiento son sintéticos o generados por plantilla a partir de un único snapshot del registro (1-2 de octubre de 2026), por lo que puede reproducir errores y fraseo del generador y quedar desactualizado.
- El propio registro no garantiza la exhaustividad ni la corrección de su contenido (condiciones de uso de mitos.gov.gr, A.6), y el modelo tampoco puede garantizarlas.
- Los modelos pequeños pueden degenerar en bucles de repetición hasta el límite de tokens; se recomienda penalización por repetición o regla de parada en producción.
- El adaptador raíz ha visto los procedimientos del split `unseen` del benchmark; para evaluación debe usarse `holdout/`.
- No se ha entrenado con system prompt y requiere el modo de razonamiento desactivado y la plantilla de chat de Qwen3.
- Licencia CC BY-SA 4.0: impone atribución y compartir igual, lo que puede condicionar el uso comercial de los pesos derivados.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d-michail/Mitos-Qwen3-14B-Dialogue-LoRA
- Modelo fusionado: https://huggingface.co/d-michail/Mitos-Qwen3-14B-Dialogue
- Dataset de entrenamiento: https://huggingface.co/datasets/d-michail/mitos-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Registro Mitos: https://mitos.gov.gr
- API de datos abiertos del registro: https://api.mitos.gov.gr/info
- Consulta de procedimientos en vivo: https://id.mitos.gov.gr/
