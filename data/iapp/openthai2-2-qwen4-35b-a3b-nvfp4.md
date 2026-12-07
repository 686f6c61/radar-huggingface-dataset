# iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4

## Resumen

OpenThai2.2-Qwen4-35b-a3b-NVFP4 es una versión cuantizada en NVFP4 del modelo OpenThai2.2-Qwen4-35b-a3b, desarrollado por el equipo OpenThai (la empresa iApp Technology junto con la asociación AIEAT de Tailandia). El modelo base es un ajuste fino de Qwen4-35B-A3B orientado a responder en tailandés e inglés sin que aparezcan palabras en chino ni caracteres de otros alfabetos mezclados en las respuestas. Esta variante reduce el peso de los 113,6 GB en BF16 a 46,9 GB repartidos en 12 shards, manteniendo intactas en BF16 las partes sensibles del modelo.

La cuantización aplica NVFP4 (4 bits, formato E2M1) únicamente a los expertos enrutados de las 40 capas del decodificador (30.720 matrices), con una escala FP8 por bloque de 16 pesos y una escala float32 por matriz, además de escalas de entrada calibradas para activaciones de 4 bits. El resto de componentes (atención, expertos compartidos, routers, normas, embeddings, torre de visión y cabeza MTP) permanece en BF16 byte a byte. El resultado es un modelo de visión-lenguaje con arquitectura MoE que cabe en una sola GPU H100 consumiendo 22,34 GiB de pesos y alcanzando 219 tokens por segundo por petición.

La relevancia de esta ficha radica en que demuestra una ruta de compresión agresiva (W4A4) sobre un MoE multimodal sin reentrenamiento posterior, con pérdida de perplejidad controlada (de 3,178 a 3,378 en el conjunto de validación) y una tasa de coincidencia del 91,7 % en el siguiente token más probable respecto a BF16. Es un caso práctico de despliegue eficiente de modelos grandes en hardware limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, base Qwen4-35B-A3B |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | 35b-a3b indica aproximadamente 3 mil millones activos por token (no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (W4A4) en expertos enrutados; FP8 (E4M3) en embedding n-gram de la capa 1; BF16 en el resto |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 46,9 GB); layout ModelOpt con `quant_algo: MIXED_PRECISION` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas de decodificador y 256 expertos por capa, más expertos compartidos, routers, hyper connections y una torre de visión que lo convierte en un modelo imagen-texto. Incorpora además una cabeza MTP (multi-token prediction) y un embedding n-gram de capa 1 con 20.500 millones de valores repartidos en 128 shards. El ajuste fino del equipo OpenThai se orientó a producir respuestas limpias en tailandés e inglés, evitando la fuga de caracteres chinos u otros alfabetos, un problema habitual en modelos multilingües entrenados mayoritariamente en chino e inglés.

La cuantización se realizó con un script propio (`q4_nvfp4.py`) que replica el comportamiento de NVIDIA ModelOpt 0.48.0: los códigos, escalas y bytes empaquetados coinciden bit a bit con `NVFP4QTensor` en bloques aleatorios. Para cada bloque de 16 pesos se elige, entre los 6 valores FP8 disponibles en o por debajo del mínimo que no recorta el bloque, el de menor error cuadrático, logrando un error relativo de 0,0863 frente al 0,0946 del escalado por defecto de ModelOpt. Las escalas de entrada se calibraron sobre 1.889 conversaciones (600.593 tokens) en tailandés, inglés, chino y otros idiomas, con y sin modo de razonamiento y con herramientas. No hubo reentrenamiento tras la cuantización y el config no solicita caché KV cuantizada (`kv_cache_quant_algo: None`).

## Capacidades

- Generación de texto y razonamiento en tailandés e inglés, con modo de pensamiento (etiquetas think) según la model card del modelo base.
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión en BF16.
- Soporte de tool calling y function calling, según los tags del repositorio.
- Capacidades de agente y razonamiento multi-paso, indicadas en los tags (`tool-calling`, `reasoning`).
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible, aunque el modelo base Qwen4 suele cubrirlas.
- Multilingüismo limitado a tailandés e inglés; el ajuste evita deliberadamente la mezcla con otros alfabetos.
- Predicción multi-token mediante cabeza MTP.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede mantener conversaciones multi-turno en tailandés e inglés sin fugas de otros idiomas, adecuado para empresas que operan en Tailandia y necesitan respuestas limpias en ambos idiomas.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, permite extraer y resumir información de capturas, formularios o facturas escaneadas en tailandés, combinando visión y generación de texto.
- Asistentes con tool calling: los tags indican soporte de llamadas a funciones, lo que permite integrarlo en flujos que consultan APIs, bases de datos o sistemas internos en producción.
- Razonamiento multi-paso para soporte técnico: el modo de pensamiento y las capacidades de agente permiten descomponer problemas complejos y encadenar pasos intermedios antes de responder.
- Despliegue en una sola GPU H100: con 22,34 GiB de pesos y 219 tokens/s por petición, es viable para servicios de inferencia con requisitos de latencia moderados sin clúster multi-GPU.
- Moderación y normalización lingüística: el ajuste del modelo base para evitar caracteres de otros alfabetos lo hace útil como capa de limpieza o generación controlada en aplicaciones tailandesas.
- Investigación sobre cuantización W4A4: el repositorio incluye el script de cuantización y el registro de calibración, lo que permite reproducir y estudiar el impacto de NVFP4 en modelos MoE multimodales.

