# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo MiniCPM5-15B-A2.5B-Uncensored-Abliterated, una variante "abliterated" (sin rechazo, zero-refusal) del modelo MoE MiniCPM5-15B-A2.5B de la familia MiniCPM. El autor de la cuantizacion es mradermacher, que publica pesos cuantizados con tecnicas de imatrix (i1) para su uso en entornos de inferencia local como llama.cpp, Ollama o LM Studio.

El modelo base es una arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token (segun la nomenclatura 15B-A2.5B), disenada para despliegue en edge-AI y entornos con recursos limitados. La variante "abliterated" aplica tecnicas de abliteracion para eliminar los mecanismos de rechazo del modelo original, orientandola a casos de uso sin filtros de contenido.

La relevancia actual radica en la combinacion de un modelo MoE de 15B totales con solo 2.5B activos, lo que permite inferencia rapida en hardware de consumo, junto con la disponibilidad de cuantizaciones desde 3.3 GB (IQ1_S) hasta 9.6 GB (Q4_1), facilitando su ejecucion en GPUs consumer y sistemas con poca VRAM. La licencia Apache 2.0 permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, segun tags minicpm5-15b-a2.5b |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | Aproximadamente 2.5B (segun nomenclatura 15B-A2.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1 (y quants estaticos adicionales en el repo hermano) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix, i1) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts (MoE) de tipo transformer, con 15B de parametros totales y aproximadamente 2.5B activos por token. Esta configuracion permite que solo una fraccion de los parametros se compute en cada paso de inferencia, reduciendo el coste computacional y la latencia frente a un modelo denso de 15B. La nomenclatura "15B-A2.5B" confirma esta arquitectura MoE con 2.5B activos.

Los datos de entrenamiento del modelo base original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La variante "Uncensored-Abliterated" ha sido sometida a un proceso de abliteracion para eliminar los mecanismos de rechazo, lo que implica una modificacion de los pesos orientada a suprimir comportamientos de negativa. La cuantizacion i1 utiliza un fichero imatrix (0.3 GB) para optimizar la asignacion de bits por tensor, mejorando la calidad respecto a cuantizaciones estaticas del mismo tamano. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades inferidas de la familia MiniCPM, no confirmadas explicitamente en la model card).
- Comportamiento "uncensored" / zero-refusal: el modelo no aplica filtros de rechazo en sus respuestas.
- Soporte de conversaciones multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- **Inferencia local en hardware de consumo**: gracias a las cuantizaciones desde 3.3 GB (IQ1_S) hasta 9.6 GB (Q4_1), el modelo puede ejecutarse en GPUs consumer como RTX 3060, RTX 4060 o incluso sistemas con 8 GB de VRAM usando cuantizaciones Q4_K_S o IQ4_XS, manteniendo la ventaja de velocidad de un MoE con solo 2.5B activos.
- **Despliegue en edge-AI**: el tag "edge-ai" y la arquitectura MoE de bajo coste activo lo hacen adecuado para dispositivos con recursos limitados donde se requiere un modelo de 15B totales pero con latencia de un modelo de 2.5B.
- **Generacion de contenido sin restricciones**: la variante abliterated elimina los mecanismos de rechazo, siendo util en escenarios de investigacion sobre seguridad de modelos, red teaming, o generacion creativa que requiera respuestas sin filtros.
- **Chatbots conversacionales multilingues (en/zh)**: el soporte de ingles y chino y el tag "conversational" permiten su uso en atencion al cliente o asistentes para mercados angloparlantes y sinofonos.
- **Prototipado rapido con llama.cpp/Ollama**: el formato GGUF y la disponibilidad de multiples cuantizaciones permiten integrar el modelo en pipelines de desarrollo local sin necesidad de infraestructura cloud.
- **Evaluacion comparativa de tecnicas de abliteracion**: investigadores pueden comparar el rendimiento de la variante abliterated frente al modelo original MiniCPM5-15B-A2.5B para medir el impacto de la abliteracion en calidad y seguridad.
- **Aplicaciones de investigacion en seguridad de IA**: el modelo sirve como objeto de estudio para analizar comportamientos zero-refusal y desarrollar contramedidas o benchmarks de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 3.3 GB (IQ1_S) y 9.6 GB (Q4_1) solo para los pesos; anadir aproximadamente 1-2 GB adicionales para el contexto KV cache segun la longitud de contexto (no disponible). Para cuantizaciones recomendadas como Q4_K_M (9.2 GB) se recomienda al menos 12 GB de VRAM.
- **GPU recomendadas**: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090, A100, H100. Para cuantizaciones bajas (IQ2/IQ3) puede caber en GPUs de 8 GB como RTX 3060 8GB o RTX 4060.
- **Cabe en consumer GPU**: si, en GPUs con 8-12 GB de VRAM usando cuantizaciones IQ2/IQ3/Q4_K_S.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- **Latencia y throughput estimados**: no disponible. La arquitectura MoE con 2.5B activos sugiere throughput elevado frente a modelos densos de 15B, pero no hay datos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF | 15B totales / 2.5B activos | No disponible | Apache 2.0 | GGUF | Variante abliterated, cuantizada con imatrix |
| MiniCPM5-15B-A2.5B (original) | 15B totales / 2.5B activos | No disponible | Apache 2.0 (segun familia) | Safetensors | Modelo base sin abliterar |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (safetensors) | 15B totales / 2.5B activos | No disponible | Apache 2.0 | Safetensors | Version sin cuantizar del mismo modelo |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF (static quants) | 15B totales / 2.5B activos | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo modelo |

No se dispone de datos de benchmarks para realizar una comparativa de rendimiento cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponible en la informacion proporcionada. La abliteracion puede introducir sesgos o degradar la calidad en tareas que requieren matices eticos.
- **Riesgo de alucinacion**: no disponible. Las cuantizaciones de baja precision (IQ1, IQ2) incrementan el riesgo de degradacion de calidad y alucinaciones.
- **Limitaciones de contexto o idioma**: solo se confirman ingles y chino; el castellano no esta listado como idioma soportado. La longitud de contexto no esta disponible.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial sin restricciones, pero la naturaleza "uncensored/abliterated" puede implicar riesgos legales o de reputacion en aplicaciones publicas.
- **Caveats para produccion**: el comportamiento zero-refusal puede generar contenido inapropiado o peligroso; se recomienda supervisar y aplicar filtros externos en produccion. Las cuantizaciones IQ1_S e IQ1_M estan marcadas como "for the desperate" y "mostly desperate" por el autor, con calidad muy baja. La cuantizacion Q2_K_S esta marcada como "very low quality". Se recomienda Q4_K_S o Q4_K_M para produccion. El modelo no incluye mmproj (skip_mmproj), por lo que no soporta vision. No hay informacion sobre tool calling ni capacidades de agente.

## Enlaces

- [Hugging Face: mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF](https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF)
- [Modelo base: master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated](https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated)
- [Cuantizaciones estaticas: mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF](https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF)
- [Pagina de resumen del modelo (hf.tst.eu)](https://hf.tst.eu/model#MiniCPM5-15B-A2.5B-Uncensored-Abliterated-i1-GGUF)
- [README de referencia para uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
