# Kalarislabs/Bujji-NVFP4

## Resumen

Bujji-NVFP4 es una exportación cuantizada en formato NVFP4 (FP4 con escalado por bloques, `e2m1`, bloque de 16) del modelo Kalarislabs/Bujji-26B-A4B-BF16, desarrollado por KalarisLabs. Se trata de un modelo de decisión ("system-1 decision model") orientado a tareas de clasificación y elección rápida dentro de pipelines de agentes, y no de un modelo conversacional de propósito general. La cuantización está pensada para aprovechar el hardware Blackwell de NVIDIA, que acelera nativamente operaciones FP4.

El checkpoint BF16 original se presenta como un modelo de 26B de parámetros con 4B activos (arquitectura MoE, según la nomenclatura A4B). Sin embargo, el repositorio cuantizado declara 14.119.310.926 parámetros reales en sus safetensors, una discrepancia que conviene verificar antes de desplegarlo en producción. El contexto, los idiomas y los datos de entrenamiento no están detallados en la model card disponible.

La relevancia de esta ficha radica en que ejemplifica una tendencia concreta: modelos especializados de decisión comprimidos a 4 bits para inferencia de baja latencia en GPUs Blackwell, con verificación de paridad de cuantización incluida por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (según nomenclatura A4B del modelo base); detalles no disponibles |
| Parametros totales | 14.119.310.926 (según safetensors del repo); el nombre del modelo base indica 26B |
| Parametros activos | 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`e2m1`, block-scaled, bloque de 16); 150 pesos cuantizados, 863 tensores en BF16 (router y norms) |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (block-scaled FP4 + BF16 mixto) |
| Tamano del repo | 18,0 GB (16,78 GiB de pesos) |
| Modelo base | Kalarislabs/Bujji-26B-A4B-BF16 |
| Herramienta de cuantizacion | Halo v1.3.0 (`quantize_to_lowp.py --verify`) |
| Huella SHA256 de pesos | 9b5690dfcd8ca355a98c1e62435b6db80116092562c78d9de3815db0c6fd9374 |
| Temperatura calibrada (T*) | 0,981511 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE), a juzgar por la nomenclatura "26B-A4B" (26B totales, 4B activos). La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones de inferencia.

La innovación técnica documentada está en la cuantización: exportación *weights-only* a NVFP4 con escalado por bloques de 16 elementos, manteniendo en BF16 el router de la MoE y las capas de normalización (863 tensores), y cuantizando 150 tensores de pesos. El autor reporta una verificación de paridad con `max dequant relerr = 0,0957` frente a una tolerancia de 0,25, y una precisión de referencia BF16 del 98,75% sobre una evaluación en vivo de 80 elementos. Estos datos son declaraciones del autor y no han sido replicados de forma independiente.

## Capacidades

- Generación de texto y clasificación/decisiones de tipo "system-1" (respuestas rápidas de elección o etiquetado).
- Diseñado como modelo de decisión dentro de sistemas de agentes, no como modelo conversacional principal.
- Soporte de tool calling / function calling: no disponible en la información.
- Razonamiento multi-paso y agentes: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. Aunque los tags incluyen `image-text-to-text` y `gemma4`, la model card no documenta capacidades multimodales verificadas.

## Casos de uso

- Enrutamiento de consultas en pipelines de agentes: usar el modelo como clasificador que decide qué herramienta o subagente debe atender una petición, aprovechando su naturaleza de modelo de decisión y su baja latencia en FP4.
- Filtrado y triaje de tickets de soporte: clasificar mensajes entrantes por categoría o urgencia antes de derivarlos a un modelo mayor, reduciendo coste por inferencia.
- Guardarraíles de contenido: evaluar si una respuesta generada por otro modelo cumple criterios de seguridad o política antes de mostrarla al usuario.
- Selección de respuesta en sistemas de muestreo múltiple: puntuar o elegir entre varias candidatas generadas por un LLM principal.
- Clasificación de intención en asistentes de voz o chat: decidir la acción siguiente en un flujo conversacional con latencia mínima.
- Evaluación automática en CI de pipelines de IA: usar el modelo como juez ligero para regresiones de calidad en entornos con GPUs Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas internas de la cuantización:

| Metrica | Valor |
|---|---|
| Error relativo máximo de desquantizacion | 0,0957 (tolerancia 0,25) |
| Precisión de referencia BF16 en eval en vivo (80 items) | 98,75% |
| Temperatura calibrada (T*) | 0,981511 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-18 GB para los pesos en NVFP4, más overhead de activaciones y KV cache (no cuantificado).
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 50xx) por el soporte nativo de FP4; el formato NVFP4 no es eficiente en arquitecturas anteriores.
- En GPUs consumer: viable en RTX 50xx con 24 GB o más; en RTX 40xx o A100/H100 requeriría desquantización a BF16, elevando el requisito a ~28 GB o más.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, TensorRT-LLM o llama.cpp no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión cuantizados en FP4) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre del modelo base indica 26B totales, pero los safetensors declaran 14.119.310.926 parámetros. Verificar antes de dimensionar el despliegue.
- Idiomas: solo inglés documentado; no apto para producción en castellano sin evaluación previa.
- Licencia Gemma: sujeta a los Gemma Terms of Use, con restricciones de uso comercial y obligaciones de atribución; revisar antes de integrar en productos.
- Modelo de decisión: no está pensado como generador conversacional general; su uso fuera del rol previsto puede degradar la calidad.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.
- La cuantización FP4 introduce pérdida de precisión (relerr máximo ~0,096); tareas sensibles a matices pueden degradarse respecto al BF16.
- Repositorio sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta); madurez y soporte inciertos.
- Sin datos de contexto máximo: no planificar aplicaciones con ventanas largas sin verificarlo empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Modelo base BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Hub principal (flagship): https://huggingface.co/Kalarislabs/Bujji
