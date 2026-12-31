# mradermacher/Smaug-gemma-4-12B-it-faithful-i1-GGUF

## Resumen
Smaug-gemma-4-12B-it-faithful-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo abacusai/Smaug-gemma-4-12B-it-faithful, un modelo de lenguaje de tipo Gemma 4 afinado para tareas de resumen con foco en fidelidad y reducción de alucinaciones. El modelo base cuenta con 11.907.350.576 parámetros en pesos completos y está orientado a un pipeline de summarization, con especial énfasis en mantener la información fiel a la fuente citada, como evidencian las etiquetas faithfulness, hallucination y dial.

Esta variante i1 emplea cuantización ponderada con matriz de importancia (imatrix), lo que permite obtener archivos GGUF desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB) manteniendo una calidad razonable en rangos de compresión agresivos. El repositorio tiene un tamaño total de 121,9 GB, lo que refleja la acumulación de todos los niveles de cuantización disponibles en un solo endpoint. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés (en).

Es relevante ahora porque ofrece una vía de despliegue local de un modelo de 12B especializado en summarization fiel, con opciones que caben en GPUs de consumo (a partir de 4-7 GB en cuantizaciones bajas) y con soporte para flujos conversacionales y de resumen en entornos con requisitos de privacidad o sin conexión a servicios en la nube. La model card indica además que el modelo es de visión, por lo que pueden existir archivos mmproj en el repositorio estático asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo se etiqueta como gemma4; la arquitectura base de Gemma no se detalla en la model card de la cuantización) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix ponderada: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | EN (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización i1 con imatrix); pesos originales en formato transformers en el modelo base |

## Arquitectura y entrenamiento
La model card de esta cuantización no describe en detalle la arquitectura del modelo base. La información disponible indica que se trata de una variante de la familia Gemma 4 (tag gemma4) con 11.907.350.576 parámetros totales, afinada para tareas de summarization y evaluada con métricas de fidelidad y detección de alucinaciones (tags faithfulness, hallucination y dial). El pipeline declarado en el Hub es summarization.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF, DPO u otras técnicas de alineación en la información proporcionada. Las etiquetas de la model card indican que el modelo es conversacional y base para tareas de resumen con énfasis en fidelidad, pero no se detallan innovaciones técnicas como decodificación especulativa, atención lineal u otras. La cuantización i1 se realizó con matriz de importancia (imatrix) sobre los pesos del modelo base convertidos al formato GGUF.

