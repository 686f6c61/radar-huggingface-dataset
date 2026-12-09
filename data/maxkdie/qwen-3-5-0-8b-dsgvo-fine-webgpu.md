# Maxkdie/qwen-3.5-0.8b-dsgvo-fine-webgpu

## Resumen

Qwen3.5-0.8B DSGVO fine-tune (Q4, WebGPU) es una adaptación del modelo base Qwen/Qwen3.5-0.8B, desarrollada por el usuario Maxkdie, orientada a la ejecución en navegador mediante transformers.js y WebGPU. El autor ha fusionado un ajuste fino LoRA denominado DSGVO (referencia al Reglamento General de Protección de Datos alemán) sobre el decodificador ONNX dinámico del modelo y lo ha cuantizado a 4 bits en bloque (Q4). El resultado es un paquete de aproximadamente 2,9 GB que no incluye pesos en FP16.

El modelo mantiene la naturaleza multimodal del Qwen3.5-0.8B original (pipeline image-text-to-text), con embeddings de tokens y codificador visual exportados también en Q4. Conserva longitudes de prompt dinámicas y la caché KV, lo que permite conversaciones multi-turno en el navegador sin recargar el modelo. Está pensado para desarrolladores que necesitan inferencia local en cliente, sin servidor, con requisitos de privacidad estrictos.

La relevancia de esta ficha radica en su nicho muy concreto: despliegue de un modelo conversacional multimodal de menos de mil millones de parámetros directamente en WebGPU, con licencia Apache 2.0. No obstante, se trata de un artefacto con muy poca tracción (16 descargas, 0 likes) y sin documentación técnica publicada más allá de la model card mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador + codificador visual), exportado a ONNX |
| Parametros totales | 0,8 mil millones (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | definida en `config.json` del modelo base; valor concreto no disponible |
| Tipos de cuantizacion | Q4 en bloque (blockwise 4-bit) para decoder, embed_tokens y vision_encoder |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Q4), sin archivos FP16 incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal con decodificador autorregresivo y codificador visual, del que no se detallan en la información disponible ni el número de tokens de entrenamiento ni la composición del dataset. Sobre ese base, el autor ha aplicado un ajuste fino LoRA denominado DSGVO, cuyos detalles (datos, hiperparámetros, objetivo) no se especifican en la model card. El LoRA se fusiona en el decodificador ONNX dinámico y el conjunto se cuantiza a 4 bits en bloque.

La innovación técnica principal es el empaquetado para transformers.js con soporte WebGPU: el decodificador conserva longitudes de prompt dinámicas y caché KV, lo que permite inferencia conversacional en el navegador. Los embeddings de tokens y el codificador visual se exportan en Q4 consistente. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en el navegador.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el codificador visual está incluido en Q4.
- Razonamiento básico y respuesta a instrucciones, heredado del modelo base Qwen3.5-0.8B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional embebido en una web: el modelo se carga con transformers.js y WebGPU directamente en el navegador del usuario, de modo que las conversaciones no salen del cliente y se facilita el cumplimiento del RGPD.
- Descripción de imágenes en aplicaciones de accesibilidad: al aceptar entrada image-text-to-text, puede generar texto alternativo o descripciones de imágenes subidas por el usuario sin enviar los datos a un servidor.
- Prototipado rápido de interfaces multimodales: desarrolladores que quieran validar una UX de chat con imagen y texto sin montar infraestructura de inferencia.
- Chatbot de soporte en entornos con requisitos de privacidad: al ejecutarse en el dispositivo, es adecuado para sectores regulados donde los datos no deben salir del navegador.
- Demo educativa de inferencia local: útil para enseñar cuantización Q4, ONNX y WebGPU en cursos de IA aplicada.
- Análisis ligero de capturas o documentos escaneados en cliente: combinando entrada visual y texto para extraer información básica sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,9 GB en Q4; en WebGPU la memoria se asigna desde la GPU del navegador, por lo que se recomienda al menos 4 GB de memoria gráfica disponible.
- GPU recomendadas: no hay datos oficiales; por el formato WebGPU, funcionaría mejor en GPUs integradas modernas y dedicadas con soporte WebGPU (por ejemplo, Apple Silicon, Intel Arc, AMD RDNA y NVIDIA RTX recientes).
- ¿Cabe en GPU de consumo? Sí, previsiblemente en la mayoría de GPUs de consumo con WebGPU y 4 GB o más de memoria gráfica; no se dispone de lista verificada.
- Opciones de despliegue: transformers.js con WebGPU (soporte oficial); otros runtimes como vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B DSGVO fine-tune (Q4, WebGPU) | 0,8 B | no disponible | Sí (image-text-to-text) | ONNX Q4 | Apache 2.0 | Hugging Face, 16 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | definido en config.json | Sí (según pipeline del base) | safetensors (previsiblemente) | Apache 2.0 | Hugging Face |
| Otros fine-tunes Qwen3.5-0.8B para WebGPU | 0,8 B | no disponible | variable | ONNX Q4 | variable | no disponible |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto con muy poca validación comunitaria: 16 descargas y 0 likes, sin issues ni discusión pública documentada.
- El ajuste DSGVO no está descrito: se desconoce qué datos se usaron, qué comportamiento se optimizó y si introduce sesgos específicos.
- Riesgo de alucinación inherente a un modelo de 0,8 B parámetros; no apto para tareas de alta precisión sin verificación.
- Idiomas soportados no declarados; el rendimiento en castellano no está verificado.
- La cuantización Q4 puede degradar la calidad respecto al modelo base en tareas de razonamiento o visión.
- Solo se documenta despliegue en transformers.js/WebGPU; no hay garantías de compatibilidad con otros runtimes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- La longitud de contexto concreta debe consultarse en el `config.json` del repositorio; no se indica en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkdie/qwen-3.5-0.8b-dsgvo-fine-webgpu
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Librería transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Documentación de WebGPU: https://developer.mozilla.org/es/docs/Web/API/WebGPU_API
