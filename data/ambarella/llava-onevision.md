# Ambarella/LLaVA-OneVision

## Resumen

LLaVA-OneVision es un modelo multimodal de visión y lenguaje que combina un codificador visual SO400M con el modelo de lenguaje Qwen-2.0 como backbone, orientado a comprensión y razonamiento conjunto sobre texto e imágenes. El modelo original fue desarrollado por el equipo LLaVA-VL (lmms-lab) y esta ficha corresponde a una redistribución publicada por Ambarella, orientada a su despliegue en el hardware de borde N1-655 mediante el SDK Cooper y Cooper Foundry.

La variante publicada en este repositorio es la de 7B parámetros (LLaVA-OneVision-Qwen2-7B), con resolución de entrada 3x384x384, lo que permite procesar imágenes de alta resolución mediante un esquema de mosaicos. El repositorio ocupa 13,9 GB e incluye pesos en formato tar para el dispositivo N1-655, además de la configuración de referencia.

Su relevancia radica en que permite ejecutar un modelo visión-lenguaje de 7B en hardware de borde con aceleración específica, algo poco habitual en esta categoría, donde la mayoría de despliegues se realizan en GPU de datacenter o consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language: codificador visual SO400M + LLM Qwen-2.0 (transformer) |
| Parametros totales | 7B (variante LLaVA-OneVision-Qwen2-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Tar específico para dispositivo N1-655 (repo de 13,9 GB); pesos de referencia en lmms-lab/llava-onevision-qwen2-7b-ov-chat |

## Arquitectura y entrenamiento

LLaVA-OneVision sigue el paradigma de proyección visual de la familia LLaVA: un codificador de visión SO400M (SigLIP) extrae representaciones de la imagen, que se proyectan al espacio de embeddings del modelo de lenguaje Qwen-2.0 mediante un conector entrenado. La resolución de entrada es 3x384x384, lo que implica un esquema de mosaicos de alta resolución para capturar detalle en imágenes grandes.

El entrenamiento y la composición exacta del dataset no se detallan en la información disponible; la model card remite al paper "LLaVA-OneVision: Easy Visual Task Transfer" (arXiv:2408.03326) para los detalles de entrenamiento, incluyendo las etapas de alineación y ajuste de instrucciones. No se especifica en la información proporcionada si hubo RLHF o DPO.

## Capacidades

- Comprensión de imágenes y razonamiento visual: respuesta a preguntas basadas en imágenes (image-grounded QA).
- Diálogo multimodal multi-turno entre texto e imágenes.
- Generación de texto condicionada por contenido visual.
- Tareas que requieren alineación entre información visual y textual (descripción, extracción de información de imágenes, razonamiento sobre escenas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo está orientado a instrucciones multimodales.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Inspección visual en el borde: despliegue en el dispositivo Ambarella N1-655 para analizar imágenes de cámaras en tiempo real (detección de objetos, descripción de escenas) sin enviar datos a la nube, gracias a la integración con Cooper SDK y Cooper Foundry.
- Asistencia en tareas de accesibilidad: descripción automática de imágenes para usuarios con discapacidad visual, aprovechando la resolución 3x384x384 para capturar detalle en escenas complejas.
- Procesamiento de documentos con imágenes: extracción de información de capturas, formularios o gráficos combinando el codificador visual con el razonamiento de Qwen-2.0.
- Diálogo multimodal en aplicaciones de atención al cliente: conversaciones multi-turno donde el usuario adjunta imágenes (productos, errores, documentos) y el modelo responde en contexto.
- Automatización de inventario y control de calidad: análisis de imágenes de productos en líneas de producción o almacenes, ejecutado localmente en hardware de borde.
- Sistemas de vigilancia y seguridad: generación de descripciones y alertas a partir de flujos de vídeo, con procesamiento local que reduce latencia y cumple requisitos de privacidad.
- Asistente de campo para técnicos: consulta de manuales e imágenes de equipos en dispositivos sin conectividad fiable, con el modelo ejecutándose en el N1-655.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 7B en precisión completa se requerirían del orden de 14-16 GB, y en cuantización de 4 bits aproximadamente 4-5 GB, pero estos valores no están confirmados para esta variante.
- GPU recomendadas: el repositorio está orientado específicamente al dispositivo Ambarella N1-655 (NPU de borde) mediante Cooper SDK 3.0.0 y Shepherd 1.6.14.
- Cabe en consumer GPU: no confirmado en la información disponible; el formato de pesos publicado es un tar específico para N1-655, no safetensors ni GGUF.
- Opciones de despliegue: Cooper SDK 3.0.0 + Shepherd 1.6.14 y Cooper Foundry 3.0 + Shepherd 1.6.14 para el N1-655. Para los pesos originales de referencia (lmms-lab/llava-onevision-qwen2-7b-ov-chat) se puede consultar la implementación de referencia LLaVA_OneVision, aunque no se detallan opciones de servidor en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLaVA-OneVision-Qwen2-7B (Ambarella, esta ficha) | 7B | No disponible | No disponible | Pesos tar para N1-655 en HF |
| llava-onevision-qwen2-7b-ov-chat (lmms-lab) | 7B | No disponible | No disponible | Pesos originales en HF |
| LLaVA-OneVision-Qwen2-0.5B (lmms-lab) | 0,5B | No disponible | No disponible | Pesos originales en HF |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de benchmarks ni de licencias que permitan una comparación rigurosa con alternativas de otros desarrolladores. La diferencia clave de esta ficha respecto a los pesos originales es el empaquetado para el dispositivo N1-655 de Ambarella.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia de los pesos originales (lmms-lab/llava-onevision-qwen2-7b-ov-chat) antes de cualquier despliegue en producción.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar descripciones o respuestas no fundamentadas en la imagen; se recomienda validación en aplicaciones críticas.
- Sesgos conocidos: no disponibles en la información proporcionada; los modelos visión-lenguaje heredan sesgos de sus datos de entrenamiento y del backbone Qwen-2.0.
- Limitaciones de contexto e idioma: no disponibles; la longitud de contexto y los idiomas soportados no se especifican.
- Formato de pesos propietario: el tar publicado está pensado para el N1-655 con Cooper SDK; no es directamente utilizable en vLLM, llama.cpp u otros servidores estándar sin conversión.
- Repositorio con muy poca tracción (5 descargas, 0 likes) y actualización reciente; conviene verificar la integridad de los pesos y la versión de Shepherd requerida (1.6.14).
- No se detallan datos de entrenamiento ni evaluaciones; el rendimiento real en tareas concretas debe medirse antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ambarella/LLaVA-OneVision
- Pesos para N1-655: https://huggingface.co/Ambarella/LLaVA-OneVision/blob/main/n1-655_llava_onevision_qwen2_7B.tar
- Pesos originales de referencia: https://huggingface.co/lmms-lab/llava-onevision-qwen2-7b-ov-chat
- Paper: https://arxiv.org/abs/2408.03326
- Implementación de referencia: https://github.com/LLaVA-VL/LLaVA-NeXT
- Cooper Shepherd: https://github.com/Ambarella-Inc/cooper-shepherd
