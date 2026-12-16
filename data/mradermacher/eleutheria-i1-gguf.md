# mradermacher/Eleutheria-i1-GGUF

## Resumen

Eleutheria-i1-GGUF es la colección de cuantizaciones en formato GGUF del modelo Eleutheria, desarrollado por CVLTAI y cuantizado por mradermacher. Se trata de un modelo multimodal de tipo Mixture of Experts (MoE) con 55.518.065.792 parámetros totales, etiquetado con las claves qwen4, moe, actgra, value-alignment y multimodal, lo que sugiere una arquitectura derivada de la familia Qwen con alineamiento por valores y capacidades de visión.

El modelo base está publicado bajo licencia Apache 2.0 y orientado a conversación en inglés, con soporte declarado para transformers y endpoints compatibles. La relevancia de esta ficha radica en que mradermacher ofrece cuantizaciones ponderadas con imatrix en un rango muy amplio de tamaños, desde 19,9 GB (IQ1_S) hasta 51,1 GB (Q6_K), lo que permite desplegar un modelo de más de 55.000 millones de parámetros en hardware de consumo y en estaciones de trabajo con GPUs de 24-48 GB.

El repositorio ocupa 678,0 GB e incluye 24 variantes de cuantización más el fichero imatrix. Los ficheros mmproj para la parte de visión se distribuyen en el repositorio estático hermano (Eleutheria-GGUF), no en este repositorio de cuantizaciones ponderadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiquetada como qwen4 y actgra; multimodal |
| Parámetros totales | 55.518.065.792 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix); el modelo base en transformers |

## Arquitectura y entrenamiento

La información disponible indica que Eleutheria es un modelo MoE multimodal, con etiquetas que apuntan a una arquitectura de la familia Qwen (qwen4) y a un mecanismo denominado actgra, cuyo significado técnico no se detalla en la model card. La etiqueta value-alignment sugiere que el modelo base ha pasado por un proceso de alineamiento orientado a valores, aunque no se especifican los métodos concretos (RLHF, DPO u otros) ni la composición del dataset de entrenamiento.

No se dispone de datos sobre el número de tokens de entrenamiento, la proporción de datos de código, matemáticas o multilingües, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El repositorio de cuantizaciones no incluye información sobre el proceso de entrenamiento del modelo base; toda esa información residiría en la model card de CVLTAI/Eleutheria, no incluida en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta conversational y el campo language de la model card.
- Capacidades multimodales: el modelo está etiquetado como multimodal y la model card indica explícitamente que es un modelo de visión, con ficheros mmproj disponibles en el repositorio estático.
- Arquitectura MoE, lo que implica que solo una fracción de los parámetros se activa por token, aunque el número de parámetros activos no está disponible.
- Alineamiento por valores (value-alignment) como característica declarada del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal en inglés: el modelo puede procesar imágenes junto con texto gracias a su naturaleza multimodal y a los ficheros mmproj del repositorio estático, lo que permite construir asistentes que respondan preguntas sobre capturas, documentos escaneados o fotografías.
- Análisis de documentos con imágenes: en un pipeline de extracción de información, el modelo puede recibir páginas escaneadas y generar resúmenes o respuestas estructuradas, aprovechando su tamaño de 55.000 millones de parámetros para tareas de comprensión compleja.
- Despliegue en estaciones de trabajo con GPU única: la cuantización i1-Q4_K_M (36,1 GB) permite ejecutar el modelo en GPUs de 48 GB como la RTX A6000 o la L40S, y la i1-IQ3_M (27,8 GB) en GPUs de 32 GB, manteniendo calidad razonable para uso interno.
- Evaluación de alineamiento por valores: dado el etiquetado value-alignment, el modelo es adecuado para experimentos de investigación sobre comportamiento alineado y respuestas seguras en dominios sensibles, comparando variantes de cuantización para medir el impacto de la compresión en la alineación.
- Prototipado con llama.cpp u Ollama: las cuantizaciones i1-Q4_K_S (34,8 GB) e i1-Q4_K_M (36,1 GB) están marcadas como óptimas en relación tamaño/velocidad/calidad, lo que facilita integrar el modelo en aplicaciones locales mediante llama.cpp sin necesidad de infraestructura de servidor.
- Generación de cuantizaciones propias: el fichero imatrix (0,5 GB) incluido en el repositorio permite a investigadores crear sus propias cuantizaciones ponderadas con calibración específica para su dominio, algo útil si se necesita un equilibrio distinto entre tamaño y calidad.
- Investigación sobre eficiencia de cuantización en MoE: el rango de 24 variantes desde IQ1_S hasta Q6_K permite estudiar la degradación de calidad de un MoE multimodal de 55.000 millones de parámetros bajo compresión extrema, un caso de interés para quienes investigan despliegue en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20 GB (i1-IQ1_M, 20,7 GB) y 52 GB (i1-Q6_K, 51,1 GB), según la cuantización elegida. La opción recomendada i1-Q4_K_M ocupa 36,1 GB.
- GPU recomendadas: para las cuantizaciones Q4_K_M y superiores, GPUs de 48 GB o más (RTX A6000, L40S, A100 80 GB, H100). Para i1-IQ3_M (27,8 GB) o i1-IQ3_S (27,6 GB), GPUs de 32 GB como la RTX 5090 o la A6000 con margen ajustado.
- Cabe en GPU de consumo: sí, en configuraciones de 24 GB con cuantizaciones de baja calidad como i1-IQ2_M (24,1 GB) o i1-Q2_K (25,3 GB), aunque la model card advierte de calidad muy baja en esos rangos. En GPUs de 24 GB (RTX 4090, RTX 3090) las opciones prácticas se limitan a IQ2/IQ3 con riesgo de degradación notable.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; también endpoints compatibles según las etiquetas del repositorio. Para la parte de visión es necesario descargar los ficheros mmproj del repositorio estático Eleutheria-GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (MoE multimodal de ~55.000 millones de parámetros) en la información proporcionada. La comparativa con alternativas como Qwen2.5-VL, Llama 3.3 70B o Mixtral 8x7B requeriría datos de benchmarks y especificaciones que no están incluidos en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eleutheria-i1-GGUF | 55.518.065.792 | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el etiquetado value-alignment sugiere un proceso de alineamiento, pero no se detallan sus criterios ni posibles sesgos residuales.
- Riesgo de alucinación: no disponible; no hay evaluaciones publicadas en la información proporcionada.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que impide valorar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base CVLTAI/Eleutheria debe verificarse por si impone condiciones adicionales no reflejadas en este repositorio de cuantizaciones.
- Caveat importante para producción: las cuantizaciones por debajo de Q3 (especialmente IQ1 e IQ2) están marcadas por el autor como de calidad baja o "para desesperados"; no se recomiendan para producción. Las variantes Q4_K_M y superiores son las únicas con calidad razonable según las notas del repositorio.
- Visión: los ficheros mmproj no están en este repositorio, sino en el repositorio estático; un despliegue multimodal incompleto si solo se descarga este repositorio.
- Parámetros activos desconocidos: al ser MoE, el coste real de inferencia depende de los parámetros activos, que no se especifican; las estimaciones de VRAM basadas en el tamaño del fichero son orientativas.
- Fecha de creación del repositorio: 2026-12-13, según los metadatos del Hub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Eleutheria-i1-GGUF
- Modelo base: https://huggingface.co/CVLTAI/Eleutheria
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Eleutheria-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Eleutheria-i1-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
