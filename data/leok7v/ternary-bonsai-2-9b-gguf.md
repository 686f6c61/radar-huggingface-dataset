# leok7v/Ternary-Bonsai-2-9B-gguf

## Resumen

Ternary Bonsai 2 9B es un modelo multimodal de 9B parámetros con pesos ternarios (trits en {-1, 0, +1}) desarrollado originalmente por Prism ML. Este repositorio concreto, publicado por el usuario leok7v, es un re-host de solo ficheros individuales bajo licencia Apache 2.0: empaqueta en un único fichero `.ggxf` los pesos de texto, el proyector de visión Q8_0 y la configuración de muestreo, tomando como base `prism-ml/Ternary-Bonsai-2-9B-gguf`.

La relevancia del modelo reside en su estrategia de cuantización extrema: los pesos ternarios ocupan 1,75 bits por parámetro en el bloque PTQ1_0 (128 pesos en 28 bytes), lo que reduce el tamaño del fichero de texto a unos 2 GB y permite despliegue en dispositivos con memoria muy limitada, incluidos móviles. Incluye además una cabeza de predicción multi-token (MTP) para decodificación especulativa y un proyector de visión, lo que habilita tareas image-text-to-text.

El repositorio no es la fuente autoritativa: todos los tensores son idénticos byte a byte a los de upstream, y el formato `.ggxf` añade claves y tensores propios que solo espera ser cargado por el runtime ChatOKF, no por lectores GGUF genéricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según metadatos `qwen35.*`); 33 bloques incluyendo cabeza MTP; pesos ternarios con rotación Hadamard plegada (bloque 4096, versión 1) |
| Parámetros totales | 9B (según nombre del modelo; desglose exacto no disponible) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | PTQ1_0 (tipo ggml 143, 1,75 bits/peso, bloques de 128 pesos en 28 bytes); Q2_0 (tipo ggml 1042 en este repo, bloques de 64 pesos); Q8_0 para la cabeza MTP y el proyector de visión |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ggxf` (GGUF extendido con tensores y claves propias; alineación a 16 KB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, con 33 bloques contando la capa de predicción multi-token (`qwen35.nextn_predict_layers = 1`, `qwen35.block_count = 33`). Los pesos del trunk son ternarios: cada peso se representa como `(trit - 1) * d` con trit en {0, 1, 2} y escala FP16 por bloque. Los pesos llevan una rotación Hadamard plegada (claves `prism.hadamard.*`, bloque 4096, versión 1, cabeza separada), una técnica de cuantización que reduce el error al distribuir valores atípicos antes de cuantizar.

El modelo incorpora una cabeza MTP de 15 tensores (8 matrices de pesos en Q8_0 y 7 normas F32) para decodificación especulativa, y un proyector de visión Q8_0 de 334 tensores para entrada de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card de este re-host no incluye esos datos; remite al repositorio original de Prism ML.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Entrada multimodal image-text-to-text mediante el proyector de visión Q8_0 incluido en el fichero.
- Decodificación especulativa con cabeza MTP (multi-token prediction) en los ficheros con sufijo `-MTP`.
- Modo de razonamiento con etiquetas think, con configuraciones de muestreo diferenciadas para thinking activado y desactivado.
- Generación de código y matemáticas: capacidad esperable por la familia Qwen3.5, aunque no se documentan benchmarks en la información disponible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Inferencia en dispositivos móviles: el fichero PTQ1_0 ocupa 2,89 GB con proyector y cabeza MTP, con tensores alineados a 16 KB (tamaño de página de un iPhone), lo que permite mapear pesos en memoria sin arrastrar páginas parciales de tensores vecinos.
- Asistentes de visión en local: el fichero único incluye el proyector de visión, de modo que un pipeline image-text-to-text no depende de ficheros externos que puedan faltar y degradar el modelo a solo texto.
- Despliegue con decodificación especulativa: los ficheros `-MTP` incorporan la cabeza de predicción multi-token, útil para reducir latencia en generación autoregresiva en runtimes que la soporten.
- Archivado reproducible de pesos: el repositorio fija un snapshot con hashes SHA-256 de cada fichero y de cada fuente upstream, adecuado para pipelines que necesitan reproducibilidad aunque el repositorio original cambie o desaparezca.
- Prototipado de cuantización ternaria: el bloque PTQ1_0 (1,75 bits/peso) y el Q2_0 de referencia permiten estudiar el compromiso entre tamaño y calidad en entornos de investigación.
- Chat en local con presupuesto de memoria reducido: el fichero Q2_0 sin cabeza MTP (3,18 GB) sirve como referencia estable cuando no se necesita drafting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este re-host remite explícitamente al repositorio original de Prism ML para benchmarks y whitepaper.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para el fichero PTQ1_0 con MTP (2,89 GB en disco), 3,2 GB para Q2_0 sin MTP (3,19 GB) y 3,4 GB para Q2_0 con MTP (3,44 GB), más overhead de contexto KV.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo RTX 3050, RTX 4060); también en Apple Silicon y dispositivos móviles de gama alta.
- GPU de datacenter: no requiere A100 ni H100; el modelo está pensado para on-device.
- Opciones de despliegue: el formato `.ggxf` solo está pensado para el runtime ChatOKF; no se espera que cargue en llama.cpp, Ollama, vLLM ni TGI estándar. Para esos runtimes habría que usar los ficheros GGUF originales de `prism-ml/Ternary-Bonsai-2-9B-gguf` con el fork de llama.cpp de PrismML (rama `prism`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2 9B (este repo) | 9B | No disponible | Ternaria PTQ1_0 / Q2_0, 1,75 bits/peso | Apache 2.0 | Hugging Face, formato `.ggxf` para ChatOKF |
| Ternary Bonsai 2 9B (upstream Prism ML) | 9B | No disponible | PTQ1_0, Q2_0, PQ2_0, BF16 projector | Apache 2.0 | Hugging Face, GGUF para fork de llama.cpp |
| Alternativas de 9B en cuantización 4 bits | ~9B | Variable | Q4_0 / Q4_K_M (~4,5 bits/peso) | Variable | Amplia disponibilidad en llama.cpp y Ollama |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`; el uso en castellano no está garantizado.
- El formato `.ggxf` no es compatible con lectores GGUF genéricos; requiere ChatOKF. Usar los GGUF upstream con el fork de llama.cpp de PrismML si se necesita otro runtime.
- Este repositorio no es la fuente autoritativa: es un re-host de snapshot; para documentación completa, benchmarks y otras variantes, consultar el repositorio original.
- La cuantización ternaria a 1,75 bits/peso implica pérdida de precisión frente a pesos completos; no hay benchmarks publicados aquí para cuantificar el impacto.
- Riesgo de alucinación estándar en modelos de 9B; no se documentan evaluaciones de fiabilidad.
- La rotación Hadamard plegada exige que el runtime aplique la transformación correspondiente; un runtime que ignore las claves `prism.hadamard.*` producirá salidas incorrectas.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del snapshot.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leok7v/Ternary-Bonsai-2-9B-gguf
- Repositorio upstream: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
