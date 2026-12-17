# dendriteholdings/Ingot-LIX-27B

## Resumen

Ingot-LIX-27B es un modelo de lenguaje de 27B parámetros distribuido en formato GGUF, publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor donde los mineros cuantizan un modelo profesor fijo (Prism ML Ternary Bonsai 2 27B) y el validador selecciona la copia más fiel al original. El modelo es un finetune/cuantización del base model prism-ml/Ternary-Bonsai-2-27B-gguf, con pesos procedentes de la subida del minero hotkey `5EFnBFvtwgFLuf2RuwgK8osmhXC9kzzwV4gVUjB2kvxadNy7` (uid 174).

La relevancia de este modelo radica en su fidelidad medida frente al profesor BF16: KL(teacher ‖ model) de 0,03253 por token de respuesta, ligeramente mejor que el 0,03327 del "king" al que superó. Está pensado para ejecutarse con el fork de llama.cpp de DendriteLabs (commit `40e2018`), que añade un parche Metal que fusiona la rotación de Hadamard y la actualización de estado de linear-attention para esta familia de modelos. Incluye soporte opcional de decodificación especulativa mediante un drafter DFlash 2 y de entrada de imágenes mediante el mmproj del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Ternary Bonsai 2; el fork menciona linear-attention y rotación de Hadamard) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2 (layout y tokenizer de Ingot-genesis-27B-Q2); drafter opcional Q8_0; mmproj Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (tamaño del repo: 10,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ternary Bonsai 2 27B de Prism ML, una familia que, según las notas del fork de llama.cpp, emplea linear-attention y rotaciones de Hadamard en el pipeline de inferencia. Los pesos publicados son los del minero, byte a byte, sin modificación posterior por parte de dendriteholdings. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

El proceso de selección en Ingot evalúa la fidelidad al profesor BF16 mediante la divergencia KL entre las distribuciones de next-token sobre los tokens de respuesta, ponderando los dominios por su cuota de muestras. El modelo ganador obtuvo 0,03253 frente al 0,03327 del rey anterior en la misma evaluación. La cuantización Q2 reduce el tamaño del archivo a aproximadamente 10 GB, lo que permite ejecutarlo en GPUs de consumo alto y en equipos Apple Silicon con memoria unificada.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling mediante `--jinja` en llama-server.
- Decodificación especulativa opcional con el drafter DFlash 2 (aceleración de ~1,8x en greedy y 1,3-1,4x con sampling).
- Entrada de imágenes opcional mediante el mmproj de Ternary Bonsai 2 (calidad no verificada para estos pesos).
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Chat conversacional en local: el modelo puede servirse con `llama-server` y `--jinja` para conversaciones multi-turno en entornos con GPU de 24 GB o más, aprovechando su tamaño Q2 (~10 GB) para dejar margen a KV cache y drafter.
- Asistente de código en estaciones de trabajo: al soportar tool calling y endpoints compatibles, puede integrarse en editores o pipelines locales que requieran generación de código sin salida a la nube.
- Evaluación de fidelidad de cuantizaciones: sirve como referencia práctica para investigadores que estudian el impacto de cuantizaciones agresivas (Q2) sobre la distribución de salida respecto a un profesor BF16.
- Despliegue en Mac Studio: con el fork de DendriteLabs y Metal, alcanza 56,4 tok/s de decode en M3 Ultra (80-core GPU, 512 GB), adecuado para prototipos y demos locales.
- Aceleración de inferencia con decodificación especulativa: en escenarios de chat greedy de un solo stream, añadir el drafter DFlash 2 reduce la latencia ~1,8x a cambio de ~6 GB extra de VRAM.
- Investigación en subnets de Bittensor: como espejo público de una submission ganadora, permite reproducir y auditar el proceso de selección de Ingot.
- Procesamiento multimodal experimental: añadiendo el mmproj de Ternary Bonsai 2 se habilita entrada de imágenes, aunque la calidad no está validada para estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model), eval ganadora | 0,03253 |
| KL del rey anterior, misma eval | 0,03327 |
| Decode tok/s, RTX PRO 6000 Blackwell (96 GB), tg128 | 137 |
| Prompt tok/s, RTX PRO 6000 Blackwell, pp512 | 3.865 |
| Decode tok/s, Mac Studio M3 Ultra, fork PrismML stock | 44,5 |
| Decode tok/s, Mac Studio M3 Ultra, fork Dendrite (Metal patch) | 56,4 |
| Prompt tok/s, Mac Studio M3 Ultra, pp512 | 432 |
| Referencia PrismML: Bonsai 2 PQ2_0 en RTX 5090 | 142 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: ~10 GB para los pesos Q2; ~16 GB si se añade el drafter DFlash 2 Q8_0 (~6 GB extra); margen adicional para KV cache y contexto.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, medida a 137 tok/s decode), RTX 5090 (referencia PrismML a 142 tok/s para el base model), A100/H100 no medidas pero compatibles por tamaño.
- Cabe en consumer GPU: sí, en GPUs con 16-24 GB de VRAM (RTX 4090, RTX 5090, RTX 3090) usando Q2; con drafter se recomienda 24 GB o más.
- Apple Silicon: Mac Studio M3 Ultra (80-core GPU, 512 GB) medido a 56,4 tok/s decode con el fork Dendrite.
- Opciones de despliegue: llama.cpp (obligatorio el fork de DendriteLabs, commit `40e2018`; llama.cpp stock no ejecuta este archivo), llama-server con `-ngl 99 -fa on --jinja`. vLLM, Ollama y TGI no están documentados como soportados.
- Latencia y throughput: ver tabla de benchmarks; la decodificación especulativa con DFlash 2 aporta ~1,8x en greedy y 1,3-1,4x con sampling.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-LIX-27B | ~26,9B | No disponible | KL 0,03253 vs profesor BF16; 137 tok/s en RTX PRO 6000 | No disponible | GGUF en HF, requiere fork Dendrite |
| prism-ml/Ternary-Bonsai-2-27B-gguf (profesor/base) | ~27B | No disponible | 142 tok/s en RTX 5090 (PQ2_0) | No disponible | GGUF en HF |
| dendriteholdings/Ingot-genesis-27B-Q2 | No disponible | No disponible | No disponible | No disponible | GGUF en HF |
| Ingot-27B-DFlash2 (drafter, no modelo completo) | No disponible | No disponible | Acelera ~1,8x en greedy | No disponible | GGUF Q8_0 en HF |

## Limitaciones y advertencias

- Requiere el fork de llama.cpp de DendriteLabs en el commit `40e2018`; llama.cpp stock no ejecuta el archivo.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- Idiomas soportados no disponibles: no hay garantía de cobertura multilingüe.
- Longitud de contexto no disponible: debe verificarse antes de desplegar en casos de contexto largo.
- La cuantización Q2 introduce degradación respecto al profesor BF16; la métrica KL de 0,03253 es el único indicador publicado de fidelidad.
- La entrada de imágenes mediante mmproj no está validada para estos pesos (el mmproj se creó para el genesis y la evaluación de Ingot solo puntúa texto).
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- El modelo es una submission de un minero en Bittensor; su procedencia y reproducibilidad dependen del proceso de validación del subnet.
- No se han publicado benchmarks estándar que permitan comparar capacidades de razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-LIX-27B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo genesis (layout y tokenizer): https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter DFlash 2: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- mmproj Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- mmproj BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
