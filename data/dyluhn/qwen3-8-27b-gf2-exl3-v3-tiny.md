# Dyluhn/qwen3.8-27b-gf2-exl3-v3-tiny

## Resumen

Qwen3.8-27B GF2 EXL3-V3 (Tiny) es una cuantización del modelo Qwen/Qwen3-27B publicada por el usuario Dyluhn en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de Qwen a un formato propietario denominado `.rad`, pensado para el motor de inferencia radiance sobre GPUs AMD RDNA4 (arquitectura `gfx1201`). El resultado es un único contenedor de 30,4 GB que incluye el plano de texto cuantizado a 3,9941 bits por peso (bpw) junto con la torre de visión y la cabeza MTP en BF16.

La relevancia de esta ficha es acotada: el modelo base Qwen3.8-27B no está documentado en la información disponible, y la model card se limita a describir el proceso de cuantización y las métricas de fidelidad respecto al original. El interés técnico reside en la técnica de compresión empleada (codebook trellis GF2, asignación de bits por tensor, empaquetado isomorfo Jensen-Walsh para MLP y KV/Q-gate, calibración Qronos secuencial y cabeza/embedding con pesos R16), que busca preservar la calidad del BF16 con menos de 4 bits por peso.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, pero su explotación práctica queda condicionada a la disponibilidad de los plugins `gf2` de radiance y a hardware AMD RDNA4. No hay descargas ni valoraciones registradas en el momento de la consulta, y la fecha de creación (2026-12-01) es posterior a la de la mayoría de modelos de referencia, lo que sugiere un artefacto de investigación más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B; detalles no disponibles) |
| Parámetros totales | 27B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor pasado a `--max-model-len` en el ejemplo de ejecución) |
| Tipos de cuantización | EXL3-V3 con codebook GF2, 3,9941 bpw en el plano de texto; visión y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor único `.rad` (radiance); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, del que no se aportan detalles de arquitectura, composición del dataset ni proceso de alineación (RLHF/DPO) en la información disponible. Lo que sí documenta la model card es la cadena de cuantización aplicada: codificación EXL3-V3 con codebook trellis GF2, asignación de bits por tensor, empaquetado isomorfo cero-byte Jensen-Walsh para las capas MLP y para KV/Q-gate, calibración Qronos secuencial y una cabeza/embedding calibrada con pesos R16 y conexión directa a la capa 64. El plano de texto ocupa 13.428.261.888 bytes, lo que arroja 3,9941 bpw efectivos.

La fidelidad respecto al modelo original se mide con el conjunto `golden/public` (`gen.u8`): 0,006693 de KLD medio y 97,22 % de coincidencia top-1 sobre 596 documentos (0,005700 y 595/596 excluyendo el documento 93). Estos valores indican una degradación baja pero no nula en la distribución de salida. El contenedor incluye además la torre de visión y la cabeza MTP en BF16, lo que sugiere que el modelo base es multimodal y dispone de decodificación especulativa multi-token, aunque la model card no desarrolla estas capacidades.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, sin documentación específica en la model card.
- Procesamiento de visión: el contenedor incluye la torre de visión en BF16, por lo que se preserva la capacidad multimodal del original.
- Decodificación especulativa: incluye la cabeza MTP en BF16, lo que permite acelerar la generación mediante multi-token prediction.
- Contexto largo: el ejemplo de ejecución configura `--max-model-len 262144`, es decir, 256K tokens.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en cuantización extrema: el artefacto sirve para estudiar la pérdida de calidad de un modelo de 27B comprimido a menos de 4 bpw mediante codebooks trellis GF2, comparando KLD y top-1 frente al BF16 original con el conjunto `golden/public`.
- Despliegue en hardware AMD RDNA4: permite ejecutar un modelo de 27B en GPUs de consumo de la familia RDNA4 usando radiance con `--tp 2`, un escenario en el que las pilas CUDA habituales no están disponibles.
- Procesamiento de documentos largos: con 256K tokens de contexto, el modelo puede resumir o extraer información de contratos, informes técnicos o expedientes completos en una sola pasada.
- Análisis de imágenes asistido por texto: al conservar la torre de visión en BF16, es adecuado para tareas de descripción de imágenes, OCR o respuesta visual a preguntas en entornos de investigación.
- Generación acelerada con MTP: la cabeza MTP en BF16 permite decodificación especulativa, útil en servicios interactivos donde la latencia por token es crítica.
- Reproducción de experimentos de compresión: el hash SHA-256 y la configuración exacta (`rows=r16`, `K=3.0` en `token_embd`, `K=4.5` en `output`) permiten replicar el proceso y validar la implementación de los plugins `gf2-v3-q27`.
- Evaluación comparativa de motores de inferencia: sirve como banco de pruebas para medir throughput y latencia de radiance frente a vLLM o llama.cpp en el mismo modelo base.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se recogen aquí los datos disponibles:

