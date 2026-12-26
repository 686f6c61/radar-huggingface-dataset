# mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF

## Resumen

Qwen3.5-2B-Uncensored-i1-GGUF es una cuantización en formato GGUF, generada por mradermacher mediante quantizaciones ponderadas con imatrix, del modelo hletrd/Qwen3.5-2B-Uncensored. Este modelo base pertenece a la familia Qwen3.5 y ha sido modificado para eliminar los mecanismos de rechazo (abliterated/uncensored), de modo que responde a solicitudes que el modelo original filtraría. Con 1.942.653.248 parámetros totales, está pensado para ejecutarse en hardware de consumo.

El repositorio ofrece más de veinte variantes de cuantización, desde IQ1_S (~0,9 GB) hasta Q6_K (~1,7 GB), lo que permite desplegar el modelo en desde un portátil hasta una GPU de gama media. La model card indica que se trata de un modelo de visión (existen ficheros mmproj en el repositorio de cuantizaciones estáticas) y que es compatible con endpoints de vLLM. La licencia Apache 2.0 facilita el uso comercial, aunque el proceso de abliteración introduce riesgos que conviene evaluar antes de llevar el modelo a producción.

Su relevancia actual radica en que ofrece una alternativa de 2B parámetros con capacidades conversacionales y de visión, cuantizada para correr en entornos locales con poca VRAM, y sin las restricciones de contenido del modelo original. Es una opción práctica para prototipado, investigación sobre alineamiento y despliegue en dispositivos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), no se detalla en la información disponible |
| Parámetros totales | 1.942.653.248 (~1,94B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (también disponibilidad de imatrix) |
| Idiomas soportados | Inglés (según metadatos `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es hletrd/Qwen3.5-2B-Uncensored, derivado de la familia Qwen3.5 de 2B parámetros. Se trata de un transformer denso de 1,94B parámetros. El proceso de abliteración (eliminación de la dirección de rechazo en los pesos) se aplicó sobre el modelo original para permitir respuestas sin los filtros de seguridad habituales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF/DPO en el modelo base.

Esta release concreta es una cuantización de terceros: mradermacher aplicó cuantizaciones ponderadas con imatrix (etiquetadas como i1) sobre los pesos del modelo base. El uso de imatrix busca mejorar la calidad de las cuantizaciones de baja precisión respecto a cuantizaciones estáticas. La model card menciona que existen ficheros mmproj en el repositorio de cuantizaciones estáticas para el soporte de visión, lo que confirma que el modelo base tiene capacidades multimodales (entrada de imagen junto con texto), aunque no se detallan los detalles del adaptador visual.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Capacidades de visión: la model card indica que es un modelo de visión y que los ficheros mmproj están en el repositorio de cuantizaciones estáticas.
- Modo de razonamiento: la familia Qwen3.5 suele incluir etiquetas think para modos de razonamiento, aunque no se confirma en la información disponible.
- Compatibilidad con vLLM y endpoints compatibles con la API de OpenAI (etiqueta `endpoints_compatible`).
- Respuestas sin filtros de contenido debido a la abliteración (comportamiento sin rechazo).
- No se confirma soporte de tool calling ni de function calling en la información disponible.
- No se confirma soporte multilingüe más allá del inglés.

## Casos de uso

- Prototipado local en portátiles o equipos con poca VRAM: con cuantizaciones Q4_K_M (~1,4 GB) o IQ4_XS (~1,3 GB) el modelo cabe en GPUs de gama baja o incluso en CPU, permitiendo iterar sobre prompts y flujos conversacionales sin coste de API.
- Investigación sobre alineamiento y seguridad: el modelo abliterated sirve como referencia para estudiar el efecto de la eliminación de la dirección de rechazo, comparando respuestas con y sin abliteración sobre el mismo conjunto de prompts.
- Asistentes conversacionales locales sin restricciones: para aplicaciones donde se necesita un asistente que no rechace solicitudes legítimas pero sensibles (por ejemplo, guiones creativos con temáticas adultas o contenido de ficción), el modelo responde sin los filtros del original.
- Análisis de imágenes en entornos con recursos limitados: el soporte de visión (vía mmproj) permite describir o clasificar imágenes en local, aunque la calidad será inferior a modelos más grandes.
- Generación de texto en pipelines de agentes con requisitos de privacidad: al ejecutarse en local, los datos no salen del entorno, lo que resulta adecuado para datos sensibles o entornos sin conexión.
- Evaluación comparativa de cuantizaciones: el repositorio incluye más de veinte variantes, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantización en calidad y velocidad en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas similares para este modelo ni para su base.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1 GB y ~2 GB según la cuantización elegida (IQ1_S ~0,9 GB hasta Q6_K ~1,7 GB), más overhead de contexto y del adaptador de visión (mmproj).
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4060, RTX 4090), así como GPUs de datacenter (A100, H100) si se busca alto throughput.
- Cabe en GPU de consumo: sí, prácticamente en cualquier GPU moderna de 4 GB o más; también es viable en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte de GGUF), y servidores compatibles con endpoints de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo de ~2B en cuantización Q4, el throughput típico en GPU de consumo suele medirse en decenas de tokens por segundo, pero no hay datos oficiales para este release.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-i1-GGUF (este) | ~1,94B | No disponible | Apache 2.0 | Hugging Face (GGUF) | Cuantizado por mradermacher, abliterated, visión |
| hletrd/Qwen3.5-2B-Uncensored (base) | ~1,94B | No disponible | Apache 2.0 | Hugging Face (safetensors) | Modelo base sin cuantizar |
| Qwen3.5-2B (original, si existe) | ~2B | No disponible | Apache 2.0 | Hugging Face | Modelo con filtros de seguridad; datos no disponibles en esta búsqueda |
| Gemma 3 2B (referencia de tamaño similar) | ~2B | 32k (según datos públicos) | Gemma Terms | Hugging Face | No comparable directamente por licencia y disponibilidad de abliteration; datos de la búsqueda no disponibles |

No se dispone de comparativas de rendimiento (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o potencialmente dañino sin advertencias. No es adecuado para aplicaciones orientadas al público general sin una capa de moderación.
- Riesgo de alucinación: al ser un modelo de ~2B parámetros, su fiabilidad factual es limitada; con cuantizaciones muy bajas (IQ1, IQ2) la calidad degrada notablemente.
- Idioma: solo se confirma inglés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto: no disponible en la información; conviene verificar la configuración del modelo base antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la abliteración pueden acarrear responsabilidades legales según el caso de uso; conviene revisar la licencia del modelo original de Qwen3.5.
- La model card advierte de que las cuantizaciones más pequeñas (IQ1_S, IQ2_XXS) son de calidad muy baja y solo recomendables en situaciones de extrema restricción de recursos.
- El soporte de visión requiere descargar los ficheros mmproj del repositorio de cuantizaciones estáticas, no del repositorio i1; es un paso adicional que puede pasarse por alto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-GGUF
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#Qwen3.5-2B-Uncensored-i1-GGUF
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
