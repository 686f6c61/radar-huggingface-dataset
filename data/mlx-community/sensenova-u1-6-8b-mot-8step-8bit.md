# mlx-community/SenseNova-U1.6-8B-MoT-8step-8bit

## Resumen

SenseNova-U1.6-8B-MoT-8step-8bit es un artefacto en formato MLX del modelo SenseNova-U1.6-8B-MoT, desarrollado por SenseTime / SenseNova y redistribuido por la comunidad mlx-community para su ejecución en Apple Silicon. Se trata de un modelo multimodal nativo "any-to-any" que unifica generación de imagen a partir de texto, edición de imagen por instrucciones y respuesta visual a preguntas (VQA) en una sola arquitectura NEO-unify Mixture-of-Transformers con rectified flow en espacio de píxeles, sin VAE. La versión U1.6 es un reentrenamiento sobre la arquitectura U1.5 orientado a mejorar la estética y la precisión del texto renderizado en las imágenes.

Este artefacto concreto incorpora la LoRA oficial de destilación a 8 pasos (versión 1.0) fusionada en el flujo de generación, más una cuantización de 8 bits con grupo de 64 aplicada a los flujos lineales. Está pensado para ejecutarse con 8 pasos de muestreo y cfg 1.0, lo que reduce drásticamente el coste de inferencia frente a un modelo de difusión convencional de decenas de pasos.

El modelo base declara 17.532.854.464 parámetros en safetensors y el repositorio ocupa 19,9 GB. La licencia es Apache-2.0 tanto del modelo upstream como de la LoRA y de esta conversión. Su relevancia actual radica en que permite generación y edición de imágenes de alta resolución (hasta 2048²) en hardware de consumo Apple Silicon con latencias de pocos segundos, algo poco habitual en modelos multimodales de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEO-unify Mixture-of-Transformers (MoT); rectified flow en espacio de píxeles, sin VAE |
| Parametros totales | 17.532.854.464 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con grupo de 64 (bloque `quantization` en `config.json`); el artefacto base upstream admite bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout de claves del runtime MLX-Swift: convoluciones NHWC; lineales cuantizados como `weight`/`scales`/`biases`) |

## Arquitectura y entrenamiento

El modelo se basa en NEO-unify Mixture-of-Transformers, una arquitectura que combina un flujo de generación de imágenes con un flujo de comprensión (entendimiento visual) dentro de un mismo transformer multimodal. La generación emplea rectified flow directamente en espacio de píxeles, prescindiendo de VAE, lo que simplifica el pipeline y evita la pérdida de detalle asociada a la compresión latente. La versión U1.6 es un reentrenamiento sobre la arquitectura de U1.5 centrado en calidad estética y exactitud del texto renderizado en imagen.

Sobre el checkpoint base se aplicó la LoRA oficial de destilación a 8 pasos (`SenseNova-U1.6-8B-MoT-LoRA-8step-v1.0`), fusionada en fp32 como W += (α/r)·BA sobre las 294 proyecciones del flujo de generación y posteriormente casteada. Después se aplicó cuantización de 8 bits con grupo de 64. El adaptador afecta únicamente al flujo de generación; el flujo de comprensión (VQA) permanece intacto respecto al modelo base U1.6. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset en la documentación proporcionada.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) con resolución de 1024² y 2048².
- Edición de imagen guiada por instrucciones (`--edit-image` en el runtime).
- Respuesta visual a preguntas, VQA (`--vqa` en el runtime), usando el flujo de comprensión del modelo base U1.6.
- Modelo multimodal nativo "any-to-any": un único modelo cubre generación, edición y comprensión visual.
- Destilado a 8 pasos: inferencia con 8 pasos de muestreo y cfg 1.0.
- Renderizado de texto en imagen: mejor manejo de texto denso con múltiples etiquetas que la generación U1.5 (según pruebas del autor del artefacto).
- Modo think: disponible como característica del modelo base, no específica de este artefacto.
- No incluye: el nivel multi-turno TailSteer, los niveles de pose ni la ventana de relleno de 16 GB (exclusivos de U1.5).

## Casos de uso

- Generación de ilustraciones y fotografía sintética en local: con 1024² en 3,4 s en un M5 Max, el modelo permite iterar prompts de estilo, composición, iluminación y textura en un portátil o equipo de sobremesa Apple Silicon sin depender de la nube.
- Edición de imágenes por instrucciones en flujos de diseño: el modo `--edit-image` permite modificar una imagen existente mediante lenguaje natural, útil para retoque rápido, cambio de estilo o ajustes de composición en herramientas de diseño.
- Creación de material gráfico con texto integrado: el modelo rinde mejor que U1.5 en infografías y carteles con múltiples etiquetas densas, lo que lo hace adecuado para prototipos de cartelería, infografías y piezas con tipografía.
- VQA y descripción de imágenes en pipelines de accesibilidad o catalogación: el flujo de comprensión responde preguntas sobre imágenes, útil para generar descripciones automáticas, etiquetado o extracción de información visual.
- Prototipado rápido de conceptos visuales para equipos de producto: la latencia de pocos segundos por imagen permite generar variaciones y explorar direcciones creativas en sesiones interactivas.
- Investigación en modelos multimodales unificados: al ser un artefacto MLX con pesos abiertos y Apache-2.0, sirve para estudiar rectified flow en espacio de píxeles, destilación a pocos pasos y cuantización de 8 bits en Apple Silicon.
- Generación de imágenes de alta resolución para impresión o fondos de pantalla: soporta 2048² en 14,0 s, adecuado para material que requiere mayor detalle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, etc.) en la información disponible. El autor del artefacto sí documenta mediciones internas de fidelidad y velocidad:

