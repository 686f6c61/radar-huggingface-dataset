# mlx-community/SenseNova-U1.6-8B-MoT-4step-4bit

## Resumen

SenseNova-U1.6-8B-MoT-4step-4bit es un artefacto para Apple Silicon (MLX) del modelo SenseNova-U1.6-8B-MoT desarrollado por SenseTime / SenseNova. Se trata de un modelo multimodal nativo y unificado que cubre generación de imágenes a partir de texto, edición de imágenes por instrucción y respuesta visual a preguntas (VQA), todo dentro de una única arquitectura NEO-unify Mixture-of-Transformers con rectified flow en espacio de píxeles y sin VAE. La versión U1.6 es un reentrenamiento sobre la arquitectura U1.5 orientado a mejorar la estética y la precisión del texto renderizado en las imágenes.

Este artefacto concreto, publicado por mlx-community, incorpora la LoRA oficial de destilación a 4 pasos fusionada en el flujo de generación y una cuantización de 4 bits (grupo 64) de los flujos del modelo. El resultado es un checkpoint de 11,8 GB en disco que se ejecuta con 4 pasos de muestreo y cfg 1, lo que reduce drásticamente el coste de inferencia frente al modelo base. Está pensado para ejecutarse en hardware Apple Silicon mediante el runtime MLX-Swift `sensenova-u1-swift`.

