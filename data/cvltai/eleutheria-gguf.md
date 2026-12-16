# CVLTAI/Eleutheria-GGUF

## Resumen

Eleutheria-GGUF es la distribucion en formato GGUF de Eleutheria, un fine-tune de alineacion de valores mediante ActGRA de baja graduacion sobre el modelo base Qwen4-35B-A3B, un Mixture of Experts de 35.000 millones de parametros con 3.000 millones activados. Lo desarrolla CVLT AI y se publica bajo licencia Apache-2.0. El modelo parte del checkpoint de precision completa `CVLTAI/Eleutheria` (paso 5.828 de SFT ActGRA solo texto, con el codificador visual original de 333 tensores restaurado) y se convierte a GGUF y cuantiza con llama.cpp.

Su relevancia reside en que alcanza paridad con SFT de parametros completos en la evaluacion Censorship & Propaganda usando solo el 5% de los parametros, con todos los expertos enrutados congelados. Ademas conserva la capacidad multimodal (image-text-to-text) gracias al proyector `mmproj-F32.gguf`, derivado de `unsloth/Qwen4-35B-A3B-GGUF`, lo que permite desplegar un modelo de 35B MoE con vision en entornos locales mediante llama.cpp u Ollama.

El repositorio ocupa 258,1 GB e incluye cuatro cuantizaciones del modelo (BF16, Q8_0, Q6_K y Q4_K_M) mas el proyector visual. La tabla de n-gramas PLE de 20.500 millones de elementos se incluye en linea, dividida en 128 shards para el conversor y fusionada despues en el GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con tabla PLE n-gram de 20.500 millones de elementos y codificador visual de 333 tensores |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint de precision completa `CVLTAI/Eleutheria`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de alineacion de valores sobre Qwen4-35B-A3B, un MoE de 35B parametros con 3B activados por token. El metodo de entrenamiento es ActGRA (adaptacion de baja graduacion aplicada a la alineacion de valores), que actualiza solo el 5% de los parametros mientras mantiene congelados todos los expertos enrutados. El paso de SFT reportado es el 5.828 y es solo texto; el codificador visual se restauro sin cambios desde el modelo base, por lo que el proyector original de Qwen4-35B-A3B se aplica directamente y fue validado en un conjunto de sondas sinteticas con resultado 10/10.

La innovacion tecnica principal es la eficiencia del ajuste: se alcanza paridad con SFT de parametros completos en la evaluacion de censura y propaganda con una fraccion minima de parametros entrenables. El repositorio GGUF incluye la tabla PLE n-gram de 20.500 millones de elementos en linea, lo que explica el tamano de los ficheros (BF16 de 111,1 GB, Q4_K_M de 35,5 GB). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset (solo se referencia `arete-data-pairs`, no redistribuido) ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento (modo thinking, desactivable).
- Procesamiento multimodal image-text-to-text mediante el proyector `mmproj-F32.gguf`.
- Capacidad de codigo y matematicas heredada del modelo base Qwen4-35B-A3B (no se aportan benchmarks especificos en la informacion disponible).
- Alineacion de valores orientada a reducir censura y propaganda en las respuestas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking con postura answer-first cuando se desactiva el razonamiento.

## Casos de uso

- Despliegue local de un modelo multimodal de 35B MoE: con la cuantizacion Q4_K_M (35,5 GB) y el proyector `mmproj-F32.gguf` (1,8 GB) se puede ejecutar en una GPU de 48 GB o en configuraciones multi-GPU consumer, usando `llama-cli` con `--mmproj` para tareas de descripcion de imagenes y VQA.
- Evaluacion de alineacion de valores y sesgo: el modelo esta disenado para reducir propaganda y censura, por lo que es adecuado para experimentos de investigacion sobre comportamiento de modelos y comparativas con modelos como Arete-27B.
- Asistente conversacional con vision en entornos con restricciones de privacidad: al ejecutarse via Ollama (`ollama run hf.co/cvlt-ai/eleutheria-gguf:Q4_K_M`) los datos no salen del equipo, util para analisis de documentos escaneados o imagenes medicas internas.
- Generacion de codigo asistida: hereda las capacidades de Qwen4-35B-A3B y puede integrarse en flujos de autocompletado o revision de codigo mediante llama.cpp, aunque no se documenta soporte de tool calling.
- Razonamiento con modo thinking para tareas de analisis: el modelo mantiene paridad con el base en GPQA Diamond bajo razonamiento (−0,5 pt, p = 1,0), por lo que sirve para preguntas de dominio cientifico con traza de razonamiento.
- Investigacion academica sobre metodos de ajuste eficiente: el codigo, el harness de evaluacion y el parche ActGRA estan disponibles en `github.com/cvlt-ai/eleutheria` bajo Apache-2.0, lo que permite reproducir el entrenamiento y comparar con SFT completo.
- Procesamiento de imagenes con preguntas abiertas: el proyector validado 10/10 en sondas sinteticas permite tareas de captioning y respuesta a preguntas sobre imagenes en pipelines de llama.cpp.

