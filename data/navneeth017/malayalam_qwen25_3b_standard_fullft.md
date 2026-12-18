# Navneeth017/Malayalam_qwen25_3b_standard_fullft

## Resumen

Malayalam_qwen25_3b_standard_fullft es un ajuste fino completo (sin adaptadores) del modelo Qwen2.5-3B sobre un corpus de instrucciones centrado en la cultura de Kerala, en malayalam. Lo desarrolla Navneeth017 (Navaneeth S. y colaboradores) en el marco de un estudio academico publicado en SPELLL 2026 sobre como el ajuste supervisado afecta a fluidez, estilo y conocimiento cultural en lenguas de bajos recursos.

El modelo parte de los 3.085.938.688 parametros de Qwen2.5-3B y aplica un entrenamiento supervisado con perdida enmascarada en el prompt sobre 75.239 ejemplos de entrenamiento repartidos en diez dominios culturales de Kerala (cocina, festivales, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda). La ventana de contexto usada durante el ajuste es de 1.536 tokens.

Su relevancia es doble: por un lado, es un ejemplo reproducible de adaptacion de un modelo multilingue generalista a una lengua de bajos recursos; por otro, el propio articulo documenta un resultado negativo importante: el ajuste instala estilo y registro en malayalam de forma fiable, pero solo logra mejoras parciales en conocimiento cultural factual, por lo que no debe usarse como fuente de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, familia Qwen2.5) |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; la secuencia de entrenamiento fue de 1.536 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Malayalam (ml) como idioma objetivo; el modelo base Qwen2.5 es multilingue |
| Licencia | Qwen Research License Agreement (qwen-research), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-3B: un transformer decoder-only denso con tokenizador Byte-BPE. Segun la model card, la tokenizacion rinde 1,35 tokens por caracter malayalam, un dato relevante para estimar coste y longitud efectiva de contexto en esta lengua.

El ajuste fino es completo (todos los pesos, sin LoRA ni adaptadores), con tasa de aprendizaje 1e-5, decaimiento coseno, 3 % de warm-up, 2 epocas, batch efectivo de 16, longitud de secuencia de 1.536, perdida solo sobre la respuesta (prompt enmascarado), precision bf16, optimizador AdamW de 8 bits y semilla 42. El corpus consta de 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, distribuidos en diez dominios culturales de Kerala. La misma receta se aplico a los nueve modelos del estudio, lo que permite comparaciones controladas. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en malayalam con plantilla de chat incluida (`chat_template.jinja`).
- Instalacion de estilo, registro y pureza de escritura en malayalam: el articulo reporta incrementos de +0,03 en pureza de script, +0,09 en coherencia y +0,61 en adherencia al registro.
- Conocimiento cultural sobre Kerala en diez dominios, aunque con ganancias parciales y poco fiables factualmente.
- Capacidad multilingue heredada del modelo base Qwen2.5-3B, no evaluada en el articulo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de texto en malayalam con registro adecuado: el modelo produce respuestas en script malayalam con estilo consistente, util para borradores y contenido editorial que luego revisa un hablante nativo.
- Prototipos de asistentes conversacionales en malayalam: la plantilla de chat y el ajuste SFT permiten montar un chatbot de investigacion para estudiar fluidez y estilo en una lengua de bajos recursos.
- Investigacion academica reproducible: el modelo forma parte de un estudio con receta, semilla y particiones documentadas, adecuado como linea base en experimentos de SFT multilingue.
- Evaluacion de tecnicas de ajuste: sirve como referencia para comparar ajuste completo frente a LoRA u otras variantes en malayalam, dado que el articulo aplica la misma receta a nueve modelos.
- Generacion de material divulgativo sobre cultura de Kerala para revision humana: util como primer borrador sobre cocina, festivales o artes, siempre con verificacion posterior por el riesgo de alucinacion.
- Estudio de pureza de script y code-switching: el modelo permite medir cuanto malayalam frente a ingles genera en distintos prompts, un problema tipico en lenguas de bajos recursos.
- Filtrado y clasificacion de texto en malayalam: como modelo causal de 3B puede usarse para puntuar o completar fragmentos en tareas de preprocesado, aunque no esta entrenado especificamente para ello.

