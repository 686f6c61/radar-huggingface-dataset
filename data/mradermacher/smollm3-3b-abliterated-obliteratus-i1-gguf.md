# mradermacher/SmolLM3-3B-abliterated-obliteratus-i1-GGUF

## Resumen

SmolLM3-3B-abliterated-obliteratus-i1-GGUF es una cuantizacion en formato GGUF del modelo SmolLM3-3B-abliterated-obliteratus, un modelo de lenguaje de 3.075.098.624 parametros derivado de SmolLM3-3B al que se le ha aplicado un proceso de "abliteration" u "obliteratus" para eliminar mecanismos de rechazo (refusal removal) mediante tecnicas de representacion-engineering. Esta version concreta la publica el usuario mradermacher, conocido por generar cuantizaciones GGUF de terceros, y utiliza cuantizacion con imatrix (pesos ponderados) para mejorar la calidad respecto a cuantizaciones estaticas.

El modelo base original (SmolLM3-3B) es un transformer de 3.000 millones de parametros desarrollado por Hugging Face, disenado para tareas de generacion de texto y conversacion. La variante abliterated es una modificacion experimental orientada a investigacion en seguridad de IA, donde se eliminan las respuestas de rechazo del modelo, lo que permite estudiar el comportamiento del modelo sin las capas de alineamiento de seguridad habituales. La licencia es Apache 2.0, aunque el modelo base de Richard Young incluye un acceso restringido (gated) que requiere solicitud manual.

