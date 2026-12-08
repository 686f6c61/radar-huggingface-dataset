# nchapman/Ternary-Bonsai-2-2B-warp34

## Resumen

Ternary-Bonsai-2-2B-warp34 es una reempaquetado cuantizado en 5 trits (1,75 bits por peso) del modelo multimodal prism-ml/Ternary-Bonsai-2-2B-mlx-2bit, desarrollado por PrismML. El autor de esta variante es nchapman, que aplica un esquema de empaquetado base-3 exacto denominado PTQ1_0 sobre el tronco lingüístico ternario puro del modelo original, manteniendo además una torre de visión calibrada en 4 bits (W4A16-HGPTQ). El resultado es un paquete multimodal completo de aproximadamente 0,66 GiB en VRAM, pensado para inferencia local rápida en GPUs de gama baja y dispositivos edge.

El modelo resuelve el problema de desplegar un modelo conversacional con capacidades de visión y código en hardware con 2 GB o más de memoria, algo inviable con pesos en FP16. La arquitectura subyacente es de tipo transformer con tronco ternario (W1.58), derivada de la familia Qwen 3.5 según la etiqueta `qwen3_5`, y con un total de 1.303.536.448 parámetros reales según los safetensors. La longitud de contexto no está disponible en la información proporcionada.

La relevancia actual reside en la combinación de tres factores: cuantización ternaria pura con rotación Hadamard (H_512) para preservar la calidad, empaquetado de 5 trits que reduce el tamaño un 16 % respecto a 2 bits, y un runtime específico (warp34) con kernels CUDA propios que decodifican de forma nativa tanto los pesos `weight_5trit` como la torre de visión. Todo ello bajo licencia Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tronco ternario W1.58, etiqueta de familia qwen3_5 |
| Parametros totales | 1.303.536.448 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria pura W1.58 empaquetada en 5 trits (1,75 bpw, esquema PTQ1_0); torre de visión en W4A16-HGPTQ (4 bits); escalas de grupo en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers), empaquetado `weight_5trit` para warp34 |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint ternario de PrismML. El tronco lingüístico emplea pesos ternarios puros en el esquema W1.58, con una rotación Hadamard H_512 y signos pre-plegados que reducen el error de cuantización. Sobre ese tronco se aplica un reempaquetado exacto en base 3 de 5 trits por grupo, lo que da 1,75 bits por peso, un 16 % menos que un esquema de 2 bits. Los embeddings (`embed_tokens`) y la cabeza de salida (`lm_head`) también están en 5 trits. La torre de visión se cuantiza de forma independiente con W4A16-HGPTQ calibrado, de modo que el paquete conserva la capacidad multimodal completa.

El autor declara paridad bit-exacta y sin pérdida con el modelo upstream de PrismML, es decir, el reempaquetado no introduce degradación adicional respecto al checkpoint ternario original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es el propio formato de empaquetado de 5 trits y su decodificación nativa en los kernels CUDA de warp34, que según la model card resulta más rápido que un esquema de 2 bits en ese runtime.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas en formato chat.
- Generación de código, según la model card orientada a "coding".
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): descripción de imágenes, VQA y tareas multimodal.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en dispositivos edge: con 0,66 GiB de VRAM, el modelo puede ejecutarse en placas con 2 GB de memoria y mantener conversaciones multi-turno sin conexión, útil en entornos con requisitos de privacidad o sin red.
- Descripción y etiquetado de imágenes en local: la torre de visión en 4 bits permite clasificar, describir o extraer información de imágenes en un portátil, integrándose en flujos de catalogación de fotos o accesibilidad.
- Autocompletado y asistencia de código en el IDE: el modelo puede generar fragmentos de código y explicaciones dentro de un plugin local, sin enviar el código a servicios externos, gracias a su naturaleza compacta y a la licencia Apache-2.0.
- Prototipado rápido de aplicaciones multimodales: sirve como modelo de referencia para validar pipelines image-text-to-text antes de escalar a los tamaños 4B, 9B o 27B de la misma serie, que comparten formato y runtime.
- Chatbot de soporte en kioscos o terminales empotrados: al caber en GPUs integradas o aceleradores de bajo consumo, permite desplegar atención al cliente básica en hardware sin refrigeración dedicada.
- Investigación en cuantización extrema: el formato de 5 trits y la rotación Hadamard lo convierten en un banco de pruebas para estudiar la degradación de calidad en regímenes por debajo de 2 bits por peso, comparando con el checkpoint upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 0,66 GiB según la model card (0,71 GB en disco).
- GPU recomendadas: cualquier GPU con 2 GB o más de memoria; el runtime warp34 está optimizado para CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y en dispositivos edge con 2 GB o más de memoria.
- Opciones de despliegue: warp34 (`warp34 serve nchapman/Ternary-Bonsai-2-2B-warp34`); la librería declarada es transformers, aunque el formato `weight_5trit` requiere decodificación específica de warp34.
- Latencia y throughput: no disponibles. La model card afirma que el empaquetado de 5 trits corre más rápido que 2 bits en los kernels CUDA de warp34, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-warp34 | 1.303.536.448 | no disponible | 5 trits (1,75 bpw) + visión 4 bits | Apache-2.0 | Hugging Face, runtime warp34 |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit (upstream) | no disponible | no disponible | 2 bits ternario | Apache-2.0 | Hugging Face, MLX |
| nchapman/Ternary-Bonsai-2-4B-warp34 | no disponible | no disponible | 5 trits, 1,23 GiB | Apache-2.0 | Hugging Face |
| nchapman/Ternary-Bonsai-2-9B-warp34 | no disponible | no disponible | 5 trits, 2,20 GiB | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantización ternaria de 1,75 bpw: la pérdida de calidad frente a un modelo en FP16 del mismo tamaño es esperable, aunque el autor declara paridad exacta con el checkpoint ternario upstream.
- La decodificación del formato `weight_5trit` depende de warp34; otros runtimes como llama.cpp, vLLM u Ollama no están confirmados como compatibles.
- Riesgo de alucinación inherente a modelos de 1,3 mil millones de parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano sin evaluación previa.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de PrismML y de los datos de entrenamiento originales.
- El número de descargas (47) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; no hay informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/Ternary-Bonsai-2-2B-warp34
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantización: https://github.com/nchapman/warp34-quant-lab
- Variante 4B: https://huggingface.co/nchapman/Ternary-Bonsai-2-4B-warp34
- Variante 9B: https://huggingface.co/nchapman/Ternary-Bonsai-2-9B-warp34
- Variante 27B: https://huggingface.co/nchapman/Ternary-Bonsai-2.5-27B-warp34
