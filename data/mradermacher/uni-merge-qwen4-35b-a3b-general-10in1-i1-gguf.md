# mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1 es un modelo MoE disperso de 35B de parámetros (A3B indica aproximadamente 3B activos) desarrollado por inclusionAI, fruto de un proceso de fusión de modelos (model merging) sobre la familia Qwen4. La versión aquí documentada es la cuantización GGUF con imatrix (calibración ponderada) realizada por mradermacher, orientada a inferencia local con llama.cpp, Ollama y derivados.

El modelo se presenta como multimodal (etiquetas vlm, multimodal, video), con capacidades declaradas de codificación, matemáticas, razonamiento, uso de herramientas, agentes y seguridad. La etiqueta "General-10in1" sugiere la combinación de diez dominios o checkpoints en un único conjunto de pesos mediante técnicas de fusion identificadas como uni-merge y calibflow.

Es relevante porque combina un tamaño de activación reducido (3B activos) con un contexto de pesos completos que, en el Hub, suma 56.376.690.560 parámetros, lo que permite desplegar un MoE de gran capacidad en hardware de consumo con cuantizaciones Q4_K_S de unos 35,3 GB. Los datos disponibles no detallan la arquitectura interna ni los datasets de entrenamiento, por lo que esta ficha marca explícitamente esos apartados como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso (sparse MoE) de la familia Qwen4, con fusión de modelos; detalles internos no disponibles |
| Parámetros totales | 56.376.690.560 según metadatos del Hub; el nombre comercial indica 35B |
| Parámetros activos | Aproximadamente 3B (indicado en el nombre 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF i1 con imatrix: Q2_K, IQ3_M, Q4_K_S, entre otras; la model card cita además Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_M, IQ1_S, IQ2_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q2_K_S |
| Idiomas soportados | Inglés, chino y multilingüe (según etiquetas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); repositorio base en transformers/safetensors |
| Modelo base | inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 |
| Tamaño del repositorio | 181,6 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura declarada es un MoE disperso de la familia Qwen4 con aproximadamente 35B de parámetros totales y unos 3B activos por token. El sufijo "General-10in1" y las etiquetas "uni-merge", "calibflow" y "model-merging" indican que los pesos resultan de la fusión de diez modelos o dominios especializados, presumiblemente cubriendo general, código, matemáticas, razonamiento, agentes, GUI, uso de herramientas, seguridad y vídeo, según las etiquetas del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o refuerzo por verificación. Tampoco se detalla si la fusión emplea merging de parámetros en espacio de pesos, task arithmetic o interpolación de expertos, ni si hay innovaciones de atención o decodificación especulativa. El único dato técnico adicional es que la cuantización GGUF se ha realizado con fichero imatrix (calibración ponderada por importancia de tensores) para preservar calidad en compresiones agresivas.

## Capacidades

- Generación de texto conversacional y razonamiento general.
- Codificación de software, apoyada por etiquetas de coding y agent.
- Resolución de problemas matemáticos.
- Capacidades multimodales declaradas (vlm, multimodal), incluyendo posible entrada de vídeo, aunque no se especifican modalidades exactas ni resolución de imagen.
- Uso de herramientas y function calling, con etiquetas de tool-use y agent.
- Operación en entornos GUI y agentes de escritorio, según las etiquetas gui y agent.
- Capacidades de seguridad, según la etiqueta security.
- Multilingüe, con énfasis documentado en inglés y chino.
- Punto de entrada compatible con endpoints (endpoints_compatible) y flujo conversacional.

## Casos de uso

- Asistencia en programación y revisión de código: un MoE de 35B totales con 3B activos puede integrarse como copilot local en IDEs o pipelines de CI mediante una cuantización Q4_K_S de 35,3 GB, manteniendo inferencia razonablemente rápida por el bajo número de parámetros activos.
- Agentes autónomos con tool calling: las etiquetas agent y tool-use indican soporte para orquestar llamadas a funciones, navegación en entornos GUI y tareas multi-paso, útil para automatización de escritorio y RPA.
- Atención al cliente multilingüe: cubre inglés y chino con etiqueta de multilingüe, adecuado para soporte en mercados internacionales, aunque el contexto máximo no está documentado.
- Análisis multimodal y revisión de vídeo en local: al estar etiquetado como vlm y video, sirve para revisión de clips, resumen de vídeo o análisis de capturas en despliegues sin conexión, usando los ficheros mmproj del repositorio estático.
- Fusión integrada de tareas técnicas: al ser un modelo general fusionado desde diez dominios, permite un único checkpoint para prototipos de matemáticas, código y razonamiento sin cambiar de modelo, simplificando despliegues.
- Despliegue en equipos de desarrollador con VRAM moderada: la variante i1-Q4_K_S (35,3 GB) o i1-IQ3_M (28,2 GB) permite ejecutar un MoE de 35B en estaciones con GPU de 24-48 GB o en configuraciones CPU+GPU con llama.cpp u Ollama.
- Evaluación de técnicas de model merging: útil para investigadores que estudian calibflow y uni-merge, comparando las cuantizaciones i1 frente a las estáticas del repositorio paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no aporta cifras de MMLU, HumanEval, GSM8K, EvalPlus ni comparativas cuantitativas.

## Requisitos de hardware

- La cuantización más ligera listada, i1-Q2_K, ocupa 25,7 GB; la i1-IQ3_M, 28,2 GB; la i1-Q4_K_S, 35,3 GB. El fichero imatrix ocupa 0,5 GB y no es necesario en inferencia.
- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más overhead de contexto; con Q4_K_S se necesita alrededor de 36-40 GB de VRAM combinada para contexto corto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 48 GB para las cuantizaciones Q4/Q5; para IQ3_M podría funcionar en configuraciones de 32 GB como RTX 5090 o A6000 con offloading.
- Cabe en consumer GPU: la i1-Q2_K (25,7 GB) puede ejecutarse en GPUs de 24-32 GB con offloading parcial de capas a CPU; en una RTX 4090 de 24 GB requiere cargar parte del modelo en RAM.
- Despliegue: llama.cpp, Ollama y derivados basados en GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con servidores tipo API.
- Latencia y throughput: no disponibles en la información proporcionada. Se espera que el número reducido de parámetros activos (unos 3B) favorezca el rendimiento por token frente a un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (i1 GGUF) | 35B (A3B), 56.376.690.560 según Hub | No disponible | Apache-2.0 | GGUF imatrix | No disponible |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 (base) | 35B (A3B) | No disponible | Apache-2.0 | Transformers/safetensors | No disponible |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF (cuantizaciones estáticas) | 35B (A3B) | No disponible | Apache-2.0 | GGUF estático | No disponible |
| Otros modelos MoE de ~30-40B de la familia Qwen | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

Únicamente se dispone de la comparativa entre la versión i1 (imatrix) y la versión estática del mismo modelo; no hay datos públicos para comparar con alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado, como es habitual en modelos sin benchmarks publicados.
- Limitación de contexto: la longitud máxima de contexto no está especificada, lo que impide garantizar tareas de contexto largo.
- Idiomas: el soporte se declara multilingüe con foco en inglés y chino; el rendimiento en castellano no está documentado.
- La fusión de diez dominios puede provocar interferencias entre especialidades y degradar tareas muy específicas frente a modelos especializados.
- Las cuantizaciones Q2_K e IQ1/IQ2 reducen notablemente la calidad; se recomienda Q4_K_S o superior para uso serio.
- Licencia Apache-2.0, permisiva para uso comercial con atribución; sin embargo, algunos modelos derivados emparentados con Qwen pueden arrastrar condiciones adicionales no documentadas aquí.
- El repositorio ocupa 181,6 GB; conviene descargar solo el fichero GGUF requerido.
- Modelo creado y actualizado el 2026-12-29, con 0 descargas en el momento de la consulta y sin validación comunitaria extensa; no está listado como pipeline estándar en el Hub.
- La versión de pesos completos (56,4B) difiere del nombre comercial (35B-A3B); es necesario verificar con cuidado el tamaño real antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF
- Página de índice de modelo (mradermacher): https://hf.tst.eu/model#Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF
- Referencia de artículo: arxiv:2612.38977 (citado en las etiquetas del repositorio)
- Fichero imatrix: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF/resolve/main/Uni-Merge-Qwen4-35B-A3B-General-10in1.imatrix.gguf
- Cuantización i1-Q2_K: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF/resolve/main/Uni-Merge-Qwen4-35B-A3B-General-10in1.i1-Q2_K.gguf
- Cuantización i1-IQ3_M: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF/resolve/main/Uni-Merge-Qwen4-35B-A3B-General-10in1.i1-IQ3_M.gguf
- Cuantización i1-Q4_K_S: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF/resolve/main/Uni-Merge-Qwen4-35B-A3B-General-10in1.i1-Q4_K_S.gguf
- Guía general de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