Esta ficha describe la version cuantizada GGUF publicada por mradermacher, que ofrece un rango amplio de niveles de cuantizacion (desde IQ1_S de 0.9 GB hasta Q6_K de mayor tamano) para facilitar su ejecucion en hardware de consumo. Es relevante ahora porque permite a investigadores en seguridad de IA y desarrolladores experimentar con modelos sin mecanismos de rechazo en equipos modestos, aunque con importantes advertencias eticas y de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1 (con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (modelo base con acceso gated) |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM3-3B, un transformer decoder-only de 3.075 millones de parametros. La variante "abliterated-obliteratus" ha sido modificada mediante tecnicas de representation-engineering para eliminar las direcciones de activacion asociadas al rechazo (refusal), un proceso conocido como abliteration. El autor del modelo base, Richard J. Young, Ph.D., lo publica como modelo de investigacion en seguridad de IA con acceso restringido (gated) que requiere justificar el uso previsto.

La cuantizacion i1-GGUF de mradermacher utiliza un archivo imatrix (importance matrix) para ponderar los pesos durante la cuantizacion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas. No se dispone de informacion detallada sobre el dataset de entrenamiento original de SmolLM3-3B ni sobre el proceso exacto de abliteration en la informacion proporcionada. El modelo base SmolLM3-3B fue entrenado por Hugging Face con datos multilingues (aunque esta variante solo declara soporte para ingles) y probablemente incluye fases de fine-tuning supervisado y alineamiento, aunque estos detalles no se especifican.

## Capacidades

- Generacion de texto en ingles con capacidad conversacional (el tag "conversational" esta presente).
- Razonamiento y respuesta a instrucciones, aunque sin las capas de rechazo habituales.
- Capacidad de mantener conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Capacidades especiales: modelo "uncensored" con refusal removal, orientado a investigacion en seguridad de IA y red-teaming.
- No se declaran capacidades de vision, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, analizando como responde a prompts sensibles y evaluando la eficacia de tecnicas de abliteration. Es adecuado para red-teaming y evaluacion de alineamiento.
- Red-teaming y evaluacion de robustez: util para probar la eficacia de filtros de seguridad externos y comparar respuestas con modelos alineados, gracias a que elimina las respuestas de rechazo internas.
- Experimentacion personal en hardware de consumo: las cuantizaciones de baja precision (IQ1_S de 0.9 GB, Q2_K de 1.4 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso CPU, facilitando la experimentacion sin infraestructura dedicada.
- Ensenanza y cursos: el modelo puede usarse en asignaturas de etica en IA y seguridad para ilustrar el funcionamiento de los mecanismos de rechazo y las tecnicas para eliminarlos, con las debidas advertencias.
- Generacion de texto creativo sin restricciones: para proyectos de escritura donde se requiere un modelo que no aplique filtros de contenido, aunque con la responsabilidad legal y etica que ello implica.
- Desarrollo de pipelines de evaluacion comparativa: permite comparar el rendimiento de un modelo alineado frente a su version abliterated en tareas de generacion de texto, midiendo el impacto de la eliminacion de rechazos en la calidad general.
- Integracion en entornos de investigacion con llama.cpp u Ollama: el formato GGUF facilita el despliegue local en frameworks de inferencia de bajo nivel para experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las cuantizaciones mas bajas (IQ1_S, IQ1_M) ocupan ~0.9 GB y pueden ejecutarse en CPU o GPU con 2 GB de VRAM. Las cuantizaciones medias (Q4_K_M, ~2 GB) requieren aproximadamente 3-4 GB de VRAM. Las cuantizaciones mas altas (Q6_K) requieren ~4-5 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar las cuantizaciones medias y altas. Para cuantizaciones bajas, incluso una GPU integrada o CPU es suficiente.
- Cabe en consumer GPU: si, practicamente en cualquier GPU consumer moderna, dado el reducido tamano del modelo (3B parametros).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Tambien puede usarse con transformers si se dispone de los pesos originales en safetensors (no incluidos en este repo GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por el tamano del modelo se espera una inferencia rapida en GPU consumer (decenas de tokens por segundo en GPUs modernas con cuantizaciones Q4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM3-3B-abliterated-obliteratus-i1-GGUF (este) | 3.075 M | No disponible | Apache 2.0 (base gated) | GGUF en HF | Version abliterated, sin rechazos |
| SmolLM3-3B (original) | 3.000 M | No disponible | Apache 2.0 | HF | Modelo alineado con rechazos |
| Llama-3.2-3B | 3.000 M | 128K (segun documentacion publica) | Llama 3.2 Community License | HF, GGUF | Modelo generalista alineado |
| Qwen2.5-3B | 3.000 M | 32K (segun documentacion publica) | Apache 2.0 | HF, GGUF | Modelo multilingue alineado |

Nota: los datos de contexto de los modelos comparativos se basan en documentacion publica general y no en la informacion proporcionada en esta ficha; se indican como referencia orientativa. El modelo de esta ficha no declara longitud de contexto en la metadata disponible.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los mecanismos de rechazo, lo que implica que puede generar contenido danino, ilegal o eticamente cuestionable sin las salvaguardas habituales. Su uso debe restringirse a investigacion en seguridad, red-teaming y evaluacion.
- El acceso al modelo base original esta restringido (gated) y requiere solicitud manual con justificacion del uso previsto; el uso comercial debe verificarse con el autor original.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero al derivar de un modelo entrenado con datos web, es probable que herede sesgos de genero, raza y otros.
- Riesgo de alucinacion: presente como en cualquier LLM de 3B parametros; la eliminacion de rechazos no reduce la probabilidad de generar informacion falsa.
- Limitaciones de contexto: no se declara la longitud de contexto en la metadata; se recomienda consultar la model card del modelo base.
- Limitaciones de idioma: solo soporta ingles segun la metadata; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene acceso gated y el autor solicita citacion en publicaciones; ademas, el uso de un modelo sin rechazos en produccion puede conllevar riesgos legales y reputacionales.
- Caveat importante para produccion: no se recomienda su uso en aplicaciones de cara al publico sin filtros de seguridad adicionales; la ausencia de rechazos puede provocar respuestas inapropiadas.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ2_XXS) degradan significativamente la calidad; se recomienda Q4_K_M o superior para uso practico.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/SmolLM3-3B-abliterated-obliteratus-i1-GGUF
- Modelo base (richardyoung): https://huggingface.co/richardyoung/SmolLM3-3B-abliterated-obliteratus
- Cuantizaciones estaticas de mradermacher: https://huggingface.co/mradermacher/SmolLM3-3B-abliterated-obliteratus-GGUF
- Pagina de resumen de mradermacher: https://hf.tst.eu/model#SmolLM3-3B-abliterated-obliteratus-i1-GGUF
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil de Hugging Face del autor del modelo base: https://huggingface.co/richardyoung
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
