# mradermacher/vega-prelude-1.1-GGUF

## Resumen

Vega-prelude-1.1 es un modelo de lenguaje de aproximadamente 752 millones de parámetros desarrollado por aiqlick-ab, especializado en el ámbito de recursos humanos y reclutamiento, con capacidades de parsing de documentos y OCR. La versión aquí descrita es una cuantización GGUF estática publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo está entrenado para trabajar con documentos en sueco (sv) e inglés (en), lo que lo orienta a flujos de selección de personal en el mercado nórdico.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir como un modelo generalista, se posiciona como una herramienta pequeña y desplegable localmente para tareas de extracción y análisis de currículums, ofertas de empleo y documentos escaneados. Al ser una cuantización de un modelo base con licencia Apache 2.0, ofrece flexibilidad para uso comercial, aunque los detalles sobre arquitectura interna, datos de entrenamiento y benchmarks no están documentados en la información disponible.

Esta ficha describe la variante GGUF; el modelo original en formato transformers se encuentra en el repositorio aiqlick-ab/vega-prelude-1.1. No se dispone de información sobre la longitud de contexto, el proceso de entrenamiento ni los resultados de evaluación del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; probablemente transformer decoder-only, sin confirmar) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base aiqlick-ab/vega-prelude-1.1. Los metadatos indican que se distribuye a través de la librería transformers y que el recuento de parámetros es de 752.393.024, lo que sitúa al modelo en la franja de los 750 millones de parámetros, un tamaño típico de modelos tipo BERT large o de pequeños decodificadores. La presencia de archivos mmproj (multi-modal supplement) en la cuantización sugiere que el modelo incorpora un componente multimodal, presumiblemente para procesamiento de imágenes de documentos (OCR), aunque no se confirma su naturaleza exacta.

No hay datos publicados sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Las etiquetas del repositorio (hr, recruitment, document-parsing, ocr, swedish) indican un ajuste orientado a tareas de recursos humanos y parsing documental, pero se desconoce si se trata de un fine-tuning sobre una base preentrenada o de un entrenamiento desde cero.

## Capacidades

- Generación de texto conversacional en sueco e inglés, orientada a interacciones de reclutamiento.
- Parsing de documentos: extracción de información estructurada de currículums y ofertas de empleo.
- OCR: procesamiento de documentos escaneados mediante el componente multimodal (archivos mmproj).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a sueco e inglés según la model card.
- Capacidades especiales: procesamiento multimodal de documentos (inferido de los archivos mmproj); no se confirma modo thinking, audio ni visión general más allá del OCR documental.

## Casos de uso

- Triaje de currículums: el modelo puede recibir currículums en sueco o inglés y extraer campos estructurados (experiencia, formación, habilidades) para alimentar un ATS, gracias a sus capacidades de parsing documental y su tamaño reducido que permite despliegue local.
- OCR de documentos de candidatos: mediante los archivos mmproj, puede procesar imágenes de currículums escaneados y convertirlos en texto estructurado, útil en procesos de selección con documentación en papel.
- Generación de descripciones de puesto: redacción de ofertas de empleo en sueco e inglés a partir de requisitos proporcionados, aprovechando su ajuste al dominio de recursos humanos.
- Preguntas frecuentes de candidatos: chatbot de atención a postulantes que responde sobre procesos de selección, plazos y requisitos, con despliegue en local para cumplir requisitos de privacidad de datos personales.
- Extracción de entidades en ofertas de empleo: identificación de habilidades, títulos y ubicaciones en anuncios para construir bases de datos de mercado laboral.
- Preselección asistida: generación de resúmenes comparativos de candidatos a partir de sus currículums, como apoyo al reclutador (siempre con revisión humana).
- Procesamiento por lotes en local: al caber en GPU de consumo en cuantizaciones Q4, permite ejecutar pipelines de parsing documental en estaciones de trabajo sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB para cuantizaciones Q2_K a Q8_0; 1,6 GB para f16; añadir 0,2-0,3 GB si se usa el componente multimodal mmproj.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones pequeñas; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen holgado; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con transformers y, presumiblemente, con TGI o vLLM (no confirmado para esta variante).
- Latencia y throughput estimados: no disponibles; por el tamaño (752M parámetros) se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (modelos pequeños especializados en RR. HH. y parsing documental). Como referencia orientativa de tamaño, podría compararse con modelos de ~750M parámetros de propósito general, pero no se han proporcionado datos de rendimiento que permitan una comparación fundamentada. Se indica "no disponible".

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al estar especializado en RR. HH., existe riesgo de sesgos en la selección de candidatos que deben mitigarse con supervisión humana.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en extracción de datos de documentos; se recomienda validación de campos extraídos.
- Idiomas limitados a sueco e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto desconocida; no se debe asumir capacidad para documentos muy largos sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales; conviene revisar el repositorio original aiqlick-ab/vega-prelude-1.1.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento en tareas de parsing; se recomienda Q4_K_M o superior.
- El componente multimodal (mmproj) debe descargarse por separado y su integración depende de la herramienta de inferencia utilizada.
- No hay información sobre el proceso de entrenamiento ni evaluación, lo que dificulta estimar su fiabilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vega-prelude-1.1-GGUF
- Modelo base: https://huggingface.co/aiqlick-ab/vega-prelude-1.1
- Página de resumen de cuantizaciones: https://hf.tst.eu/model#vega-prelude-1.1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
