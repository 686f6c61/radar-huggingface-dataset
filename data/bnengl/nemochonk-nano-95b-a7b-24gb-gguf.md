# BNENGL/NemoChonk-Nano-95B-A7B-24GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-24GB-GGUF es una cuantización GGUF del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral AI, preparada por el usuario BNENGL para ejecutar el modelo completo en una única GPU de consumo de 24 GB (RTX 3090 o RTX 4090). Se trata de un modelo MoE (Mixture of Experts) con 95.000 millones de parámetros totales y 7.000 millones activos por token, del que se han podido eliminar 128 de los 512 expertos enrutados por capa mediante una variante de la técnica REAP, manteniendo el contexto de 128.000 tokens y la cabecera MTP (Multi-Token Prediction) integrada.

La build resultante ocupa un único archivo de 20,7 GiB con expertos cuantizados a IQ2_XXS (con matriz de importancia), tronco en Q5_K y embeddings/output en Q6_K. Está optimizada específicamente para generación de código: según el autor, alcanza 0,841 en HumanEval+ y 0,738 en MBPP+ con razonamiento en modo "low", frente a 0,896/0,804 del modelo completo en MXFP4 (~50 GiB). Su relevancia radica en que permite ejecutar un MoE de 95B con contexto largo y decodificación especulativa MTP en hardware de consumo, a unos 140 tokens/s.

