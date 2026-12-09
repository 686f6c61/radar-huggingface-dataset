# mavis-ai/Qwen4-Small-MLF-Q5T

## Resumen

Qwen4-Small-MLF-Q5T es una variante preparada y no publicada del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario mavis-ai bajo el formato propietario QELVARI. Se trata de un artefacto de cuantizacion de 4 bits (formato Q5T-N8c-E8c) sobre el que se ha fusionado un LoRA publico de correccion multilingue (Multilingual Fix LoRA, Global v3.2) con una intensidad de 0.6, aplicado exclusivamente sobre la cabeza de salida (lm_head). El autor advierte explicitamente de que no es un modelo soportado ni verificado.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, distribuido bajo licencia Apache-2.0. Esta variante conserva los expertos enrutados en formato EXL3 trellis K5.0 sin modificar y reemplaza unicamente los tensores de lm_head, ademas de reconstruir el drafter de decodificacion especulativa (MTP) y la ProposalHead a partir de la cabeza fusionada.

La relevancia de esta ficha es limitada: se trata de un experimento de empaquetado y cuantizacion, no de un modelo con benchmarks publicados ni validacion de inferencia. El propio autor indica que no se ha realizado ninguna carga, generacion ni medicion de tasa de acierto del drafter. Para desarrolladores e investigadores, resulta util como referencia del ecosistema de cuantizacion QELVARI y del flujo de fusion de LoRA sobre cabezas de salida, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con decodificacion especulativa MTP |
| Parametros totales | 16.199.817.107 (segun safetensors del repo) |
| Parametros activos | no disponible (el modelo base se describe como 35B-A3B, pero el conteo del repo no coincide) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit; formato Q5T-N8c-E8c: matrices no-expertas affine Q8/group64 form (c) refit, expertos enrutados EXL3 trellis K5.0 |
| Idiomas soportados | no disponible (el LoRA fusionado se denomina "Multilingual Fix") |
| Licencia | no disponible en el repo; el modelo base es Apache-2.0 y el LoRA es apache-2.0 |
| Formato de pesos | safetensors (model-core-00001-of-00001.safetensors, drafts/, peft/) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35 mil millones de parametros totales y 3 mil millones activos, segun la nomenclatura del autor. Esta variante no entrena el modelo: parte del pack `Qwen4-35B-A3B-Q5T-N8c-E8c` (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb) y aplica una fusion de LoRA sobre la cabeza de salida. El adaptador `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` tiene rango 37, alpha 37, afecta solo a `lm_head` y se aplica con fuerza 0.6 mediante W' = BF16 round-to-nearest-even de (W + 0.6 · B·A), con la suma en FP64. La norma relativa de la actualizacion es ||0.6 · B·A|| / ||W|| = 0.196.

La innovacion tecnica del pack es el pipeline de cuantizacion QELVARI: la cabeza fusionada se re-codifica con la misma receta affine 8-bit g64 form (c) refit del pack base, con un error relativo MSE de 2.900e-05 frente a W' (el de la cabeza base es 2.628e-05 frente a W). Los expertos enrutados permanecen byte a byte identicos al pack base. El drafter MTP se reconstruye a partir de la actualizacion de 12-07 del release (revision c93e56b88723044caa5fb44d752795e41f7a0cc8) y la ProposalHead se regenera desde W'. No hay datos sobre el dataset de entrenamiento original, tokens vistos ni proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se han verificado en esta variante.
- Modo thinking y non-thinking: el pack define dos columnas de muestreo, con temperature 1.0, top_p 0.85, top_k 20 y presence_penalty 0.0 para thinking, y temperature 0.7, top_p 0.80, top_k 20 y presence_penalty 1.5 para non-thinking.
- Decodificacion especulativa: incluye drafter MTP (`drafts/Qwen4-35B-A3B-Draft-Q8/`) y ProposalHead para acelerar la generacion.
- Correccion multilingue: el LoRA fusionado se denomina "Multilingual Fix", orientado a mejorar el comportamiento en varios idiomas, aunque no se especifica cuales.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.
- Requiere tabla NGram externa: el pack no incluye tabla n-gram y necesita `Qwen4-35B-A3B-NGram-Q8` o `Qwen4-35B-A3B-NGram` colocada en el directorio padre.

