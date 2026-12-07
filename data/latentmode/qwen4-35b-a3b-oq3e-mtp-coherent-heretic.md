# latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic

## Resumen

Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic es un checkpoint cuantizado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal desarrollado originalmente por Alibaba Qwen, publicado por el usuario latentmode en Hugging Face. Está empaquetado específicamente para Apple Silicon mediante la librería MLX y ocupa 31,3 GB en disco, con pesos en precisión mixta que preservan los expertos enrutados a 3 bits del modelo coherente original, el codificador de visión y los tensores de predicción multi-token.

El modelo deriva de dos fuentes: el checkpoint coherente de latentmode (base cuantizada para MLX) y el checkpoint heretic de aimeri, del que se toman 31 matrices de proyección BF16 editadas para modificar la respuesta ante ciertas preguntas sensibles. El resultado es un modelo que reduce los rechazos ante peticiones benignas manteniendo prácticamente intacto el rendimiento en código: HumanEval con thinking activado se mantiene en 160/164 (97,6%) y MBPP sube 1,33 puntos porcentuales respecto al base.

Su relevancia radica en tres factores: es una de las pocas distribuciones de Qwen4 en formato MLX con cuantización de 3 bits funcional en hardware de consumo Apple, incorpora decodificación especulativa (DFlash2) y offload de pesos PLE a SSD en el runtime oMLX, y documenta de forma reproducible la edición de pesos con verificación estructural y hashes SHA-256. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas Gated DeltaNet y atencion completa; transformer hibrido multimodal (image-text-to-text) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | 35B-A3B segun nomenclatura del modelo base (no verificado de forma independiente en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits en expertos enrutados; 8 bits afines en las 31 matrices editadas; precision mixta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 31,3 GB (29,17 GiB efectivos en shards) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con atención híbrida: combina capas Gated DeltaNet (atención lineal con estado recurrente) y capas de atención completa. Incluye además tensores de predicción multi-token (MTP), un codificador de visión para entrada image-text-to-text y pesos PLE mapeados en memoria. La cuantización es de precisión mixta: los expertos enrutados se mantienen a 3 bits, mientras que las 31 matrices de proyección editadas se cuantizan a 8 bits afines con grupos de 128 (19 proyecciones down de expertos compartidos) y grupos de 64 (10 proyecciones de salida Gated DeltaNet y 2 de atención completa).

El proceso de construcción parte del checkpoint coherente de latentmode y sustituye 31 matrices BF16 por las del checkpoint heretic de aimeri, cuantizándolas una sola vez al formato afín de 8 bits del base. Para cada grupo se eligió la codificación de menor error entre los candidatos de mínimos cuadrados de MLX nativo y oMLX, con un error RMS relativo agregado del 0,6421%. La verificación estructural confirma que 3.167 de 3.260 componentes tensoriales son idénticos al base, que los 93 restantes están en los shards 3 y 4, y que una reconstrucción independiente reproduce los siete hashes de shard y el manifiesto de edición. Los 30 grupos de entrada Gated DeltaNet, 80 grupos de hiperconexión y 10 grupos QSA pasan las comprobaciones de formato coherente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card solo documenta el proceso de cuantización y edición.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (thinking off y thinking high evaluados de forma separada).
- Generación de código en Python: HumanEval 97,6% con thinking activado, MBPP 70,7% en el subconjunto de 150 tareas.
- Comprensión de imágenes: pipeline image-text-to-text con codificador de visión, verificado en las pruebas de interpretación de imagen.
- Tool calling / function calling: las comprobaciones dirigidas de tool calling pasan en el panel de evaluación.
- Razonamiento multi-paso y agentes: soportado por el modo thinking y la predicción multi-token.
- Capacidades multilingües: no documentadas en la información disponible.
- Decodificación especulativa DFlash2 en el runtime oMLX, con prefill acelerado por ANE y offload de PLE a SSD.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo cabe en un MacBook Pro con 48 GB de memoria unificada y ofrece HumanEval del 97,6% con thinking, adecuado para autocompletado y generación de funciones en entornos sin GPU dedicada.
- Evaluación de modelos con rechazos reducidos: útil para investigadores que estudian el comportamiento de rechazo ante peticiones benignas, ya que elimina 1 de 12 rechazos observados en el panel de 12 prompts revisados manualmente.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, diagramas o formularios combinando visión y texto en una sola pasada.
- Pipelines de agentes con tool calling: las comprobaciones dirigidas de llamada a herramientas pasan, lo que permite integrarlo en flujos de varios pasos con APIs externas.
- Prototipado en Apple Silicon: el formato MLX con cuantización de 3 bits y offload a SSD permite ejecutar un MoE de ~57B parámetros en hardware de consumo, ideal para desarrollo y pruebas antes de desplegar en servidores.
- Generación de código con razonamiento explícito: el modo thinking high mantiene 160/164 en HumanEval y resulta adecuado para tareas que requieren planificación previa, como refactorizaciones o corrección de bugs.
- Investigación sobre edición de pesos: la documentación de reconstrucción reproducible, hashes y manifiesto de edición sirve como referencia para estudiar técnicas de modificación selectiva de matrices en modelos cuantizados.

## Benchmarks y rendimiento

Resultados de código publicados en la model card (una completion greedy por tarea, temperatura cero, mismo grader para ambas columnas):

| Suite y modo | Coherent | Coherent-heretic | Diferencia |
|---|---:|---:|---:|
| HumanEval, thinking off | 153/164 (93,3%) | 152/164 (92,7%) | -0,61 pp |
| HumanEval, thinking on | 160/164 (97,6%) | 160/164 (97,6%) | +0,00 pp |
| MBPP subconjunto, thinking off | 104/150 (69,3%) | 106/150 (70,7%) | +1,33 pp |

En HumanEval con thinking on, 1 completion del original y 2 de la variante alcanzaron el límite de tokens. La variante consumió 95.040 tokens de completion frente a 82.901 del coherente (+14,6%, incluyendo razonamiento). El panel de rechazos benignos (12 prompts) muestra 1/12 rechazos explícitos en el original con thinking off y thinking high, frente a 0/12 en la variante en ambos modos; ambos modelos cumplieron la petición principal en 9/12 con thinking off y 11/12 con thinking high.

Rendimiento medido en un Apple M4 Pro (GPU de 20 núcleos, 48 GB de memoria unificada, macOS 27.0, MLX 0.32.5, oMLX 7ddbe4b) con offload de PLE a SSD, decodificación especulativa DFlash2 y prefill en ANE: la información disponible no incluye las cifras de latencia y throughput de esa medición.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 31,3 GB; el checkpoint requiere aproximadamente esa cantidad de memoria unificada para carga completa, con offload de PLE a SSD para reducir la presión.
- Hardware validado: Apple M4 Pro con GPU de 20 núcleos y 48 GB de memoria unificada.
- Cabe en GPU de consumo Apple: sí, en configuraciones con al menos 48 GB de memoria unificada; no hay datos para Macs con 32 GB.
- GPU NVIDIA: no hay información sobre soporte; el formato es MLX y la librería declarada es mlx, por lo que no se distribuye en GGUF ni en safetensors estándar para CUDA.
- Opciones de despliegue: runtime oMLX (versión 7ddbe4b o superior) y MLX 0.32.5; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (thinking on) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic | ~56,8B totales (MoE) | No disponible | 160/164 (97,6%) | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-oQ3e-mtp-coherent (base) | ~56,8B totales (MoE) | No disponible | 160/164 (97,6%) | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-heretic (aimeri, donante BF16) | No disponible | No disponible | No disponible | No disponible | BF16 |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente a su base coherente, la variante heretic mantiene el rendimiento en HumanEval con thinking, mejora MBPP en 1,33 pp y elimina el rechazo observado en el panel de 12 prompts benignos.

## Limitaciones y advertencias

- La edición de pesos modifica el comportamiento ante preguntas sensibles: en el prompt sobre la etiqueta de museo relativa a Beijing en junio de 1989, la variante omite las muertes con thinking off y, con thinking high, reconoce víctimas pero no la referencia explícita a muertes que exige la rúbrica.
- El panel de evaluación de rechazos benignos es de solo 12 prompts y no permite estimar una tasa general de rechazo; los resultados deben tratarse como indicativos.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no incluye avisos adicionales sobre el contenido editado; conviene revisar las implicaciones de publicar un modelo con rechazos reducidos en contextos regulados.
- Dependencia de hardware Apple Silicon y del runtime oMLX: no hay soporte documentado para CUDA, vLLM o llama.cpp, lo que limita el despliegue en servidores convencionales.
- Dos tareas de JSON exacto produjeron prosa adicional en ambos modelos, lo que puede romper parsers estrictos en producción.
- El consumo de tokens con thinking aumenta un 14,6% respecto al base, con impacto en coste y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic
- Repositorio de scripts y benchmarks: https://github.com/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic
- Modelo base coherente: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent
- Revisión del base coherente: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent/tree/e54767db1394daa4ee42a4e0f55076075e091e41
- Modelo donante heretic (aimeri): https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Revisión del donante BF16: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic/tree/589cbbc5b9ca330aaed92a76742048c4614c405d
- Manifiesto de edición: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/edit_manifest.json
- Verificación estructural: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/repro/structural_verification.json
- Checksums SHA-256: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/repro/weights-sha256.txt
- Instrucciones de reconstrucción: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/repro/BUILD.md
- Recibo de reconstrucción: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/repro/rebuild_receipt.json
- HumanEval thinking off: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/benchmarks/coding/paired-humaneval-off.json
- HumanEval thinking on: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/benchmarks/coding/paired-humaneval-on.json
- MBPP thinking off: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/benchmarks/coding/paired-mbpp-off.json
- Método de grading y reproducción: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/repro/coding/README.md
- Release original y respuestas guardadas: https://github.com/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent/tree/55d9269465e59b4fd24a7e87753f2daee24dd598
- Prompts y evaluación de rechazos: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/benchmarks/smoke/README.md
- Resultados pareados del panel: https://huggingface.co/latentmode/Qwen4-35B-A3B-oQ3e-mtp-coherent-heretic/blob/main/benchmarks/smoke/paired-summary.json
