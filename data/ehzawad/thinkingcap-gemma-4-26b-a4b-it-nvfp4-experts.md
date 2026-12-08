# ehzawad/ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts

## Resumen

ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts es una versión cuantizada a NVFP4 (FP4 de NVIDIA, 4 bits) del modelo bottlecapai/ThinkingCap-gemma-4-26B-A4B-it, un modelo de arquitectura Mixture of Experts (MoE) construido sobre la familia Gemma 4 de Google. La cuantización ha sido realizada por el usuario ehzawad mediante compressed-tensors y llm-compressor, y está empaquetada para su uso con vLLM. El modelo base combina capacidades de razonamiento ("thinking"), uso agéntico y procesamiento de imagen y texto (pipeline image-text-to-text).

El nombre indica 26B parámetros totales con 4B activos por token (A4B), aunque los safetensors del repositorio reportan 16.552.535.856 parámetros reales, una discrepancia que conviene tener en cuenta. El repositorio pesa 20,3 GB y está pensado para servir el modelo en hardware NVIDIA con soporte de FP4, reduciendo los requisitos de VRAM frente a la versión en BF16.

La relevancia de esta ficha es doble: por un lado, muestra el estado de las técnicas de cuantización de precisión ultra-baja (NVFP4) aplicadas a modelos MoE multimodales; por otro, su licencia es estrictamente de investigación y no comercial, y el acceso está restringido (gated), lo que limita su uso en producción. Es un artefacto técnico para experimentación, no un modelo listo para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4, transformer multimodal |
| Parametros totales | 16.552.535.856 (según safetensors); el nombre indica 26B |
| Parametros activos | 4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA), empaquetado con compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | ehzawad-research-noncommercial-1.0 (solo investigación, no comercial) |
| Formato de pesos | safetensors (compressed-tensors), pensado para vLLM |
| Modalidad | image-text-to-text (visión y lenguaje) |
| Modelo base | bottlecapai/ThinkingCap-gemma-4-26B-A4B-it |
| Librería de inferencia | vLLM |
| Acceso | Restringido (gated) |
| Tamaño del repositorio | 20,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Gemma 4 con capacidades multimodales (entrada de imagen y texto). La nomenclatura A4B indica que, de los 26B parámetros nominales, se activan aproximadamente 4B por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación alta. Los safetensors del repositorio cuantizado reportan 16,55B parámetros, posiblemente por el empaquetado FP4 y la forma en que se contabilizan los expertos.

Esta versión concreta no ha sido reentrenada: es una cuantización post-entrenamiento a NVFP4 realizada con llm-compressor y el formato compressed-tensors. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas específicas de esta variante más allá del propio esquema de cuantización FP4, que reduce el peso de los expertos a 4 bits para abaratar el almacenamiento y la inferencia en GPUs NVIDIA compatibles.

## Capacidades

- Generación de texto y razonamiento: el nombre "ThinkingCap" sugiere un modo de razonamiento extendido (etiquetas think), aunque no se documenta explícitamente en la información disponible.
- Procesamiento de imagen y texto: pipeline image-text-to-text, por lo que acepta imágenes junto a instrucciones textuales.
- Uso agéntico: la model card incluye la etiqueta "agentic", lo que apunta a soporte para flujos multi-paso.
- Posible soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): visión confirmada; audio y modo thinking no confirmados.

## Casos de uso

- Investigación en cuantización FP4: servir el modelo con vLLM en GPUs NVIDIA con soporte NVFP4 para medir la degradación de calidad frente al modelo base en BF16. Es adecuado porque el artefacto está empaquetado específicamente para ese stack.
- Evaluación de modelos MoE multimodales: comparar el rendimiento de un MoE con 4B activos frente a modelos densos de tamaño similar en tareas de imagen y texto, dentro de un entorno de laboratorio.
- Prototipado de asistentes con visión: construir demos que reciban una imagen y una pregunta y generen una respuesta razonada, aprovechando la modalidad image-text-to-text.
- Experimentos de razonamiento agéntico: probar cadenas de pasos con el modelo como planificador en entornos controlados, dado el etiquetado "agentic".
- Estudio de eficiencia de memoria: medir la VRAM ocupada por un MoE de 16,5B parámetros en FP4 frente a su versión BF16, útil para investigar despliegues en hardware limitado.
- Benchmarking de pipelines vLLM: validar la integración de pesos compressed-tensors y NVFP4 en versiones recientes de vLLM y documentar latencias y throughput.
- Docencia y formación: usar el modelo como ejemplo práctico de cuantización de precisión ultra-baja en cursos de ingeniería de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 20,3 GB, por lo que se necesita al menos ~21-24 GB de VRAM para cargar los pesos, más overhead de KV cache y activaciones.
- GPU recomendadas: GPUs NVIDIA con soporte de FP4 (arquitecturas Blackwell, como B200) para aprovechar NVFP4; en GPUs Ampere o Hopper puede requerirse de-cuantización o soporte parcial.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 4090 (24 GB) si el runtime soporta el formato, aunque el margen es ajustado y depende de la longitud de contexto.
- Opciones de despliegue: vLLM (soporte nativo declarado); llama.cpp y Ollama no están confirmados para NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts | 16,55B (nominal 26B) | 4B | no disponible | Research non-commercial | Gated |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it (base) | 26B | 4B | no disponible | no disponible | Público en HF |
| Gemma 4 (familia base de Google) | variable | variable | no disponible | Términos Gemma | Público en HF |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia estrictamente de investigación y no comercial: prohibido el uso en productos o servicios comerciales.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Cuantización FP4: puede degradar la calidad respecto al modelo base en tareas sensibles, especialmente razonamiento matemático y generación de código.
- Compatibilidad de hardware limitada: NVFP4 requiere GPUs NVIDIA con soporte específico; en otras GPUs el rendimiento puede ser deficiente o el modelo no cargar.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no documentados, pero heredados del modelo base y de sus datos de entrenamiento.
- Idiomas y contexto: no disponibles, lo que impide planificar despliegues multilingües o de contexto largo con garantías.
- Discrepancia de parámetros: el nombre indica 26B y los safetensors 16,55B; conviene verificar el conteo real antes de dimensionar hardware.
- Repositorio con pocas descargas (42) y sin likes: poca validación comunitaria; usar con cautela en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ehzawad/ThinkingCap-gemma-4-26B-A4B-it-NVFP4-experts
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
