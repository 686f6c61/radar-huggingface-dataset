# mradermacher/KAT-Dev-GGUF

## Resumen

KAT-Dev es un modelo de lenguaje de 32.762 millones de parámetros (aproximadamente 32,8 mil millones) desarrollado por Kwaipilot. Se distribuye originalmente bajo una licencia propia denominada kwaipilot-license. La versión aquí descrita es una cuantización GGUF realizada por mradermacher, un conocido publicador de cuantizaciones en Hugging Face, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo está orientado a tareas conversacionales y multilingües, según las etiquetas de su model card. La cuantización de mradermacher ofrece un abanico de variantes que van desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB), lo que facilita el despliegue en distintos perfiles de VRAM. El repositorio completo ocupa 224 GB e incluye todos los archivos de cuantización publicados.

Esta ficha se centra en la versión GGUF cuantizada, ya que la información disponible proviene fundamentalmente de la model card de mradermacher y de los metadatos del repositorio. Los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original no están incluidos en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 32.762.123.264 (≈32,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); disponibles también cuantizaciones ponderadas/imatrix en repositorio separado |
| Idiomas soportados | multilingüe (sin lista específica) |
| Licencia | kwaipilot-license (la model card declara apache-2.0 en el campo license, pero también license_name: kwaipilot-license) |
| Formato de pesos | GGUF (cuantizado); el modelo base original en safetensors |
| Tamaño del repositorio | 224,0 GB |
| Descargas | 808 |
| Likes | 8 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original Kwaipilot/KAT-Dev en la documentación proporcionada. Los metadatos indican que se trata de un modelo de tipo transformer compatible con la librería transformers, con un total de 32.762.123.264 parámetros. No se especifica si emplea mezcla de expertos (MoE), atención lineal, SSM ni ninguna otra innovación arquitectónica.

Tampoco se detallan los datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La model card de la cuantización se limita a describir el proceso de conversión a GGUF y las variantes disponibles, sin aportar información sobre el entrenamiento del modelo base. Cualquier dato adicional sobre el entrenamiento debe consultarse en la model card original de Kwaipilot/KAT-Dev, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational", lo que indica que está ajustado para mantener diálogos multi-turno.
- Soporte multilingüe: la etiqueta "multilingual" sugiere capacidad para varios idiomas, aunque no se especifica la lista concreta ni el nivel de competencia por idioma.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Ejecución local mediante GGUF: al estar cuantizado en formato GGUF, puede ejecutarse con llama.cpp, Ollama y otras herramientas compatibles, lo que facilita su uso en entornos sin GPU de datacenter.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modos de pensamiento explícitos.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede desplegarse en servidores propios mediante llama.cpp u Ollama con la cuantización Q4_K_M (19,9 GB), ofreciendo un asistente multilingüe sin dependencia de APIs externas. Es adecuado por su naturaleza conversacional y su tamaño manejable en GPUs de gama alta de consumo.
- Procesamiento de texto multilingüe por lotes: gracias a su etiqueta multilingüe, puede emplearse para tareas de traducción, resumen o clasificación de documentos en varios idiomas, ejecutándose en local con cuantizaciones Q5_K_M o Q6_K para preservar calidad.
- Prototipado e investigación: investigadores que necesiten evaluar el comportamiento de un modelo de 32,8 B pueden usar las cuantizaciones Q3_K_M o IQ4_XS (16-18 GB) para experimentar en una única GPU de 24 GB, reduciendo costes frente al modelo completo en fp16.
- Generación de contenido asistida en estaciones de trabajo: con la variante Q8_0 (34,9 GB) en una GPU de 48 GB o en configuraciones multi-GPU, el modelo puede emplearse para redacción y edición de textos con la máxima calidad que permite la cuantización.
- Integración en pipelines compatibles con endpoints: la etiqueta endpoints_compatible permite desplegarlo detrás de servidores de inferencia que expongan la API estándar, facilitando su incorporación en aplicaciones existentes que ya consumen modelos de Hugging Face.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantización, lo que permite a equipos de ingeniería medir el compromiso entre tamaño, velocidad y calidad para su caso concreto antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: 12,4 GB
  - Q3_K_S: 14,5 GB
  - Q3_K_M: 16,1 GB
  - Q3_K_L: 17,4 GB
  - IQ4_XS: 18,0 GB
  - Q4_K_S: 18,9 GB
  - Q4_K_M: 19,9 GB
  - Q5_K_S: 22,7 GB
  - Q5_K_M: 23,3 GB
  - Q6_K: 27,0 GB
  - Q8_0: 34,9 GB
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, las cuantizaciones Q4 caben en GPUs de 24 GB (RTX 3090, RTX 4090, A10G); Q6_K requiere 32 GB o más (A100 40 GB, RTX A6000); Q8_0 requiere 40-48 GB (A100 40 GB ajustado, A6000 48 GB, L40S).
- Cabe en GPU de consumo: sí, las variantes Q2_K a Q4_K_M caben en GPUs de 16-24 GB; Q5 requiere 24 GB con margen ajustado.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. También se menciona compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de la misma categoría (32-33 B parámetros, licencia propia, multilingüe) en la documentación proporcionada para establecer una comparativa rigurosa con datos verificables. La model card no incluye referencias a modelos alternativos ni resultados comparativos.

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| KAT-Dev (este) | 32,8 B | no disponible | kwaipilot-license | sí (mradermacher) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia ambigua: la model card declara simultáneamente `license: apache-2.0` y `license_name: kwaipilot-license`. Antes de usar el modelo en producción comercial es imprescindible verificar los términos reales de la licencia kwaipilot-license en el repositorio original, ya que la declaración de apache-2.0 puede ser un error de metadatos.
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado con datos web, es probable que herede sesgos presentes en esos datos, pero no hay confirmación oficial.
- Riesgo de alucinación: no cuantificado en la documentación; como todo modelo generativo, puede producir información falsa con apariencia de veracidad.
- Limitaciones de contexto e idioma: se desconoce la longitud máxima de contexto y la lista concreta de idiomas soportados; la etiqueta "multilingual" es genérica y no garantiza un rendimiento uniforme en todos los idiomas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El repositorio completo ocupa 224 GB, lo que exige espacio de almacenamiento considerable si se descargan todas las variantes.
- No hay información sobre el proceso de alineación (RLHF/DPO) del modelo base, por lo que se desconoce su comportamiento en temas sensibles.
- La fecha de actualización del repositorio (2026-12-06) es posterior a la de creación (2025-09-16); conviene verificar que los archivos no hayan cambiado respecto a la versión evaluada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/KAT-Dev-GGUF
- Modelo base original: https://huggingface.co/Kwaipilot/KAT-Dev
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/KAT-Dev-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#KAT-Dev-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