Es importante señalar que el modelo está pensado para código y no para chat general: en instrucciones generales presenta más truncamientos y repeticiones que el modelo completo (35 % frente a 21 % en 100 prompts). Además, es solo texto (la visión fue eliminada) y únicamente soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con cabecera MTP integrada; expertos podados mediante variante de REAP |
| Parametros totales | 95B (modelo base); 384 de 512 expertos enrutados por capa tras poda |
| Parametros activos | 7B (10 expertos activos por token, como en el modelo base) |
| Longitud de contexto | 128.000 tokens (hasta 256.000 con `--n-cpu-moe 8`) |
| Tipos de cuantizacion | GGUF: expertos IQ2_XXS (IQ2_S en las dos primeras y dos últimas capas MoE), tronco Q5_K, output y embeddings Q6_K, con matriz de importancia (imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF (un único archivo de 20,7 GiB; repo de 22,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95B parámetros totales y 7B activos por token, con 512 expertos enrutados por capa (10 activos por token) y una cabecera MTP (Multi-Token Prediction) que permite decodificación especulativa. La build GGUF aplica poda de expertos: se conservan 384 de los 512 expertos por capa, seleccionados con `weighted_ean_up_rms_sum` (peso del router multiplicado por la norma de la salida proyectada del experto, sumado sobre ~375.000 tokens de calibración), una variante de REAP (arXiv:2510.13999). La calibración fue 80 % código (soluciones de Codeforces, mayoritariamente C++; trayectorias de agente SWE-Gym) y 20 % chat.

Los expertos conservados se copian byte a byte del checkpoint MXFP4 antes de recuantizar. Los expertos de la cabecera MTP se ordenan por energía de activación con `llama-imatrix --nextn` y se podan del mismo modo. La divergencia KL respecto al modelo completo es de 0,381, con un 83,8 % de mismo token top-1 sobre 33.000 tokens de código de repositorios posteriores al lanzamiento del modelo base. El autor advierte que una build con mejor KL (0,29) fallaba en código real, por lo que la KL no predijo qué build funciona.

## Capacidades

- Generación de código: principal fortaleza del modelo, con resultados medidos en HumanEval+ y MBPP+.
- Razonamiento con modo configurable: el parámetro `--reasoning-effort` admite `low` (recomendado) y `high` (por defecto, pero degrada el rendimiento en esta build).
- Decodificación especulativa MTP integrada: soporte de `--spec-type draft-mtp` en llama.cpp para acelerar la generación.
- Conversacional y text-generation en inglés.
- Contexto largo de 128.000 tokens (ampliable a 256.000 con descarga parcial de expertos a CPU).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; la calibración incluyó trayectorias de agente SWE-Gym, pero no se detallan capacidades de agente.
- Multilingüe: solo inglés (los prompts en alemán mostraron un 24/50 de bucles o truncamientos).
- Visión: eliminada (modelo solo texto).
- Audio: no disponible.

## Casos de uso

- Generación de código en producción: el modelo está calibrado con código y obtiene 0,841 en HumanEval+ y 0,738 en MBPP+; puede integrarse en pipelines de CI/CD o asistentes de autocompletado en una sola RTX 3090/4090.
- Asistente de programación local con contexto largo: con 128.000 tokens de ventana puede cargar repositorios completos o ficheros extensos y mantener el contexto en una GPU de consumo a ~140 tokens/s.
- Resolución de problemas competitivos de programación: la calibración incluyó soluciones de Codeforces en C++, lo que lo hace adecuado para tareas de programación algorítmica.
- Tareas de agente de software (SWE): el dataset de calibración incluyó trayectorias de agente SWE-Gym, por lo que puede usarse en flujos de edición de código multi-paso, aunque el soporte de tool calling no está documentado.
- Despliegue en estaciones de trabajo con una sola GPU: al caber en 24 GB con contexto de 128k, es adecuado para entornos donde no se dispone de A100/H100 y se necesita un MoE grande.
- Evaluación e investigación de técnicas de poda de expertos: la build documenta el proceso REAP, la selección de expertos y las métricas de divergencia KL, útil como referencia reproducible.
- Generación de código con razonamiento controlado: el modo `--reasoning-effort low` permite equilibrar calidad y latencia en tareas de código donde el modo `high` trunca respuestas.

## Benchmarks y rendimiento

| Modelo | Memoria GPU | Razonamiento | HumanEval+ | MBPP+ | Respuestas truncadas |
|---|---|---|---|---|---|
| Modelo completo, GGUF MXFP4 de ggml-org | ~50 GiB | high (por defecto) | 0,896 | 0,804 | 4 % / 3 % |
| Esta build | 20,1 GiB | low | 0,841 | 0,738 | 8 % / 8 % |
| Esta build | 20,1 GiB | high | 0,774 | 0,725 | 17 % / 13 % |

Evaluación con evalplus 0.3.1, greedy pass@1, límite de respuesta de 8.192 tokens (truncado = fallo). El modelo completo se midió solo con `high`.

Otros datos reportados por el autor:
- Divergencia KL respecto al modelo completo: 0,381; mismo token top-1 en el 83,8 % (33.000 tokens de código de repositorios posteriores al lanzamiento).
- Prompts generales (50 IFEval en inglés + 50 instrucciones en alemán, límite 4.096 tokens): 35 % de bucles o truncamientos (inglés 11/50, alemán 24/50) frente al 21 % del modelo completo (1/50, 20/50).
- Contexto en RTX 3090 (escritorio en la misma GPU, prompt de 30.000 tokens): 32k → 22,1 GiB; 64k → 22,4 GiB; 128k → 23,4 GiB de pico, todos a ~140 tokens/s de generación y ~2.000 tokens/s de prompt; 256k requiere `--n-cpu-moe 8` (103 tokens/s). No se midió la velocidad con el contexto de 128k/256k completamente lleno.

## Requisitos de hardware

- VRAM estimada: 20,1 GiB para el modelo; 22,1 GiB con contexto de 32k, 22,4 GiB con 64k y 23,4 GiB de pico con 128k (incluyendo escritorio en la misma GPU).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB). Para 256k de contexto se necesita `--n-cpu-moe 8` (descarga parcial de expertos a CPU).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de NemoChonk y MTP integrado (PRs ggml-org/llama.cpp#35028 y #35052, probado en el commit `20dfac56`). LM Studio y Ollama no han sido probados según el autor.
- Latencia y throughput: ~140 tokens/s de generación a 32k, 64k y 128k; 103 tokens/s a 256k con `--n-cpu-moe 8`; ~2.000 tokens/s de procesamiento de prompt.
- Comando de referencia: `llama-server -m NemoChonk-Nano-95B-A7B-24GB-REAP384-IQ2_XXS-MTP.gguf -ngl 99 -fa on -c 131072 --spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-p-min 0.0 --reasoning-effort low`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparativa cuantitativa. La única comparación documentada es con el propio modelo base y con otras builds de igual tamaño del mismo proceso de poda:

| Modelo | Memoria GPU | HumanEval+ | MBPP+ | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (MXFP4, ggml-org) | ~50 GiB | 0,896 | 0,804 | Modelo completo, sin poda, modo high |
| Esta build (384 expertos, IQ2_XXS) | 20,1 GiB | 0,841 | 0,738 | Modo low recomendado |
| Build B (256 expertos) | similar | no disponible | no disponible | Mejor KL (0,29) pero falla en código real (pierde indentación anidada) |

## Limitaciones y advertencias

- Orientado a código: en instrucciones generales presenta más truncamientos y repeticiones que el modelo completo (35 % frente a 21 % en 100 prompts). Para chat general se recomienda una cuantización mayor del modelo completo.
- Solo texto: la capacidad de visión fue eliminada.
- Solo inglés: los prompts en alemán mostraron un 24/50 de bucles o truncamientos.
- Modo de razonamiento: con `--reasoning-effort high` (valor por defecto) el modelo piensa demasiado y baja a 0,774 en HumanEval+; se recomienda `low`.
- La divergencia KL no predice la calidad real en código: una build con mejor KL fallaba en tareas reales.
- Requiere una versión específica de llama.cpp con soporte de NemoChonk y MTP integrado; LM Studio y Ollama no están probados.
- Licencia: Mistral 5 Ecosystem Open-Weight License; es necesario revisar los términos de uso comercial en el archivo LICENSE.md del repositorio.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Riesgo de alucinación no cuantificado en la información disponible.
- No se midió la velocidad con el contexto de 128k/256k completamente lleno.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es una build de autor individual, no oficial de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/BNENGL/NemoChonk-Nano-95B-A7B-24GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper REAP: https://arxiv.org/abs/2510.13999
- PR de llama.cpp con soporte NemoChonk: https://github.com/ggml-org/llama.cpp/pull/35028
- PR de llama.cpp con MTP integrado: https://github.com/ggml-org/llama.cpp/pull/35052
- Licencia: LICENSE.md en el repositorio de Hugging Face