| Medición | Resultado |
|---|---|
| Velocidad 1024² (M5 Max) | 3,4 s (≈0,43 s por paso) |
| Velocidad 2048² (M5 Max) | 14,0 s (≈1,74 s por paso) |
| Memoria en disco | 19,9 GB |
| Memoria residente tras carga | 18,95 GB |
| Pico de memoria a 1024² | 19,6 GB |
| Pico de memoria a 2048² | 20,1 GB |
| Fidelidad 8-bit vs bf16 (paisaje, seed 42) | cos 0,998 / 34,5 dB |
| Fidelidad 8-bit vs bf16 (retrato, seed 42) | cos 0,9998 / 45,2 dB |
| Fidelidad 8-bit vs bf16 (prompts con texto) | cos 0,42–0,95 (etiquetas correctas en todos los casos) |
| Diferencia vs U1.5 8step-v2 (seed 42) | cos 0,28–0,92 (muestreo distinto, no reajuste de tono) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,95 GB residentes tras carga; pico de 19,6 GB a 1024² y 20,1 GB a 2048².
- Hardware objetivo: Apple Silicon con MLX. Las mediciones oficiales se realizaron en un M5 Max; se requiere memoria unificada suficiente (en la práctica, equipos con 24 GB o más para 1024² y algo más para 2048² con margen).
- GPU NVIDIA: no aplicable a este artefacto MLX; para CUDA habría que usar el checkpoint upstream o la implementación de referencia.
- Despliegue: runtime `sensenova-u1-swift` (MLX-Swift) ≥ 0.8.0, variante `u1.6-8step-8bit` (`SenseNovaVariant.u16Fast8`). No está pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,4 s por imagen a 1024² y 14,0 s a 2048² en M5 Max, con reclamación exclusiva de GPU; repeticiones dentro de 0,1 s a 1024².
- Salida: tensor `.npy` en el espacio normalizado del modelo (`x·0.5 + 0.5` → RGB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-8B-MoT-8step-8bit (este) | 17,53 B | no disponible | 1024² / 2048² | Apache-2.0 | MLX, Apple Silicon |
| SenseNova-U1.6-8B-MoT (base upstream) | 17,53 B | no disponible | no disponible | Apache-2.0 | Pesos upstream, implementación de referencia |
| SenseNova-U1.5 (niveles 8step-v2) | no disponible | no disponible | no disponible | Apache-2.0 | Pesos upstream y artefactos MLX |
| Modelos de difusión texto-imagen convencionales | no disponible | no disponible | variable | variable | amplia |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está diseñado exclusivamente para MLX y Apple Silicon; no es portable directamente a CUDA sin reconversión.
- La cuantización de 8 bits reproduce fielmente el bf16 en prompts fotográficos, pero en prompts con mucho texto el muestreo es menos estable entre precisiones (cos 0,42–0,95), aunque las etiquetas se escriben correctamente.
- En carteles minimalistas con título, el modelo añade marcas extrañas o tipografía pequeña corrupta; el problema está en el adaptador (también ocurre en bf16), no en la cuantización.
- El adaptador de 8 pasos solo modifica el flujo de generación; el flujo de comprensión es el de U1.6, por lo que las respuestas de VQA difieren de los niveles de U1.5.
- No incluye el nivel multi-turno TailSteer, los niveles de pose ni la ventana de relleno de 16 GB, que son exclusivos de U1.5.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación en la documentación disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base upstream y de la LoRA por si añaden restricciones adicionales.
- El modelo tiene pocas descargas (115) y ningún "like" en el momento de la consulta, lo que indica adopción temprana y poca validación comunitaria.
- Para producción se recomienda fijar la semilla y validar la estabilidad del muestreo en los prompts concretos de uso, dado el comportamiento variable en escenas con texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-8step-8bit
- Modelo base upstream: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Commit del modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT/commit/8f582699bac7f1e5362df2a776397d0e1a963b6c
- LoRA de destilación 8 pasos: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs
- Commit de la LoRA: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs/commit/3f955cc2e3ed9077f38844ae3b9ec5fedda5d660
- Espejo de la LoRA: https://huggingface.co/xocialize/SenseNova-U1.6-8B-MoT-LoRAs
- Runtime MLX-Swift: https://github.com/xocialize/sensenova-u1-swift
- Implementación de referencia: https://github.com/OpenSenseNova/SenseNova-U1
- Paper U1.5: https://arxiv.org/abs/2609.11929
- Paper U1: https://arxiv.org/abs/2605.12500
