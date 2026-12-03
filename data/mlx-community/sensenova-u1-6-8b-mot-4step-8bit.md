# mlx-community/SenseNova-U1.6-8B-MoT-4step-8bit

## Resumen

SenseNova-U1.6-8B-MoT-4step-8bit es un artefacto para Apple Silicon (MLX) del modelo SenseNova-U1.6-8B-MoT de SenseTime / SenseNova. Se trata de un modelo multimodal nativo y unificado que cubre generación de imagen a partir de texto, edición de imágenes por instrucción y respuesta visual a preguntas (VQA). La arquitectura es NEO-unify Mixture-of-Transformers con rectified flow en espacio de píxeles y sin VAE. U1.6 es un reentrenamiento sobre la arquitectura de U1.5 orientado a mejorar la estética y la precisión del texto renderizado en las imágenes.

Este artefacto concreto no es el checkpoint base, sino una conversión de formato: fusiona el LoRA oficial de destilación a 4 pasos en el flujo de generación, aplica un cast a bf16 y cuantiza a 8 bits con grupo de 64. El resultado se ejecuta con 4 pasos de muestreo y cfg 1, lo que reduce drásticamente el coste de inferencia frente a las variantes de 8 pasos. Los pesos están almacenados en el layout de claves del runtime MLX-Swift, con convoluciones en NHWC y lineales cuantizadas como weight/scales/biases.

El modelo suma 17.532.854.464 parámetros reales según safetensors (aunque la nomenclatura comercial lo etiqueta como 8B, probablemente por los parámetros activos o el flujo de generación), ocupa 19,9 GB en disco y está pensado para ejecutarse en hardware Apple con memoria unificada. Es relevante ahora porque demuestra que un modelo any-to-any de esta escala puede correr en un portátil de gama alta con latencias de 1,8 s para 1024² y 7,0 s para 2048².

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEO-unify Mixture-of-Transformers, rectified flow en espacio de píxeles, sin VAE |
| Parametros totales | 17.532.854.464 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con grupo de 64 (convención MLX); el base admite bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, layout NHWC y lineales cuantizadas) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NEO-unify Mixture-of-Transformers, una propuesta que combina un flujo de generación y un flujo de comprensión dentro de un mismo transformer multimodal. La generación de imagen utiliza rectified flow directamente en espacio de píxeles, prescindiendo de VAE, lo que simplifica el pipeline y evita la pérdida de detalle asociada a la compresión latente. U1.6 es un reentrenamiento sobre la arquitectura de U1.5 centrado en dos ejes: calidad estética y precisión del texto en las imágenes generadas.

