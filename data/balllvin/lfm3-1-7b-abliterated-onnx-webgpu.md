# balllvin/LFM3-1.7B-Abliterated-ONNX-WebGPU

## Resumen

LFM3-1.7B-Abliterated-ONNX-WebGPU es una conversión al formato ONNX del modelo LFM3-1.7B-Abliterated-NVFP4, publicada por el usuario balllvin. Se trata de una variante "abliterated" del modelo LFM3 de 1.700 millones de parámetros de Liquid AI, un transformer de tipo denso diseñado para generación de texto y conversación, que ha sido modificado para eliminar (ablacionar) la dirección de rechazo en el espacio de activaciones, de modo que el modelo responde a solicitudes que el modelo original tendería a declinar.

La conversión está orientada específicamente al despliegue en navegador mediante ONNX Runtime Web con el backend WebGPU, lo que permite ejecutar el modelo del lado del cliente sin infraestructura de servidor. El repositorio ocupa 1,4 GB e incluye código personalizado (`custom_code`), lo que implica que la inferencia no se realiza con los operadores estándar de ONNX Runtime sin más, sino que requiere cargar módulos adicionales definidos por el autor.

El modelo está publicado con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es lfm1.0, la licencia propia de Liquid AI, cuyo uso comercial está sujeto a los términos del modelo base original. El interés actual de esta ficha radica en que ejemplifica el patrón de cuantización y exportación de modelos pequeños a WebGPU para aplicaciones de IA en el navegador, un nicho en crecimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LFM3, base de Liquid AI); exportado a ONNX |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Derivado de NVFP4 (formato de 4 bits de NVIDIA); el artefacto publicado es ONNX para WebGPU, precision efectiva no disponible |
| Idiomas soportados | Ingles (tag `en` en el repositorio); resto no disponible |
| Licencia | lfm1.0 (licencia propia de Liquid AI), etiquetada como `license:other` |
| Formato de pesos | ONNX (onnxruntime / onnxruntime-web); repo de 1,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es LFM3, un transformer denso de 1.700 millones de parámetros desarrollado por Liquid AI. El modelo original ha sido sometido a un proceso de "abliteration", una técnica de modificación de pesos que identifica la dirección en el espacio de activaciones asociada al rechazo de solicitudes y la proyecta fuera, de forma que el modelo deja de negarse a responder a determinados prompts. Esta modificación se aplicó sobre la variante NVFP4 (cuantización de 4 bits en formato de punto flotante de NVIDIA) y de ahí se generó la exportación ONNX que nos ocupa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, más allá de lo que declare la model card de Liquid AI para LFM3. La innovación técnica destacable de esta publicación concreta no está en el entrenamiento, sino en el pipeline de exportación: conversión a ONNX con código personalizado para su ejecución en ONNX Runtime Web con backend WebGPU, lo que habilita inferencia en el navegador del usuario final. El repositorio incluye el tag `custom_code`, señal de que la carga requiere módulos Python/JS específicos más allá de los operadores estándar.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento básico y respuesta a instrucciones, heredado de LFM3.
- Generación de código y tareas de matemáticas elementales (capacidad típica de modelos de 1.7B, sin datos de benchmark específicos).
- Ejecución en navegador mediante ONNX Runtime Web + WebGPU, sin backend de servidor.
- Comportamiento "abliterated": responde a solicitudes que el modelo base rechazaría, lo que amplía el rango de prompts aceptados pero elimina las salvaguardas de rechazo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los tags; resto no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Demostraciones de IA en navegador: el modelo puede cargarse con ONNX Runtime Web y ejecutarse íntegramente en el cliente vía WebGPU, útil para prototipos de asistentes sin servidor y para escenarios con requisitos de privacidad donde los datos no deben salir del dispositivo.
- Aplicaciones de escritorio Electron o PWA: al ser un artefacto ONNX de 1,4 GB, encaja en aplicaciones empaquetadas que necesiten un modelo conversacional local sin depender de APIs externas.
- Investigación sobre abliteration: sirve como caso de estudio para comparar el comportamiento de un modelo con la dirección de rechazo eliminada frente al original, en entornos controlados y de investigación.
- Chat de propósito general en inglés: con 1.7B de parámetros, cubre conversación, resumen y redacción sencilla en inglés, adecuado para tareas de baja latencia en el navegador.
- Generación de código asistida en herramientas web: puede integrarse en editores o playgrounds online que ejecuten el modelo en el cliente, evitando enviar el código del usuario a un servidor.
- Evaluación de pipelines de cuantización: el repositorio documenta el paso de NVFP4 a ONNX para WebGPU, por lo que es útil como referencia para equipos que quieran replicar el flujo con otros modelos pequeños.
- Filtrado y clasificación de texto en el cliente: tareas de etiquetado o moderación ligera que se beneficien de ejecución local y sin coste de inferencia por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 1,4 GB en disco; en ejecución WebGPU la memoria necesaria depende de la precisión efectiva de los tensores ONNX, no confirmada. Como referencia, un modelo de 1.7B en FP16 requiere unos 3,4 GB y en 4 bits en torno a 1 GB, pero no se dispone del dato exacto de esta exportación.
- GPU recomendadas: al ejecutarse en navegador, depende del soporte WebGPU del cliente. GPUs de escritorio recientes (NVIDIA RTX serie 30/40, AMD RX 6000/7000, Apple Silicon M1/M2/M3) ofrecen soporte estable; GPUs integradas pueden funcionar con latencia alta.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con WebGPU, dado el tamaño reducido del modelo; la cifra exacta de memoria no está disponible.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (objetivo principal), ONNX Runtime nativo, y potencialmente otros runtimes compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Dependen fuertemente del hardware del cliente y del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Abliterated-ONNX-WebGPU | 1.7B | No disponible | lfm1.0 | ONNX / WebGPU | Objeto de esta ficha; acceso restringido |
| LFM3-1.7B (original, Liquid AI) | 1.7B | No disponible | lfm1.0 | Safetensors, GGUF (según distribución) | Modelo base sin abliteration; mantiene salvaguardas |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF, ONNX | Alternativa abierta de tamaño similar, con licencia permisiva |
| Llama-3.2-1B-Instruct | 1.2B | 131.072 tokens | Llama 3.2 Community License | Safetensors, GGUF | Menor tamaño, contexto muy superior, licencia con restricciones |

