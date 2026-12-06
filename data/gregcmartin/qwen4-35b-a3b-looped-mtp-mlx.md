# gregcmartin/Qwen4-35B-A3B-Looped-MTP-MLX

## Resumen

Qwen4-35B-A3B-Looped-MTP-MLX es un adaptador experimental para Apple Silicon que introduce una recurrencia personalizada sobre el modelo Qwen4-35B-A3B en su conversión MLX cuantizada. Lo publica el usuario gregcmartin y no se trata de un LoRA PEFT estándar ni de un checkpoint fusionado, sino de una superposición de recurrencia ("recurrent-depth") que hace que las capas 12 a 27 se ejecuten dos veces compartiendo pesos base, con cachés de atención y recurrentes independientes en cada pasada. El adaptador entrenado ocupa solo 22,3 MiB y contiene 5.849.088 parámetros entrenables.

El problema que aborda es el coste de decodificación en modelos grandes sobre hardware de consumo: al reutilizar el tronco dos veces con puentes aprendidos, el autor reporta mejoras de precisión en tareas aritméticas y de formato bajo un presupuesto de tiempo fijo, además de integrarse con el cabezal MTP (multi-token prediction) nativo para acelerar la generación. Es relevante ahora porque demuestra una vía de bajo coste (un adaptador de decenas de MiB sobre un base de 35,2 GB) para ajustar comportamiento en equipos Apple sin reentrenar el modelo completo.

La arquitectura subyacente es un transformer MoE (35B totales, 3B activos según el nombre) en formato MLX de 4 bits, con contexto de servicio configurable (32.768 tokens por defecto en el runner). El adaptador se entrenó sobre la variante de texto de 4 bits y se validó en el checkpoint de servicio oQ4e-MTP con oMLX 0.8.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con superposición de recurrencia (capas 12-27 ejecutadas dos veces) sobre base Qwen4-35B-A3B en MLX |
| Parametros totales | 35B (modelo base); adaptador: 5.849.088 parámetros entrenables |
| Parametros activos | 3B (según denominación A3B del base; no detallado en la información) |
| Longitud de contexto | 32.768 tokens configurados por defecto en el runner; probado hasta 65.296 tokens de prompt en M6 con límite Metal ampliado |
| Tipos de cuantizacion | Base MLX oQ4e (mixed-precision 4-bit) y variante 4-bit text; opción `affine8` para KV cache |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX (no safetensors PEFT estándar); base en MLX cuantizado |

## Arquitectura y entrenamiento

El adaptador implementa una recurrencia selectiva: las capas 12 a 27 (indexadas desde cero) se ejecutan dos veces con pesos base compartidos pero cachés de atención y recurrentes independientes. La segunda pasada recibe un puente de entrada aprendido y aplica puentes por bloque y LoRAs de salida entrenados; las capas 28 a 31 también reciben LoRAs de salida en la lectura final. El puerto oMLX permite que el verificador MTP nativo use el tronco recurrente. MTP se describe como una optimización de inferencia, no como una etapa del entrenamiento del adaptador.

El entrenamiento se realizó sobre el base MLX 4-bit text congelado (verificando los siete shards), no sobre el checkpoint oQ4e-MTP de servicio. Se entrenó solo la superposición durante 100 actualizaciones AdamW a tasa 1e-4, con cuatro microbatches por actualización y límite de 1.024 tokens, en una M5 Max. Se comparó entropía cruzada sola frente a entropía cruzada con término KL de profesor ponderado a 0,1; el candidato destilado ganó en datos de desarrollo antes de la evaluación en holdout. Los datos fueron 602 ejemplos sintéticos, 94 filas de entrenamiento de GSM8K y 104 de MBPP, totalizando 800 ejemplos que cubren aritmética, código, formato de salida y respuestas a resultados de herramientas registrados. La evaluación usó prompts sintéticos separados y filas oficiales del test de GSM8K.

## Capacidades

- Generación de texto en inglés con razonamiento aritmético y de formato reforzado por la recurrencia.
- Razonamiento multi-paso mediante doble pasada sobre capas intermedias.
- Generación de código y respuesta a problemas de programación (entrenado con MBPP).
- Respuesta a resultados de herramientas registrados (tool results), con mejora reportada de 0/40 a 40/40 en la palabra de estado exacta.
- Cumplimiento de contratos de salida estructurada: JSON anidado de 14/40 a 40/40 en pruebas sintéticas.
- Compatibilidad con decodificación especulativa mediante el cabezal MTP nativo del base.
- Soporte de tool calling a nivel de formato de respuesta; las pruebas sintéticas no validan invocación autónoma de herramientas.
- Capacidades multilingües: solo inglés declarado.
- Sin soporte de visión ni audio documentado.

## Casos de uso

- Evaluación de investigación en recurrencia sobre transformers: permite estudiar el efecto de ejecutar capas dos veces con puentes aprendidos sin reentrenar el base, gracias a un adaptador de 22,3 MiB.
- Ajuste de comportamiento en equipos Apple: desarrolladores con M5 Max o M5 Ultra pueden desplegar el adaptador sobre el base MLX 4-bit y medir mejoras en aritmética y formato con coste de almacenamiento mínimo.
- Generación de JSON estructurado en pipelines: la mejora de 14/40 a 40/40 en JSON anidado lo hace adecuado para extracción de datos y respuestas de API con esquema fijo en inglés.
- Razonamiento aritmético bajo presupuesto de latencia: en GSM8K con presupuesto de 3,98 s en M5 Max logra 90/100 frente a 87/100 del stock, con 1,70 s por respuesta correcta frente a 2,64 s.
- Aceleración de decodificación en producción local: combinado con MTP nativo, el autor reporta 247,3 tok/s frente a 148,6 tok/s en M5 Ultra sin adaptador, útil para asistentes locales en Apple Silicon.
- Pruebas de recall en contexto largo: validado a 65.296 tokens de prompt en M6 de 32 GiB con límite Metal ampliado, aplicable a tareas de recuperación de información en documentos largos en inglés.
- Prototipado de agentes con historial de herramientas: el adaptador responde correctamente a resultados de herramientas registrados, útil para simular bucles de agente antes de integrar invocación real.

