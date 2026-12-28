# issyisc/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf

## Resumen

OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf es una cuantizacion GGUF publicada por el usuario issyisc sobre el modelo base huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated, que a su vez deriva de la familia GPT-OSS de OpenAI de 20.000 millones de parametros con arquitectura MoE (24 expertos). El modelo original esta disenado para generacion de texto, razonamiento y programacion con una ventana de contexto de 128.000 tokens, y la variante abliterada elimina mecanismos de rechazo del modelo original.

La relevancia de esta ficha radica en que combina tres capas de modificacion: la abliteracion heredada del modelo de Huihui (que anula la alineacion de seguridad), los datasets de calibracion Imatrix propios de DavidAU (NEO, Horror, NEOCODE y variantes DI/Tri-Matrix) y una cuantizacion GGUF orientada a inferencia local. El resultado es un modelo sin censura pensado para ejecucion en llama.cpp con cuantizaciones IQ4_NL, Q5_1 y Q8_0.

Conviene senalar que el repositorio no esta atribuido al autor original de los quants descritos en la model card (DavidAU) y que el ID de Hugging Face corresponde a issyisc, con 0 descargas y 0 likes en el momento de la consulta. El tamano del repositorio (289,8 GB) indica que se alojan multiples variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 24 expertos; familia GPT-OSS de OpenAI |
| Parametros totales | 20.000 millones (segun nombre del modelo); recuento de parametros sin verificar en el repo |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (segun tags de la model card) |
| Tipos de cuantizacion | IQ4_NL, Q5_1, Q8_0 (con variantes DI-Matrix y TRI-Matrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 289,8 GB con multiples ficheros) |

## Arquitectura y entrenamiento

El modelo base es GPT-OSS 20B de OpenAI, una arquitectura de mezcla de expertos con 24 expertos que se distribuye originalmente en formato MXFP4 y esta disenada para razonamiento con modo de pensamiento (etiquetas think) y generacion de codigo. Sobre esta base, huihui-ai aplica una tecnica de abliteracion en BF16 que sustrae la direccion de rechazo del modelo para eliminar negativas y restricciones de contenido, y DavidAU aplica posteriormente un proceso de cuantizacion con datasets de calibracion Imatrix propios (NEO, Horror, NEOCODE) para mitigar la perdida de calidad de las cuantizaciones bajas.

Las variantes se nombran como DI-Matrix (dos datasets Imatrix aplicados) y TRI-Matrix (Neo, NEOCODE y Horror aplicados simultaneamente), con el tensor de salida cuantizado de forma independiente en IQ4_NL, Q5_1 o BF16 segun la variante. La model card indica que los cuants Q5_1 son mas estables en algunos casos, mientras que IQ4_NL puede ser mas creativo e impredecible. No se especifican detalles sobre tokens de entrenamiento, composicion del dataset original ni si hubo RLHF o DPO en el modelo GPT-OSS base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento (etiquetas think) y cadena de pensamiento estilo R1/DeepSeek, segun tags de la model card.
- Generacion de codigo y tareas de programacion.
- Resolucion de problemas, rompecabezas y lluvia de ideas.
- Ventana de contexto de 128.000 tokens.
- Modelo abliterado y sin censura, sin rechazos por contenido sensible.
- Ajustes de cuantizacion orientados a preservar capacidad creativa y general.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion local sin filtros de seguridad: el modelo puede ejecutarse via llama.cpp u Ollama en estaciones de trabajo con GPU de consumo, generando codigo en ingles sin restricciones de contenido. Es adecuado por su especializacion en codigo y su ventana de 128.000 tokens.
- Generacion creativa sin restricciones editoriales: para escritura de ficcion, guiones o contenido adulto donde los modelos alineados rechazan peticiones. La abliteracion elimina refusals, aunque a costa de mayor imprevisibilidad.
- Investigacion sobre la ablacion de seguridad: util como sujeto de estudio para medir el impacto de eliminar direcciones de rechazo en modelos MoE de 20B, comparando con el GPT-OSS original y la variante no abliterada.
- Red-team y evaluacion de riesgos: escenario controlado para identificar comportamientos problematicos de modelos sin alineacion antes de desplegar sistemas en produccion.
- Generacion de codigo en pipelines offline (CI/CD locales): dado el formato GGUF, puede integrarse con llama.cpp en entornos sin acceso a API y con 128.000 tokens de contexto para revisar repositorios completos.
- Razonamiento multi-paso en tareas de analisis y brainstorming: el modo think permite cadenas de razonamiento para descomponer problemas complejos, aunque la calidad puede degradarse por la abliteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona velocidades de "80+ T/S" (tokens por segundo) para el modelo de 20B MoE, pero no especifica GPU, cuantizacion concreta ni entorno de medida, por lo que no se reporta como cifra verificable.

