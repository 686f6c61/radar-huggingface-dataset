# hex-community/qwen-image-2512

## Resumen

Qwen-Image-2512 Lightning (8 steps) para el motor Héctor es una conversión cuantizada del modelo de generación de imágenes a partir de texto Qwen-Image-2512, desarrollado por el equipo Qwen, con el LoRA Lightning de 8 pasos de lightx2v fusionado en los pesos del transformer. La conversión la publica el usuario hex-community y está empaquetada en el contenedor HNF v10, un formato propio orientado a inferencia local en C++/CUDA mediante el motor Héctor.

El objetivo de esta versión es reducir el coste de inferencia de un modelo de difusión de gran tamaño para que pueda ejecutarse en GPU de consumo: el archivo ocupa 10,7 GB y el autor reporta unos 10 segundos por imagen a 1024×1024 con 8 pasos en una RTX 4070 Ti de 12 GB, sin guidance. La arquitectura subyacente es un transformer de difusión (DiT) con un codificador de texto derivado de Qwen2.5-VL y un VAE, cuantizados de forma agresiva en el contenedor HNF.

Su relevancia radica en demostrar que un modelo text-to-image de la familia Qwen puede ejecutarse en hardware de consumo con cuantización de 3 bits en los bloques DiT y sin capa de guidance, a cambio de una pérdida de fidelidad medible (error L2 del 11-15 % en los pesos del DiT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con codificador de texto Qwen2.5-VL (solo parte de texto) y VAE; LoRA Lightning fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Bloques DiT en `hq31_g16` (3,75 bits, grupos de 16 pesos, 120 bytes por 256 pesos), resto del DiT en HQ8, codificador de texto en HQ44, VAE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor propio del motor Hector); archivo `qwen-image-2512-lightning8-g16.v10.hnf` de 10,7 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen-Image-2512, un modelo de difusión con backbone DiT para generación de imágenes a partir de texto. Sobre él se fusiona el LoRA Lightning de 8 pasos de lightx2v, que permite muestrear en 8 pasos sin classifier-free guidance. La conversión realizada por hex-community introduce varios cambios respecto al original: se fusiona el LoRA en los pesos del transformer, se precomputa la modulación de timestep de cada bloque para los 8 pasos fijos de Lightning y se almacena como tablas en lugar de capas de modulación, se conserva únicamente la parte de texto del codificador Qwen2.5-VL (sin vision tower ni LM head), se reducen las convoluciones 3D causales del VAE a 2D para imagen única, y los tensores se renombran y reempaquetan en el contenedor HNF v10 con la cuantización descrita.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF/DPO. La innovación técnica destacable de esta versión es la cuantización `hq31_g16` de 3 bits con grupos de 16 pesos aplicada a los bloques DiT, que reduce el peso del modelo a 10,7 GB con un error L2 reportado del 11-15 % en esos pesos, junto con la precomputación de la modulación de timestep para los 8 pasos fijos.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en 8 pasos sin guidance.
- Resolución de salida de 1024×1024 según el ejemplo de uso del autor.
- Muestreo determinista mediante semilla (`--seed`).
- Inferencia local en C++/CUDA mediante el motor Héctor, con soporte para Windows x64 y Linux x64.
- No se documentan capacidades de edición de imagen, visión, audio, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (el codificador de texto es Qwen2.5-VL, pero no se especifican idiomas soportados).

## Casos de uso

- Generación de ilustraciones para prototipado rápido: con unos 10 segundos por imagen a 1024×1024 en una RTX 4070 Ti, el modelo permite iterar sobre prompts y semillas en un flujo de diseño local sin depender de servicios en la nube.
- Creación de assets para videojuegos y aplicaciones: la generación de imágenes únicas a 1024×1024 con semilla fija encaja en pipelines que necesitan variaciones reproducibles de fondos, iconos o texturas.
- Automatización de contenido para marketing: el muestreo en 8 pasos sin guidance simplifica el pipeline (no requiere doble pasada de CFG) y reduce el coste por imagen en entornos con GPU de consumo.
- Generación por lotes en estaciones de trabajo: el tamaño de 10,7 GB permite mantener el modelo cargado en GPU de 12 GB y procesar colas de prompts de forma continua.
- Investigación en cuantización de modelos de difusión: el formato `hq31_g16` y el error L2 reportado sirven como caso de estudio para evaluar el impacto de la cuantización de 3 bits en la calidad de imagen.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con el motor Héctor, las imágenes y los prompts no salen de la máquina, lo que es adecuado para contenido sensible.
- Evaluación comparativa de motores de inferencia: el mismo modelo base Qwen-Image-2512 puede compararse frente a otras implementaciones (por ejemplo, con el LoRA Lightning sin cuantizar) para medir la degradación introducida por la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es el tiempo de inferencia: aproximadamente 10 segundos por imagen a 1024×1024 con 8 pasos en una RTX 4070 Ti de 12 GB, desglosado en 9,1 s para el DiT, 0,35 s para el codificador de texto y 0,28 s para el VAE. También se reporta un error L2 del 11-15 % en los pesos del DiT cuantizados en `hq31_g16`.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 10,7 GB en disco; el autor lo ha ejecutado en una GPU de 12 GB (RTX 4070 Ti). No se han probado tarjetas con menos de 12 GB.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la única configuración verificada por el autor. No se dispone de datos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: sí, al menos en tarjetas de 12 GB como la RTX 4070 Ti.
- Opciones de despliegue: motor Héctor (C++/CUDA), versión `2026.12.08.1` o posterior, compilado desde `main`; soporte para Windows x64 y Linux x64. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato HNF v10 es propio del motor Héctor).
- Latencia y throughput estimados: unos 10 s por imagen a 1024×1024 y 8 pasos en RTX 4070 Ti; no se reporta throughput para otros tamaños ni resoluciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hex-community/qwen-image-2512 (HNF v10, 3 bits DiT) | no disponible | no disponible | ~10 s/imagen a 1024×1024 en RTX 4070 Ti, 8 pasos | Apache 2.0 | Hugging Face, motor Héctor |
| Qwen/Qwen-Image-2512 (original) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| lightx2v/Qwen-Image-2512-Lightning (LoRA) | no aplica (LoRA) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría. La diferencia principal de esta versión frente al modelo original y al LoRA por separado es el empaquetado en HNF v10 con cuantización de 3 bits en los bloques DiT y la precomputación de la modulación de timestep para los 8 pasos fijos.

## Limitaciones y advertencias

- La cuantización `hq31_g16` introduce un error L2 del 11-15 % en los pesos del DiT, lo que puede degradar la fidelidad de las imágenes respecto al modelo original.
- El modelo está fijado a 8 pasos de muestreo sin guidance; no admite configurar otros schedules de pasos ni escalas de guidance sin volver a los pesos originales.
- Solo se ha probado en una RTX 4070 Ti de 12 GB; el comportamiento en GPU con menos VRAM es desconocido.
- El formato HNF v10 es propietario del motor Héctor y requiere compilar dicho motor (versión `2026.12.08.1` o posterior); no es compatible con ecosistemas estándar como diffusers, ComfyUI o vLLM.
- El VAE se ha reducido a convoluciones 2D para imagen única, por lo que no se soporta generación de vídeo ni lotes con dimensión temporal.
- El codificador de texto conserva solo la parte de texto de Qwen2.5-VL, sin vision tower ni LM head; no hay capacidades multimodales de entrada.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni idiomas soportados; se remite a la model card original de Qwen-Image-2512 para el uso previsto y las limitaciones.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y del LoRA originales, así como el proyecto Héctor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hex-community/qwen-image-2512
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- LoRA Lightning: https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
