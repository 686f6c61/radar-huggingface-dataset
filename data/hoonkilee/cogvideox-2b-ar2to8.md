# HoonkiLee/CogVideoX-2b-AR2to8

## Resumen

CogVideoX-2b-AR2to8 es una versión cuantizada del modelo de generación de vídeo texto-a-vídeo CogVideoX-2b de THUDM (Zhipu AI / Tsinghua), publicada por el usuario HoonkiLee. La cuantización emplea un método denominado Any-Rate (AR), que permite seleccionar dinámicamente el ancho de bits de 2 a 8 tanto en el transformer de difusión como en el codificador de texto T5, dejando el VAE sin cuantizar. El resultado es un checkpoint de aproximadamente 1.780 millones de parámetros empaquetados en 8,1 GB de repositorio.

El modelo base CogVideoX-2b es un transformer de difusión para vídeo con atención 3D completa, entrenado por THUDM y publicado con licencia Apache 2.0. Esta variante AR no modifica la arquitectura ni el proceso de entrenamiento: es una conversión de pesos orientada a reducir el coste de memoria y cómputo en inferencia, manteniendo la compatibilidad con el pipeline `CogVideoXPipeline` de la librería diffusers.

La relevancia de esta ficha es acotada: se trata de una conversión comunitaria con muy poca adopción (8 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados. Resulta útil como referencia para quienes exploran cuantización de modelos de difusión de vídeo, pero no debe considerarse un modelo de producción validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) para vídeo, con codificador de texto T5 y VAE; atención espacio-temporal 3D |
| Parámetros totales | 1.776.727.872 (según safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el prompt de texto está limitado por el encoder T5 del modelo base, típicamente 226 tokens; no confirmado en la información proporcionada) |
| Tipos de cuantización | Any-Rate (AR) con anchos de bits seleccionables: 2, 2,5, 3, 3,5, 4, 6 y 8 bits; aplicado al transformer y al encoder T5; VAE sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compatible con diffusers (`CogVideoXPipeline`) |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de CogVideoX-2b: un transformer de difusión que procesa latentes de vídeo con atención 3D, acompañado de un VAE para codificar y decodificar fotogramas y de un encoder de texto T5 para condicionar la generación. Esta variante no incluye reentrenamiento ni ajuste fino; es una conversión de pesos mediante cuantización Any-Rate, que asigna anchos de bits variables (de 2 a 8) a las distintas capas o tensores del transformer y del T5, preservando el VAE en precisión original.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO), ni sobre el procedimiento exacto de calibración de la cuantización AR. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El pipeline declarado es `diffusers.CogVideoXPipeline`, lo que implica que la carga y el uso siguen la interfaz estándar de diffusers para CogVideoX.

## Capacidades

- Generación de vídeo a partir de prompts de texto (text-to-video) mediante difusión.
- Selección de ancho de bits en inferencia entre 2, 2,5, 3, 3,5, 4, 6 y 8 bits, lo que permite intercambiar calidad por memoria y velocidad.
- Compatibilidad con el ecosistema diffusers a través de `CogVideoXPipeline`.
- Cuantización aplicada tanto al transformer como al encoder de texto T5, con VAE intacto.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking; no aplica a un modelo de difusión de vídeo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Prototipado rápido de texto-a-vídeo en entornos con VRAM limitada: usar el modo de 2 o 3 bits para generar clips de prueba en GPUs de consumo, aceptando menor fidelidad visual a cambio de que el modelo quepa en memoria.
- Investigación en cuantización de modelos de difusión: comparar la calidad de salida entre los distintos anchos de bits (2 a 8) sobre el mismo prompt para estudiar la degradación introducida por AR.
- Generación de storyboards o previsualizaciones: producir clips cortos de baja resolución para validar una idea narrativa antes de recurrir a un modelo de mayor calidad.
- Evaluación de pipelines diffusers: servir como checkpoint de prueba para verificar la integración de `CogVideoXPipeline` con pesos cuantizados en un entorno de CI.
- Docencia y demostraciones: ilustrar el funcionamiento de la difusión de vídeo con un modelo pequeño (1,78 mil millones de parámetros) que cabe en hardware asequible.
- Experimentación con decodificación y postprocesado: usar las salidas del modelo como entrada para pipelines de interpolación de fotogramas o upscaling, donde la calidad absoluta del clip no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de vídeo (FVD, CLIP score, etc.) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repo ocupa 8,1 GB, por lo que la inferencia en el ancho de 8 bits requiere al menos esa cantidad más el overhead del VAE y del pipeline; los modos de 2 a 4 bits reducen sustancialmente la huella, aunque no se documentan cifras exactas.
- GPU recomendadas: no especificadas por el autor. Por tamaño, es plausible en GPUs de consumo con 12-24 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) en los modos de menor ancho de bits; para los modos de 6-8 bits se recomiendan GPUs de 24 GB o superiores (RTX 4090, A100, H100).
- Cabe en GPU de consumo: probablemente sí en los modos de 2-4 bits, aunque no está verificado en la información disponible.
- Opciones de despliegue: diffusers con `CogVideoXPipeline`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / prompt | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CogVideoX-2b-AR2to8 (este) | 1.776.727.872 | no disponible | Apache 2.0 | Hugging Face, diffusers | Cuantización AR de 2 a 8 bits, comunidad, 8 descargas |
| THUDM/CogVideoX-2b (base) | ~2 mil millones (no confirmado en la información) | no disponible | Apache 2.0 | Hugging Face, diffusers | Pesos originales sin cuantizar; referencia de calidad |
| Otros modelos texto-a-vídeo de tamaño similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre esta variante y el modelo base, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo comunitario con adopción mínima (8 descargas, 0 likes): no hay validación externa de calidad ni de estabilidad.
- Sin benchmarks publicados: se desconoce la degradación real de calidad respecto a CogVideoX-2b en cada ancho de bits.
- La cuantización a 2-3 bits puede introducir artefactos visuales y pérdida de coherencia temporal; no documentado por el autor.
- Riesgo de alucinación visual y de prompts mal interpretados, inherente a los modelos de difusión texto-a-vídeo.
- Idiomas soportados no declarados; el encoder T5 del modelo base está orientado principalmente al inglés, aunque no se confirma en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de THUDM/CogVideoX-2b conviene verificar los términos del modelo base y de sus dependencias (T5, VAE).
- No apto para producción sin evaluación previa: falta documentación de calibración, hardware probado y latencias.
- El VAE no está cuantizado, por lo que su huella de memoria se suma a la del transformer en todos los modos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoonkiLee/CogVideoX-2b-AR2to8
- Modelo base: https://huggingface.co/THUDM/CogVideoX-2b
- Repositorio de referencia de CogVideoX (THUDM): no disponible en la información proporcionada
- Paper de CogVideoX: no disponible en la información proporcionada
- Demo oficial: no disponible en la información proporcionada