## Casos de uso

- Evaluacion de pipelines de cuantizacion QELVARI: el pack sirve para estudiar como se comporta la fusion de un LoRA de cabeza sobre un modelo MoE cuantizado, comparando el error relativo MSE de la cabeza fusionada (2.900e-05) con el de la base (2.628e-05).
- Investigacion sobre correccion multilingue: permite medir el efecto de aplicar el LoRA "Multilingual Fix" a fuerza 0.6 sobre `lm_head` en tareas multilingues, siempre que se disponga de la tabla NGram requerida.
- Pruebas de decodificacion especulativa: el drafter MTP y la ProposalHead reconstruidos permiten experimentar con tasas de acierto del drafter, aunque el autor no ha medido ninguna.
- Referencia de empaquetado reproducible: el `qelvari-pack.json`, los hashes sha256 y el `quantization_policy.json` documentan cada parte, lo que facilita reproducir el proceso de fusion y cuantizacion.
- Desarrollo de motores de inferencia compatibles con QELVARI: el pack declara que un K/V almacenado del pack base no es leido por este, lo que sirve para validar la gestion de identidad de packs en motores propios.
- Estudio de formatos de cuantizacion mixtos: la combinacion de affine Q8/group64 en matrices no-expertas y EXL3 trellis K5.0 en expertos enrutados es un caso de analisis de precision por tipo de tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha realizado carga, generacion, medicion de tasa de acierto del drafter ni conteo de fugas en su motor, y que los planes son para "main". La model card menciona que KLD y velocidad se midieron con NGram-Q8, pero no proporciona las cifras.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 25.4 GB en safetensors; para inferencia en 4 bits se necesita al menos ese orden de magnitud, mas la tabla NGram externa y el drafter.
- GPU recomendadas: no disponible; el autor no especifica GPU ni configuracion probada.
- Cabe en consumer GPU: no confirmado; 25.4 GB de pesos excede la VRAM de la mayoria de GPU de consumo (RTX 4090 con 24 GB), por lo que probablemente requiere GPU profesional o descarga parcial, pero no hay dato verificado.
- Opciones de despliegue: el pack usa un formato propietario QELVARI con `qelvari-pack.json`, `qelvari-ngram-table.json` y `quantization_policy.json`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-Small-MLF-Q5T (esta variante) | 16.199.817.107 segun safetensors | no disponible | no disponible en el repo | repo publico, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache-2.0 | publico en Qwen |
| Qwen4-35B-A3B-Q5T-N8c-E8c (pack base) | no disponible | no disponible | no disponible | pack QELVARI del mismo autor |

No se dispone de datos de rendimiento para comparar; la unica diferencia documentada frente al pack base es la sustitucion de los tres tensores de `language_model.lm_head`, la ProposalHead y los ficheros que los declaran.

## Limitaciones y advertencias

- Modelo no publicado ni soportado: el autor lo califica como "PREPARED VARIANT - not published, not a supported model".
- Sin verificacion: no se ha realizado carga, generacion, medicion de tasa de acierto del drafter ni conteo de fugas en el motor del autor.
- Requiere tabla NGram externa: sin `Qwen4-35B-A3B-NGram-Q8` o `Qwen4-35B-A3B-NGram` en el directorio padre, el pack no es funcional.
- Discrepancia de parametros: el conteo de safetensors (16.199.817.107) no coincide con la nomenclatura 35B-A3B del modelo base, lo que sugiere que el conteo del repo no refleja los parametros totales reales o que el empaquetado omite partes.
- Licencia no declarada en el repo: aunque el base y el LoRA son Apache-2.0, el repo no indica licencia propia; conviene verificar antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluado en esta variante; se heredan los del modelo base, no documentados aqui.
- Idioma y contexto: no se especifican idiomas soportados ni longitud de contexto.
- Formato propietario: la dependencia de QELVARI limita la portabilidad a motores estandar.
- Identidad de pack: un K/V almacenado del pack base no es valido para este, lo que puede romper caches reutilizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q5T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
