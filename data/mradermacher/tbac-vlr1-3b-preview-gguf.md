# mradermacher/TBAC-VLR1-3B-preview-GGUF

## Resumen

TBAC-VLR1-3B-preview es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,1 mil millones) desarrollado por TencentBAC bajo licencia Apache 2.0. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que facilita su ejecución en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF. La model card del repositorio cuantizado no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base.

El modelo está etiquetado como "conversational" y soporta únicamente inglés según los metadatos del Hub. Su relevancia práctica radica en que permite desplegar un modelo de 3B con cuantizaciones desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), lo que lo hace viable en GPU de consumo y CPU. La versión cuantizada fue creada el 25 de abril de 2025 y actualizada el 1 de enero de 2027.

El repositorio GGUF incluye doce variantes de cuantización estática (Q2_K a f16), y mradermacher ofrece además cuantizaciones con imatrix en un repositorio separado. No se dispone de información detallada sobre el contexto máximo, los datos de entrenamiento ni los benchmarks del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer conversacional según metadatos) |
| Parámetros totales | 3.085.938.688 (aproximadamente 3,1B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes imatrix en repositorio i1-GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en formato Transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base TencentBAC/TBAC-VLR1-3B-preview. Los metadatos indican que es un modelo conversacional de aproximadamente 3,1B de parámetros y que la versión cuantizada se ha convertido desde el formato de Transformers a GGUF (convert_type: hf). No se indica que sea un modelo MoE, híbrido ni SSM.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La cuantización aplicada por mradermacher es estática (quantize_version: 2), con cuantizaciones ponderadas/imatrix disponibles en el repositorio i1-GGUF.

## Capacidades

- Generación de texto en inglés con orientación conversacional, según la etiqueta "conversational" del Hub.
- Compatible con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, audio, tool calling, función calling ni agentes en la información disponible.
- No se documenta modo de pensamiento ni etiquetas think.
- Capacidades multilingües: únicamente inglés según los metadatos.

## Casos de uso

- Chat conversacional local en inglés: el modelo puede ejecutarse en un portátil o equipo de sobremesa con GPU de consumo gracias a las cuantizaciones de 1,9 a 2,3 GB (Q4_K_S, Q4_K_M, Q5_K_M), lo que permite prototipar asistentes conversacionales sin depender de la nube.
- Despliegue en entornos con recursos limitados: la variante Q2_K de 1,4 GB o Q3_K_S de 1,6 GB permite ejecutar el modelo en CPU o en GPUs con poca VRAM, útil para pruebas en contenedores o dispositivos embebidos.
- Integración en pipelines con llama.cpp: al estar en formato GGUF, puede cargarse directamente con llama.cpp, Ollama o servidores compatibles para tareas de generación de texto en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes y un repositorio adicional con imatrix, lo que permite medir el impacto de la cuantización en calidad y velocidad en un mismo modelo.
- Prototipado de aplicaciones conversacionales en inglés: la etiqueta "conversational" y la compatibilidad con endpoints permiten usar el modelo como backend de chat en pruebas de concepto.
- Investigación sobre cuantización GGUF: el conjunto de cuantizaciones estáticas e imatrix sirve como material para estudiar el compromiso entre tamaño, perplejidad y rendimiento en modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB con Q2_K, 1,9 a 2,0 GB con Q4_K_S/Q4_K_M, 2,3 GB con Q5_K_M, 2,6 GB con Q6_K, 3,4 GB con Q8_0 y 6,3 GB con f16 (según los tamaños de archivo publicados).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores con las cuantizaciones Q4 a Q8.
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 4 GB o más de VRAM usando cuantizaciones Q4 o inferiores; las variantes Q8_0 y f16 requieren más VRAM.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base es compatible con Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible realizar una comparativa cuantitativa fiable con alternativas de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TBAC-VLR1-3B-preview (GGUF) | 3,1B | no disponible | Apache 2.0 | Hugging Face (GGUF e imatrix) |
| Alternativas de 3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos del Hub; no se documenta soporte multilingüe.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni calidad de las respuestas conversacionales.
- No se documenta la longitud de contexto máxima, lo que impide planificar aplicaciones que requieran ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una versión "preview" de TencentBAC, por lo que su estabilidad y soporte no están garantizados.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad; la model card recomienda Q4_K_S y Q4_K_M como opciones rápidas y Q6_K/Q8_0 para mayor calidad.
- El repositorio tiene 199 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se dispone de información sobre tool calling, agentes ni capacidades de razonamiento estructurado, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TBAC-VLR1-3B-preview-GGUF
- Modelo base: https://huggingface.co/TencentBAC/TBAC-VLR1-3B-preview
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/TBAC-VLR1-3B-preview-i1-GGUF
- Página de descarga del modelo: https://hf.tst.eu/model#TBAC-VLR1-3B-preview-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
