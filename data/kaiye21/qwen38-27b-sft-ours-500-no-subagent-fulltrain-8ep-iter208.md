# kaiye21/qwen38-27b-sft-ours-500-no-subagent-fulltrain-8ep-iter208

## Resumen

Qwen3.8-27B SFT · ours-500-no-subagent-fulltrain-8ep es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen3.8-27B, publicado por el usuario kaiye21 en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un punto de control final (paso 208 de 208) de una ejecución de 8 épocas sobre un conjunto de 500 trayectorias conversacionales sin subagente, con las cadenas de credenciales redactadas en 10 de ellas antes del empaquetado.

El modelo conserva la arquitectura del backbone de texto Qwen3.8-27B, con 27.320.697.856 parámetros totales según los tensores safetensors, y una longitud de contexto de 262.144 tokens empleada durante el entrenamiento con empaquetado offline. La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero valoraciones en el momento de la consulta, útil para reproducir el experimento de SFT y para estudiar el efecto de un ajuste ligero sobre un modelo de 27B.

La licencia declarada es Apache 2.0, lo que permite uso comercial según los términos de dicha licencia, si bien el autor no documenta los idiomas soportados ni publica resultados de evaluación. El checkpoint incluye además 15 tensores MTP (multi-token prediction) sin modificar, exportados en un fichero separado, con una capa MTP declarada en la configuración que comparte los embeddings del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone de texto Qwen3.8-27B), con una capa MTP declarada en la configuracion |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 262.144 tokens (empleada en entrenamiento con empaquetado offline) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos safetensors en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `model-mtp-base.safetensors` con 15 tensores MTP) |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de Qwen3.8-27B y se ajusta mediante SFT de parámetros completos con Megatron Bridge en BF16 y FlashAttention. La ejecución empleó 8 GPU con paralelismo TP 2, PP 1, CP 4 y DP 1, batch global de 4 y micro-batch de 1, con 103 secuencias empaquetadas por época y una longitud de contexto de 262.144 tokens. La supervisión se aplicó únicamente sobre los turnos del asistente (assistant-only loss).

El optimizador fue AdamW con β₁ 0,9, β₂ 0,999, weight decay 0,01 y recorte de gradiente 3,0. La tasa de aprendizaje tuvo un pico de 5e-06, un mínimo de 5e-07, decaimiento coseno y 15 pasos de calentamiento. El entrenamiento duró 8 épocas, 208 pasos de optimizador y 26 pasos por época, con semilla 1234 y checkpoints cada 50 pasos. La validación se desactivó, por lo que no hay métricas de validación. La pérdida de entrenamiento registrada en el checkpoint publicado fue 0,40909, con tasa de aprendizaje de 5e-07 en ese paso. El dataset completo consta de 500 trayectorias sin subagente: 477 de entrenamiento y 23 de validación, estas últimas incorporadas también al entrenamiento.

Como innovación técnica destacable, la exportación incluye 15 tensores MTP sin modificar respecto al checkpoint original de Qwen3.8-27B, en `model-mtp-base.safetensors`. La cabeza MTP quedó fuera del modelo ajustado y la configuración declara una capa MTP que comparte los embeddings del modelo principal. No se documentan técnicas de RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto conversacional: el ajuste se realizó sobre trayectorias de diálogo con supervisión limitada a los turnos del asistente.
- Razonamiento multi-turno: el formato de entrenamiento (trayectorias completas) favorece la coherencia en conversaciones encadenadas.
- Contexto largo: el entrenamiento con 262.144 tokens y empaquetado offline habilita el procesamiento de documentos extensos, aunque no se publican evaluaciones que lo confirmen.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el dataset excluye explícitamente subagentes ("no-subagent"), por lo que no se entrena para orquestación de agentes.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el modelo es un backbone de texto y la model card no menciona vision ni audio.
- Predicción multi-token (MTP): los tensores MTP se exportan sin cambios, pero no se documenta su uso en inferencia.

## Casos de uso

