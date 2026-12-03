# mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF

## Resumen

El modelo `mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF` es una cuantización GGUF del modelo `andreafanfani/gemma-4-12B-it-abliterated-negative-emotions`, un derivado afinado de Gemma 4 12B instruct. La particularidad del modelo base es que combina dos técnicas de modificación de comportamiento: la "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) y el "steering" de emociones negativas, orientado a modular la expresividad afectiva del modelo. El resultado es un modelo conversacional con un perfil de respuesta menos restrictivo y con control sobre el tono emocional.

El trabajo de cuantización lo firma mradermacher, un autor habitual en el ecosistema GGUF que publica versiones con matrices de importancia (imatrix) para mejorar la calidad por bit. Este repositorio concreto ofrece una batería amplia de cuantizaciones i1 (IQ1 a Q6_K), lo que permite desplegar el modelo desde entornos muy limitados (unos 3 GB) hasta configuraciones de mayor fidelidad (unos 9 GB).

Con 11.907.350.576 parámetros (aproximadamente 11,9 mil millones), el modelo se sitúa en la franja de tamaño medio, apta para GPU de consumo con cuantizaciones agresivas. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene revisar antes de un uso comercial. Es relevante ahora porque ejemplifica una tendencia creciente: modelos base de gran calidad modificados mediante técnicas reproducibles de steering conductual, distribuidas en formatos ligeros para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), multimodal (el autor indica que es un modelo de visión) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, y superiores (Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, entre otras) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (con fichero imatrix incluido) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Gemma 4 en su variante instruct de 12B, sobre el que se han aplicado dos transformaciones de comportamiento. La primera, la abliteración, elimina la dirección de activación asociada al rechazo, de modo que el modelo reduce la tendencia a declinar peticiones. La segunda, el steering de emociones negativas, modifica el espacio de activaciones para modular la expresividad emocional del modelo. Ambas técnicas se presentan como reproducibles (etiqueta `reproducible`), lo que permite reconstruir el proceso.

Los detalles concretos sobre datos de entrenamiento, número de tokens, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada. Tampoco se especifican innovaciones de decodificación ni detalles de la atención. La cuantización se ha realizado con matrices de importancia (imatrix) ponderadas, una técnica que estima la importancia de cada peso a partir de activaciones de calibración para preservar calidad en cuantizaciones bajas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Gemma 4 instruct.
- Capacidades multimodales (visión): el autor indica explícitamente que es un modelo de visión; los ficheros mmproj, si existen, se alojan en el repositorio estático.
- Modulación de tono emocional mediante steering, orientada a controlar la expresividad afectiva.
- Comportamiento menos restrictivo gracias a la abliteración, con menor tendencia al rechazo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés (`en`).
- Modo "thinking" u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre steering conductual: el modelo sirve como banco de pruebas para estudiar cómo la abliteración y el steering emocional afectan a la calidad de las respuestas y a la calibración del rechazo, comparando contra el modelo base sin modificar.
- Despliegue local en hardware modesto: con cuantizaciones i1-IQ2 o i1-IQ3 (entre 3,7 y 5,8 GB), el modelo cabe en GPU de consumo de 8 GB y permite experimentar con un modelo de ~12B en local.
- Generación creativa con tono controlado: el steering de emociones negativas permite explorar narrativa o diálogo con registros afectivos específicos, útil en escritura asistida y prototipado de personajes.
- Análisis de robustez y seguridad: al ser un modelo abliterado, es útil para evaluar filtros de seguridad, clasificadores de contenido y políticas de moderación frente a modelos con menos restricciones.
- Evaluación comparativa de cuantizaciones: la amplia batería de quants i1 permite medir empíricamente la degradación de calidad por nivel de compresión en tareas concretas.
- Prototipado de asistentes conversacionales en inglés: para flujos de chat donde se requiera un modelo de tamaño medio con contexto conversacional, desplegable con llama.cpp u Ollama.
- Experimentación multimodal en local: si se dispone de los ficheros mmproj del repositorio estático, puede probarse la componente de visión en entornos de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF):
  - i1-IQ1_S / IQ1_M: ~3,1–3,3 GB.
  - i1-IQ2_XXS a IQ2_M: ~3,7–4,5 GB.
  - i1-Q2_K / IQ3_XXS: ~4,9 GB.
  - i1-IQ3_XS a IQ3_M: ~5,4–5,8 GB.
  - i1-Q3_K_M / Q3_K_L: ~6,2–6,7 GB.
  - i1-IQ4_XS / IQ4_NL / Q4_0 / Q4_K_S: ~6,7–7,1 GB.
  - Cuantizaciones superiores (Q4_K_M, Q5, Q6_K): por encima de 7 GB (tamaños exactos no disponibles en el fragmento de model card proporcionado).
- GPU recomendadas: para cuantizaciones IQ2–IQ3, GPU de consumo con 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070); para Q4 en adelante, 12–16 GB (RTX 4070 Ti, RTX 4080, RTX 4090); para despliegue en fp16, GPU de datacenter (A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q4 en GPUs de 8–12 GB; las cuantizaciones más bajas caben incluso en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio declara `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo OpenAI a través de servidores GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF | ~11,9 B | no disponible | apache-2.0 (enlace a Gemma 4) | GGUF (i1) | Abliterado + steering emocional, multimodal |
| andreafanfani/gemma-4-12B-it-abliterated-negative-emotions | ~11,9 B | no disponible | apache-2.0 (enlace a Gemma 4) | safetensors (presumiblemente) | Modelo base del que deriva esta cuantización |
| mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF | ~11,9 B | no disponible | apache-2.0 | GGUF (static) | Cuantizaciones estáticas del mismo modelo, con mmproj |
| Gemma 4 12B instruct (original de Google) | ~12 B | no disponible | Gemma 4 license | safetensors / GGUF | Modelo de referencia sin modificaciones de comportamiento |

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que reduce las barreras de seguridad del modelo original; puede producir contenido que el modelo base rechazaría.
- El steering de emociones negativas puede sesgar el tono de las respuestas hacia registros afectivos no deseados según el caso de uso.
- Riesgo de alucinación inherente a los modelos de ~12B, agravado en cuantizaciones muy bajas (IQ1, IQ2, Q2_K), que el propio autor etiqueta como "for the desperate" o "very low quality".
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no documentada en la información disponible; conviene verificarla antes de desplegar en producción.
- Licencia: aunque se declara apache-2.0, el enlace apunta a la licencia de Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial; es imprescindible revisar los términos reales.
- El repositorio tiene 0 likes y no se han publicado benchmarks; la calidad real de las cuantizaciones i1 frente a las estáticas no está validada de forma independiente en la información disponible.
- El tamaño del repositorio (140,4 GB) incluye todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Modelo base: https://huggingface.co/andreafanfani/gemma-4-12B-it-abliterated-negative-emotions
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