Sobre el checkpoint base, este artefacto fusiona el LoRA oficial de destilación a 4 pasos (SenseNova-U1.6-8B-MoT-LoRA-4step-v1.0) en fp32 mediante W += (α/r)·BA sobre las 294 proyecciones del flujo de generación, y después aplica cast a bf16 y cuantización de 8 bits con grupo de 64. El adaptador solo modifica esas 294 proyecciones del flujo de generación, de modo que el flujo de comprensión (VQA) queda intacto respecto al base U1.6. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con control de resolución (1024² y 2048² verificados).
- Edición de imágenes por instrucción (instruction editing) mediante el flag `--edit-image` del runtime.
- Respuesta visual a preguntas (VQA) usando el flujo de comprensión de U1.6 sin modificar.
- Modelo any-to-any y multimodal nativo: unifica generación, edición y comprensión en una sola arquitectura.
- Destilación a 4 pasos con cfg 1, lo que permite inferencia rápida sin sacrificar demasiada fidelidad en prompts fotográficos.
- Soporte de modo think en la variante base (no es una característica específica de este tier destilado).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación de imágenes fotorrealistas en local: el modelo produce renders fotográficos con alta fidelidad a semilla fija (cos 0,9987 y 36,8 dB en prompts de paisaje), adecuado para ilustración y previsualización en estaciones de trabajo Apple Silicon sin depender de la nube.
- Edición de imágenes por instrucción: mediante `--edit-image`, permite modificar una imagen existente con una descripción textual, útil para retoque rápido y variaciones de producto en flujos de diseño.
- Generación de carteles e infografías con texto: U1.6 mejora la precisión de etiquetas densas; en la infografía de cuatro pasos imprime cada etiqueta una sola vez, lo que lo hace apto para material promocional con texto integrado.
- Respuesta visual a preguntas (VQA): el flujo de comprensión de U1.6 permite interrogar imágenes sobre su contenido, útil para accesibilidad, catalogación automática y extracción de información visual.
- Prototipado rápido en portátil: con 1,8 s por imagen a 1024² y 7,0 s a 2048² en un M5 Max, encaja en iteración creativa interactiva y pruebas de concepto sin GPU dedicada.
- Generación de assets para videojuegos y aplicaciones: la resolución 2048² y la coherencia fotográfica permiten producir texturas y fondos directamente en el equipo del artista.
- Investigación en modelos any-to-any: al ser un artefacto MLX de código abierto con licencia Apache-2.0, sirve para estudiar destilación, cuantización y arquitecturas sin VAE en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| Resolución 1024² | 1,8 s (≈0,43 s por paso) |
| Resolución 2048² | 7,0 s (≈1,74 s por paso) |
| Memoria en disco | 19,9 GB |
| Memoria residente tras carga | 18,95 GB |
| Pico de memoria a 1024² | 19,6 GB |
| Pico de memoria a 2048² | 20,1 GB |
| Fidelidad 8-bit vs bf16 (paisaje) | cos 0,9987 / 36,8 dB |
| Fidelidad 8-bit vs bf16 (retrato) | cos 0,9998 / 44,0 dB |
| Fidelidad 8-bit vs bf16 (prompts con texto) | cos 0,42–0,95 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 19-20 GB residentes; se recomienda un equipo con al menos 24 GB de memoria unificada para margen operativo.
- Hardware validado: Apple M5 Max (memoria unificada), con latencias de 1,8 s a 1024² y 7,0 s a 2048².
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que este artefacto está en formato MLX para Apple Silicon; para CUDA habría que usar el checkpoint base o su implementación de referencia.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en chips con 24 GB o más de memoria unificada (M-series Pro/Max/Ultra). No está pensado para GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: runtime `sensenova-u1-swift` (MLX-Swift) ≥ 0.8.0, variante `u1.6-4step-8bit` (`SenseNovaVariant.u16Turbo8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 1,8 s por imagen a 1024² y 7,0 s a 2048² en M5 Max con reclamación exclusiva de GPU; repetibilidad dentro de 0,1 s a 1024².

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-8B-MoT-4step-8bit | 17.532.854.464 | no disponible | Any-to-any MLX, 4 pasos, 8 bits | Apache-2.0 | Hugging Face (mlx-community) |
| SenseNova-U1.6-8B-MoT (base) | no disponible | no disponible | Any-to-any, flujo completo | Apache-2.0 | Hugging Face (sensenova) |
| SenseNova-U1.5 8step-v2 | no disponible | no disponible | Any-to-any, 8 pasos | Apache-2.0 | Hugging Face (sensenova) |

Frente a U1.5 8step-v2, U1.6 produce un draw distinto (cos 0,28–0,92) y mejora el texto denso multi-etiqueta, aunque empeora en carteles minimalistas con marcas extra o tipografía pequeña corrupta. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits es fiel en prompts fotográficos, pero menos estable en prompts con mucho texto (cos 0,42–0,95 frente al merge bf16); la tipografía puede variar entre precisiones.
- En carteles minimalistas con título, U1.6 añade marcas extra o tipografía pequeña corrupta; el problema persiste en el merge bf16, por lo que es del adaptador y no de la cuantización.
- El adaptador de 4 pasos solo modifica el flujo de generación; las respuestas de VQA provienen del flujo de comprensión de U1.6, que difiere del de U1.5.
- No están disponibles en U1.6 el tier multi-turno TailSteer, los tiers de pose ni la ventana de relleno de 16 GB, que son exclusivos de U1.5.
- El modo think es una característica del tier base, no específica de este artefacto destilado.
- Riesgo de alucinación visual y de texto: no se han publicado evaluaciones formales al respecto en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del checkpoint base y del LoRA upstream.
- Este artefacto es una conversión de formato con modificaciones; debe citarse como tal y no como el modelo original.

## Enlaces

- [Hugging Face: mlx-community/SenseNova-U1.6-8B-MoT-4step-8bit](https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-4step-8bit)
- [Modelo base: sensenova/SenseNova-U1.6-8B-MoT](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT)
- [LoRA de destilación: sensenova/SenseNova-U1.6-8B-MoT-LoRAs](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs)
- [Mirror del LoRA: xocialize/SenseNova-U1.6-8B-MoT-LoRAs](https://huggingface.co/xocialize/SenseNova-U1.6-8B-MoT-LoRAs)
- [Runtime MLX-Swift: xocialize/sensenova-u1-swift](https://github.com/xocialize/sensenova-u1-swift)
- [Implementación de referencia: OpenSenseNova/SenseNova-U1](https://github.com/OpenSenseNova/SenseNova-U1)
- [Paper U1.5 (arXiv:2609.11929)](https://arxiv.org/abs/2609.11929)
- [Paper U1 (arXiv:2605.12500)](https://arxiv.org/abs/2605.12500)
