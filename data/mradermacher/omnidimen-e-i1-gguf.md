# mradermacher/OmniDimen-e-i1-GGUF

## Resumen

OmniDimen-e-i1-GGUF es una colección de cuantizaciones GGUF, generadas con imatrix, del modelo multimodal OmniDimen-e desarrollado por el colectivo OmniDimen. El trabajo de cuantización corre a cargo de mradermacher, un conocido publicador de cuantizaciones para llama.cpp que mantiene un catálogo extenso de modelos en Hugging Face. El modelo base es un transformer denso de aproximadamente 26.900 millones de parámetros (26,9 B) con capacidades de visión, según indica la model card al referirse a él como "vision model" y a la existencia de ficheros mmproj en el repositorio estático.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware de consumo mediante cuantizaciones que van desde 7,8 GB (IQ1_S) hasta 22,2 GB (Q6_K). Las cuantizaciones i1 (imatrix) suelen ofrecer mejor calidad que las estáticas equivalentes en tamaño, lo que hace especialmente atractivas las variantes IQ3 e IQ4 para equipos con 16-24 GB de VRAM. El modelo base está publicado bajo licencia MIT, lo que facilita su uso comercial sin restricciones adicionales.

El repositorio tiene 6.920 descargas y solo 1 like, lo que sugiere un modelo de nicho o reciente. La fecha de creación indicada (2026-12-04) es anómala y probablemente errónea en los metadatos, por lo que no debe tomarse como referencia temporal fiable. Los idiomas declarados en la model card son chino (zh) e inglés (en), sin que se indique soporte explícito de castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), según model card; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Chino (zh) e inglés (en) según model card; castellano no declarado |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); pesos originales del modelo base presumiblemente en safetensors |
| Tamano del repo | 305,8 GB (incluye todas las cuantizaciones) |
| Modelo base | OmniDimen/OmniDimen-e |
| Vision | Sí (mmproj en repositorio estático) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base OmniDimen-e más allá de que se trata de un transformer multimodal con capacidad de visión. No se especifican el número de capas, la dimensionalidad del hidden state, el mecanismo de atención (full, sliding window, linear), ni la composición del dataset de entrenamiento. Tampoco se indica si se aplicaron técnicas de alineación como RLHF, DPO o SFT, ni el número de tokens de entrenamiento.

Lo que sí se conoce es el proceso de cuantización: mradermacher ha generado cuantizaciones i1 (imatrix) utilizando un fichero imatrix propio (0,1 GB) que permite ponderar la importancia de cada tensor durante la cuantización, mejorando la calidad respecto a cuantizaciones estáticas del mismo tamaño. La model card menciona que las cuantizaciones estáticas están disponibles en un repositorio separado (mradermacher/OmniDimen-e-GGUF) y que los ficheros mmproj para la torre de visión se encuentran en ese repositorio estático, no en el de cuantizaciones i1.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está ajustado para diálogo multi-turno.
- Procesamiento de imágenes: la model card lo describe explícitamente como "vision model", con ficheros mmproj para la torre visual.
- Multilingüismo limitado: chino e inglés declarados; no se confirma castellano.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Asistente conversacional multimodal en local: con la cuantización Q4_K_M (16,8 GB) el modelo cabe en una GPU de 24 GB y puede gestionar diálogos multi-turno con entrada de imágenes, útil para prototipos de asistentes personales sin dependencia de la nube.
- Análisis de documentos con imágenes: al combinar visión y texto, puede emplearse para extraer información de capturas, diagramas o formularios escaneados en flujos de automatización documental.
- Despliegue en entornos con requisitos de soberanía del dato: al ser MIT y ejecutable con llama.cpp, permite inferencia completamente offline en infraestructura propia, adecuado para sectores regulados.
- Investigación en cuantización: el repositorio ofrece 23 variantes de cuantización con imatrix, lo que lo convierte en un banco de pruebas para estudiar el impacto del nivel de cuantización en tareas multimodales.
- Chat bilingüe chino-inglés: para equipos que trabajan con documentación en ambos idiomas, el modelo declara soporte nativo de estas dos lenguas.
- Evaluación de modelos multimodales de 27 B: como baseline en comparativas de eficiencia entre cuantizaciones i1 y estáticas, gracias a la disponibilidad de ambas familias en repositorios separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (solo pesos, sin overhead de contexto):
  - IQ1_S (7,8 GB): cabe en GPU de 8-10 GB.
  - IQ2_M (10,5 GB): cabe en GPU de 12 GB.
  - IQ3_M (12,9 GB): cabe en GPU de 16 GB.
  - IQ4_XS (15,4 GB) / Q4_K_M (16,8 GB): requieren 20-24 GB.
  - Q5_K_M (19,4 GB): requiere 24 GB con margen ajustado.
  - Q6_K (22,2 GB): requiere 24 GB o más; en GPUs de 24 GB puede necesitar offloading parcial.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y superiores; RTX 4080 / 4070 Ti Super (16 GB) para IQ3; RTX 3060 12 GB para IQ2; A100 40/80 GB o H100 para FP16 sin cuantizar (≈54 GB solo pesos).
- Cabe en GPU de consumo: sí, desde 8 GB (IQ1_S) hasta 24 GB (Q6_K).
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con la API de llama.cpp. Para la torre de visión es necesario descargar el mmproj del repositorio estático.
- Latencia y throughput: no disponibles. Como referencia orientativa para un modelo denso de 27 B en Q4_K_M sobre RTX 4090, cabría esperar decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniDimen-e (este) | 26,9 B | No disponible | Sí | MIT | GGUF i1 y estático |
| Gemma 3 27B | 27 B | 128K (según Google) | Sí | Gemma license | GGUF, safetensors |
| Qwen2.5-VL 32B | 32 B | 128K (según Qwen) | Sí | Apache 2.0 | GGUF, safetensors |
| InternVL 2.5 26B | 26 B | No disponible | Sí | MIT (según variante) | safetensors, GGUF |

La comparativa se ofrece como referencia de categoría (modelos multimodales densos de 26-32 B); no se dispone de datos de rendimiento del modelo OmniDimen-e que permitan una comparación cuantitativa. Los datos de los modelos alternativos provienen de sus respectivas documentaciones públicas y pueden variar según la versión.

## Limitaciones y advertencias

- Información muy escasa: la model card del repositorio de cuantización no describe el modelo base, su entrenamiento ni sus capacidades; se desconoce el contexto máximo, el comportamiento en tareas de razonamiento y la calidad real.
- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano no está verificado y podría ser deficiente.
- Riesgo de alucinación: no cuantificado por el autor; como en cualquier LLM, debe validarse en producción.
- Sesgos: no documentados; el dataset de entrenamiento es desconocido.
- Cuantizaciones extremas: las variantes IQ1 e IQ2 degradan notablemente la calidad (la propia model card advierte "for the desperate" en IQ1_S); no se recomiendan para producción.
- Visión: los ficheros mmproj no están en este repositorio i1, sino en el estático; hay que descargarlos por separado para usar la torre visual.
- Licencia MIT: permisiva para uso comercial, pero al ser una cuantización de un modelo base ajeno, conviene verificar la licencia del modelo original OmniDimen/OmniDimen-e (declarada MIT en los metadatos).
- Fecha de creación anómala (2026): los metadatos temporales no son fiables.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/OmniDimen-e-i1-GGUF
- Repositorio de cuantizaciones estáticas y mmproj: https://huggingface.co/mradermacher/OmniDimen-e-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e
- Página de descargas del cuantizador: https://hf.tst.eu/model#OmniDimen-e-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
