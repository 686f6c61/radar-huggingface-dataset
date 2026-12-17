# mradermacher/Prentis-EQ-2-abliterated-i1-GGUF

## Resumen

Prentis-EQ-2-abliterated-i1-GGUF es una colección de cuantizaciones GGUF en formato i1 (imatrix) del modelo Prentis-EQ-2-abliterated, publicado por el usuario mradermacher a partir del modelo base de HeXis-YS. El modelo original está orientado a inteligencia emocional y conversación, e incorpora una variante "abliterated" obtenida mediante proyección oblicua (oblique projection) para eliminar la dirección de rechazo, además de capacidades de razonamiento. Según los metadatos del Hub, el modelo tiene 26.895.998.464 parámetros (aproximadamente 26,9 mil millones), lo que lo sitúa en la categoría de modelos de ~27B.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas con imatrix para ejecutar un modelo de ese tamaño en hardware de consumo, con opciones desde IQ1_S (7,8 GB) hasta Q6_K (22,2 GB). El autor indica que se trata de un modelo con capacidad de visión, aunque los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estáticas. La licencia es propietaria ("other"/proprietary), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer; detalles no publicados) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh |
| Licencia | proprietary ("other") |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); repo de 306,6 GB con todos los ficheros |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base. Los metadatos de la model card indican que se trata de un modelo con capacidad de visión (se mencionan ficheros mmproj en el repositorio estático) y que el modelo base es HeXis-YS/Prentis-EQ-2-abliterated. Los tags incluyen "emotional-intelligence", "conversational", "abliterated", "oblique-projection" y "reasoning", lo que sugiere un ajuste orientado a conversación emocional y razonamiento, con una modificación de tipo abliteration mediante proyección oblicua para suprimir la dirección de rechazo del modelo original.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Las cuantizaciones i1 se generan con un fichero imatrix (0,1 GB) que pondera la cuantización por importancia de los tensores.

## Capacidades

- Generación de texto y conversación multi-turno orientada a inteligencia emocional.
- Razonamiento (etiqueta "reasoning" en los metadatos del modelo).
- Capacidad de visión según la model card (ficheros mmproj en el repositorio estático, si existen).
- Soporte multilingüe limitado a inglés y chino (en, zh).
- Comportamiento "abliterated": se ha eliminado la dirección de rechazo, por lo que el modelo tiende a no negarse a peticiones que el modelo original rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Chat de acompañamiento emocional: el modelo está etiquetado como "emotional-intelligence" y "conversational", por lo que puede gestionar conversaciones empáticas multi-turno en inglés o chino; su variante abliterated evita rechazos en temas sensibles, algo relevante en contextos terapéuticos o de apoyo.
- Asistente conversacional sin filtros para investigación: al estar abliterated, es adecuado para estudiar el comportamiento de modelos sin la dirección de rechazo, por ejemplo en experimentos de alineación o evaluación de sesgos.
- Despliegue local en estación de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB) permiten ejecutar un modelo de ~27B en GPUs de 24 GB (RTX 3090/4090) con llama.cpp u Ollama.
- Prototipado de aplicaciones de visión-lenguaje: si se dispone de los ficheros mmproj del repositorio estático, el modelo puede procesar imágenes junto con texto, útil para prototipos de descripción de imágenes o VQA.
- Generación de texto en inglés y chino para contenidos bilingües: el soporte declarado de en y zh permite tareas de traducción o redacción en ambos idiomas, aunque sin garantías de calidad en otros idiomas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 22 cuantizaciones distintas más el fichero imatrix, lo que permite medir el impacto de la cuantización en calidad (perplejidad) y velocidad para un modelo de ~27B.
- Razonamiento asistido en entornos sin conexión: al ser GGUF, puede ejecutarse en máquinas aisladas con llama.cpp, útil para tareas de razonamiento que no pueden enviarse a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, más overhead de contexto y KV cache):
  - IQ1_S: ~7,8 GB; IQ2_M: ~10,5 GB; IQ3_S: ~12,8 GB; Q4_K_M: ~16,9 GB; Q5_K_M: ~19,5 GB; Q6_K: ~22,2 GB.
- GPU recomendadas: para Q4_K_M o Q5_K_M, GPU de 24 GB (RTX 3090, RTX 4090, A5000) o superiores (A100 40/80 GB, H100) para mayor contexto y throughput. Para cuantizaciones IQ2/IQ3, GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti 16 GB) pueden ser suficientes con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3 (con pérdida de calidad).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El tag "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face. vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo tiene ~26,9B parámetros, licencia propietaria y soporte en/zh, pero no se han encontrado en la información disponible alternativas comparables con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prentis-EQ-2-abliterated-i1-GGUF | ~26,9B | no disponible | proprietary | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propietaria ("other"/proprietary): el uso comercial requiere revisar los términos del modelo base HeXis-YS/Prentis-EQ-2-abliterated; no se garantiza uso comercial libre.
- Al ser una variante abliterated, el modelo puede producir contenido que el modelo original rechazaría; esto implica riesgos de seguridad y de cumplimiento en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como modelo conversacional de ~27B, es esperable un riesgo no despreciable de alucinación, especialmente en cuantizaciones muy bajas (IQ1/IQ2).
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: la longitud de contexto no está disponible, por lo que no se puede planificar su uso en tareas de contexto largo.
- Las cuantizaciones IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M y Q2_K_S tienen calidad muy reducida según las notas del propio autor ("for the desperate", "very low quality"); no son recomendables para producción.
- El repositorio ocupa 306,6 GB en total; descargar todas las cuantizaciones no es práctico y conviene seleccionar solo la variante necesaria.
- Los ficheros mmproj (visión) no están en este repositorio, sino en el de cuantizaciones estáticas; si no existen allí, la capacidad de visión no estará disponible.
- No hay información sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Prentis-EQ-2-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/HeXis-YS/Prentis-EQ-2-abliterated
- Repositorio de cuantizaciones estáticas (incluye mmproj si existe): https://huggingface.co/mradermacher/Prentis-EQ-2-abliterated-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Prentis-EQ-2-abliterated-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
