# Navneeth017/Malayalam_qwen25_15b_standard_fullft

## Resumen

Malayalam_qwen25_15b_standard_fullft es un ajuste fino completo (full fine-tuning, sin adaptadores) del modelo base Qwen2.5-1.5B, desarrollado por Navneeth017 como parte del estudio *Malayalam Large Language Models through Supervised Fine-Tuning: Effects on Fluency, Style, and Cultural Knowledge* (SPELLL 2026). El objetivo es adaptar un modelo multilingue de proposito general al malayalam y, en particular, al conocimiento cultural de Kerala mediante aprendizaje supervisado sobre un corpus de instrucciones en diez dominios culturales.

El modelo tiene 1.543.714.304 parametros (1,54B), utiliza la arquitectura Qwen2 con tokenizador Byte-BPE (1,35 tokens por caracter malayalam) y se distribuye en formato safetensors bajo licencia Apache-2.0. Su relevancia radica en que documenta de forma rigurosa y reproducible que el SFT instala estilo, pureza de escritura y registro en malayalam, pero solo produce ganancias parciales en conocimiento cultural factual: incluso el mejor modelo del estudio promedia 1,18 sobre 3 en contenido cultural.

La ficha debe leerse con una advertencia clara del propio autor: no debe confiarse en este modelo para informacion factual. Es un artefacto de investigacion util para estudiar efectos del SFT en lenguas de bajos recursos, no un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 1.536 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via librerias estandar) |
| Idiomas soportados | malayalam (ml) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tokenizador | Byte-BPE (1,35 tokens por caracter malayalam) |
| Tamano del repositorio | 3,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only con atencion causal estandar de la familia Qwen2. El ajuste es completo (todos los pesos se actualizan, sin LoRA ni otros adaptadores). El corpus de instrucciones contiene 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, repartidos en diez dominios culturales de Kerala: cocina, festivales, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y proverbios, historia y ayurveda.

La receta de entrenamiento fue identica para los nueve modelos del estudio: learning rate 1e-5, decaimiento coseno, 3% de warm-up, 2 epocas, batch efectivo de 16, longitud de secuencia de 1.536 tokens, perdida con mascara de prompt (completion-only), precision bf16, optimizador AdamW de 8 bits y semilla 42. No se menciona RLHF ni DPO en la informacion disponible; el entrenamiento es exclusivamente SFT supervisado. El modelo incluye una plantilla de chat (`chat_template.jinja`) para formatear conversaciones con roles system y user.

## Capacidades

- Generacion de texto conversacional en malayalam con formato de chat (system/user/assistant).
- Instalacion de estilo, pureza de escritura (script purity) y registro en malayalam: el estudio reporta un delta de adherencia de +0,56 en la bateria automatica de 96 sondas.
- Respuestas sobre temas culturales de Kerala (cocina, festivales, artes, historia, ayurveda, etc.), aunque con calidad factual limitada.
- Razonamiento y codigo: heredados del base Qwen2.5-1.5B, pero no evaluados ni documentados en la informacion disponible para este ajuste.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al malayalam segun los metadatos del modelo.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre SFT en lenguas de bajos recursos: el modelo sirve como punto de comparacion reproducible (receta fija, semilla 42) para medir el efecto del ajuste supervisado en fluidez, estilo y conocimiento cultural en malayalam.
- Generacion de texto en malayalam con estilo y registro adecuados: util para prototipos de redaccion o parafraseo donde importa la pureza de escritura y no la exactitud factual, dado el delta de adherencia de +0,56.
- Evaluacion de benchmarks culturales: el modelo puede integrarse en baterias de sondas sobre Kerala (33 sondas especificas y 96 sondas automaticas del estudio) para replicar o extender los resultados publicados.
- Base para experimentos de destilacion o ajuste posterior: al ser un full fine-tuning con licencia Apache-2.0 y safetensors, es un punto de partida para probar tecnicas adicionales (DPO, RAG, cuantizacion) sobre un modelo ya adaptado al malayalam.
- Educacion y demostraciones academicas: permite ilustrar en clase o en articulos como el SFT mejora el estilo pero no garantiza conocimiento factual (puntuacion media de 1,18/3 en contenido cultural).
- Generacion de datos sinteticos en malayalam para filtrar y revisar manualmente: util como generador de borradores que un humano valida, nunca como fuente de verdad.

