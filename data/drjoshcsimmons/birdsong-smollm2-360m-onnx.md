# drjoshcsimmons/birdsong-smollm2-360m-onnx

## Resumen

birdsong-smollm2-360m-onnx es un checkpoint ONNX afinado de SmolLM2-360M-Instruct, desarrollado por drjoshcsimmons como componente del proyecto Birdsong, una herramienta de esteganografía lingüística que codifica mensajes de 48 bits mediante codificación aritmética sobre texto generado. El modelo no está pensado como asistente conversacional general, sino como motor de generación de texto con alta entropía de tokens que permita ocultar información en publicaciones de longitud limitada.

El problema concreto que resuelve es la fuga de instrucciones del sistema: el SmolLM2-360M-Instruct original filtraba fragmentos del prompt (por ejemplo, referencias a "170 characters" o "280") en aproximadamente el 33 % de las salidas codificadas aritméticamente, y además truncaba frases a mitad de cláusula en el límite de 280 caracteres de X. Este checkpoint, obtenido mediante LoRA y fusionado en FP32, se entrenó sobre 8.000 publicaciones limpias en ASCII imprimible para eliminar esas fugas.

Se distribuye en dos variantes ONNX (INT8 dinámica de 364 MB y FP32 de 1,45 GB) y está empaquetado para transformers.js, lo que permite ejecutarlo en el navegador mediante WebGPU o Wasm. La relevancia actual reside en su uso como ejemplo de despliegue de un modelo pequeño (360 M de parámetros) en extensiones de Chrome con Manifest V3 y en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 M (modelo base SmolLM2-360M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base SmolLM2-360M-Instruct soporta contexto nativo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | INT8 dinamica (364,1 MB) y FP32 (1,45 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_int8.onnx, model.onnx); exportado con optimum-cli con text-generation-with-past |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA (r=16, lora_alpha=32, learning rate 2e-4, 2 épocas, máscara de pérdida solo sobre tokens del asistente), posteriormente fusionado en FP32 y exportado a ONNX mediante `optimum-cli export onnx --task text-generation-with-past`. El prompt de entrenamiento emplea un formato ChatML solo con turno de usuario, sin instrucciones de sistema, para evitar que el modelo aprenda a reproducir meta-instrucciones.

Los datos de entrenamiento consisten en un subconjunto filtrado de 8.000 publicaciones (longitud media de 123,3 caracteres, máximo 255, terminadas en `.`, `!` o `?`, sin URLs, menciones ni hashtags), derivado de `cardiffnlp/tweet_eval` (subconjuntos sentiment, emotion, irony y emoji) y de `mteb/tweet_sentiment_extraction`. La validación reportada muestra una reducción de `val_loss` de 4,58 a 3,77 (perplejidad 43,36), manteniendo alta entropía de tokens para preservar la capacidad esteganográfica. La innovación técnica principal no está en la arquitectura, sino en el objetivo de entrenamiento: maximizar la diversidad léxica y eliminar la fuga de instrucciones para que la codificación aritmética de 48 bits funcione de forma fiable.

## Capacidades

- Generación de texto corto en ASCII imprimible, orientada a publicaciones de hasta 255 caracteres.
- Producción de texto con alta entropía de tokens, requisito para la codificación aritmética de 48 bits del proyecto Birdsong.
- Generación condicionada por un topic prompt en formato ChatML user-only.
- Ejecución en navegador mediante transformers.js con backend WebGPU o Wasm (onnxruntime-web SIMD).
- Inferencia determinista entre entornos: la variante FP32 produce logits bit-idénticos (~1e-5) en onnxruntime de Python, onnxruntime-node y onnxruntime-web Wasm; la variante INT8 es determinista entre usuarios que ejecutan el mismo binario Wasm.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles (el entrenamiento se realizó sobre datos en inglés de tweet_eval).

## Casos de uso

- Esteganografía lingüística en redes sociales: el modelo genera publicaciones naturales que ocultan 48 bits mediante codificación aritmética, gracias a su entrenamiento específico para evitar fugas de prompt y truncamientos en el límite de 280 caracteres de X.
- Extensión de Chrome (Manifest V3): la variante INT8 de 364 MB se ejecuta con onnxruntime-web SIMD en Wasm dentro del navegador, sin necesidad de servidor ni clave de API, lo que encaja con las restricciones de las extensiones MV3.
- Aplicaciones web offline-first: al empaquetarse con transformers.js y ejecutarse en WebGPU o Wasm, permite generar texto en el cliente sin conexión ni backend, útil en demos y prototipos de privacidad por diseño.
- Generación de texto corto con estilo de red social: el ajuste sobre tweet_eval produce salidas con registro informal y longitud controlada, adecuado para tareas de aumento de datos o simulación de publicaciones.
- Investigación en esteganografía y marcas de agua: sirve como banco de pruebas reproducible para estudiar la relación entre entropía de tokens, capacidad de codificación y detectabilidad estadística del mensaje oculto.
- Evaluación de cuantización en el borde: comparar las variantes INT8 y FP32 permite medir el impacto de la cuantización dinámica en la fidelidad de logits y en la tasa de errores de decodificación esteganográfica.
- Docencia y experimentación con ONNX: el par de modelos FP32/INT8 y el pipeline de exportación con optimum-cli constituyen un ejemplo completo de despliegue de un LLM pequeño en múltiples runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación del ajuste fino: `val_loss` de 4,58 a 3,77 y perplejidad de 43,36, junto con la eliminación de fugas de prompt en las salidas codificadas (el modelo base filtraba instrucciones en aproximadamente el 33 % de los casos).

## Requisitos de hardware

- VRAM estimada: la variante INT8 (364,1 MB) requiere menos de 1 GB de memoria en inferencia; la variante FP32 (1,45 GB) requiere aproximadamente 1,5-2 GB.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en navegador (WebGPU/Wasm) y CPU, por lo que no depende de GPU dedicada.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU y en el navegador; el tamaño del repositorio completo es de 1,8 GB.
- Opciones de despliegue: transformers.js (WebGPU, Wasm), onnxruntime-web, onnxruntime-node y onnxruntime de Python; exportado con `optimum-cli` para `text-generation-with-past`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| birdsong-smollm2-360m-onnx | 360 M | No disponible | ONNX (INT8/FP32) | Apache 2.0 | Esteganografía lingüística, navegador |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360 M | No disponible en esta ficha | Safetensors, GGUF (comunidad) | Apache 2.0 | Asistente conversacional general |
| Qwen2.5-0.5B-Instruct | 500 M | 32.768 tokens | Safetensors, GGUF, ONNX (comunidad) | Apache 2.0 | Asistente general multilingüe |
| TinyLlama-1.1B-Chat | 1,1 B | 2.048 tokens | Safetensors, GGUF | Apache 2.0 | Chat general en inglés |

La comparación directa con SmolLM2-360M-Instruct es la más relevante: comparten arquitectura y tamaño, pero este checkpoint sustituye el comportamiento de asistente por una generación de alta entropía sin fugas de prompt. Frente a Qwen2.5-0.5B-Instruct o TinyLlama, el modelo de Birdsong sacrifica capacidades conversacionales y multilingües en favor de un objetivo muy específico y de un despliegue optimizado para navegador.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un asistente general y su calidad conversacional, razonamiento o código no está evaluada ni garantizada.
- Entrenado exclusivamente sobre publicaciones en inglés de tweet_eval; el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Riesgo de alucinación y de generar contenido incoherente fuera del dominio de publicaciones cortas en estilo de red social.
- La variante INT8 puede introducir diferencias numéricas respecto a FP32 que afecten a la decodificación esteganográfica; el autor recomienda INT8 solo cuando se busca determinismo entre usuarios con el mismo binario Wasm.
- La longitud de contexto no está documentada en la ficha; no debe asumirse la del modelo base sin verificación.
- El uso de esteganografía puede entrar en conflicto con las políticas de contenido de plataformas o con normativa sobre comunicaciones ocultas; la licencia Apache 2.0 no exime de esas obligaciones.
- Sesgos heredados del corpus de tweets (sentimiento, emoción, ironía y emoji) sin evaluación de sesgo publicada.
- El repositorio tiene 337 descargas y 0 likes, por lo que carece de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drjoshcsimmons/birdsong-smollm2-360m-onnx
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio del proyecto Birdsong: https://github.com/jcpsimmons/birdsong
- Dataset cardiffnlp/tweet_eval: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Dataset mteb/tweet_sentiment_extraction: https://huggingface.co/datasets/mteb/tweet_sentiment_extraction
