# mradermacher/Aurelius-9B-GGUF

## Resumen

Aurelius-9B-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Aurelius-9B, publicada por el usuario mradermacher. El modelo original, desarrollado por Aurelien33, es un ajuste fino (fine-tuning) mediante LoRA fusionado sobre una base etiquetada como "qwen3.5", orientado a tareas de razonamiento, matemáticas y generación de código. Con 9.197.093.888 parámetros totales (aproximadamente 9,2 mil millones), se sitúa en la franja de modelos de tamaño medio que pueden ejecutarse en hardware de consumo si se emplean cuantizaciones agresivas.

La relevancia de esta publicación radica en que facilita el despliegue local del modelo mediante llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, etc.), ofreciendo un abanico de cuantizaciones que van desde Q2_K (4,1 GB) hasta f16 (18,5 GB), además de dos ficheros mmproj que sugieren capacidades multimodales. El modelo está entrenado sobre el dataset zwhe99/DeepMath-103K y declara soporte exclusivo para inglés.

La ficha describe tanto el modelo base como las cuantizaciones derivadas. Dado que la model card del repositorio GGUF es fundamentalmente un README de cuantización, varios datos técnicos (longitud de contexto, composición exacta del dataset de entrenamiento, detalles de RLHF) no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base etiquetada como qwen3.5; detalles no disponibles) |
| Parámetros totales | 9.197.093.888 (~9,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamaño del repositorio | 85,5 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base Aurelius-9B se presenta como un ajuste fino fusionado (merged LoRA) sobre una arquitectura denominada "qwen3.5" en las etiquetas del repositorio. No se dispone de información detallada sobre el número de capas, dimensión de los embeddings, mecanismo de atención ni innovaciones arquitectónicas específicas (como atención lineal o decodificación especulativa) en la documentación proporcionada.

El entrenamiento se realizó sobre el dataset zwhe99/DeepMath-103K, un conjunto orientado a razonamiento matemático. Las etiquetas indican que el modelo está especializado en razonamiento, matemáticas y código. No se especifica el número total de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF o DPO. La presencia de ficheros mmproj en las cuantizaciones sugiere que el modelo base podría tener capacidades multimodales (visión), aunque esta información no se confirma explícitamente en la model card.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático, reforzado por el entrenamiento sobre DeepMath-103K.
- Generación y comprensión de código, según las etiquetas del modelo.
- Razonamiento multi-paso (etiqueta "reasoning"); la model card no detalla si emplea etiquetas think explícitas.
- Posible soporte multimodal (visión) inferido de la presencia de ficheros mmproj, aunque no confirmado en la documentación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Multilingüe: limitado a inglés según la declaración del autor.

## Casos de uso

- Resolución de problemas matemáticos: el modelo se ha ajustado específicamente sobre DeepMath-103K, por lo que es adecuado para asistir en ejercicios de cálculo, álgebra y razonamiento cuantitativo, tanto en entornos educativos como en herramientas de verificación de resultados.
- Generación de código en local: gracias a las cuantizaciones Q4_K_M (5,9 GB) puede ejecutarse en una GPU de consumo y emplearse como asistente de programación en entornos sin conexión o con requisitos de privacidad estrictos.
- Asistente de razonamiento paso a paso: la etiqueta "reasoning" sugiere que el modelo está preparado para descomponer problemas complejos en etapas, útil en herramientas de análisis y depuración lógica.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantización Q2_K (4,1 GB) permite ejecución en CPU mediante llama.cpp, adecuada para prototipos y pruebas de concepto.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, lo que lo convierte en un banco de pruebas útil para estudiar el impacto de la cuantización en tareas matemáticas y de código.
- Integración en pipelines de CI/CD para revisión de código: con Q8_0 (9,9 GB) o Q6_K (7,7 GB) puede desplegarse en servidores con GPU moderada para tareas de análisis estático asistido por IA.
- Experimentación con modelos multimodales: los ficheros mmproj permiten probar entrada de imágenes en llama.cpp, si el modelo base confirma esa capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~4,1 GB de pesos; ~5-6 GB de VRAM total con contexto moderado.
  - Q4_K_M: ~5,9 GB de pesos; ~7-8 GB de VRAM total.
  - Q8_0: ~9,9 GB de pesos; ~11-12 GB de VRAM total.
  - f16: ~18,5 GB de pesos; ~20 GB de VRAM total.
- GPU recomendadas:
  - Consumer: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4 a Q8.
  - Profesional: A100, H100 para f16 o despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, con cuantizaciones Q2_K a Q5_K_M en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: vLLM, TGI o transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aurelius-9B-GGUF | ~9,2 B | no disponible | Apache 2.0 | GGUF | Especializado en matemáticas y código; solo inglés |
| Qwen2.5-7B-Instruct | ~7,6 B | 128K (según versión) | Apache 2.0 | safetensors, GGUF | Multilingüe, uso general; referencia habitual en esta franja |
| Llama-3.1-8B-Instruct | ~8 B | 128K | Llama 3.1 Community | safetensors, GGUF | Multilingüe, ecosistema amplio; licencia con restricciones |
| Mistral-7B-Instruct | ~7,2 B | 32K | Apache 2.0 | safetensors, GGUF | Uso general, menor especialización matemática |

La comparación se ofrece a título orientativo: no se dispone de benchmarks del modelo Aurelius-9B que permitan una confrontación cuantitativa directa con estas alternativas. La principal ventaja diferencial de Aurelius-9B es su especialización declarada en razonamiento matemático y código, mientras que su limitación es el soporte exclusivo de inglés.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un dataset matemático, puede presentar sesgos propios de la distribución de dicho corpus.
- Alucinación: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en razonamiento matemático de varios pasos; se recomienda verificación externa.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base (Aurelien33/Aurelius-9B) y la base "qwen3.5" deben verificarse por separado para confirmar compatibilidad de licencias en producción.
- Cuantizaciones de baja precisión: Q2_K y Q3_K_S pueden degradar notablemente el rendimiento en tareas matemáticas, donde la precisión es crítica; se recomienda Q4_K_M o superior para uso serio.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria.
- Capacidad multimodal no confirmada: los ficheros mmproj apuntan a visión, pero la model card no lo detalla; conviene validarlo antes de confiar en esa funcionalidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aurelius-9B-GGUF
- Modelo base: https://huggingface.co/Aurelien33/Aurelius-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Página de descargas del cuantizador: https://hf.tst.eu/model#Aurelius-9B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
