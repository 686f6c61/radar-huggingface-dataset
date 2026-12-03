# mradermacher/Qwen3-4B-Outlaws-heretic-i1-GGUF

## Resumen

Qwen3-4B-Outlaws-heretic-i1-GGUF es una colección de cuantizaciones GGUF, generadas con el método imatrix de mradermacher, del modelo aminroumiany/Qwen3-4B-Outlaws-heretic. Este modelo base es a su vez una variante "abliterated" o "decensored" del Qwen3-4B de Alibaba, es decir, un ajuste que elimina total o parcialmente los mecanismos de rechazo y alineación de seguridad del modelo original. El resultado es un modelo de 4.022 millones de parámetros orientado a generación conversacional sin filtros.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de cuantización (no un modelo entrenado desde cero) cuyo valor está en ofrecer 26 variantes GGUF con distintos compromisos de tamaño, velocidad y calidad, desde 1,2 GB hasta 3,4 GB. Por otro lado, ilustra una práctica habitual en la comunidad open source: tomar un modelo base de calidad contrastada y aplicar técnicas de abliteration para eliminar restricciones de contenido.

El modelo hereda la arquitectura y el contexto del Qwen3-4B original, pero la información proporcionada no detalla la longitud de contexto ni los datos de entrenamiento del ajuste heretic. La licencia declarada es Apache 2.0, remitiendo a la licencia del Qwen3-4B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; detalles no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es un conjunto de cuantizaciones del checkpoint aminroumiany/Qwen3-4B-Outlaws-heretic, que a su vez deriva del Qwen3-4B. La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only denso de 4.022 millones de parámetros; la información proporcionada no especifica número de capas, dimensión oculta, cabezas de atención ni longitud de contexto.

El proceso de cuantización utiliza el método imatrix (importance matrix) de mradermacher, que calcula una matriz de importancia a partir de datos de calibración para preservar mejor los pesos relevantes en cuantizaciones agresivas. Se ofrecen tanto cuantizaciones i1 (con imatrix) como el fichero imatrix.gguf para que el usuario genere sus propias cuantizaciones. El ajuste "heretic" del modelo base aplica técnicas de abliteration (abliterated/decensored) para eliminar la negativa del modelo a responder a ciertos contenidos; la información disponible no detalla el dataset ni el procedimiento exacto de ese ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen3-4B.
- Respuestas sin los mecanismos de rechazo típicos de modelos alineados (abliterated/decensored).
- Razonamiento y generación de código, en la medida en que el Qwen3-4B base los soporta.
- Soporte de cuantizaciones desde 1,2 GB hasta 3,4 GB, lo que permite ejecución en CPU y GPU de gama baja.
- Capacidad multilingüe limitada: la model card declara únicamente inglés (en), aunque el Qwen3 base es multilingüe; no hay confirmación de que el ajuste heretic preserve otros idiomas.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Experimentación con modelos sin filtros: investigadores que estudian el efecto de la abliteration sobre el comportamiento del modelo pueden comparar esta variante con el Qwen3-4B original usando las mismas cuantizaciones.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas que los modelos alineados rechazan, ejecutando la cuantización i1-Q4_K_M (2,6 GB) en una GPU de consumo.
- Prototipado local en portátiles: la cuantización i1-IQ2_M (1,6 GB) permite cargar el modelo en equipos con poca VRAM o incluso en CPU vía llama.cpp, útil para pruebas rápidas de prompts.
- Evaluación de robustez y red teaming: equipos de seguridad pueden usar el modelo para generar contenido adversario y probar sus propios filtros o clasificadores.
- Investigación sobre sesgos y alineación: al carecer de rechazos, el modelo expone de forma más directa los sesgos aprendidos del corpus de entrenamiento, lo que facilita su análisis.
- Despliegue en pipelines de generación de texto en inglés con requisitos de latencia baja: la cuantización i1-Q4_K_S (2,5 GB) ofrece un equilibrio razonable tamaño/calidad para servicios de generación de texto simples.
- Fine-tuning posterior sobre la variante sin cuantizar: el modelo base aminroumiany/Qwen3-4B-Outlaws-heretic puede servir como punto de partida para ajustes específicos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y el ajuste heretic no documenta evaluaciones de calidad tras la abliteration.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para i1-IQ2_M (1,6 GB de pesos), 3-3,5 GB para i1-Q4_K_M (2,6 GB) y 4-4,5 GB para i1-Q6_K (3,4 GB), añadiendo margen para el contexto KV.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para las cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde IQ2 hasta Q6_K en tarjetas con 4-6 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la cuantización y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Outlaws-heretic-i1-GGUF (este) | 4.022 M | no disponible | apache-2.0 | GGUF (24 cuantizaciones) | Variante abliterated cuantizada con imatrix |
| Qwen3-4B (original) | 4.022 M | no disponible en esta ficha | apache-2.0 | safetensors, GGUF | Modelo alineado de referencia; rechaza contenido restringido |
| mradermacher/Qwen3-4B-Outlaws-heretic-GGUF | 4.022 M | no disponible | apache-2.0 | GGUF (cuantizaciones estáticas) | Misma base, cuantizaciones estáticas en lugar de imatrix |
| aminroumiany/Qwen3-4B-Outlaws-heretic | 4.022 M | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar del que deriva este repositorio |

## Limitaciones y advertencias

- Modelo abliterated/decensored: no aplica los filtros de seguridad del Qwen3-4B original y puede generar contenido dañino, ofensivo o ilegal. No es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación: la abliteration puede degradar la coherencia y la fidelidad factual respecto al modelo original; no hay evaluaciones publicadas que cuantifiquen esta degradación.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: la longitud de contexto no está documentada en la información disponible; no debe asumirse la del Qwen3-4B sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado y de cumplir la normativa aplicable.
- Cuantizaciones muy agresivas (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte "very low quality" en Q2_K_S y recomienda IQ3_XXS frente a Q2_K.
- El repositorio ocupa 48 GB por incluir todas las variantes; conviene descargar solo la cuantización necesaria.
- Sin datos de benchmarks ni de evaluación de seguridad: no hay evidencia publicada sobre su comportamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3-4B-Outlaws-heretic-i1-GGUF
- Modelo base: https://huggingface.co/aminroumiany/Qwen3-4B-Outlaws-heretic
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3-4B-Outlaws-heretic-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3-4B-Outlaws-heretic-i1-GGUF
- Licencia del Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