## Benchmarks y rendimiento

Resultados medidos en esta build frente a BF16 (PyTorch sobre una H100, 150 conversaciones retenidas, 85.024 posiciones donde el asistente escribe):

| Métrica | BF16 | NVFP4 pesos, activaciones 16 bits | NVFP4 pesos y activaciones 4 bits |
|---|---:|---:|---:|
| Perplejidad, 150 conversaciones | 3,178 | 3,378 | no ejecutado |
| Mismo token más probable que BF16, 150 conversaciones | — | 91,7 % | no ejecutado |
| Perplejidad, primeras 40 conversaciones (23.524 posiciones) | 2,398 | 2,560 | 2,697 |
| Mismo token más probable que BF16, primeras 40 conversaciones | — | 91,6 % | 90,0 % |
| Divergencia KL media respecto a BF16, primeras 40 conversaciones (624 posiciones) | — | 0,088 | 0,133 |

Rendimiento en vLLM sobre una H100:

| Métrica | BF16 | NVFP4 |
|---|---:|---:|
| Memoria de GPU para pesos | 65 GiB | 22,34 GiB |
| Velocidad (tokens/s por petición) | 161 | 219 |
| Respuestas con caracteres no tailandeses ni ingleses (4.060 pruebas) | 6 | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,34 GiB solo para pesos en NVFP4; el total con caché KV y activaciones depende de la longitud de contexto (no disponible).
- GPU recomendadas: H100 (medido), A100 80 GB, y en general GPUs con soporte de FP4/FP8 nativo para máximo rendimiento.
- Cabe en GPU de consumo: no confirmado; 22,34 GiB de pesos superan los 24 GB de una RTX 4090 solo si se deja margen mínimo para caché KV, por lo que el despliegue en consumer es ajustado y no está verificado en la información disponible.
- Opciones de despliegue: vLLM y SGLang (según los tags), con layout compatible con el checkpoint de ModelOpt de RadixArk/Qwen4-35B-A3B-NVFP4.
- Latencia y throughput: 219 tokens/s por petición en H100 con vLLM, frente a 161 tokens/s en BF16.
- El config no solicita caché KV cuantizada; el tipo de caché KV se configura en el comando de vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-NVFP4 | 56,8 B totales | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face |
| OpenThai2.2-Qwen4-35b-a3b (BF16) | 56,8 B totales | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 (mismo layout) | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base y al checkpoint de referencia de RadixArk, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el ajuste del modelo base busca evitar fugas de otros alfabetos, lo que puede introducir sesgos de normalización lingüística.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización NVFP4 incrementa la perplejidad (3,178 a 3,378) y reduce la coincidencia con BF16 al 91,7 %, lo que puede aumentar ligeramente la divergencia en producción.
- Limitaciones de contexto e idioma: solo tailandés e inglés; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los datos de entrenamiento.
- Caveat de producción: el calibrado de escalas de entrada se hizo sobre 1.889 conversaciones; 26 expertos vieron menos de 256 tokens y 2 no vieron ninguno, lo que puede afectar a la precisión en dominios poco representados.
- La cuantización de activaciones a 4 bits (W4A4) no se ejecutó en el conjunto completo de 150 conversaciones, solo en las primeras 40, por lo que su impacto a escala completa no está medido.
- El script de cuantización depende de módulos auxiliares del código de entrenamiento que no están en el repositorio, lo que limita la reproducción completa del paso de calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Checkpoint de referencia del layout: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Script de cuantización: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4/blob/main/q4_nvfp4.py
- Registro de calibración: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4/blob/main/nvfp4_record.json
- Recursos gráficos: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets/resolve/main/openthai-iapp-logos.png
