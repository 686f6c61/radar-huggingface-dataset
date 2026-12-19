# mrretslav/veltra-qwen4-35b-a3b-eagle3-v5

## Resumen

Veltra Qwen4-35B-A3B EAGLE-3 Drafter (`v5_bigft`) es un modelo borrador (drafter) especulativo de tipo EAGLE-3, desarrollado por el usuario mrretslav, diseñado para acelerar la decodificación del modelo base `Qwen/Qwen4-35B-A3B` dentro del motor de inferencia Veltra. No es un modelo generativo independiente: su única función es proponer tokens candidatos que el modelo base verifica en paralelo, reduciendo el coste por token generado en entornos con cuello de botella de memoria, como la inferencia en CPU.

El artefacto ocupa 37,31 MB (frente a los decenas de GB del modelo base) y se distribuye en formato propietario `E3L4` (extensión `.e3`), con pesos cuantizados a 4 bits, proyección de fusión `fc` a 8 bits, entrenamiento con QAT y una cabeza de parada calibrada (`stop_head`). Su relevancia radica en que, según las mediciones del autor, permite multiplicar por más de cuatro el throughput en CPU respecto a `llama.cpp` en la misma máquina, manteniendo paridad bit a bit con la decodificación no especulativa a temperatura 0.

La arquitectura es un transformer de 2 capas con dimensión oculta 1024 y FFN intermedio de 2560, con un vocabulario de borrador reducido a los 32.768 tokens más frecuentes mediante un mapeo `d2t`. El modelo está pensado para ejecutarse junto al base en Veltra, no de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer EAGLE-3 de 2 capas (drafter especulativo), d=1024, FFN intermedio I=2560 |
| Parametros totales | no disponible (peso del fichero: 37.314.690 bytes) |
| Parametros activos | no aplica (el drafter no es MoE; el modelo base Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | no disponible para el drafter; el ejemplo de uso emplea `--ctx 16384` |
| Tipos de cuantizacion | Pesos 4 bits (`n4`), proyección de fusión `fc` a 8 bits, QAT |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.e3` (formato `E3L4` propietario de Veltra) |

## Arquitectura y entrenamiento

El drafter sigue el esquema EAGLE-3: una red ligera de 2 capas que consume los estados ocultos del modelo base y predice el siguiente token en el espacio del vocabulario base, restringido a un subconjunto de 32.768 tokens mediante la tabla `d2t`. Incluye una proyección de fusión `fc` en 8 bits que combina las características del drafter con las del modelo objetivo, y una cabeza de parada (`stop_head`) calibrada para decidir cuándo detener la propuesta de tokens. Los pesos se cuantizan a 4 bits y se entrenaron con Quantization-Aware Training (QAT), lo que permite mantener la calidad de propuesta tras la cuantización.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o datos de destilación) no están disponibles en la información proporcionada. El repositorio se etiqueta como `v5_bigft`, lo que sugiere una fase de fine-tuning extensiva sobre una versión anterior, pero no se documenta la metodología concreta. El modelo base asociado, `Qwen/Qwen4-35B-A3B`, es un Mixture-of-Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura del identificador.

## Capacidades

- Propuesta especulativa de tokens para decodificación EAGLE-3 sobre `Qwen4-35B-A3B`.
- Verificación greedy bit a bit idéntica a la decodificación no especulativa a temperatura 0 (14/14 casos MD5 idénticos en las pruebas del autor).
- Vocabulario de borrador reducido a 32.768 tokens con mapeo `d2t` al vocabulario del modelo base.
- Cabeza de parada calibrada (`stop_head`) para controlar la longitud de la propuesta.
- Integración con decodificación en árbol (`VELTRA_Q4_TREE`) y estrategias híbridas n-gram.
- No es un modelo de chat, razonamiento, código ni visión por sí mismo: hereda las capacidades del modelo base solo a través del proceso de verificación.
- No soporta tool calling, agentes ni capacidades multilingües de forma autónoma.

## Casos de uso

- Aceleración de inferencia en CPU: el caso principal es ejecutar `Qwen4-35B-A3B` en servidores sin GPU, donde el cuello de botella es el ancho de banda de memoria. El drafter permite pasar de 8,77 tok/s (decodificación plana en `llama.cpp`) a 38,48 tok/s en la configuración medida por el autor, un factor de 4,4×.
- Despliegue de bajo coste en hardware de escritorio: en un Ryzen 9 3900 con DDR4-2666 y 9 hilos se obtienen decenas de tokens por segundo, lo que hace viable servir un MoE de 35B en un equipo doméstico o en un nodo edge sin acelerador.
- Generación de código en local: el prompt `code_cpp_gen` alcanza 33,46 tok/s y `code_cpp_edit` llega a 57,34 tok/s (pico de 57,53), lo que resulta adecuado para asistentes de edición de código en entornos sin GPU.
- Procesamiento de contextos largos: en la prueba `long_ctx` con 2.362 tokens se mantienen 33,73 tok/s, útil para resúmenes o análisis de documentos extensos en CPU.
- Servicio de chat interactivo: los prompts `chat_nl` y `chat_en` rondan 31 tok/s, suficiente para una experiencia conversacional fluida en un único nodo.
- Integración en pipelines de generación determinista: la paridad MD5 bit a bit a temperatura 0 permite usar decodificación especulativa en flujos que requieren reproducibilidad exacta, como tests de regresión o generación de código versionado.
- Evaluación comparativa de motores de inferencia: sirve como referencia para medir ganancias de decodificación especulativa frente a `llama.cpp` con MTP (`n=2`, `n=3`) en la misma máquina.

## Benchmarks y rendimiento

Mediciones del autor en `de-1`: AMD Ryzen 9 3900, 9 hilos, DDR4-2666, CPU-only, `temp=0`, `n_predict=128`, mediana de 3 repeticiones en 4 prompts y 2 repeticiones en `long_ctx`.

| Motor / configuración | Media (4 prompts) | `code_cpp_gen` | `chat_nl` | `chat_en` | `code_cpp_edit` | `long_ctx` (2.362 tok) | Paridad MD5 greedy |
|---|---:|---:|---:|---:|---:|---:|---|
| `llama.cpp` (UD-Q4_K_M, plano) | 8,77 tok/s | 8,81 | 8,73 | 8,71 | 8,81 | - | Línea base |
| `llama.cpp` (UD-Q4_K_M, MTP n=2) | 11,35 tok/s | 9,90 | 12,16 | 10,82 | 12,52 | - | - |
| `llama.cpp` (UD-Q4_K_M, MTP n=3) | 12,74 tok/s | 11,05 | 13,86 | 11,53 | 14,53 | - | - |
| Veltra `v5_lossless` (`--apex --moe-k 5` + este drafter) | 38,48 tok/s | 33,46 | 31,66 | 31,45 | 57,34 (pico 57,53) | 33,73 tok/s | 14/14 bit-exact |

Nota del autor: `--apex` usa los 5 expertos enrutados de mayor puntuación (`--moe-k 5`) en lugar de los 8 nativos. Dentro de esa configuración, la verificación especulativa con este drafter es 14/14 MD5 idéntica a `--mtp 0` / decodificación plana. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el drafter no se evalúa como modelo generativo.

## Requisitos de hardware

- VRAM estimada: el drafter ocupa 37,31 MB en disco y se ejecuta en CPU; no requiere VRAM dedicada. El modelo base `Qwen4-35B-A3B` en cuantización Q4 requiere aproximadamente 18-20 GB de RAM/VRAM, aunque la cifra exacta no está disponible en la información proporcionada.
- GPU recomendadas: no aplica para el drafter; el motor Veltra descrito es CPU-only en las mediciones. Para el modelo base, no se especifican GPU recomendadas.
- Cabe en consumer GPU: el drafter sí; el modelo base depende de la cuantización y de la memoria disponible, dato no disponible.
- Opciones de despliegue: Veltra (`veltra-gen`, repositorio `MrRetslav/veltra-public`, commit `524c476`), con fichero `.lbt`/`.vlt` del modelo base convertido. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato `.e3`.
- Latencia y throughput: 38,48 tok/s de media en Ryzen 9 3900 con 9 hilos y DDR4-2666; 33,73 tok/s en contexto de 2.362 tokens; pico de 57,53 tok/s en edición de código C++.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Veltra Qwen4-35B-A3B EAGLE-3 v5 (este) | Drafter EAGLE-3 | 37,31 MB | no disponible | 38,48 tok/s (Ryzen 9 3900, CPU) | Apache-2.0 | Hugging Face + Veltra |
| `llama.cpp` MTP n=3 sobre `Qwen4-35B-A3B` | Decodificación especulativa MTP | integrado en el base | según base | 12,74 tok/s (misma máquina) | según base | llama.cpp |
| `llama.cpp` decodificación plana | Sin especulación | integrado en el base | según base | 8,77 tok/s (misma máquina) | según base | llama.cpp |
| Otros drafters EAGLE-3 para Qwen | Drafter EAGLE-3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las configuraciones medidas por el autor en la misma máquina; no se dispone de datos de otros drafters EAGLE-3 públicos para `Qwen4-35B-A3B`.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el fichero `.lbt`/`.vlt` del modelo base `Qwen4-35B-A3B` convertido, el drafter no puede ejecutarse.
- Formato propietario `.e3` (`E3L4`): no es compatible con ecosistemas estándar como GGUF, safetensors, vLLM o llama.cpp; requiere el motor Veltra.
- Las ganancias de rendimiento están medidas en una única máquina (Ryzen 9 3900, DDR4-2666, 9 hilos) y con una configuración concreta (`--apex --moe-k 5`); no hay datos de generalización a otras CPU, GPU o configuraciones de hilos.
- La paridad bit a bit solo está verificada a temperatura 0 y en 14 casos de prueba; no se documenta comportamiento a temperatura > 0 ni en otras tareas.
- El uso de `--apex --moe-k 5` reduce los expertos activos de 8 a 5 respecto al modelo base nativo, lo que puede afectar a la calidad de las respuestas; no se publican evaluaciones de calidad con esa configuración.
- No hay información sobre sesgos, riesgos de alucinación ni limitaciones idiomáticas propias del drafter; estos dependen del modelo base, cuyos datos no se incluyen.
- La licencia Apache-2.0 cubre el drafter, pero el uso del modelo base `Qwen4-35B-A3B` está sujeto a su propia licencia, no detallada aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo aparece como 0.0 GB pese a que la model card declara 37,31 MB; conviene verificar el checksum SHA-256 tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/mrretslav/veltra-qwen4-35b-a3b-eagle3-v5
- Repositorio del motor Veltra: https://github.com/MrRetslav/veltra-public
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Descarga directa del drafter: https://huggingface.co/mrretslav/veltra-qwen4-35b-a3b-eagle3-v5/resolve/main/qwen4_eagle3_v5_d_v32768_i2560.e3
- SHA-256 del fichero: `cd917009d2a56dd20f00fe7354782bb4a3ef0a67d64b10ac61263f7a8659ec3d`
