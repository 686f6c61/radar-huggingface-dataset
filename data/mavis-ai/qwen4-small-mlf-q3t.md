# mavis-ai/Qwen4-Small-MLF-Q3T

## Resumen

Qwen4-Small-MLF-Q3T es un empaquetado derivado (pack) del modelo Qwen/Qwen4-35B-A3B, una arquitectura MoE de Qwen con 35B de parámetros totales y 3B activos, publicado bajo licencia Apache-2.0. Este pack concreto, identificado internamente como `qwen38FlashNext/Qwen4-Small-MLF/Q3T/r9`, aplica el LoRA público "Multilingual Fix LoRA" (Global v3.2) de LPFchan sobre la cabeza de salida (`lm_head`) del modelo base, con una fuerza de mezcla de 0,6 (W + 0,6 · B·A), y lo combina con la receta de cuantización Q3T-N8c-E8c del pack base.

El resultado es un artefacto de 17,3 GB con 12.173.285.267 parámetros almacenados en safetensors, donde las matrices no-expertas usan cuantización afín Q8 con grupo 64 (forma (c) refit) y los expertos enrutados emplean trellis EXL3 K3.0. El autor declara explícitamente que se trata de una "variante preparada, no publicada y no soportada", sin verificación de carga ni de generación en su motor.

La relevancia es limitada y muy específica: se trata de un experimento de fusión de adaptadores sobre un modelo aún no publicado oficialmente (Qwen4), empaquetado para un motor propietario (QELVARI) que requiere repositorios auxiliares de tabla n-gram. No es un modelo para uso general, sino una pieza de un pipeline de cuantización y parcheo concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe); 35B totales / 3B activos en el modelo base |
| Parámetros totales | 12.173.285.267 (según safetensors del pack cuantizado) |
| Parámetros activos | 3B (heredado del base Qwen4-35B-A3B; no confirmado en el pack) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 afín grupo 64 (matrices no-expertas), EXL3 trellis K3.0 (expertos enrutados), cabeza en 8-bit g64 |
| Idiomas soportados | no disponible (el LoRA aplicado se denomina "Multilingual Fix") |
| Licencia | no disponible en el repo del pack; el modelo base es Apache-2.0 y el LoRA es Apache-2.0 |
| Formato de pesos | safetensors (BF16 para cabeza fusionada, cuantizado para el resto) |

## Arquitectura y entrenamiento

El pack deriva del modelo base Qwen/Qwen4-35B-A3B (revisión c06f0c19d9411aba77f8d5948f69ae825c7161cb), una arquitectura MoE con 35B de parámetros totales y 3B activos. Sobre ese base se ha fusionado el LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (rank 37, alpha 37, solo `lm_head`), aplicado a fuerza 0,6 mediante W' = BF16 round-to-nearest-even de (W + 0,6 · B·A), con la suma calculada en FP64 a partir de los valores BF16. La norma relativa de la edición es ||0,6 · B·A|| / ||W|| = 0,196, y la cabeza en 8-bit conserva la edición dentro del 3,64 % de ||0,6 · B·A|| (error relativo MSE 2,900e-05 frente a W', frente a 2,628e-05 del base).

