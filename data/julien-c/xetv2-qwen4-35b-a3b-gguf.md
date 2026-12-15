# julien-c/xetv2-Qwen4-35B-A3B-GGUF

## Resumen

`julien-c/xetv2-Qwen4-35B-A3B-GGUF` es una cuantización en formato GGUF del modelo multimodal Qwen4-35B-A3B, publicada por el usuario julien-c en Hugging Face. El modelo base, desarrollado por Qwen (Alibaba), es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, diseñado para tareas de imagen-texto-a-texto (image-text-to-text). Esta versión GGUF está pensada para ejecución local con llama.cpp y el ecosistema de herramientas compatibles (Ollama, Llama app, etc.).

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de un modelo MoE multimodal de gran tamaño, con cuantizaciones que van desde Q8_0 hasta Q2_K, lo que permite desplegarlo en hardware consumer de gama alta. El repositorio incluye además el proyector multimodal (mmproj) en Q8_0 y sidecars MTP para decodificación especulativa, lo que facilita su uso en pipelines de inferencia local con visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) multimodal |
| Parametros totales | 35B (55.518.065.792 según metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q2_K, IQ4_NL (tabla PLE n-gram), BF16 (hyper-connections) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj Q8_0 y sidecars MTP BF16/Q8_0/Q4_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados más 1 experto compartido por capa, y una capa MTP (Multi-Token Prediction). La arquitectura incorpora además una tabla PLE n-gram de 20B parámetros, que en esta cuantización se almacena en IQ4_NL y se carga de forma perezosa desde disco bajo el modo `--lazy-mode auto`, por lo que no reside en RAM por defecto. Los tensores no expertos (embeddings, atención, expertos compartidos, PLE) se mantienen en Q8_0, y las hyper-connections en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización Q2_K calibra los tensores gate/up de los expertos enrutados con una imatrix publicada en `pcuenq/qwen4-imatrix`, mientras que los tensores down de los expertos enrutados se mantienen en Q4_K. El modelo incluye un proyector multimodal (mmproj) en Q8_0 para el codificador de visión y sidecars MTP para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes mediante el codificador de visión incluido en el mmproj.
- Decodificación especulativa mediante sidecars MTP (Multi-Token Prediction), lo que acelera la generación.
- Ejecución local con llama.cpp y compatibilidad con endpoints (tag `endpoints_compatible`).
- Conversación multi-turno (tag `conversational`).
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imágenes y texto para responder preguntas sobre el contenido visual, ejecutándose en local con llama.cpp y el mmproj Q8_0 incluido, lo que evita el envío de datos a la nube.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o documentos escaneados en flujos de trabajo internos, aprovechando la combinación de visión y generación de texto.
- Prototipado de aplicaciones de visión por computador: integración en pipelines de investigación para evaluar respuestas imagen-texto sin depender de APIs externas.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, es adecuado para organizaciones que no pueden usar servicios en la nube.
- Generación de descripciones y etiquetado de imágenes a escala: uso en tareas de anotación semiautomática o generación de metadatos visuales.
- Inferencia acelerada con decodificación especulativa: los sidecars MTP permiten reducir la latencia en aplicaciones interactivas donde la velocidad de generación es crítica.
- Experimentación con modelos MoE cuantizados: útil para investigadores que comparan el impacto de distintas cuantizaciones (Q8_0, Q4_K_M, Q2_K) en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 117,2 GB, pero la inferencia depende de la cuantización elegida. Para Q8_0 se estima un uso de VRAM cercano a los 35-40 GB (más overhead del mmproj y sidecars MTP); para Q4_K_M, aproximadamente 20-25 GB; para Q2_K, en torno a 12-15 GB. Estas cifras son estimaciones basadas en el tamaño de los parámetros, no datos oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para Q8_0; RTX 4090 (24 GB) para Q4_K_M; GPUs consumer de 16 GB o más para Q2_K.
- Cabe en GPU consumer: sí, con cuantizaciones Q4_K_M y Q2_K en GPUs de 24 GB o 16 GB respectivamente.
- Opciones de despliegue: llama.cpp (requiere build con soporte `qwen4_moe`, PR #33626), Llama app (`llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF`), y herramientas compatibles con GGUF como Ollama.
- Latencia y throughput: no disponible. La decodificación especulativa con sidecars MTP puede reducir la latencia, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Hugging Face |
| julien-c/xetv2-Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Alternativas MoE similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; como todo modelo generativo, existe riesgo de respuestas incorrectas, especialmente en tareas visuales complejas.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Requiere una build de llama.cpp con soporte `qwen4_moe` (PR #33626), lo que puede limitar la compatibilidad con versiones estables actuales.
- La tabla PLE n-gram de 20B se carga de forma perezosa desde disco; si se desactiva el modo lazy, el consumo de RAM aumenta significativamente.
- La cuantización Q2_K puede degradar la calidad respecto a Q8_0 o Q4_K_M; se recomienda validar en el caso de uso concreto.
- El modelo fue convertido automáticamente con `ggml-org/convert`, por lo que pueden existir diferencias respecto al modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/julien-c/xetv2-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imatrix: https://huggingface.co/pcuenq/qwen4-imatrix
- Llama app: https://llama.app
- PR de llama.cpp con soporte qwen4_moe: https://github.com/ggml-org/llama.cpp/pull/33626
- Herramienta de conversión: https://github.com/ggml-org/convert
