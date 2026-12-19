# florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-STQ-Basalt es una cuantización de precisión reducida del modelo multimodal DeepSeek-V4.1-Flash-1017 (arquitectura MoE, pipeline image-text-to-text), publicada por el usuario florian862-art. No es un modelo entrenado desde cero, sino un empaquetado en formato STQ (Structured Trellis Quantization, variante PAIR1 v8) pensado para ejecutarse en estaciones de trabajo con GPU de consumo y memoria DDR5, mediante la librería Basalt (v0.7.2+). El objetivo declarado es reducir el peso de los expertos entre un 30 % y un 40 % respecto a cuantizaciones GGUF convencionales, de modo que más expertos quepan en VRAM y se elimine el desbordamiento a SSD.

El repositorio ocupa 912,9 GB e incluye varios niveles de empaquetado (ediciones para 128 GB, 192 GB y 256 GB de RAM, con variantes como STQ-1.75bpw-Q8Trunk, STQ-2.750bpw y STQ-FullLoopCoda). La model card reporta mejoras medidas de velocidad y calidad frente a cuantizaciones GGUF IQ/Q_K sobre un sistema de 2× RTX 5070 Ti de 16 GiB. La licencia declarada es MIT y los idiomas soportados son inglés y chino.

Es relevante ahora porque propone una alternativa a las cuantizaciones escalares por bloques para modelos MoE de gran tamaño, con kernels CUDA y AVX2 propios integrados en Basalt, y porque el autor afirma que el código de decodificación STQ está fusionado en el repositorio upstream de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona `pp16384` en pruebas de prompt processing) |
| Tipos de cuantizacion | STQ PAIR1 v8: 1.750 / 2.250 / 2.750 / 3.250 bpw (en el checkpoint 1214); en este repo: STQ-2.750bpw, STQ-1.75bpw-Q8Trunk, STQ-FullLoopCoda |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | STQ-Trellis nativo de Basalt (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de DeepSeek. La model card no aporta detalles sobre número de parámetros, número de expertos, tokens de entrenamiento ni proceso de alineación (RLHF/DPO); toda esa información figura como no disponible.

La innovación destacable está en la cuantización, no en el entrenamiento. STQ PAIR1 aplica codificación trellis estructurada sobre teselas de pesos rotadas con Hadamard, asignación de bitrate mixto por experto (más precisión en expertos de alto impacto, menos en expertos fríos) y compensación de error consciente de activaciones. La model card afirma que opera cerca del límite teórico de compresión de Shannon. Además, el autor describe kernels de decodificación CUDA y AVX2 optimizados manualmente, soporte multi-GPU con `--gpu-mode peer`, control adaptativo de bus y enrutado por niveles de VRAM, todo integrado en Basalt v0.7.2+. Las variantes STQ-1.75bpw-Q8Trunk y STQ-FullLoopCoda trasplantan expertos STQ calibrados del proyecto `beamivalice/sushi` (de beamster) al orden canónico de routers BF16 (0..383) dentro del contenedor Q8_0 de Basalt, sin recuantización.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (pipeline declarado).
- Razonamiento en modo bucle ("looped reasoning"), con la model card mencionando estabilidad en T=2/T=3 para la variante FullLoopCoda.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de código, matemáticas o visión detallada: no disponible en la información proporcionada.
- Ejecución en estaciones de trabajo PC con GPU NVIDIA y memoria DDR5, con decodificación especulativa mediante `--draft-experts 32` (parámetro de benchmark citado).

## Casos de uso

- Inferencia local de un MoE multimodal en estación de trabajo: con las variantes de 121–146 GiB activos y 0 % de spill, el modelo puede ejecutarse íntegramente en VRAM y RAM DDR5 de un equipo con 2× RTX 5070 Ti de 16 GiB, sin depender de SSD.
- Procesamiento de prompts largos: la model card reporta 1.979 tok/s en `pp16384`, lo que lo hace adecuado para tareas de resumen o análisis de documentos extensos en inglés o chino.
- Investigación sobre cuantización: sirve como referencia práctica para comparar STQ PAIR1 frente a GGUF IQ/Q_K en términos de KLD, PPL y velocidad de decodificación.
- Despliegue en entornos con restricciones de memoria: la reducción del 30–40 % en el tamaño de los expertos permite encajar modelos MoE grandes en configuraciones de 128, 192 o 256 GB de RAM.
- Evaluación de decodificación especulativa: los parámetros `--draft-experts 32` y `--split-peer-fetch 8` permiten experimentar con configuraciones de borrador y fetch entre pares de GPU.
- Integración en pipelines de investigación multimodal: al ser un modelo image-text-to-text, puede emplearse en tareas de descripción de imágenes o respuesta a preguntas visuales, aunque la model card no detalla el rendimiento en estas tareas.

## Benchmarks y rendimiento

Datos medidos por el autor en 2× RTX 5070 Ti 16 GiB + Intel Core Ultra 7 270K Plus + 192 GiB DDR5, modo split, `--kv fp8`, DSpark activado:

| Variante | Memoria activa | Spill | KLD / PPL | Velocidad decodificación | Prompt processing |
|---|---|---|---|---|---|
| STQ-1.75bpw-Q8Trunk | 121,0 GiB | 0 % | KLD 0,2153 (vs 0,2408 de UD-IQ2_XXS) | 134,9 tok/s struct (vs 93 de UD-IQ2_XXS) | 1.979 tok/s pp16384 |
| STQ-FullLoopCoda | 145,6 GiB | 0 % | PPL 2,733 (vs 2,738 de UD-Q2_K_XL) | 111,2 tok/s struct (vs 83,2 de UD-Q2_K_XL) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: las variantes requieren entre 121,0 GiB y 145,6 GiB de memoria activa según el empaquetado; el repo completo ocupa 912,9 GB.
- GPU recomendadas: la model card cita 2× RTX 5070 Ti de 16 GiB en modo split; también menciona optimizaciones para niveles de VRAM y modo peer multi-GPU.
- GPU de consumo: sí, cabe en configuraciones de dos GPU de 16 GiB con memoria del sistema DDR5 de 192 GiB o superior.
- Despliegue: exclusivamente mediante Basalt v0.7.2+ (versiones anteriores no pueden cargar los ficheros). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 134,9 tok/s (struct) y 1.979 tok/s (pp16384) para STQ-1.75bpw-Q8Trunk; 111,2 tok/s (struct) para STQ-FullLoopCoda, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Memoria activa | KLD / PPL | Velocidad struct | Licencia |
|---|---|---|---|---|
| STQ-1.75bpw-Q8Trunk | 121,0 GiB | KLD 0,2153 | 134,9 tok/s | MIT |
| UD-IQ2_XXS (GGUF) | 161,4 GiB | KLD 0,2408 | 93 tok/s | no disponible |
| STQ-FullLoopCoda | 145,6 GiB | PPL 2,733 | 111,2 tok/s | MIT |
| UD-Q2_K_XL (GGUF) | ~193 GiB | PPL 2,738 | 83,2 tok/s | no disponible |

La comparativa se limita a las cuantizaciones GGUF citadas por el autor; no hay datos de modelos alternativos de la misma categoría (otros MoE multimodales) en la información disponible.

## Limitaciones y advertencias

- Solo es compatible con Basalt v0.7.2+; las versiones anteriores (≤ v0.7.1) no pueden cargar los ficheros.
- Los benchmarks reportados son mediciones del propio autor en un hardware concreto y no han sido verificados de forma independiente.
- Idiomas limitados a inglés y chino; no se declara soporte para español.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento en producción más allá de lo indicado.
- El tamaño del repositorio (912,9 GB) implica requisitos de almacenamiento considerables.
- La licencia MIT se aplica al empaquetado; no se detalla si el modelo base DeepSeek-V4.1-Flash-1017 tiene restricciones adicionales.
- Existe un checkpoint más reciente (DeepSeek-V4.1-Flash-1214-STQ-Basalt) que el autor recomienda para nuevas instalaciones.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint más reciente: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- PR #1793 (STQ v8): https://github.com/jesdga95/basalt/pull/1793
- PR #2215 (multi-GPU peer): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (AVX2 wide-decode): https://github.com/jesdga95/basalt/pull/2422
- Proyecto Sushi (beamivalice): https://github.com/beamivalice/sushi
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