| Métrica | Valor |
|---|---|
| KLD medio (`golden/public`, `gen.u8`) | 0,006693 (0,005700 excluyendo doc 93) |
| Coincidencia top-1 | 97,22 % sobre 596 documentos (595/596 excluyendo doc 93) |
| Bits por peso (plano de texto) | 3,9941 bpw |
| Tamaño del plano de texto | 13.428.261.888 bytes |
| Tamaño total del repo | 30,4 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor completo ocupa 30,4 GB; el plano de texto son 13,43 GB y el resto corresponde a visión y cabeza MTP en BF16. Para inferencia con caché KV en BF16 y contexto largo se necesita bastante más memoria que el tamaño de los pesos.
- GPU recomendadas: AMD RDNA4 (`gfx1201`) exclusivamente, según la model card; el ejemplo de ejecución usa `--tp 2`, es decir, dos GPUs en tensor parallel.
- GPU de consumo: sí, siempre que sean RDNA4 y se reparta la carga entre dos unidades; no hay soporte documentado para GPUs NVIDIA ni para RDNA3.
- Opciones de despliegue: únicamente radiance con los plugins `gf2` EXL3-V3 de la rama `gf2-v3-q27` del repositorio Dyluhn/radiance. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas que permitan una comparación cuantitativa fiable. La siguiente tabla recoge únicamente los atributos verificables a partir de la información disponible.

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.8-27B GF2 EXL3-V3 Tiny (este) | 27B | 262.144 tokens (config. de ejemplo) | `.rad` (EXL3-V3, 3,9941 bpw) | Apache 2.0 | AMD RDNA4, radiance |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors (BF16) | Apache 2.0 | GPU con soporte BF16 |
| Otras cuantizaciones del mismo base | 27B | no disponible | no disponible | Apache 2.0 | no disponible |

No se conocen alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor y unos plugins muy específicos: sin la rama `gf2-v3-q27` de Dyluhn/radiance y sin GPU AMD RDNA4, el modelo no se puede ejecutar.
- Pérdida de fidelidad medible: 97,22 % de top-1 y KLD de 0,006693 implican que aproximadamente 1 de cada 36 tokens predichos difiere del modelo original en el conjunto de calibración.
- El documento 93 del conjunto `golden/public` empeora las métricas globales (0,006693 frente a 0,005700), lo que sugiere un caso atípico no resuelto por la cuantización.
- Ausencia total de documentación sobre sesgos, alucinación, idiomas y capacidades del modelo base; no se puede garantizar un comportamiento seguro en producción.
- Sin descargas ni validación comunitaria: el artefacto no ha sido contrastado por terceros.
- Aunque la licencia es Apache 2.0, la licencia del modelo base Qwen3.8-27B debe verificarse por separado antes de un uso comercial.
- El tamaño del repo (30,4 GB) y el contexto de 256K hacen inviable su ejecución en una única GPU de consumo sin cuantización adicional del caché KV.
- El formato `.rad` no es interoperable con herramientas estándar del ecosistema (transformers, vLLM, llama.cpp), lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dyluhn/qwen3.8-27b-gf2-exl3-v3-tiny
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de calibración: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins gf2 EXL3-V3 (rama `gf2-v3-q27`): https://github.com/Dyluhn/radiance/tree/gf2-v3-q27
