# ichibanm/tts-1.6b-en_fr-XENO

## Resumen

`ichibanm/tts-1.6b-en_fr-XENO` es una redistribución del modelo de síntesis de voz `kyutai/tts-1.6b-en_fr` de Kyutai, empaquetada con el códec de compresión sin pérdida XENO (formato de contenedor `XNT1`). No es un modelo nuevo ni un ajuste fino: los pesos BF16 son idénticos bit a bit a los del modelo base, y cada tensor incluye su hash SHA-256 en la cabecera del contenedor para verificación en carga. El repositorio ocupa 3,0 GB en disco frente a los 4,07 GB de los safetensors originales, lo que supone una reducción del 27,11 % (ratio de compresión del 72,89 %).

El modelo subyacente es un TTS de 1.600 millones de parámetros (1,6B) orientado a inglés y francés, con arquitectura Moshi (familia de modelos de audio de Kyutai) y licencia CC-BY-4.0. Su relevancia es logística más que algorítmica: permite distribuir y almacenar el modelo base con menor huella de disco sin degradar la fidelidad numérica de los pesos, algo poco habitual en el ecosistema de modelos abiertos, donde la reducción de tamaño suele implicar cuantización con pérdida.

La ficha describe tanto el contenedor XENO como el modelo TTS subyacente, ya que el uso práctico exige descomprimir primero los tensores y cargarlos con la librería `moshi`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moshi (modelo de audio de Kyutai); detalles internos del transformer no disponibles en la información proporcionada |
| Parametros totales | 1,6B (según el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica: compresión sin pérdida XENO sobre BF16; no es cuantización |
| Idiomas soportados | inglés y francés (según el sufijo `en_fr` del modelo base) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | contenedor `XNT1` (`.safetensors.xnt`) con tensores BF16 comprimidos o `raw`; requiere descompresión a safetensors para su uso |
| Tamano del repo | 3,0 GB |
| Libreria | moshi |
| Pipeline | text-to-speech |
| Modelo base | kyutai/tts-1.6b-en_fr |

## Arquitectura y entrenamiento

El modelo subyacente `kyutai/tts-1.6b-en_fr` pertenece a la familia Moshi de Kyutai, una línea de modelos de audio diseñada para generación y comprensión de voz en tiempo real. La información disponible no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención ni tokenizador de audio), por lo que esos datos se marcan como no disponibles. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación no está en el modelo sino en el empaquetado: el códec XENO aplica compresión sin pérdida a cada tensor BF16 y almacena en la cabecera JSON el nombre, dtype, forma, método (`bf16` o `raw`), longitudes, offset y SHA-256 de los bytes originales. La carga con `iter_xnt_tensors(..., verify=True)` comprueba la integridad bit a bit, de modo que el resultado es numéricamente indistinguible del modelo base. El ahorro se concentra en el shard principal `dsm_tts_1e68beda@240.safetensors.xnt` (3,68 GB a 2,58 GB, ratio 70,05 %); el shard del tokenizador apenas se reduce (0,38 GB a 0,38 GB, ratio 100,01 %).

## Capacidades

- Síntesis de voz (text-to-speech) en inglés y francés a partir de texto.
- Generación de audio de alta fidelidad numérica: los pesos son idénticos al modelo base, por lo que la calidad de salida debería ser equivalente.
- Verificación de integridad de pesos mediante SHA-256 por tensor en la cabecera del contenedor `XNT1`.
- Carga directa en modelos Moshi mediante `load_xnt_into_model(model, shard_dir=...)`.
- Conversión a safetensors estándar para usar con `transformers` u otras herramientas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad más allá del audio.

## Casos de uso

- Distribución de modelos TTS en entornos con almacenamiento limitado: el repositorio ocupa 3,0 GB frente a 4,07 GB del original, lo que reduce el coste de réplica en registros privados, CDN o imágenes de contenedor sin perder fidelidad de pesos.
- Despliegue de síntesis de voz en inglés y francés para aplicaciones de lectura de contenido, audiolibros o avisos automatizados, descomprimiendo los tensores una vez y sirviendo el modelo con la librería `moshi`.
- Verificación de procedencia e integridad en pipelines de MLOps: el hash SHA-256 por tensor permite auditar que los pesos desplegados coinciden exactamente con los del modelo base de Kyutai.
- Archivado a largo plazo de checkpoints: la compresión sin pérdida permite conservar copias exactas del modelo base con menor huella de disco, algo útil en repositorios de investigación.
- Integración en flujos de conversión: el script de ejemplo extrae los tensores a `model.safetensors` y permite cargarlos con `transformers` como cualquier modelo safetensors, facilitando su uso en herramientas que no soportan `XNT1`.
- Evaluación comparativa de fidelidad: al ser bit-exacto, sirve como referencia para medir el impacto de cuantizaciones con pérdida (GGUF, AWQ, etc.) frente al modelo original en tareas de TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de compresión: ratio del 70,05 % en el shard principal, 100,01 % en el tokenizador y 72,89 % en el total, con verificación SHA-256 bit a bit.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 1,6B en BF16 requiere aproximadamente 3,2 GB solo para pesos, más overhead de activaciones y del códec de audio.
- GPU recomendadas: no disponibles; por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: la librería `moshi` de Kyutai es la vía documentada; el contenedor `XNT1` requiere el códec `bahira/xeno` (`xnt.py`) para descomprimir. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ichibanm/tts-1.6b-en_fr-XENO | 1,6B | no disponible | en, fr | CC-BY-4.0 | XNT1 (BF16 sin pérdida) | Redistribución comprimida del base |
| kyutai/tts-1.6b-en_fr | 1,6B | no disponible | en, fr | CC-BY-4.0 | safetensors | Modelo base original |
| Otros TTS open source (p. ej. Coqui XTTS, Bark) | no disponible | no disponible | varios | varía | varía | No se dispone de datos comparativos en la información proporcionada |

La única comparación con datos verificables es frente al modelo base: mismos parámetros, mismos idiomas y misma licencia, con un 27,11 % menos de tamaño en disco y fidelidad bit a bit garantizada por SHA-256.

## Limitaciones y advertencias

- No es un modelo nuevo ni un ajuste fino: cualquier limitación del modelo base `kyutai/tts-1.6b-en_fr` (sesgos, alucinaciones en la prosodia, cobertura lingüística limitada a inglés y francés) se hereda íntegramente.
- El repositorio no es directamente cargable por herramientas estándar: requiere el códec `bahira/xeno` y un paso de descompresión previo a safetensors.
- El shard del tokenizador no se comprime de forma efectiva (ratio 100,01 %), por lo que el ahorro real depende del shard de pesos.
- La licencia CC-BY-4.0 exige atribución a Kyutai (modelo base) y a bahira (códec XENO); conviene revisar los términos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso en producción.
- No se documentan requisitos de hardware, latencia ni benchmarks de calidad de audio; cualquier decisión de despliegue debería validarse con pruebas propias.
- La fecha de creación del repositorio (2026-12-19) es posterior a la del modelo base; no se especifica si el contenedor se ha validado contra todas las versiones de la librería `moshi`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichibanm/tts-1.6b-en_fr-XENO
- Modelo base: https://huggingface.co/kyutai/tts-1.6b-en_fr
- Códec XENO: https://github.com/bahira/xeno
- Apoyo al autor del códec: https://ko-fi.com/bahira
