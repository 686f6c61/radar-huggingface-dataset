# mradermacher/OneJev-9B-GGUF

## Resumen

OneJev-9B-GGUF es la versión cuantizada en formato GGUF del modelo OneJev-9B, desarrollado por OmniJev y empaquetado por mradermacher. Se trata de un modelo multimodal de aproximadamente 8.950 millones de parámetros (8,95 B) orientado a la toma de decisiones calibrada y a la interacción con interfaces gráficas (GUI agents), con soporte de vídeo y de razonamiento tipo "system-one" (respuestas rápidas e intuitivas frente al razonamiento deliberativo). El modelo base se distribuye bajo licencia Apache 2.0.

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con los pesos originales en safetensors (el repositorio completo ocupa 83 GB). El autor ofrece una batería de cuantizaciones estáticas desde Q2_K (3,9 GB) hasta f16 (18 GB), además de los ficheros mmproj necesarios para el procesamiento multimodal.

La información pública disponible es limitada: la model card del repositorio GGUF es una plantilla genérica de mradermacher que remite al modelo base, y no se detallan arquitectura interna, composición del dataset ni resultados de benchmarks. Esta ficha refleja esa escasez de datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal; transformer presumiblemente, sin confirmar) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base OmniJev/OneJev-9B. Las etiquetas de la model card indican que es un modelo multimodal con capacidades de procesamiento de vídeo e interacción con interfaces gráficas, y que incorpora mecanismos de calibración en la toma de decisiones. El término "system-one" sugiere un diseño orientado a inferencia rápida y directa, en contraste con modelos de razonamiento extendido.

El dataset de entrenamiento referenciado es OmniJev/OneJev-Data, del que no se publican detalles sobre número de tokens, composición ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. Toda esta información debería consultarse en la model card del modelo base, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento multimodal: la presencia de ficheros mmproj confirma soporte de entrada visual (imágenes y, según las etiquetas, vídeo).
- Interacción con interfaces gráficas (GUI agent): el modelo está etiquetado como apto para controlar o interpretar entornos de escritorio.
- Toma de decisiones calibrada: la etiqueta "calibration" indica que el modelo está entrenado para expresar confianza en sus decisiones.
- Razonamiento tipo system-one: respuestas rápidas y directas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no confirmado explícitamente, aunque la orientación a GUI agents lo sugiere.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede interpretar capturas de pantalla y decidir la siguiente acción en una interfaz gráfica, lo que permite construir agentes que rellenen formularios, naveguen por menús o ejecuten flujos repetitivos en aplicaciones legacy sin API.
- Asistentes de soporte técnico con entrada visual: al aceptar imágenes, puede analizar capturas de error enviadas por un usuario y proponer pasos de resolución concretos, con la ventaja de que su naturaleza system-one reduce la latencia en conversaciones interactivas.
- Análisis de vídeo para control de calidad: la etiqueta "video" sugiere capacidad de procesar secuencias; podría emplearse para detectar anomalías en grabaciones de procesos industriales o en revisiones de material audiovisual.
- Sistemas de decisión con umbral de confianza: gracias a su orientación a la calibración, encaja en pipelines donde el modelo debe indicar su grado de certeza y derivar los casos dudosos a revisión humana.
- Despliegue en hardware de consumo para prototipado: las cuantizaciones Q4_K_M (5,7 GB) y Q5_K_M (6,6 GB) permiten ejecutar el modelo en GPUs de gama media o incluso en CPU con llama.cpp, facilitando pruebas de concepto sin infraestructura dedicada.
- Evaluación de agentes GUI en investigación: al ser un modelo de 9 B con licencia Apache 2.0, es adecuado como línea base reproducible en estudios académicos sobre automatización de interfaces.
- Procesamiento local con requisitos de privacidad: al poder ejecutarse íntegramente en local mediante GGUF, permite analizar capturas de pantalla o vídeo con datos sensibles sin enviarlos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~3,9 GB; Q4_K_M ~5,7 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18 GB. Añadir entre 0,7 y 1,0 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q6 con margen para contexto; RTX 4090 (24 GB) para Q8_0 o f16; A100/H100 solo necesarias para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB (con contexto reducido) hasta Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors requeriría transformers con vLLM o TGI, pero esta versión GGUF está pensada para llama.cpp.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos multimodales de ~9 B orientados a agentes GUI), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idiomas: el modelo está entrenado y etiquetado únicamente para inglés; su rendimiento en castellano es incierto.
- Datos incompletos: no se publican detalles de arquitectura, contexto, dataset ni benchmarks, lo que dificulta evaluar su idoneidad para producción.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la calidad, especialmente en tareas de decisión calibrada donde la precisión es crítica.
- Calibración tras cuantización: las cuantizaciones estáticas pueden alterar la calibración de confianza del modelo original; conviene revalidar los umbrales de decisión si se usa en sistemas automatizados.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir acciones o descripciones incorrectas en entornos GUI, con riesgo operativo si se le concede control directo.
- Uso comercial: la licencia Apache 2.0 lo permite sin restricciones adicionales, pero la ausencia de garantías del autor es aplicable.
- Proyecto de cuantización de terceros: esta versión no la mantiene el autor original del modelo; posibles problemas de compatibilidad deben reportarse al cuantizador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev-9B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev-9B
- Dataset: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Página de descargas del cuantizador: https://hf.tst.eu/model#OneJev-9B-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
