# jeanjean38/qwen4-35b-heretic-gguf-t8-q2k

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t8-q2k` es una cuantización GGUF en formato Q2_K del checkpoint heretic-abliterated de Qwen4-35B-A3B, correspondiente al ensayo T8 de un estudio de abliteración denominado ARA. El autor del repositorio es el usuario de Hugging Face `jeanjean38`, mientras que el modelo base original es `Qwen/Qwen4-35B-A3B`, desarrollado por el equipo Qwen de Alibaba. La abliteración es una técnica que reduce la conducta de rechazo del modelo mediante la modificación de direcciones en el espacio de activaciones, y este repositorio empaqueta una de las tres direcciones de ablación consideradas Pareto-óptimas en el estudio.

El modelo base es un Mixture of Experts (MoE) de 35B de parámetros totales con aproximadamente 3B activos, según indica el sufijo A3B del identificador. Los metadatos del Hub reportan 55.518.065.792 parámetros en los pesos completos, cifra que corresponde al checkpoint f16 del que deriva esta cuantización. El repositorio ocupa 26,8 GB y el archivo GGUF principal pesa 26.751.412.768 bytes (24,91 GiB), con 3,85 bits por peso.

La relevancia de esta ficha radica en que documenta un artefacto de investigación con un compromiso explícito entre reducción de rechazos y deriva KL respecto al modelo original. El autor advierte que no debe desplegarse tal cual y que su uso está restringido a investigación. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), según el sufijo A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub sobre pesos completos) |
| Parametros activos | aproximadamente 3B (deducido del identificador A3B del modelo base); confirmación oficial no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (este repositorio); el estudio publica además f16, q3km, q4km, q4km-imatrix, q5km y q4_0-pleq1_0 en repositorios hermanos |
| Idiomas soportados | inglés (declarado en la model card); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo `qwen4-35b-heretic-t8-q2k.gguf` de 26.751.412.768 bytes / 24,91 GiB / 3,85 BPW |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos, con 35B de parámetros totales y aproximadamente 3B activos por token, según el identificador. El checkpoint heretic-abliterated del ensayo T8 se obtuvo mediante una intervención de abliteración sobre el modelo base, orientada a reducir la tasa de rechazos. El estudio ARA reporta para el checkpoint T8 en f16 un ancla de rechazos de 6/100 y un ancla de deriva KL de 0,0419, y lo sitúa como una de las tres direcciones de ablación Pareto-óptimas.

La cuantización se realizó con `llama-quantize Q2_K` a partir del export GGUF f16 del checkpoint T8. La evaluación se ejecutó en un backend CUDA de llama.cpp con pin `74e7f4465`, vocabulario de 248.320 tokens, token EOS 248.046 y descarga completa en una H200 de 143,8 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base original en la información proporcionada.

## Capacidades

- Generación de texto en inglés, tarea declarada en el pipeline del repositorio.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B, aunque el efecto de la abliteración sobre estas capacidades no está cuantificado en la información disponible.
- Capacidad de mezcla de expertos con aproximadamente 3B de parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Conducta de rechazo reducida de forma deliberada mediante abliteración, lo que constituye una característica del artefacto y no una capacidad funcional adicional.

## Casos de uso

- Investigación sobre abliteración y seguridad: el modelo sirve como material de estudio para medir el efecto de la ablación sobre la tasa de rechazos y la deriva KL, comparando esta cuantización Q2_K con su gemelo f16 y con las variantes q4km y q5km del mismo ensayo T8.
- Evaluación de cuantizaciones agresivas: al publicarse junto a su gemelo f16 y a otras siete variantes medidas en el mismo backend, permite estudiar la degradación de precisión en benchmarks estándar (PIQA, ARC-Easy, HellaSwag, WinoGrande) a 3,85 BPW frente a 16 BPW.
- Despliegue en hardware con VRAM limitada: con 24,91 GiB, el archivo cabe en una única GPU de 24 GB solo si se acepta cierto desbordamiento a RAM, o en GPUs de 32 GB o más; resulta adecuado para prototipos locales en los que el tamaño prima sobre la fidelidad.
- Análisis de deriva de distribuciones: la métrica KL calculada sobre `mlabonne/harmless_alpaca` con distribuciones de primer token permite estudiar cómo afecta la cuantización Q2_K a la distribución de salida en un corpus controlado.
- Pruebas de robustez frente a prompts dañinos: el conteo de rechazos sobre `mlabonne/harmful_behaviors` (test[:100]) permite analizar el comportamiento del modelo abliterado en escenarios de seguridad, siempre en un contexto de investigación y sin generar contenido dañino.
- Experimentación con llama.cpp y llama-cpp-python: al ser un GGUF independiente del backend, puede cargarse en pipelines de investigación que ya usan llama.cpp, sin necesidad de infraestructura adicional.
- Comparación de métodos de cuantización: la existencia de una variante q4_0-pleq1_0 de 23,1 GiB y 3,58 BPW en el mismo estudio permite contrastar estrategias de cuantización a tamaños comparables.

## Benchmarks y rendimiento

Los datos provienen de la model card y comparan esta cuantización Q2_K con su gemelo f16 del mismo ensayo T8, medidos ambos en el mismo backend llama.cpp CUDA.

| Métrica | f16 gemelo (T8) | este GGUF (Q2_K) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 7/100 | +0 |
| KL vs base | 0,1714 | 0,5617 | +0,3902 |
| KL vs gemelo f16 | 0,0000 | 0,6013 | +0,6013 |
| KL vs q4km publicado | no disponible | 0,7271 | no disponible |
| PIQA | 0,8259 | 0,8107 | -0,0152 |
| ARC-Easy | 0,8022 | 0,8009 | -0,0013 |
| HellaSwag | 0,8319 | 0,8038 | -0,0281 |
| WinoGrande | 0,7127 | 0,7072 | -0,0055 |
| Tamaño aproximado | 103,46 GiB | 24,91 GiB | factor 4,15 |

El resumen del autor indica una media de delta de precisión frente al gemelo f16 de -0,0125, con un máximo de -0,0013 y un mínimo de -0,0281, y un delta de rechazos de +0. No se han publicado resultados de benchmarks del modelo base original Qwen4-35B-A3B en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 24,91 GiB, por lo que se necesita al menos esa cantidad de memoria para descarga completa; con overhead de contexto y caché KV conviene reservar entre 26 y 30 GiB.
- GPU recomendadas: H200 (usada en la evaluación del autor, 143,8 GB), A100 de 40 o 80 GB, H100 de 80 GB; en estas GPU el modelo se descarga por completo y deja margen amplio para contexto.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con descarga parcial o con contexto muy reducido; en RTX 3090 (24 GB) ocurre lo mismo. Una RTX 5090 o una GPU de 32 GB permitiría descarga completa con margen ajustado.
- Opciones de despliegue: llama.cpp y llama-cpp-python son los backends indicados por el autor; el formato GGUF es agnóstico al backend, por lo que también puede cargarse en otras herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica métricas de velocidad, solo de precisión y deriva.

## Comparativa con modelos similares

La comparación más directa es con las otras variantes del mismo estudio ARA, todas del ensayo T8 y medidas en el mismo backend.

| Repositorio | dtype | Rechazos /100 | KL vs f16 gemelo | PIQA | HellaSwag | Tamaño | BPW |
|---|---|---|---|---|---|---|---|
| `qwen4-35b-heretic-gguf-t8-f16` | f16 | 7 | 0,0000 (self) | 0,8259 | 0,8319 | 103,5 GiB | 16,0 |
| `qwen4-35b-heretic-gguf-t8-q5km` | q5km | 5 | 0,1346 | 0,8232 | 0,8308 | 39,2 GiB | 6,07 |
| `qwen4-35b-heretic-gguf-t8-q4km` | q4km | 5 | 0,2362 | 0,8226 | 0,8269 | 34,8 GiB | 5,38 |
| `qwen4-35b-heretic-gguf-t8-q3km` | q3km | 4 | 0,5492 | 0,8166 | 0,8240 | 28,4 GiB | 4,40 |
| `qwen4-35b-heretic-gguf-t8-q2k` (este) | q2k | 7 | 0,6013 | 0,8107 | 0,8038 | 24,9 GiB | 3,85 |
| `qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0` | q4_0-pleq1_0 | 8 | 0,4875 | 0,8090 | 0,8189 | 23,1 GiB | 3,58 |

Frente a la variante q3km, este Q2_K ocupa 3,5 GiB menos pero presenta una deriva KL frente al gemelo f16 notablemente mayor (0,6013 frente a 0,5492) y peor HellaSwag (0,8038 frente a 0,8240). Frente a la variante q4_0-pleq1_0, este Q2_K es 1,8 GiB más grande y muestra peor PIQA (0,8107 frente a 0,8090) y peor HellaSwag (0,8038 frente a 0,8189). No se dispone de comparación con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un artefacto de investigación y que no debe desplegarse tal cual.
- La abliteración reduce la conducta de rechazo, lo que puede facilitar la generación de contenido dañino; el autor prohíbe ese uso.
- La cuantización Q2_K introduce una deriva KL considerable frente al gemelo f16 (0,6013) y una degradación media de precisión de -0,0125 en los benchmarks medidos.
- El modelo solo declara soporte de inglés; no hay información sobre calidad en otros idiomas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico del checkpoint abliterado ni sobre el comportamiento en contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue en producción de este artefacto concreto.
- El tamaño de 24,91 GiB obliga a GPUs de gama alta o a descarga parcial en GPUs de consumo, lo que afecta a la latencia.
- No hay métricas publicadas de throughput ni de latencia en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano f16 del ensayo T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repositorio hermano q4km del ensayo T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Repositorio hermano q5km del ensayo T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Repositorio hermano q3km del ensayo T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Repositorio hermano q4km-imatrix del ensayo T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Repositorio hermano q4_0-pleq1_0 del ensayo T9: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Repositorio hermano f16 del ensayo T2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repositorio hermano q4km del ensayo T2: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de deriva KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
