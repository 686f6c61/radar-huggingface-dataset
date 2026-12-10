# balllvin/LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU

## Resumen

LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU es una exportación a formato ONNX del modelo balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, un derivado del LFM3 de Liquid AI de 1.700 millones de parámetros que ha sido sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) y afinado con el dataset NousResearch/arete-data-pairs. El resultado se ha convertido a ONNX y optimizado para ejecutarse en navegador mediante ONNX Runtime Web con el backend WebGPU, lo que permite inferencia local en el cliente sin servidor.

El modelo resuelve un nicho muy concreto: desplegar un modelo conversacional de ~1,7B parámetros directamente en el navegador aprovechando la GPU del usuario a través de WebGPU. Esto lo hace relevante para aplicaciones web que requieren privacidad total (los datos no salen del dispositivo), demos interactivas sin coste de servidor y prototipos de asistentes embebidos en la propia página.

Se distribuye bajo licencia LFM1.0 (la licencia original de Liquid AI, marcada como "other" en Hugging Face), con acceso restringido que exige aceptar condiciones en la plataforma. El repositorio ocupa 1,4 GB y está etiquetado para inglés. La información pública disponible es escasa: no se detallan composición del dataset de abliteration, número de tokens de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM3 de Liquid AI), exportado a ONNX |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en el modelo base; exportación ONNX/WebGPU (cuantizacion exacta del artefacto no detallada) |
| Idiomas soportados | ingles (etiqueta "en"); resto no disponible |
| Licencia | LFM1.0 (etiquetada como "other"); acceso restringido (gated) |
| Formato de pesos | ONNX (onnxruntime, onnxruntime-web, WebGPU) |

## Arquitectura y entrenamiento

El modelo parte de la familia LFM3 de Liquid AI, una arquitectura transformer de 1,7B parámetros diseñada para eficiencia en dispositivos de borde. Sobre esa base se aplicó un proceso de abliteration, una técnica que modifica los pesos para eliminar la dirección latente asociada a los rechazos, y posteriormente un ajuste fino con el dataset NousResearch/arete-data-pairs. El pipeline completo es: LFM3 original → versión abliterated + Arete → cuantización NVFP4 → exportación a ONNX para WebGPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset Arete, ni si hubo fases de RLHF o DPO posteriores. La innovación técnica destacable es la propia exportación: el modelo se empaqueta para ONNX Runtime Web con backend WebGPU, lo que permite ejecutar las operaciones del transformer en la GPU del navegador mediante shaders WebGPU, con el repositorio etiquetado como `custom_code` (probablemente incluye código de pre/post-procesado o kernels específicos).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento básico y respuesta a preguntas de dominio general, limitado por su tamaño de 1,7B.
- Generación de código y matemáticas a nivel básico (capacidad esperable en un modelo de este tamaño; sin benchmarks publicados que lo confirmen).
- Ejecución local en navegador mediante ONNX Runtime Web y WebGPU, sin backend.
- Comportamiento "abliterated": menor tendencia a rechazar peticiones que el modelo base.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Asistentes embebidos en aplicaciones web con privacidad por diseño: el modelo se ejecuta en la GPU del cliente vía WebGPU, de modo que ninguna conversación abandona el navegador; adecuado para sectores regulados o herramientas internas.
- Demos interactivas y playgrounds sin coste de inferencia en servidor: al cargar el ONNX en el navegador, el autor de la web evita facturas de GPU y límites de rate limiting.
- Chat de soporte en páginas estáticas o documentación: un widget conversacional que funciona incluso con backend mínimo, aprovechando la ventana de contexto del modelo para conversaciones multi-turno.
- Prototipado rápido de productos de IA en el navegador: permite validar UX y flujos conversacionales antes de invertir en infraestructura de servidor.
- Herramientas de escritura y edición de texto offline-first: aplicaciones PWA que generan o reescriben texto sin conexión una vez cacheado el modelo.
- Investigación sobre alineación y abliteration: el modelo sirve como caso de estudio de cómo se comporta un modelo "desinhibido" de 1,7B en tareas de seguridad y rechazo.
- Educación y experimentación con WebGPU: referencia práctica para desarrolladores que quieren aprender a desplegar LLMs en el navegador con ONNX Runtime Web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,4 GB; la inferencia en WebGPU requiere memoria de GPU del navegador, típicamente en el rango de 2-4 GB según la cuantización efectiva del artefacto ONNX.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome/Edge recientes); en escritorio, RTX 3060/4060 o superiores ofrecen buena experiencia; en portátiles, iGPU recientes con WebGPU pueden funcionar con latencia mayor.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs dedicadas de los últimos años y en muchas integradas modernas.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) en navegador; también puede ejecutarse con onnxruntime nativo en servidor o escritorio.
- Latencia y throughput: no disponibles; dependen fuertemente de la GPU del cliente y del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU | 1,7B | no disponible | ONNX (WebGPU) | LFM1.0 (gated) | Hugging Face, acceso restringido |
| LFM3-1.7B (original, Liquid AI) | 1,7B | no disponible | safetensors/GGUF | LFM1.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (según versión) | safetensors/GGUF/ONNX | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128K | safetensors/GGUF | Llama 3.2 Community | Hugging Face |

La ventaja diferencial de esta ficha frente a las alternativas es la exportación específica para WebGPU en navegador y el proceso de abliteration; en cambio, Qwen2.5-1.5B y Llama-3.2-1B ofrecen licencias más permisivas y ecosistemas de despliegue más maduros.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es apto para producción sin filtros externos.
- Riesgo de alucinación elevado por su tamaño de 1,7B y por el ajuste fino sobre un dataset conversacional limitado.
- Idiomas: solo se declara inglés; el rendimiento en castellano es incierto y probablemente deficiente.
- Licencia LFM1.0 con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y revisar los términos de uso comercial antes de desplegar.
- Longitud de contexto no documentada; conviene validarla empíricamente antes de diseñar aplicaciones multi-turno largas.
- La inferencia en navegador depende de la disponibilidad de WebGPU, que varía entre navegadores y sistemas operativos; no hay fallback documentado a WASM/CPU.
- Repositorio con muy pocas descargas y sin validación comunitaria: la calidad y estabilidad del artefacto ONNX no están contrastadas.
- El modelo base es un derivado de terceros (balllvin) sobre LFM3; no hay garantías de soporte por parte de Liquid AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-ONNX-WebGPU
- Modelo base (NVFP4): https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- WebGPU: https://www.w3.org/TR/webgpu/
