# mradermacher/Inkling-2-Mini-ROGUE-i1-GGUF

## Resumen

Inkling-2-Mini-ROGUE-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo carsenk/Inkling-2-Mini-ROGUE, un modelo de lenguaje conversacional de tipo mixture-of-experts (MoE) con aproximadamente 26.070 millones de parámetros totales. El modelo base se presenta como una variante "abliterated" (con los mecanismos de rechazo eliminados) orientada a conversación, y el repositorio de cuantizaciones emplea la técnica i1 (imatrix) de mradermacher para producir ficheros de menor tamaño que los cuantizados estáticos convencionales.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de ~26B en hardware de consumo mediante cuantizaciones que van desde 8,7 GB (i1-IQ1_S) hasta 23,6 GB (i1-Q6_K), con la opción intermedia i1-Q4_K_M de 17,6 GB marcada por el autor como "fast, recommended". El repositorio incluye además un fichero imatrix (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

La información disponible sobre el modelo base es limitada: no se detallan la longitud de contexto, el número de parámetros activos ni los datos de entrenamiento. La model card del cuantizador indica que se trata de un modelo de visión (los ficheros mmproj, si existen, residen en el repositorio estático), aunque no se aportan detalles adicionales sobre dicha capacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), según tags del repositorio; detalles no disponibles |
| Parámetros totales | 26.070.385.152 (~26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, además de fichero imatrix |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |
| Tamaño del repositorio | 311,6 GB |
| Descargas | 5.461 |
| Fecha de creación | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini-ROGUE se etiqueta como mixture-of-experts con 26.070 millones de parámetros totales. No se dispone de información sobre el número de expertos, la proporción de parámetros activos por token, la dimensión oculta ni el número de capas. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El calificativo "abliterated" y la etiqueta "rogue" indican que el modelo base ha sido sometido a un proceso de eliminación de direcciones de rechazo (abliteration), lo que reduce la probabilidad de respuestas negativas ante peticiones sensibles. Esta modificación afecta al comportamiento conversacional y a los mecanismos de seguridad originales del modelo del que deriva. El repositorio de cuantizaciones no documenta qué modelo subyacente sirvió de base a Inkling-2-Mini, ni la innovación técnica concreta del entrenamiento.

La cuantización i1 de mradermacher emplea ficheros imatrix (importance matrix) para ponderar la cuantización según la relevancia de cada tensor, lo que en la práctica permite conservar mayor calidad que las cuantizaciones estáticas de tamaño equivalente. El autor incluye el fichero imatrix en el repositorio para que terceros puedan reproducir o generar sus propias variantes.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Capacidad de visión declarada en la model card del cuantizador (los ficheros mmproj, si existen, se alojan en el repositorio estático).
- Comportamiento "abliterated": menor tasa de rechazos ante peticiones que el modelo original rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un MoE de ~26B en estación de trabajo: con la cuantización i1-Q4_K_M (17,6 GB) el modelo cabe en una GPU de 24 GB (RTX 4090) o en dos GPU de 12 GB, permitiendo conversación local sin dependencia de API.
- Prototipado de asistentes conversacionales sin filtros de rechazo: la variante abliterated resulta adecuada para investigación sobre comportamiento de modelos y para entornos controlados donde se necesita estudiar respuestas sin sesgo de negativa.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantización más el fichero imatrix, lo que permite medir el impacto de la compresión (de 8,7 a 23,6 GB) sobre la perplejidad y la calidad de salida en una misma tarea.
- Generación de cuantizaciones propias: el fichero imatrix incluido (0,2 GB) permite a otros desarrolladores producir variantes adaptadas a su hardware con llama.cpp.
- Experimentación con modelos MoE en investigación: al ser un MoE de 26B con licencia Apache 2.0, sirve para estudiar el comportamiento de mezclas de expertos en tareas de conversación sin restricciones de licencia comercial.
- Integración en pipelines de inferencia con llama.cpp u Ollama: el formato GGUF y la compatibilidad declarada con endpoints permiten desplegar el modelo en servidores locales con API compatible con OpenAI.
- Análisis de imágenes en flujos conversacionales: si se confirma la capacidad de visión mediante los ficheros mmproj del repositorio estático, podría emplearse para descripción de imágenes o respuesta a preguntas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización:
  - i1-IQ1_S: 8,7 GB (calidad muy degradada, "for the desperate").
  - i1-IQ2_M: 10,8 GB.
  - i1-IQ3_S: 12,7 GB (el autor indica que supera a Q3_K*).
  - i1-IQ4_XS: 14,5 GB.
  - i1-Q4_K_M: 17,6 GB (recomendada por el autor).
  - i1-Q5_K_M: 20,0 GB.
  - i1-Q6_K: 23,6 GB (prácticamente equivalente a Q6_K estático).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q6_K; RTX 3090 (24 GB) equivalente; A100/H100 para despliegues de mayor concurrencia; configuraciones multi-GPU para las variantes de mayor tamaño.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB (con IQ2/IQ3) hasta una RTX 4090 de 24 GB (con Q4_K_M o Q6_K).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-ROGUE-i1-GGUF | ~26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Abliterated, conversacional, inglés |
| Modelo base carsenk/Inkling-2-Mini-ROGUE | ~26,07 B (MoE) | no disponible | Apache 2.0 | safetensors | Sin cuantizar; origen de esta ficha |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la información proporcionada |

## Limitaciones y advertencias

- La información sobre el modelo base es muy escasa: no se documentan contexto, parámetros activos, dataset ni proceso de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- El proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inseguro sin las salvaguardas del modelo original. No es recomendable para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual.
- El modelo está etiquetado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Las cuantizaciones de menor tamaño (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; el autor desaconseja explícitamente las variantes IQ1 salvo como último recurso.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción y el contexto de despliegue.
- No se dispone de información sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad.
- El repositorio ocupa 311,6 GB; la descarga selectiva de una sola cuantización es imprescindible.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/Inkling-2-Mini-ROGUE-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Inkling-2-Mini-ROGUE-GGUF
- Modelo base: https://huggingface.co/carsenk/Inkling-2-Mini-ROGUE
- Página de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-ROGUE-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
