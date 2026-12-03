# mradermacher/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B es un modelo de traducción automática desarrollado por Tencent, publicado originalmente en el repositorio `tencent/Hy-MT3-30B-A3B`. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parámetros totales, tal y como confirman los pesos en formato safetensors, y con 3B de parámetros activos por token (según indica el sufijo A3B del nombre). Su propósito principal es la traducción multilingüe, tal como refleja su pipeline `translation` y la etiqueta `translation` de la model card.

La ficha que nos ocupa documenta la versión cuantizada en GGUF publicada por el usuario mradermacher, que ofrece el modelo en múltiples niveles de cuantización (desde Q2_K hasta Q8_0) para facilitar su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio tiene un tamaño de 204,7 GB e incluye tanto cuantizaciones estáticas como, en un repositorio separado, cuantizaciones ponderadas con imatrix.

El modelo es relevante porque cubre un rango extremadamente amplio de idiomas (más de 90 códigos ISO en la model card, incluyendo castellano, catalán, gallego y euskera) y porque su naturaleza MoE permite, en teoría, un rendimiento cercano a un modelo denso de 30B con el coste computacional de activar solo una fracción de los parámetros. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parámetros totales | 30.064.725.888 (30B) |
| Parámetros activos | 3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); cuantizaciones imatrix en repositorio separado |
| Idiomas soportados | Más de 90 idiomas, entre ellos: zh, en, es, ca, gl, eu, fr, de, it, pt, ru, ja, ko, ar, hi, tr, vi, th, id, nl, pl, uk, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versión cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts (MoE) de 30B parámetros totales y aproximadamente 3B activos por token, según se deduce del nombre `Hy-MT3-30B-A3B`. La model card del repositorio GGUF no proporciona detalles sobre el número de capas, la configuración de atención, el número de expertos, la función de activación ni la estrategia de enrutamiento. Tampoco se especifican los datos de entrenamiento: número de tokens, composición del corpus, proporción de datos paralelos por par de idiomas, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico para traducción.

La información disponible en esta ficha proviene exclusivamente de la model card del repositorio de cuantizaciones de mradermacher, que no incluye detalles técnicos del entrenamiento ni innovaciones arquitectónicas más allá de la propia naturaleza MoE. No se dispone de información sobre decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, incluyendo pares con lenguas de bajos recursos como camboyano (km), birmano (my), tibetano (bo), mongol (mn), uigur (ug), cantonés (yue), etc.
- Traducción desde y hacia castellano, catalán, gallego y euskera.
- Generación de texto conversacional (la etiqueta `conversational` aparece en los tags del repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión o audio.
- No se dispone de información sobre capacidades de código o matemáticas.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo puede traducir manuales y guías entre los más de 90 idiomas soportados, lo que resulta adecuado para organizaciones que publican contenido en muchos mercados y necesitan consistencia terminológica.
- Localización de interfaces de software: con soporte para lenguas minoritarias (catalán, gallego, euskera, cantonés, tibetano), el modelo permite localizar aplicaciones para comunidades lingüísticas que a menudo quedan fuera de los pipelines comerciales de traducción.
- Traducción de atención al cliente en tiempo real: la naturaleza MoE con 3B parámetros activos reduce el coste computacional por token, lo que facilita desplegar traducción en vivo en chats de soporte con latencia aceptable.
- Procesamiento de corpus multilingües para investigación: investigadores que necesitan alinear o traducir grandes volúmenes de texto entre pares de idiomas poco frecuentes pueden usar las cuantizaciones Q4_K_M o Q5_K_M para ejecutar el modelo en clústeres modestos.
- Traducción de contenido legal o administrativo: para organismos públicos que deben publicar documentos en varias lenguas cooficiales, el modelo ofrece una alternativa autoalojada con licencia Apache 2.0, sin dependencia de APIs externas.
- Generación de subtítulos y transcripciones traducidas: integrado en pipelines de procesamiento de audio (previa transcripción con un modelo ASR), el modelo puede traducir los textos resultantes a múltiples idiomas de destino en una sola pasada.
- Despliegue en hardware de consumo para prototipado: las cuantizaciones Q2_K (11,2 GB) y Q3_K_S (13,2 GB) permiten ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM, lo que facilita pruebas y desarrollo local sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: 11,2 GB
  - Q3_K_S: 13,2 GB
  - Q3_K_M: 14,5 GB
  - Q3_K_L: 15,7 GB
  - IQ4_XS: 16,4 GB
  - Q4_K_S: 17,3 GB
  - Q4_K_M: 18,3 GB
  - Q5_K_S: 20,8 GB
  - Q5_K_M: 21,5 GB
  - Q6_K: 24,8 GB
  - Q8_0: 32,1 GB
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de VRAM, las cuantizaciones Q2_K a Q3_K_S podrían caber en GPUs de consumo como RTX 3060 12 GB, RTX 4070 Ti 16 GB o RTX 4080 16 GB; las cuantizaciones Q4 y superiores requieren GPUs de 24 GB o más (RTX 3090, RTX 4090, A5000) o múltiples GPUs.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K, Q3_K_S y potencialmente Q3_K_M, dependiendo de la VRAM disponible y del contexto utilizado.
- Opciones de despliegue: llama.cpp y cualquier herramienta compatible con GGUF (Ollama, LM Studio, text-generation-webui, koboldcpp). El tag `endpoints_compatible` sugiere compatibilidad con infraestructuras de endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `tencent/Hy-MT3-30B-A3B` es la referencia directa, pero no se han encontrado en la información disponible datos de otros modelos de traducción MoE de características equiparables (parámetros, contexto, licencia) para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo; al ser un modelo de traducción multilingüe, es probable que presente sesgos derivados de la distribución de sus datos de entrenamiento, pero no se han documentado.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de traducción, el riesgo se manifiesta como omisiones, adiciones o reescrituras no fieles al texto original.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide garantizar el rendimiento en documentos largos.
- Limitaciones de idioma: aunque se listan más de 90 idiomas, no se especifica la calidad por par de idiomas; los pares con lenguas de bajos recursos podrían tener un rendimiento inferior.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero esta licencia se aplica al modelo base; las cuantizaciones GGUF heredan la misma licencia según la model card.
- Caveat para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de traducción; para producción se recomienda Q4_K_M o superior. Las cuantizaciones imatrix, disponibles en un repositorio separado, suelen ofrecer mejor calidad a igual tamaño.
- El repositorio tiene un tamaño de 204,7 GB, lo que requiere espacio de almacenamiento considerable si se descargan varias cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Hy-MT3-30B-A3B-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Hy-MT3-30B-A3B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