## Capacidades
- Resumen fiel de documentos: la etiqueta summarization y el nombre "faithful" indican que el modelo está optimizado para resumir manteniendo la información del texto original sin añadir contenido no presente en la fuente.
- Mitigación de alucinaciones: las etiquetas faithfulness, hallucination y dial sugieren un entrenamiento orientado a reducir contenido inventado en tareas de resumen.
- Razónamiento conversacional: la etiqueta conversational indica soporte para conversaciones de múltiples turnos.
- Capacidad de visión: la model card indica explícitamente "This is a vision model", y los archivos mmproj estarían en el repositorio estático asociado (mradermacher/Smaug-gemma-4-12B-it-faithful-GGUF).
- Multilingüe: limitado únicamente al inglés (en) según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think), audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso
- Resumen de informes técnicos y documentación corporativa: el modelo puede recibir un documento extenso y generar un resumen que mantenga fidelidad al contenido original, gracias a su entrenamiento específico en faithfulness y reducción de alucinaciones, lo que reduce el riesgo de errores en resúmenes que luego alimenten decisiones operativas.
- Verificación de contenido en flujos de trabajo legales o de compliance: el énfasis en no inventar información lo hace adecuado para resumir contratos, normativas o expedientes donde cualquier contenido fabricado puede tener consecuencias, aunque la salida debe revisarse por un humano.
- Atención al cliente automatizada: la etiqueta conversational indica que el modelo puede gestionar conversaciones multi-turno; se usaría en un flujo de soporte para resumir el historial del cliente y proponer respuestas fieles a las políticas almacenadas en la base de conocimiento.
- Integración en pipelines de procesamiento de documentos: el formato GGUF permite ejecutar el modelo con llama.cpp u Ollama en servidores locales o en edge, integrándolo en un pipeline que extraiga texto (PDF, HTML) y genere resúmenes sin enviar datos sensibles a la nube.
- Despliegue en entornos con restricciones de privacidad: al ofrecer cuantizaciones desde 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K), permite ejecutar el modelo en hardware local, lo que es útil en sectores sanitarios, financieros o gubernamentales que no pueden usar APIs externas.
- Generación de resúmenes de reuniones o transcripciones: el modelo puede condensar transcripciones largas en puntos clave manteniendo trazabilidad con la fuente, aprovechando su orientación a fidelidad para evitar atribuir afirmaciones que no se hicieron.
- Resumen de artículos científicos o noticias técnicas: el modelo puede condensar textos largos en inglés para alimentar boletines internos o sistemas de recomendación, con la ventaja de ser desplegable sobre GPUs de consumo.
- Pipeline de evaluación de fidelidad: dado que la model card etiqueta el modelo con dial y faithfulness, puede usarse como referencia para comparar resúmenes generados por otros sistemas y detectar divergencias respecto al texto fuente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según tamaño de la cuantización GGUF):
  - IQ1_S (3,1 GB) → ~4 GB de VRAM
  - IQ2_M (4,5 GB) → ~5-6 GB de VRAM
  - Q4_K_S (7,1 GB) / Q4_K_M (7,5 GB) → ~8-9 GB de VRAM
  - Q5_K_M (8,6 GB) → ~9-10 GB de VRAM
  - Q6_K (9,9 GB) → ~11-12 GB de VRAM
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4/Q5; RTX 4080/4090 para Q6_K y contexto largo; A100/H100 solo si se requiere alto throughput o contexto muy grande.
- Cabe en GPU de consumo: sí. Con IQ1/IQ2 en GPUs de 4-6 GB (GTX 1660, RTX 3050); con Q4_K_M en RTX 3060/4060 de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se recomienda vLLM o TGI para esta variante GGUF concreta; para esos motores habría que usar los pesos del modelo base en formato transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-12B-it-faithful-i1-GGUF (este) | 11,9 B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| abacusai/Smaug-gemma-4-12B-it-faithful (modelo base) | 11,9 B | No disponible | Sin benchmarks en la información | Apache 2.0 | Pesos transformers en Hugging Face |
| mradermacher/Smaug-gemma-4-12B-it-faithful-GGUF (cuantizaciones estáticas) | 11,9 B | No disponible | Sin benchmarks | Apache 2.0 | GGUF estáticos en Hugging Face |
| Otros modelos de 12B orientados a summarization | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de otras familias (Mistral 7B/12B, Llama 3 8B, Qwen 2.5 14B) no se incluye porque no hay datos de benchmarks del modelo proporcionado para realizar una comparación rigurosa; cualquier tabla con esas cifras sería inventada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse con un dataset mayoritariamente en inglés, es esperable un sesgo lingüístico hacia esa lengua y una menor calidad en otros idiomas, pero no se documenta explícitamente.
- Riesgo de alucinación: aunque el modelo se presenta como "faithful" y con etiqueta hallucination, ningún modelo elimina el riesgo de alucinación; en producción debe validarse el resumen contra la fuente o con revisión humana, especialmente en dominios con consecuencias legales o médicas.
- Limitaciones de contexto: la longitud de contexto no está disponible; no se debe asumir una ventana superior a la documentada en el modelo base sin verificarla antes de procesar documentos largos.
- Idioma: el modelo solo declara inglés; su rendimiento en castellano no está garantizado y probablemente sea inferior, por lo que no debería desplegarse en flujos en castellano sin evaluación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, deben respetarse las condiciones del modelo base abacusai/Smaug-gemma-4-12B-it-faithful, que también declara Apache 2.0 en esta ficha.
- Caveats para producción: las cuantizaciones IQ1/IQ2 tienen calidad notablemente reducida y la model card las etiqueta como "for the desperate" / "mostly desperate" / "very low quality"; para producción se recomienda Q4_K_M o superior. Los archivos mmproj (componente de visión) están en el repositorio estático asociado, no en este repositorio i1, por lo que un despliegue multimodal requiere descargarlos de allí.
- Tamaño del repositorio: 121,9 GB en total; el usuario debe descargar solo los archivos necesarios y no clonar el repositorio completo.

## Enlaces
- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Smaug-gemma-4-12B-it-faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Smaug-gemma-4-12B-it-faithful-GGUF
- Página de modelo y lista de descargas: https://hf.tst.eu/model#Smaug-gemma-4-12B-it-faithful-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
