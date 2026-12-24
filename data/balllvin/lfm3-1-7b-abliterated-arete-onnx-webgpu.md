# balllvin/LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU

## Resumen

LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU es una exportación a ONNX Runtime del modelo LFM3-1.7B-Abliterated-Arete-NVFP4, publicada por el usuario `balllvin`. Se trata de un modelo de generación de texto y conversación de 1,7B de parámetros, derivado de la familia LFM3 (Liquid Foundation Model 3), transformado mediante técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) y ajustado con el dataset `NousResearch/arete-data-pairs`.

Su relevancia radica en el formato de despliegue: los pesos están exportados a ONNX y configurados para ejecutarse en el navegador mediante ONNX Runtime Web con la GPU WebGPU, lo que permite inferencia local en el cliente sin servidor. El repositorio ocupa 1,4 GB y está restringido (gated), por lo que requiere aceptar las condiciones en Hugging Face antes de la descarga.

La licencia declarada es `lfm1.0` (etiquetada como `other` en los tags), y la model card no publica datos sobre idiomas soportados, número de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia LFM3; arquitectura concreta no especificada en la informacion disponible) |
| Parametros totales | 1,7B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportacion ONNX para ONNX Runtime Web; el modelo padre esta en formato NVFP4; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (tag de idioma: `en`) |
| Licencia | lfm1.0 (tag `license:other`) |
| Formato de pesos | ONNX (onnxruntime, onnxruntime-web, WebGPU) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia LFM3 y su tamaño de 1,7B de parámetros. El pipeline declarado es `text-generation` con modo conversacional y requiere `custom_code` en la carga, lo que indica que la tokenización o el grafo ONNX incluyen código personalizado no estándar.

El modelo es el resultado de una cadena de derivaciones: parte de la familia LFM3, se somete a abliteration (una técnica que proyecta fuera del espacio de activaciones las direcciones asociadas a respuestas de rechazo, reduciendo la negativa del modelo a responder), se ajusta con `NousResearch/arete-data-pairs` y se cuantiza a NVFP4. La versión publicada aquí es la exportación ONNX/WebGPU de ese modelo NVFP4. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Respuestas con menor tasa de rechazo gracias a la abliteration, lo que amplía el rango de temas que el modelo aborda sin negarse.
- Inferencia local en navegador mediante ONNX Runtime Web y WebGPU.
- Capacidad multilingüe: no disponible (solo se declara el tag `en`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Chat en el navegador sin backend: el modelo ONNX se ejecuta en el cliente con WebGPU, de modo que la conversación no sale del dispositivo; es adecuado para aplicaciones de privacidad por diseño.
- Asistentes de texto en aplicaciones web offline: al no requerir servidor, puede integrarse en PWA o extensiones donde la inferencia local es prioritaria.
- Generación de contenido creativo no filtrado: la abliteration reduce las negativas, útil en escenarios editoriales o creativos donde el filtrado estándar resulta limitado.
- Prototipado rápido de interfaces conversacionales: el formato ONNX permite probar flujos de chat en el navegador sin infraestructura de GPU en servidor.
- Demos educativas de inferencia en el cliente: sirve para explicar el funcionamiento de WebGPU y ONNX Runtime en talleres y documentación técnica.
- Evaluación de modelos abliterated en entornos controlados: investigadores pueden comparar el comportamiento de la versión abliterated frente al modelo base en tareas de seguridad y alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el repositorio pesa 1,4 GB en formato ONNX; la inferencia en WebGPU depende de la memoria de la GPU del cliente, pero no se publican cifras de pico.
- GPU de servidor recomendadas: no disponible; el formato está orientado a WebGPU, no a despliegue en A100, H100 o similares.
- GPU de consumo: al estar pensado para WebGPU, puede ejecutarse en navegadores con GPU integrada o dedicada que soporten WebGPU, aunque no se detallan los modelos compatibles.
- Opciones de despliegue: ONNX Runtime Web (navegador, WebGPU); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta exportación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU | 1,7B | no disponible | ONNX (WebGPU) | lfm1.0 | Gated en Hugging Face |
| LFM3-1.7B-Abliterated-Arete-NVFP4 (modelo padre) | 1,7B | no disponible | NVFP4 | lfm1.0 | Hugging Face |
| LFM3 base (familia LFM3) | 1,7B | no disponible | no disponible | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento que permitan comparar benchmarks con modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo y puede aumentar la probabilidad de respuestas inapropiadas o dañinas; requiere filtrado adicional si el uso es público.
- Riesgo de alucinación no cuantificado; al ser un modelo de 1,7B, su fiabilidad factual es limitada.
- No se documentan idiomas ni longitud de contexto, lo que dificulta prever el comportamiento en tareas multilingües o de contexto largo.
- Licencia `lfm1.0` con tag `license:other`: es necesario revisar los términos antes de cualquier uso comercial.
- El acceso está restringido (gated): la descarga requiere aceptar las condiciones del repositorio.
- La ejecución depende de `custom_code` y de soporte de WebGPU en el navegador, lo que limita la portabilidad.
- Las métricas de uso son muy bajas (3 descargas, 0 likes) y no hay benchmarks publicados, por lo que la calidad no está validada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Modelo padre: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- WebGPU: https://www.w3.org/TR/webgpu/