La comparativa se limita a parámetros y licencia porque no hay datos de rendimiento publicados para el modelo de esta ficha.

## Limitaciones y advertencias

- El proceso de abliteration elimina las salvaguardas de rechazo del modelo original: puede generar contenido que el modelo base declinaría. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo elevado de alucinación inherente a un modelo de 1.7B; no debe usarse como fuente de verdad en dominios factuales.
- Idiomas: solo inglés confirmado; el rendimiento en castellano no está verificado.
- Licencia lfm1.0: el uso comercial está sujeto a los términos de Liquid AI y requiere revisión legal; el repositorio está marcado como `license:other` y con acceso restringido (gated), por lo que es necesario aceptar condiciones antes de descargar.
- El repositorio depende de `custom_code`: la carga no funciona con ONNX Runtime estándar sin los módulos del autor, lo que complica la integración en producción.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- El modelo base es una cuantización NVFP4, por lo que puede arrastrar pérdida de calidad respecto al LFM3 original en FP16/BF16.
- El soporte WebGPU varía según navegador y sistema operativo; conviene validar en los clientes objetivo antes de desplegar.
- Repositorio con muy poca tracción (5 descargas, 0 likes) y sin documentación de benchmarks: tratarlo como artefacto experimental, no como base de producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-ONNX-WebGPU
- Modelo base (NVFP4): https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-NVFP4
- Liquid AI (desarrollador de LFM3): https://www.liquid.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- WebGPU (especificación W3C): https://www.w3.org/TR/webgpu/