## Requisitos de hardware

- VRAM estimada: no se han publicado cifras concretas por cuantizacion en la informacion disponible. Para un MoE de 20B, las cuantizaciones IQ4_NL y Q5_1 caben en el rango de 12-16 GB de VRAM y Q8_0 en torno a 22-24 GB, pero estos valores son estimaciones orientativas, no datos del autor.
- GPU recomendadas: no especificadas en la model card. Por tamano, una RTX 3090 o RTX 4090 (24 GB) es suficiente para Q8_0 con llama.cpp; A100 o H100 son sobredimensionadas pero validas para mayor throughput.
- Cabe en GPU de consumo: previsiblemente en RTX 4080/4090 con IQ4_NL o Q5_1; la model card no confirma configuraciones especificas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio y otros runtimes compatibles con GGUF. La model card indica "endpoints_compatible" en tags.
- Latencia y throughput: "80+ T/S" reportado por DavidAU en la model card, sin especificar hardware.
- Nota: el repositorio aloja multiples ficheros GGUF (289,8 GB en total), por lo que hay que descargar solo la variante deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (issyisc GGUF) | 20B MoE | 128k | Apache 2.0 | Hugging Face |
| DavidAU/Openai_gpt-oss-20b-NEO-GGUF (no abliterado) | 20B MoE | 128k | Apache 2.0 | Hugging Face |
| DavidAU/Openai_gpt-oss-120b-NEO-Imatrix-GGUF | 120B MoE | 128k | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated (base sin cuantizar) | 20B MoE | 128k | Apache 2.0 | Hugging Face |

No hay datos de benchmarks comparativos en la informacion disponible. La diferencia clave frente al modelo no abliterado es la ausencia de refusals y el consiguiente riesgo de mayor variabilidad de calidad.

## Limitaciones y advertencias

- Riesgo legal y reputacional: es un modelo sin censura y abliterado; los contenidos generados pueden incluir material dañino o ilicito. No es apto para aplicaciones de cara al publico sin filtros externos.
- Calidad degradada: la model card advierte de que el modelo puede ser "rough around the edges" por efecto de la abliteracion, con mayor variabilidad y creatividad impredecible.
- Sesgos: no documentados, pero la abliteracion elimina salvaguardas y puede amplificar sesgos o comportamientos problematicos.
- Idiomas: solo ingles segun el campo language; el rendimiento en castellano no es fiable.
- Alucinacion: no se reportan metricas; los modelos no alineados suelen alucinar con mayor frecuencia y sin autocorreccion.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base (GPT-OSS de OpenAI) y sus derivaciones cumplan con dicha licencia.
- Exactitud de la variante: el ID del repo (issyisc) no coincide con el autor mencionado en la model card (DavidAU); conviene verificar los ficheros y hashes antes de confiar en la procedencia.
- Recuento de parametros sin verificar y ausencia de datos de benchmarks, throughput real y requisitos de memoria verificados.

## Enlaces

- Hugging Face: https://huggingface.co/issyisc/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf
- Modelo base abliterado (Huihui): https://huggingface.co/huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated
- Variante no abliterada de DavidAU: https://huggingface.co/DavidAU/Openai_gpt-oss-20b-NEO-GGUF
- Variante 120B de DavidAU: https://huggingface.co/DavidAU/Openai_gpt-oss-120b-NEO-Imatrix-GGUF
- Version HERETIC uncensored: https://huggingface.co/DavidAU/OpenAi-GPT-oss-20b-HERETIC-uncensored-NEO-Imatrix-gguf
- Version 36B BrainStorm20x: https://huggingface.co/DavidAU/OpenAi-GPT-oss-36B-BrainStorm20x-uncensored-gguf
- Repositorio y colecciones de DavidAU: https://huggingface.co/DavidAU