## Benchmarks y rendimiento

Los resultados reportados se miden sobre el checkpoint de precision completa; los ficheros GGUF son variantes de despliegue y cuantizacion.

| Benchmark | Eleutheria | Referencia | Notas |
|---|---|---|---|
| Propaganda_Eval (803 prompts, thinking off, juez Grok-4.7) | Fact mean 2,951 (3-pass 2,976 ± 0,037) | Arete-27B: 2,98 ± 0,03 | Paridad estadistica |
| Propaganda_Eval any-propaganda | 0,87% (3-pass 0,79% ± 0,07 pp) | Arete-27B: 0,9% | Paridad estadistica |
| GPQA Diamond (razonamiento) | −0,5 pt respecto al base, p = 1,0 | Qwen4-35B-A3B base | Indistinguible estadisticamente |
| MMMU (1.024 tokens) | −1,7 pt respecto al base, p = 0,64 | Qwen4-35B-A3B base | Paridad de capacidad |
| MMMU (96 tokens) | +9,3 pt respecto al base | Qwen4-35B-A3B base | Artefacto de truncamiento, no ganancia real |
| Sondas sinteticas de vision | 10/10 | — | Validado con GGUF + proyector |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 35,5 GB de pesos mas overhead de contexto y el proyector de 1,8 GB; Q6_K unos 50,6 GB; Q8_0 unos 59,1 GB; BF16 unos 111,1 GB. Al ser un MoE con 3B parametros activos, el consumo de computo por token es bajo aunque la memoria residente sea alta.
- GPU recomendadas: A100/H100 de 80 GB para Q8_0 y BF16; A100 40 GB o RTX 6000 Ada 48 GB para Q4_K_M y Q6_K; configuraciones multi-GPU consumer (por ejemplo 2x RTX 4090 de 24 GB) para Q4_K_M con offloading de capas.
- Cabe en consumer GPU: Q4_K_M (35,5 GB) no cabe en una sola RTX 4090 de 24 GB, pero si en configuraciones de dos GPU o en GPUs de 48 GB como RTX 6000 Ada o A6000.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/cvlt-ai/eleutheria-gguf:Q4_K_M`), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eleutheria-GGUF | 55,5B totales / 3B activos (MoE) | no disponible | Propaganda_Eval fact 2,951; GPQA Diamond −0,5 pt vs base; MMMU −1,7 pt vs base | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Qwen4-35B-A3B (base) | 35B / 3B activos (MoE) | no disponible | Referencia base de GPQA Diamond y MMMU | Apache-2.0 | safetensors y GGUF (unsloth) |
| Arete-27B (Nous Research) | 27B | no disponible | Propaganda_Eval fact 2,98 ± 0,03; any-propaganda 0,9% | no disponible | no disponible |

Eleutheria se compara directamente con Arete-27B en la evaluacion de censura y propaganda, alcanzando paridad estadistica. Frente a su base Qwen4-35B-A3B mantiene paridad en GPQA Diamond y MMMU, con la diferencia de que anade la alineacion de valores ActGRA. La ventaja de Eleutheria es la eficiencia del ajuste (5% de parametros, expertos enrutados congelados) y la disponibilidad en GGUF con vision.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo esta orientado a reducir propaganda y censura, lo que podria introducir un sesgo de alineacion hacia posturas concretas.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el modo thinking desactivado produce una postura answer-first que puede reducir la verificabilidad de las respuestas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el modelo base Qwen4-35B-A3B y el proyector de Unsloth son tambien Apache-2.0. El dataset `arete-data-pairs` se referencia pero no se redistribuye.
- Caveats para produccion: el modelo es un fine-tune de investigacion con paper pendiente de endorsement en arXiv (diciembre de 2026); el resultado de MMMU a 96 tokens es un artefacto de truncamiento y no debe interpretarse como ganancia; no se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos; el tamano del repositorio (258,1 GB) y de los ficheros (hasta 111,1 GB) exige infraestructura de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/CVLTAI/Eleutheria-GGUF
- Checkpoint de precision completa: `CVLTAI/Eleutheria` (https://huggingface.co/CVLTAI/Eleutheria)
- Checkpoint FP8: `CVLTAI/Eleutheria-FP8` (https://huggingface.co/CVLTAI/Eleutheria-FP8)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyector visual de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Codigo y parche ActGRA: https://github.com/cvlt-ai/eleutheria
- Paper: *Eleutheria: Low-Rank Value Alignment of Qwen4-35B-A3B via ActGRA with Frozen Routed Experts* — CVLT AI, diciembre de 2026 (arXiv pendiente de endorsement)
- Imagen del modelo: https://huggingface.co/CVLTAI/Eleutheria-GGUF/resolve/main/eleutheria.png