- Reproducción de experimentos de SFT: el repositorio incluye el registro de entrenamiento, las métricas por paso y la configuración resuelta, lo que permite replicar la ejecución de 8 épocas y 208 pasos sobre el mismo dataset.
- Estudio del sobreajuste en ajustes ligeros: con 500 trayectorias y 8 épocas sin validación, el checkpoint sirve para analizar la pérdida de entrenamiento (0,40909) y comparar con variantes intermedias guardadas cada 50 pasos.
- Evaluación de la retención de capacidades del modelo base: al ser un ajuste de parámetros completos sobre un backbone de 27B, permite medir cuánto se degradan o preservan las habilidades originales de Qwen3.8-27B.
- Generación de texto conversacional en investigación: el formato assistant-only loss lo hace adecuado para prototipos de diálogo donde se quiere imitar el estilo de las trayectorias de entrenamiento.
- Procesamiento de documentos largos en laboratorio: la ventana de 262.144 tokens permite experimentar con resúmenes y extracción sobre corpus extensos, siempre con validación manual dado que no hay benchmarks.
- Análisis de seguridad y redacción de datos: las 10 trayectorias con credenciales redactadas permiten estudiar el efecto del saneamiento de datos sensibles en el comportamiento final del modelo.
- Base para posteriores ajustes: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para nuevos SFT o para experimentos de decodificación con la cabeza MTP exportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida de entrenamiento en el paso 208 (0,40909); no hay pérdida de validación, MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,6 GB solo para pesos (27.320.697.856 parámetros × 2 bytes), más overhead de activaciones y caché KV para contexto largo.
- VRAM estimada en cuantización de 8 bits: alrededor de 27,3 GB para pesos; en 4 bits, alrededor de 13,7 GB, aunque el repositorio no publica versiones cuantizadas y habría que generarlas.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 con contexto completo; para contextos reducidos, una RTX 4090 de 24 GB solo sería viable con cuantización agresiva (4 bits) y ventanas mucho menores.
- Cabe en GPU de consumo: no en BF16; en 4 bits podría intentarse en RTX 4090 o RTX 3090, con limitaciones severas de contexto y sin garantías de calidad.
- Opciones de despliegue: transformers (librería declarada), además de vLLM, TGI o llama.cpp si se generan los formatos correspondientes; el repositorio no incluye GGUF.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kaiye21/qwen38-27b-sft-ours-500-no-subagent-fulltrain-8ep | 27,3 B | 262.144 | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint SFT de investigación, sin benchmarks |
| Qwen3.8-27B (modelo base) | 27,3 B (según este repo) | 262.144 (según este repo) | no disponible en esta ficha | no disponible en esta ficha | Modelo original del que deriva el checkpoint; no se dispone de su ficha completa |
| Alternativas de ~27B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de la misma categoría más allá del propio modelo base; los datos de alternativas no están disponibles en la búsqueda realizada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.8-27B, hereda los sesgos del modelo base y del dataset de 500 trayectorias, que no se describe en composición ni procedencia.
- Riesgo de alucinación: no evaluado; sin validación ni benchmarks, no hay evidencia sobre la fiabilidad factual del checkpoint.
- Limitaciones de contexto e idioma: la ventana de 262.144 tokens es la empleada en entrenamiento, pero no se han publicado pruebas de recuperación en contexto largo; los idiomas soportados no están declarados.
- Sobreajuste probable: 8 épocas sobre 500 trayectorias con batch global de 4 y sin validación es un régimen propenso a memorización; la pérdida de 0,40909 no es interpretable sin una referencia de validación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documenta la procedencia del dataset, lo que traslada al usuario la responsabilidad sobre posibles derechos de terceros.
- Caveat para producción: cero descargas y cero valoraciones; es un artefacto de investigación sin soporte, sin evaluación independiente y con validación desactivada, por lo que no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- Redacción de credenciales: aunque se redactaron cadenas en 10 trayectorias, no se garantiza que no queden datos sensibles residuales en el dataset de entrenamiento ni en los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-500-no-subagent-fulltrain-8ep
- Registro de entrenamiento: train.log (referenciado en la model card, alojado en el repositorio)
- Métricas por paso: loss.csv (referenciado en la model card, alojado en el repositorio)
- Configuración resuelta: training_config.yaml (referenciado en la model card, alojado en el repositorio)
- Curva de pérdida: loss.png (referenciado en la model card, alojado en el repositorio)
- Tensores MTP: model-mtp-base.safetensors (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponible
