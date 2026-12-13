# florentin-one/Bienenelfe-1.1-GGUF

## Resumen

Bienenelfe 1.1 GGUF es la colección de cuantizaciones en formato GGUF del modelo Bienenelfe 1.1, un modelo de razonamiento de arquitectura mixture-of-experts (MoE) desarrollado por Aleph Alpha y orientado a los idiomas alemán e inglés. Este repositorio, publicado por el usuario florentin-one, no contiene pesos originales sino conversiones optimizadas para su ejecución con llama.cpp, lo que permite desplegar el modelo en hardware con memoria limitada.

El modelo subyacente cuenta con aproximadamente 75.100 millones de parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos grandes que requieren cuantización agresiva para caber en GPUs de consumo o en configuraciones multi-GPU. La licencia Apache 2.0 del modelo base facilita su uso comercial, y el soporte bilingüe alemán-inglés lo hace especialmente relevante para aplicaciones en el mercado germanoparlante.

La relevancia de este repositorio radica en que ofrece múltiples niveles de cuantización (desde Q8_0 hasta GSQ-RCO de 1,75 bpw) con métricas de degradación de calidad publicadas, lo que permite a los desarrolladores elegir el equilibrio adecuado entre precisión y requisitos de memoria. No obstante, en el momento de la publicación, llama.cpp todavía no soporta el modelo de forma nativa y requiere compilar desde una pull request específica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parámetros totales | 75.112.665.344 (aproximadamente 75,1 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, GSQ-RCO 2.25 bpw, GSQ-RCO 2.00 bpw, GSQ-RCO 1.75 bpw |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Bienenelfe 1.1 emplea una arquitectura mixture-of-experts (MoE), según se indica en la model card del repositorio. Esto implica que, aunque el total de parámetros asciende a unos 75.100 millones, solo una fracción de ellos se activa por token durante la inferencia, lo que reduce el coste computacional en comparación con un modelo denso del mismo tamaño. No se dispone de información detallada sobre el número de expertos, la proporción de parámetros activos ni la composición exacta del dataset de entrenamiento en la información proporcionada.

Tampoco se especifican en los datos disponibles los detalles sobre el proceso de alineación (RLHF, DPO u otras técnicas), el número de tokens de entrenamiento ni innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal. La model card original de Aleph Alpha (enlazada desde este repositorio) es la fuente recomendada para obtener esa información, pero su contenido no se ha incluido en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento en alemán e inglés, según la orientación del modelo base.
- Razonamiento multi-paso, dado que el modelo se describe como "reasoning model" en la model card.
- Ejecución local mediante llama.cpp, lo que permite integración en entornos sin conexión o con requisitos de privacidad.
- Soporte de cuantizaciones de muy bajo bitrate (hasta 1,75 bpw) para despliegue en hardware restringido.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible" en el Hub).
- No se dispone de información sobre soporte de tool calling, function calling, visión, audio ni otras capacidades especiales en la información proporcionada.

## Casos de uso

- Asistencia conversacional en alemán para atención al cliente: el modelo puede mantener diálogos multi-turno en alemán, aprovechando su entrenamiento bilingüe para empresas del mercado DACH que necesiten procesar consultas en ese idioma sin depender de APIs externas.
- Generación de documentación técnica bilingüe: útil para equipos que redactan en alemán e inglés y necesitan borradores coherentes en ambos idiomas, ejecutando el modelo en local con la cuantización Q4_K_M para un equilibrio razonable entre calidad y memoria.
- Razonamiento sobre textos legales o administrativos en alemán: la naturaleza de "reasoning model" del modelo base lo hace adecuado para tareas de análisis y resumen de documentos extensos, aunque la longitud de contexto no está confirmada.
- Despliegue en entornos con requisitos de soberanía de datos: al poder ejecutarse con llama.cpp en infraestructura propia, encaja en organizaciones que no pueden enviar datos a servicios en la nube, especialmente en sectores regulados europeos.
- Prototipado e investigación en NLP alemán: investigadores que necesiten un modelo MoE de gran tamaño en formato GGUF para experimentos de cuantización o evaluación comparativa pueden usar las distintas variantes publicadas.
- Integración en pipelines de generación aumentada por recuperación (RAG) para corpus en alemán: el modelo puede generar respuestas a partir de contextos recuperados, aunque se debe validar su ventana de contexto real antes de production.

## Benchmarks y rendimiento

La model card del repositorio incluye una tabla de calidad relativa por cuantización, comparando cada variante con el modelo original Bienenelfe 1.1 en las métricas "Overall (EN)" y "Overall (DE)". La puntuación de referencia del modelo original es 73,2 en "Overall". Las diferencias publicadas son las siguientes:

| Cuantización | Delta Overall (respecto al original) |
|---|---|
| Q8_0 | −0,3 |
| Q6_K | +0,3 |
| Q5_K_M | +0,1 |
| Q4_K_M | −0,7 |
| Q4_0 | −0,2 |
| IQ4_XS | −0,4 |
| Q3_K_M | −1,2 |
| GSQ-RCO 2.25 bpw | −2,6 |
| GSQ-RCO 2.00 bpw | no disponible en el fragmento |
| GSQ-RCO 1.75 bpw | no disponible en el fragmento |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada: con 75.100 millones de parámetros, una cuantización Q4_K_M requiere aproximadamente 40-45 GB de memoria, mientras que Q8_0 supera los 75 GB. Las variantes GSQ-RCO de 1,75-2,25 bpw reducen el requisito a unos 18-25 GB, a costa de una degradación de calidad de hasta 2,6 puntos.
- GPU recomendadas: para Q8_0 se necesitan múltiples A100 80GB o H100; para Q4_K_M es viable en una A100 80GB o en configuraciones multi-GPU de consumo (por ejemplo, dos RTX 4090 de 24 GB).
- GPU de consumo: las cuantizaciones de 1,75-2,25 bpw podrían caber en una única RTX 4090 (24 GB), aunque con pérdida de calidad notable. El autor desaconseja explícitamente la ejecución solo en CPU.
- Opciones de despliegue: llama.cpp (llama-server), con la advertencia de que se requiere compilar desde la pull request ggml-org/llama.cpp#32891 hasta que se fusione. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente en los datos proporcionados para establecer una comparativa rigurosa con modelos alternativos de la misma categoría (MoE bilingüe alemán-inglés de gran tamaño). Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Bienenelfe 1.1 | ~75,1 mil millones (MoE) | no disponible | Apache 2.0 | Sí (este repositorio) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El soporte de llama.cpp para este modelo aún no está fusionado en la rama principal; es necesario compilar desde la pull request indicada, lo que añade fricción al despliegue.
- La ejecución solo en CPU está desaconsejada por el propio autor, lo que limita su uso a entornos con GPU.
- Las cuantizaciones de bajo bitrate (Q3_K_M y GSQ-RCO) presentan degradaciones de calidad medibles (hasta −2,6 puntos en la métrica Overall), que pueden afectar a tareas de razonamiento complejo.
- El modelo solo soporta alemán e inglés; no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones específicas de contexto en la documentación proporcionada.
- Aunque la licencia es Apache 2.0, se recomienda revisar la model card del modelo base para condiciones adicionales de uso responsable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/florentin-one/Bienenelfe-1.1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Blog de Aleph Alpha: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32891