## Benchmarks y rendimiento

Los datos disponibles provienen del articulo asociado (SPELLL 2026) y comparan el modelo base con el ajustado en sondas culturales de Kerala y en una bateria automatica de estilo.

Puntuacion humana ciega de contenido (0-3) y usabilidad en 33 sondas especificas de Kerala, base → SFT:

| Metrica | Base | SFT | Delta [IC 95%] | Holm p |
|---|---|---|---|---|
| Puntuacion de contenido | 0,00 | 0,45 | +0,45 [0,24; 0,70] | <0,001 |
| Usable (%) | 0 | 9 | no disponible | no disponible |

Deltas automaticos de estilo (base → SFT) en la bateria de 96 sondas:

| DeltaPureza | DeltaCoherencia | DeltaAdherencia | DeltaBPC |
|---|---|---|---|
| +0,02 | +0,01 | +0,56 | -0,03 |

Hallazgo principal del estudio: el SFT instala de forma fiable estilo, pureza de escritura y registro en malayalam, pero las ganancias en conocimiento cultural son solo parciales; incluso el mejor modelo del estudio promedia 1,18/3 y la mayoria de salidas no son usables como respuestas factuales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en bf16/fp16 para los pesos (1,54B parametros), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits el requisito baja de forma proporcional (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; A100, H100 o RTX 4090 sobran para este tamano y permiten alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores; tambien en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado en la model card con `AutoTokenizer`, `AutoModelForCausalLM`, `device_map="auto"` y `chat_template.jinja`), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), y en principio vLLM, llama.cpp u Ollama tras conversion a GGUF (no documentado oficialmente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Notas |
|---|---|---|---|---|---|
| Malayalam_qwen25_15b_standard_fullft | 1,54B | no disponible | malayalam | Apache-2.0 | SFT completo sobre Qwen2.5-1.5B; conocimiento cultural parcial (1,18/3 maximo en el estudio) |
| Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens (segun documentacion publica de Qwen2.5) | multilingue | Apache-2.0 | Modelo de partida; no especializado en malayalam ni en cultura de Kerala |
| Otros modelos del estudio SPELLL 2026 | no disponible | no disponible | malayalam | no disponible | El articulo evalua nueve modelos con la misma receta; no se detallan en la informacion proporcionada |

No se dispone de datos comparativos con otros modelos especializados en malayalam (por ejemplo, variantes de IndicBERT o modelos indicos de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo alto de alucinacion factual: el propio autor advierte explicitamente que no se confie en el modelo para informacion factual; la puntuacion media de contenido cultural es de 1,18/3 como maximo en el estudio y solo el 9% de las salidas son usables.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus se centra en cultura de Kerala, lo que puede sesgar las respuestas hacia esa region.
- Limitaciones de idioma: metadatos restringidos a malayalam (ml); el rendimiento en otros idiomas no esta evaluado.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el entrenamiento uso secuencias de 1.536 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo fue modificado mediante full fine-tuning y debe citarse el articulo asociado; conviene revisar las obligaciones de atribucion de la licencia del modelo base.
- Caveat para produccion: es un artefacto de investigacion con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de validacion en entornos productivos ni de soporte de tool calling o agentes.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar su rendimiento general con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Navneeth017/Malayalam_qwen25_15b_standard_fullft
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_47
- Modelo base Qwen2.5-1.5B: no se proporciona enlace directo en la informacion disponible (referencia: familia Qwen2.5 de Alibaba).