## Benchmarks y rendimiento

| Experimento | Resultado |
|---|---|
| GSM8K disjunto, 100 ítems, presupuesto 3,98 s, M5 Max | Stock 87/100; bucle destilado 90/100. Tiempo por respuesta correcta 2,64 → 1,70 s (35,7% menos). Intervalo de precisión pareado al 95%: −2 a +8 puntos |
| Contratos de salida sintéticos, M5 Max | JSON anidado 14/40 → 40/40. Palabra de estado exacta desde resultados de herramientas 0/40 → 40/40 |
| Baseline MTP stock, M5 Ultra, sin adaptador | Decodificación mediana 148,6 → 247,3 tok/s con MTP activo, en 18 peticiones pareadas. Ambos brazos pasaron 15/18 comprobaciones |
| Comprobación funcional combinada bucle + MTP, M5 Ultra | Mismas respuestas finales con MTP off y on en tres fixtures. MTP nativo aceptó 32/44 propuestas |
| Recall cercano a 64K, M6 de 32 GiB, límite Metal temporal de 30 GiB | KV nativa y `affine8` pasaron a 65.296 tokens de prompt. Memoria libre mínima 6% en ambos. Sin swap nuevo. MTP aceptó 8/10 vs 8/12 propuestas |

El autor advierte que estos experimentos no establecen calidad general en código, visión o contexto largo, y que la velocidad MTP stock no es el throughput del modelo adaptado.

## Requisitos de hardware

- Apple Silicon obligatorio: probado en M5 Max, M5 Ultra y M6 de 32 GiB.
- Base de 35,2 GB en MLX oQ4e; el adaptador añade solo 22,3 MiB.
- macOS con build compatible de MLX, Python 3.11 y entorno aislado.
- oMLX 0.8.5 (wheel universal2) y xgrammar 0.2.9.
- Offload PLE a SSD habilitado en el runner de servicio.
- Contexto por defecto 32.768 tokens; 31.546 tokens de prompt pasaron con ajustes Metal stock en M6 de 32 GiB.
- Cercano a 64K requirió límite wired temporal ampliado en M6; cercano a 128K no completó de forma segura en M6.
- `affine8` para KV cache no mostró ventaja de memoria a ~64K.
- Despliegue vía oMLX con endpoint compatible OpenAI en localhost:8000; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido con MTP nativo: 247,3 tok/s medianos en M5 Ultra (baseline stock sin adaptador).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-MTP-MLX (este) | 35B totales / 3B activos + adaptador 5,85M | 32.768 config.; probado a 65.296 | Apache 2.0 | Hugging Face, MLX, Apple Silicon | Recurrencia experimental, solo inglés |
| Qwen4-35B-A3B base (MLX 4-bit) | 35B totales / 3B activos | Según configuración del runner | Apache 2.0 | Hugging Face (mlx-community) | Sin recurrencia; referencia stock en benchmarks |
| Qwen4-35B-A3B oQ4e-MTP | 35B totales / 3B activos | Según configuración | Apache 2.0 | Hugging Face (mlx-community) | Checkpoint de servicio con cabezal MTP nativo |
| Looped-Qwen4-35B-A3B-MLX (referencia sin entrenar) | 35B totales / 3B activos | No disponible | No disponible | Hugging Face (jayyun98) | Bucle sin adaptador entrenado; base del proyecto |

## Limitaciones y advertencias

- Modelo experimental: el autor no garantiza transferencia de calidad del base de entrenamiento al base de servicio oQ4e-MTP.
- Solo inglés declarado; sin soporte multilingüe documentado.
- Las pruebas de herramientas son sintéticas y no validan invocación autónoma de herramientas.
- Los experimentos no establecen calidad general en código, visión ni contexto largo.
- Cercano a 128K no completó de forma segura en M6 de 32 GiB; el contexto configurado no garantiza que todo prompt quepa.
- El convertidor genérico excluye el estado de caché QSA auxiliar de Qwen4.
- Requiere código de tokenizer y processor personalizado del upstream; revisar los archivos fijados antes de ejecutar.
- Dependencia de oMLX 0.8.5 y parcheo de vendor (`patch_vendor.py`); no es un adaptador PEFT estándar ni un checkpoint fusionado.
- Riesgo de alucinación no cuantificado en la información disponible; sin datos de sesgos publicados.
- Licencia Apache 2.0 permite uso comercial, pero el carácter experimental y las advertencias del autor desaconsejan producción sin validación propia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/gregcmartin/Qwen4-35B-A3B-Looped-MTP-MLX
- Base MLX 4-bit text: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text/tree/a273992c21ffb7ce7fdfd67c360a6497d5bb364f
- Checkpoint de servicio oQ4e-MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/1818a053e7a73515b84be7661dd628c4db7e375f
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de bucle sin entrenar: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/tree/04501b168888489bb69f8e848f8a1c7539e272ff
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Wheel oMLX 0.8.5: https://github.com/jundot/omlx/releases/download/v0.8.5/omlx-0.8.5-cp311-cp311-macosx_15_0_universal2.whl
- Documentación de benchmarks (BENCHMARKS.md) y entrenamiento (TRAINING.md): referenciados en el repositorio del modelo.
