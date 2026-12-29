# Jpluethe/Loyal-6GB-Snapdragon-X2-GGUF

## Resumen

Loyal-6GB-Snapdragon-X2-GGUF es una conversión experimental del modelo LoyalAI/loyal-6gb a formato GGUF, publicada por el usuario Jpluethe. El modelo original, desarrollado por LoyalAI con aviso de copyright de Alibaba Cloud, es un transformer híbrido de 26.895.998.464 parámetros totales (aproximadamente 26,9B) con pesos ternarios que, según la model card, ocupa unos 6,16 GB en su formato original TQ1_0.

La relevancia de esta publicación radica en que demuestra que un modelo de casi 27.000 millones de parámetros puede ejecutarse localmente en las CPU ARM64 y la NPU Hexagon v81 de un Snapdragon X2 Elite, alcanzando 12,45–14,03 tokens/s según la configuración. Esta conversión concreta repacka las 400 matrices ternarias densas TQ1_0 a Q2_0, generando un archivo GGUF de 7,87 GB y verificando los 24.326.963.200 pesos decodificados.

No es un modelo entrenado ni afinado: es una cuantización comunitaria orientada al desarrollo de kernels de dos bits, a la comparación de cuantizadores de activación y a la reproducción del experimento de activaciones Q8_K emparejadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida y transformada de Hadamard (según la model card); número de capas y detalles de atención no disponibles |
| Parametros totales | 26.895.998.464 (26,9B) según metadatos del Hub; 24.326.963.200 pesos decodificados verificados tras la repack |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona una prueba aislada de recuperación con 32K de contexto usando los pesos TQ1_0 originales |
| Tipos de cuantizacion | Q2_0 (4 bloques de 64 valores por bloque de entrada de 256, con escala FP16 original); el checkpoint base usa pesos ternarios TQ1_0; caché KV en Q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con aviso de copyright 2026 Alibaba Cloud en la licencia upstream); el código del proyecto en GitHub es MIT |
| Formato de pesos | GGUF (archivo Loyal-6GB-Snapdragon-X2-Q2_0.gguf, 7,87 GB; repo de 7,9 GB); el formato original es TQ1_0 |

## Arquitectura y entrenamiento

Según la model card, el modelo base LoyalAI/loyal-6gb emplea pesos ternarios, atención híbrida y una transformada de Hadamard aplicada explícitamente después. Esta combinación es la que permite que un modelo de 26,9B parámetros quepa en unos 6,16 GB y se ejecute en CPU ARM64 con decodificación a ~14 tokens/s.

Esta publicación no implica entrenamiento ni fine-tuning: Jpluethe repackó las 400 matrices ternarias densas TQ1_0 en Q2_0, convirtiendo cada bloque de entrada de 256 valores en cuatro bloques de 64 valores con la escala FP16 original, y verificó los 24.326.963.200 pesos decodificados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones del checkpoint original en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva (pipeline: text-generation; tag conversacional).
- Ejecución local en CPU ARM64 y, de forma experimental, en NPU Hexagon v81 (los 800 productos escalares muestreados pasaron en hardware físico; el offload de la capa 0 ralentizó la generación y alteró los logits).
- Razonamiento a contexto largo: se documenta una prueba aislada de recuperación a 32K con pesos TQ1_0 originales y caché KV Q8, donde el objetivo quedó primero a 2K y 4K y segundo a 8K, 16K y 32K. No evalúa el checkpoint repackeado.
- Decodificación codiciosa reproducible: diez tokens codiciosos coincidieron en las pruebas cortas de CPU.
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Desarrollo de kernels de dos bits: el archivo Q2_0 sirve para implementar y depurar kernels cuantizados de 2 bits en ARM64, comparando el formato de activación estándar (diferencia máxima absoluta de logit de 0,25153) frente a activaciones Q8_K emparejadas (diferencia 0).
- Comparación de cuantizadores de activación: el repositorio permite reproducir el experimento de activaciones emparejadas Q8_K con una referencia de logits exacta, útil para investigar el impacto de la cuantización de activaciones.
- Inferencia local en portátiles ARM64 Linux: con el runtime parcheado de GitHub, el modelo TQ1_0 original corre a 13,72–14,03 tokens/s en 12 hilos de CPU, sin SDK de Qualcomm, lo que lo hace adecuado para asistencia de texto sin conexión en un Zenbook A16 o equipos equivalentes.
- Prototipado de offload a NPU: los tests de productos escalares en Hexagon v81 y la observación de que el offload de la capa 0 degrada los logits sirven de base para diseñar estrategias de partición CPU/NPU.
- Evaluación de recuperación en contexto largo: la prueba de 32K con el modelo original orienta qué ventanas de contexto son viables en hardware de consumo antes de comprometerse con un despliegue.
- Verificación de integridad de cuantizaciones: el flujo incluye digest SHA-256 y comprobación de los 24,3B de pesos decodificados, replicable en pipelines de control de calidad para artefactos GGUF.

## Benchmarks y rendimiento

Resultados de la model card en ARM64 Linux (ASUS Zenbook A16, Snapdragon X2 Elite):

| Configuracion | Tokens/s en decodificacion | Diferencia maxima absoluta de logit |
|---|---:|---:|
| TQ1_0 original, 12 hilos | 13,72 | Referencia |
| NEON emparejado | 12,21 | 0 |
| Hadamard fusionada | 13,85 | 0 |
| Ambas optimizaciones | 12,53 | 0 |
| Q2_0, activaciones estándar | 9,64 | 0,25153 |
| Q2_0, activaciones Q8_K emparejadas | 12,45 | 0 |

En tres ensayos de 16 salidas, la transformada fusionada alcanzó una mediana de 14,03 tokens/s y reprodujo todos los logits de referencia; la mediana upstream fue de 13,81. La prueba es una completación corta del prompt «The capital of France is» con resultado « Paris.». Las diferencias entre las marcas más rápidas son pequeñas frente a la variación entre ejecuciones.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/tamaño en memoria: el archivo Q2_0 ocupa 7,87 GB (repo de 7,9 GB); el checkpoint TQ1_0 original ocupa 6,16 GB. La caché KV en Q8 añade memoria proporcional al contexto (no cuantificada en la información).
- GPU recomendadas: no disponible; las mediciones se han hecho en CPU ARM64 y NPU Hexagon v81 de Snapdragon X2 Elite.
- Cabe en GPU de consumo: no disponible; el foco es hardware Snapdragon X2 (portátiles ARM64).
- Opciones de despliegue: runtime parcheado de JLuethe (https://github.com/JLuethe/snapdragon-x2-loyal-6gb), con distribución precompilada para ARM64 Linux; un runner GGUF estándar puede carecer de la transformada de Hadamard explícita posterior. Otras herramientas (llama.cpp estándar, Ollama, vLLM, TGI) no están validadas en la información disponible.
- Latencia y throughput: 12,45 tokens/s con Q2_0 y activaciones Q8_K emparejadas; 13,72–14,03 tokens/s con TQ1_0 y 12 hilos. Los prompts largos tardan más.
- NPU Hexagon v81: ruta experimental; el offload de la capa 0 ralentizó la generación y cambió los logits.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (mismo tamaño con pesos ternarios o mismo objetivo de despliegue en Snapdragon X2).

## Limitaciones y advertencias

- Conversión comunitaria sin respaldo de LoyalAI ni de Qualcomm: el proyecto no implica aprobación oficial.
- El archivo Q2_0 es más grande que el checkpoint original (7,87 GB frente a 6,16 GB) y empeora la calidad con activaciones estándar (diferencia de logit de 0,25153); para inferencia ordinaria la model card recomienda los pesos TQ1_0 originales.
- La ruta NPU es experimental: el offload de capa 0 altera los logits y reduce la velocidad.
- La prueba de contexto largo a 32K se hizo con pesos TQ1_0 originales, no con el checkpoint repackeado; es un único experimento de recuperación.
- Un runner GGUF estándar puede no incluir la transformada de Hadamard explícita posterior, lo que produce resultados distintos.
- Las conclusiones de rendimiento se limitan a un dispositivo (ASUS Zenbook A16), un prompt corto y una variación entre ejecuciones que solapa varias configuraciones.
- Licencia Apache 2.0 con aviso de copyright de Alibaba Cloud en la licencia upstream: revisar los términos antes de uso comercial.
- No disponible: sesgos conocidos, tasas de alucinación, idiomas soportados y evaluación de seguridad o alineamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jpluethe/Loyal-6GB-Snapdragon-X2-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Revisión del modelo base: https://huggingface.co/LoyalAI/loyal-6gb/tree/5a1e0aadca6e25468146e0ef18e1f191102de693
- Repositorio del runtime: https://github.com/JLuethe/snapdragon-x2-loyal-6gb
- Mediciones y limitaciones: https://github.com/JLuethe/snapdragon-x2-loyal-6gb/blob/main/BENCHMARKS.md
- Releases ARM64 Linux: https://github.com/JLuethe/snapdragon-x2-loyal-6gb/releases/latest
- Conversor: https://github.com/JLuethe/snapdragon-x2-loyal-6gb/blob/main/convert.cpp
- Digest SHA-256: https://huggingface.co/Jpluethe/Loyal-6GB-Snapdragon-X2-GGUF/blob/main/SHA256SUMS
- Aviso de modificación: https://huggingface.co/Jpluethe/Loyal-6GB-Snapdragon-X2-GGUF/blob/main/MODIFICATIONS.md