Su relevancia actual radica en que permite llevar un modelo multimodal de generación y comprensión de imágenes a equipos de sobremesa con GPU integrada de Apple, con latencias de 1,7 s para 1024² y 6,9 s para 2048² en un M5 Max, manteniendo licencia Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEO-unify Mixture-of-Transformers (MoE de transformadores), rectified flow en espacio de píxeles, sin VAE |
| Parametros totales | 17.532.854.464 (17,53 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con grupo 64 (convención MLX, bloque `quantization` en `config.json`); el modelo base admite bf16 |
| Idiomas soportados | no disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, layout NHWC para convoluciones; lineales cuantizadas como `weight`/`scales`/`biases`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura NEO-unify Mixture-of-Transformers, una propuesta multimodal nativa que unifica el flujo de generación de imágenes y el flujo de comprensión visual en un mismo backbone de tipo mezcla de transformadores. La generación utiliza rectified flow directamente en espacio de píxeles, prescindiendo de un VAE, lo que simplifica el pipeline y evita la pérdida de información asociada a la compresión latente. El checkpoint procede de un reentrenamiento (U1.6) sobre la arquitectura U1.5, orientado específicamente a mejorar la calidad estética y la exactitud del texto renderizado en las imágenes generadas.

Sobre el checkpoint base se ha aplicado la LoRA oficial de destilación a 4 pasos (`SenseNova-U1.6-8B-MoT-LoRA-4step-v1.0`), fusionada en fp32 como W += (α/r)·BA sobre las 294 proyecciones del flujo de generación y posteriormente casteada. Después se aplicó una cuantización de 4 bits con grupo 64 a los flujos del modelo. El adaptador afecta únicamente al flujo de generación, por lo que el flujo de comprensión (VQA) permanece intacto respecto al modelo base U1.6. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con 4 pasos de muestreo y cfg 1.
- Edición de imágenes por instrucción (`--edit-image` en el runtime).
- Respuesta visual a preguntas (VQA) sobre imágenes (`--vqa` en el runtime).
- Modelo multimodal nativo any-to-any: texto, imagen y pares imagen-texto en un mismo backbone.
- Renderizado de texto en imagen: destacado en escenarios de múltiples etiquetas densas (infografías), donde U1.6 imprime cada etiqueta una sola vez frente a la duplicación observada en U1.5.
- Modo think (etiquetas think): funcionalidad del modelo base, no del adaptador de 4 pasos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso basado en agentes.

## Casos de uso

- Generación de ilustraciones y fotografías sintéticas: el modelo produce imágenes de 1024² en 1,7 s en un M5 Max, adecuado para prototipado rápido de conceptos visuales en estudios de diseño que trabajen en macOS.
- Creación de infografías y carteles con texto denso: U1.6 mejora la precisión del texto renderizado en escenarios de múltiples etiquetas, lo que permite generar material divulgativo con rótulos legibles en una sola pasada de 4 pasos.
- Edición de imágenes por instrucción: el runtime admite `--edit-image`, útil para retocar fotografías de producto o modificar composiciones sin reentrenar ni recurrir a herramientas externas.
- Asistencia a personas con discapacidad visual: la capacidad de VQA permite describir imágenes o responder preguntas sobre su contenido, ejecutándose localmente en un portátil Apple Silicon.
- Generación de variantes visuales para marketing: con 4 pasos y cfg 1, el coste por imagen es bajo, lo que facilita producir lotes de propuestas creativas a partir de descripciones de estilo, composición e iluminación.
- Investigación en modelos multimodales unificados: al ser un artefacto MLX con licencia Apache-2.0, sirve como base para experimentar con destilación, cuantización y arquitecturas sin VAE en hardware de consumo.
- Automatización de documentación técnica: generación de diagramas e infografías con etiquetas correctas para manuales, aprovechando la mejora en texto denso de U1.6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card proporciona métricas de fidelidad y rendimiento medidas internamente:

| Metrica | Valor |
|---|---|
| Memoria en disco | 11,8 GB |
| Memoria residente tras carga | 11,22 GB |
| Pico de memoria a 1024² | 11,9 GB |
| Pico de memoria a 2048² | 12,4 GB |
| Latencia 1024² (M5 Max) | 1,7 s (~0,43 s por paso) |
| Latencia 2048² (M5 Max) | 6,9 s (~1,74 s por paso) |
| Similitud coseno 4-bit vs bf16 (paisaje) | 0,980 / 25,2 dB |
| Similitud coseno 4-bit vs bf16 (retrato) | 0,991 / 28,3 dB |
| Similitud coseno 4-bit vs bf16 (texto denso) | 0,42–0,95 |
| Similitud coseno vs U1.5 8step-v2 | 0,28–0,92 |

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 11,22 GB residentes tras carga; pico de 11,9 GB a 1024² y 12,4 GB a 2048².
- Hardware objetivo: Apple Silicon con GPU integrada; las mediciones oficiales se realizaron en un M5 Max.
- No cabe en GPUs de consumo NVIDIA de 8 GB; requiere al menos 12 GB de memoria unificada en el ecosistema Apple.
- Despliegue: runtime `sensenova-u1-swift` (MLX-Swift) versión ≥ 0.8.0, variante `u1.6-4step-4bit` (`SenseNovaVariant.u16Turbo4`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el artefacto es específico de MLX.
- Latencia y throughput: 1,7 s por imagen a 1024² y 6,9 s a 2048² en M5 Max, con 4 pasos y cfg 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-8B-MoT-4step-4bit | 17,53 mil millones | no disponible | Multimodal unificado MLX, 4 pasos | Apache-2.0 | Hugging Face (mlx-community) |
| SenseNova-U1.6-8B-MoT (base) | 17,53 mil millones | no disponible | Multimodal unificado, sin destilar | Apache-2.0 | Hugging Face (sensenova) |
| SenseNova-U1.5 8step-v2 | no disponible | no disponible | Multimodal unificado, 8 pasos | Apache-2.0 | Hugging Face (sensenova) |

La comparación con modelos de otras familias (por ejemplo, generadores texto-imagen con VAE o modelos de difusión latente) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- En prompts de texto denso, la cuantización a 4 bits produce resultados menos estables entre precisiones (coseno 0,42–0,95 frente al merge bf16), aunque las etiquetas de las infografías se escriben correctamente en todas las precisiones.
- En carteles minimalistas con título, el modelo añade marcas extrañas o texto pequeño corrupto; el problema persiste en el merge bf16, por lo que se atribuye al adaptador y no a la cuantización.
- El adaptador modifica únicamente las 294 proyecciones del flujo de generación; el flujo de comprensión (VQA) es el de U1.6 y difiere del de U1.5, por lo que las respuestas no son comparables con las de la generación anterior.
- No están disponibles en U1.6: el tier multi-turno TailSteer, los tiers de pose y la ventana de relleno de 16 GB, que son exclusivos de U1.5.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación visual y de texto en imágenes no cuantificado en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el artefacto es una conversión de formato con modificaciones (fusión de LoRA, casteo a bf16, cuantización) que deben conservarse y atribuirse según la propia model card.
- Dependencia estricta del runtime MLX-Swift `sensenova-u1-swift` ≥ 0.8.0; no es portable a otros backends sin conversión adicional.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-4step-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Commit del modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT/commit/8f582699bac7f1e5362df2a776397d0e1a963b6c
- LoRAs oficiales: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs
- Espejo de las LoRAs: https://huggingface.co/xocialize/SenseNova-U1.6-8B-MoT-LoRAs
- Runtime MLX-Swift: https://github.com/xocialize/sensenova-u1-swift
- Implementación de referencia: https://github.com/OpenSenseNova/SenseNova-U1
- Paper U1.5: https://arxiv.org/abs/2609.11929
- Paper U1: https://arxiv.org/abs/2605.12500