La receta de cuantización es la del pack base Q3T-N8c-E8c: matrices no-expertas en Q8 afín grupo 64 forma (c) refit, expertos enrutados en EXL3 trellis K3.0 (byte-idénticos al base), sin tabla n-gram incluida. Se incluye un drafter MTP (`drafts/Qwen4-35B-A3B-Draft-Q8/`) reconstruido a partir de la actualización MTP del release del 12-07 y un ProposalHead reconstruido desde W'. El embedding de entrada, `config.json` y el tokenizer son byte-idénticos al pack base. No se especifican datos de entrenamiento, número de tokens ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B (no verificadas en este pack).
- Modo thinking: el pack incluye `generation_config.json` con la columna de muestreo para modo thinking (temperature 1,0, top_p 0,85, top_k 20, presence_penalty 0,0); el motor aplica la columna no-thinking cuando la petición desactiva thinking y no especifica valores.
- Multilingüismo: el LoRA fusionado se denomina "Multilingual Fix", orientado a corregir comportamiento multilingüe, aunque no se detallan los idiomas cubiertos.
- Decodificación especulativa: incluye drafter MTP y ProposalHead para decodificación especulativa en el motor QELVARI.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación de fusión de LoRA sobre cabezas de salida: el pack permite reproducir el efecto de aplicar un adaptador multilingüe a fuerza 0,6 sobre `lm_head` y medir el impacto en calidad y deriva de tokens frente al base.
- Investigación en cuantización mixta: sirve para estudiar la combinación de Q8 afín grupo 64 en matrices densas con trellis EXL3 K3.0 en expertos enrutados, y el error introducido por la re-codificación de la cabeza fusionada.
- Benchmarking de decodificación especulativa: el drafter MTP y el ProposalHead permiten medir tasas de acierto y latencia en el motor QELVARI, aunque el autor no ha publicado estas métricas.
- Pruebas de corrección multilingüe: útil para comparar el comportamiento del base frente al parcheado en tareas multilingües concretas, siempre que se disponga de la tabla n-gram auxiliar.
- Reproducibilidad de pipelines de empaquetado: el pack documenta hashes sha256 de cada componente, lo que facilita auditorías de integridad en cadenas de cuantización.
- Desarrollo sobre el motor QELVARI: como artefacto de referencia para validar la carga de packs con identidad `qwen38FlashNext/Qwen4-Small-MLF/Q3T/r9` y la resolución de dependencias n-gram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que KLD y velocidad se midieron con NGram-Q8, pero no se aportan cifras. Tampoco se verificó carga, generación, tasa de acierto del drafter ni recuento de fugas en su motor.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 17,3 GB en safetensors; con overhead de runtime y caché KV, se estima un mínimo de ~20-24 GB de VRAM para carga completa, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de 24 GB o más (RTX 4090, L40S, A100 40GB, H100).
- ¿Cabe en consumer GPU? Probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB), sujeto a verificación; no confirmado.
- Opciones de despliegue: el pack está diseñado para el motor QELVARI y requiere una tabla n-gram (`Qwen4-35B-A3B-NGram-Q8` u `Qwen4-35B-A3B-NGram`) colocada en el directorio padre. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-Small-MLF-Q3T (este pack) | 12,17B almacenados (base 35B-A3B) | no disponible | no disponible (base Apache-2.0) | Repo HF, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Repo HF oficial |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA rank 37 sobre lm_head | n/a | Apache-2.0 | Repo HF público |
| Qwen4-35B-A3B-Q3T-N8c-E8c (pack base) | 12,17B almacenados | no disponible | no disponible | Pack del mismo autor |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es una "variante preparada, no publicada y no soportada"; no hay verificación de carga ni de generación.
- Requiere obligatoriamente una tabla n-gram externa (`Qwen4-35B-A3B-NGram-Q8` o `Qwen4-35B-A3B-NGram`, solo una de las dos) colocada en el directorio padre; sin ella el pack no es funcional en el motor previsto.
- La licencia del pack no está declarada en el repo; aunque el base y el LoRA son Apache-2.0, la redistribución comercial del pack requiere verificación legal adicional.
- El LoRA se aplica solo a `lm_head` a fuerza 0,6; el efecto sobre calidad global, sesgos y alucinación no está medido.
- No se han publicado evaluaciones de sesgo, alucinación ni rendimiento multilingüe del pack fusionado.
- El modelo base (Qwen4) no está publicado oficialmente según la información disponible; el ecosistema de herramientas puede no soportarlo.
- La identidad del pack (`qwen38FlashNext/Qwen4-Small-MLF/Q3T/r9`) no coincide con el nombre de la carpeta; un K/V almacenado del pack base no es leído por este.
- El drafter MTP y el ProposalHead se reconstruyeron sin verificación de tasa de acierto; la decodificación especulativa podría degradar latencia si el drafter no acierta.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento en producción.

## Enlaces

- Repo Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revisión c06f0c19d9411aba77f8d5948f69ae825c7161cb)
- Actualización MTP del base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revisión c93e56b88723044caa5fb44d752795e41f7a0cc8)
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (commit b34eb577a3a488f593a992c8f7a2f82cbf940a67)
- Tabla n-gram Q8 requerida: https://huggingface.co/mavis-ai/Qwen4-35B-A3B-NGram-Q8 (referenciada, no verificada)
- Tabla n-gram BF16 requerida: https://huggingface.co/mavis-ai/Qwen4-35B-A3B-NGram (referenciada, no verificada)