## Benchmarks y rendimiento

Los unicos resultados publicados provienen del articulo y se basan en evaluacion humana ciega y metricas automaticas de estilo, no en benchmarks estandar como MMLU o HumanEval.

Evaluacion humana ciega sobre 33 sondas especificas de Kerala (escala 0-3), base a SFT:

| Metrica | Base | SFT | Delta [IC 95 %] | p de Holm |
|---|---|---|---|---|
| Puntuacion de contenido | 0,06 | 0,67 | +0,61 [0,36, 0,85] | <0,001 |
| Utilizable (%) | 0 | 9 | No disponible | No disponible |

Deltas automaticos de estilo sobre una bateria de 96 sondas (base a SFT):

| Delta pureza | Delta coherencia | Delta adherencia | Delta BPC |
|---|---|---|---|
| +0,03 | +0,09 | +0,61 | -0,34 |

El hallazgo principal del articulo es que el SFT instala estilo y registro en malayalam de forma fiable, pero el conocimiento cultural mejora solo parcialmente: incluso el mejor modelo del estudio promedia 1,18/3 y la mayoria de salidas no son utilizables como respuestas factuales. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 6,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 8-10 GB para secuencias cortas.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, unos 2 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para servido en produccion; una RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecuta el modelo holgadamente en bf16.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en bf16/fp16 con secuencias moderadas, y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp/Ollama si se generan pesos GGUF, aunque no se publican conversiones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malayalam_qwen25_3b_standard_fullft | 3,09 B | No disponible (entrenado a 1.536) | SFT completo en malayalam y cultura de Kerala | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| Qwen2.5-3B (base) | 3,09 B | 32.768 tokens | Modelo generalista multilingue | Qwen Research / Apache 2.0 segun variante | Ampliamente disponible |
| Otros modelos del estudio SPELLL 2026 | No disponible | No disponible | Misma receta SFT sobre otras bases | No disponible | No disponible en la informacion proporcionada |

La comparacion directa mas informativa es con su propio modelo base: el articulo reporta que el SFT sube la puntuacion humana de contenido de 0,06 a 0,67 y la adherencia de estilo en +0,61, a costa de un descenso de -0,34 en BPC. Frente al base, el modelo gana en estilo y registro en malayalam pero no en fiabilidad factual.

## Limitaciones y advertencias

- Riesgo alto de alucinacion factual: el propio autor advierte explicitamente de no usar el modelo para informacion factual. Solo el 9 % de las salidas resulto utilizable como respuesta en la evaluacion humana.
- Conocimiento cultural limitado: la puntuacion media maxima del estudio es 1,18/3 en sondas de Kerala, con una puntuacion de 0,67 para este modelo concreto.
- Restriccion de licencia: Qwen Research License Agreement, uso no comercial y solo investigacion. No apto para produccion comercial sin licencia adicional de Alibaba Cloud.
- Modelo modificado: es un derivado de Qwen2.5-3B via SFT completo, con las obligaciones de atribucion y aviso correspondientes (`LICENSE` y `NOTICE`).
- Cobertura idiomatica: entrenado solo en malayalam; el comportamiento en otros idiomas no esta evaluado y puede degradarse respecto al base.
- Contexto efectivo: la secuencia de entrenamiento fue de 1.536 tokens; no se documenta la ventana nativa soportada tras el ajuste, por lo que secuencias largas pueden degradar la calidad.
- Sesgos: el corpus se centra en Kerala y diez dominios culturales concretos, lo que puede introducir sesgo regional y de dominio; no se documenta analisis de sesgos.
- Adopcion practica: 0 descargas y 0 likes en el Hub; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Sin cuantizaciones oficiales ni resultados de benchmarks estandar, lo que dificulta comparar su rendimiento con modelos de la misma categoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/Malayalam_qwen25_3b_standard_fullft
- Articulo (SPELLL 2026, Springer CCIS vol. 3283): https://doi.org/10.1007/978-3-032-47180-2_47
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen Research: https://huggingface.co/Navneeth017/Malayalam_qwen25_3b_standard_fullft/blob/main/LICENSE
