# innovius/shinrai-pii-m-v1.3

## Resumen

Shinrai PII M v1.3 es un modelo de clasificación de tokens (token-classification) especializado en detección de información personal identificable (PII), desarrollado por innovius. Está construido sobre jhu-clsp/mmBERT-base, un encoder multilingüe basado en arquitectura ModernBERT, y se distribuye con pesos en safetensors y ONNX. Su función principal es identificar entidades sensibles en texto para tareas de anonimización y pseudonimización, un paso previo habitual en pipelines de privacidad y cumplimiento normativo.

El modelo cubre 15 idiomas (alemán, inglés, francés, español, italiano, polaco, portugués, ruso, ucraniano, turco, árabe, hebreo, japonés y coreano, entre otros) y se orienta a casos de uso donde el texto debe procesarse antes de almacenarse, compartirse o enviarse a otros sistemas. Su relevancia actual radica en la creciente demanda de herramientas ligeras y multilingües de redacción de datos personales que puedan desplegarse en entornos con requisitos de privacidad estrictos.

El acceso al modelo está restringido (gated) en Hugging Face: es necesario aceptar las condiciones de uso antes de descargarlo. La licencia es innovius-open-license-1.1, una licencia propia del autor que conviene revisar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-base |
| Parámetros totales | 307.632.515 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen safetensors y ONNX) |
| Idiomas soportados | de, en, fr, es, it, pl, pt, ru, uk, tr, ar, he, ja, ko (15 idiomas) |
| Licencia | innovius-open-license-1.1 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT optimizado para multilingüismo. La tarea es de token-classification (etiquetado de secuencias, equivalente a NER), por lo que la cabeza de salida produce etiquetas BIO o similares por token para delimitar entidades PII. El tamaño total de parámetros registrado en el Hub es de 307.632.515, coherente con un encoder base multilingüe con vocabulario amplio.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de las anotaciones ni si hubo fases de ajuste fino supervisado o técnicas de aumento de datos. Tampoco se documentan innovaciones técnicas específicas más allá de la arquitectura ModernBERT subyacente. El repositorio incluye exportaciones ONNX, lo que facilita la inferencia en entornos de producción sin depender exclusivamente de PyTorch.

## Capacidades

- Detección de PII mediante etiquetado de tokens (token-classification / NER).
- Soporte para anonimización y pseudonimización de entidades detectadas en texto.
- Cobertura multilingüe en 15 idiomas, incluyendo lenguas europeas, árabe, hebreo y asiáticas (japonés, coreano).
- Capacidad de integración en pipelines de privacidad y cumplimiento (por ejemplo, RGPD).
- Exportación a ONNX para despliegue optimizado.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; al ser un encoder de clasificación, estas capacidades no aplican.

## Casos de uso

- Redacción de documentos antes de almacenarlos: el modelo etiqueta nombres, direcciones, identificadores y otras entidades PII para que un paso posterior las sustituya o enmascare antes de guardar el texto en bases de datos o sistemas de registro.
- Cumplimiento del RGPD en atención al cliente: permite procesar transcripciones de chats y correos para eliminar datos personales antes de analizarlos con herramientas de analítica o de enviarlos a terceros.
- Preprocesado para entrenamiento de modelos: se usa para filtrar y anonimizar corpus multilingües antes de incorporarlos a datasets de entrenamiento, reduciendo el riesgo de memorización de datos personales.
- Enmascarado en pipelines de logging: integrado como etapa previa al envío de logs a sistemas de observabilidad, detecta y oculta PII en mensajes de aplicación y trazas.
- Pseudonimización en entornos sanitarios o financieros: permite sustituir identificadores por tokens reversibles en bases de datos internas, manteniendo la trazabilidad sin exponer datos reales.
- Procesamiento multilingüe en organizaciones internacionales: al cubrir 15 idiomas, un único modelo puede aplicarse a flujos de documentos en distintas lenguas sin desplegar modelos separados por idioma.
- Despliegue en entornos con requisitos de privacidad: la disponibilidad de ONNX y el tamaño moderado del encoder permiten ejecutar la inferencia en infraestructura propia o en el borde, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 307,6 millones de parámetros, en precisión FP32 se requerirían aproximadamente 1,2 GB solo para pesos; en FP16/BF16, unos 0,6 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como con A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, por el tamaño del encoder, aunque no hay cifras oficiales de consumo.
- Opciones de despliegue: inferencia con PyTorch/Transformers, ONNX Runtime (se incluyen pesos ONNX), y potencialmente servidores de inferencia compatibles con modelos de clasificación. No se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se apoya en jhu-clsp/mmBERT-base, por lo que su rendimiento en tareas multilingües de clasificación será comparable al de otros encoders multilingües de tamaño similar (por ejemplo, variantes de XLM-R base o mDeBERTa), pero no hay cifras que permitan una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Shinrai PII M v1.3 | 307.632.515 | no disponible | innovius-open-license-1.1 | Restringido (gated) |
| jhu-clsp/mmBERT-base (base) | no disponible | no disponible | no disponible | Público |
| Alternativas de NER multilingüe | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación: al ser un modelo de etiquetado de tokens, no genera texto libre, pero puede producir falsos positivos y falsos negativos en la detección de PII, lo que afecta directamente a la eficacia de la anonimización.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada; conviene verificarla antes de procesar documentos largos.
- Cobertura de idiomas: se listan 15 idiomas, pero no se especifica el nivel de rendimiento por idioma ni si el entrenamiento fue equilibrado entre ellos.
- Restricciones de licencia: la licencia innovius-open-license-1.1 es una licencia propia; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- Acceso restringido: el modelo es gated en Hugging Face y requiere aceptar condiciones, lo que puede complicar la automatización de descargas en pipelines de CI/CD.
- Caveat para producción: no hay benchmarks publicados que respalden el rendimiento en producción; se recomienda una evaluación propia con datos representativos antes de desplegarlo en flujos críticos de privacidad.

## Enlaces

- Hugging Face: https://huggingface.co/innovius/shinrai-pii-m-v1.3
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
