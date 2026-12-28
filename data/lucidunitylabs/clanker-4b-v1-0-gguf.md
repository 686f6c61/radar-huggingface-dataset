# lucidunitylabs/Clanker-4B-v1.0-GGUF

## Resumen

Clanker-4B v1.0 es un ajuste fino (fine-tune) multimodal de Qwen/Qwen3.5-4B, desarrollado por lucidunitylabs y distribuido en formato GGUF. El modelo está orientado a la llamada de herramientas (tool calling) local fiable, la inferencia rápida y el procesamiento de visión en equipos portátiles con entre 8 y 16 GB de memoria. La publicación incluye cuantizaciones generadas con `llama-imatrix` y un proyector visual opcional.

El entrenamiento parte del modelo base Qwen3.5-4B y aplica un ajuste con ToolACE mediante Dr.GRPO on-policy, manteniendo intacta la torre de visión. El resultado se publica bajo licencia Apache-2.0 con 4.326.350.848 parámetros totales y un tamaño de repositorio de 5,7 GB repartido entre cuantizaciones Q4_K_M, IQ3_M y el proyector mmproj.

Su relevancia radica en que ofrece capacidades de tool calling y visión en un paquete de menos de 3 GB por cuantización, ejecutable con Ollama y llama.cpp en GPUs de consumo, con mejoras verificadas frente al modelo base en BFCL v4 y MMMU según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B; torre de visión intacta) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks se ejecutaron a 768 y 4096 tokens) |
| Tipos de cuantizacion | Q4_K_M (imatrix), IQ3_M (imatrix), proyector mmproj F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-4B, un transformer multimodal de aproximadamente 4.326 millones de parámetros. El ajuste fino emplea ToolACE mediante Dr.GRPO on-policy y una cuantización posterior con `llama-imatrix`; el autor indica que la torre de visión no fue modificada durante el entrenamiento. Los datasets de referencia listados son open-r1/OpenR1-Math-220k y Team-ACE/ToolACE.

La publicación incluye dos cuantizaciones principales: Q4_K_M (2,82 GB) con perplejidad en conjunto reservado de 2,4305 frente a 2,4503 de un Q4_K_M estándar, e IQ3_M (2,25 GB, un 20,1 % más pequeño) con perplejidad 2,5042. El proyector visual `clanker-4b-v1-mmproj-f16.gguf` ocupa 0,67 GB y solo es necesario para entrada de imágenes. El autor utiliza etiquetas think para el modo de razonamiento, desactivado en la evaluación de los benchmarks publicados.

## Capacidades

- Generación de texto conversacional y razonamiento en varios pasos.
- Llamada de herramientas y funciones con mejora específica mediante ToolACE.
- Procesamiento de entrada imagen-texto (visión) con proyector mmproj opcional.
- Ejecución de matemáticas y razonamiento lógico verificado en MATH-500 Hard y MMLU-Pro.
- Generación y evaluación de código en HumanEval+.
- Soporte de modo de razonamiento con etiquetas think.
- Compatibilidad con endpoints y despliegue local en Ollama y llama.cpp.
- Decodificación especulativa compatible con z-lab DFlash.

## Casos de uso

- Asistentes locales con visión en portátiles: el modelo procesa imágenes con el proyector mmproj y se ejecuta en equipos con 8-16 GB de RAM mediante Ollama o llama-mtmd-cli, siendo apropiado para tareas de descripción y análisis de imagen sin conexión.
- Agentes de automatización con tool calling: la mejora verificada en BFCL v4 (86,1 % en 1.200 tareas) lo hace adecuado para pipelines donde el modelo debe seleccionar funciones y emitir llamadas estructuradas.
- Copiloto de código en CI/CD: con 72,5 % en HumanEval+ y pass@4 verificado del 82,5 %, puede integrarse para generación de funciones y propuestas de correcciones en pipelines controlados.
- Atención al cliente automatizada local: su naturaleza conversacional permite desplegar diálogos multi-turno en infraestructura propia, aunque la longitud de contexto no está documentada.
- Evaluación y prototipado de modelos multimodales: con comparativas publicadas frente a Gemma 4 E4B y el modelo base en MMMU, es útil para experimentación reproducible de visión en clon locales.
- Razonamiento matemático moderado: pese a no superar al modelo base en MATH-500 Hard + MMLU-Pro (75,0 % frente a 75,6 %), sirve para asistencia en ejercicios acotados a ventanas de 4.096 tokens.
- Despliegue en Apple Silicon: la integración con decodificación especulativa DFlash alcanza 89 tok/s en un M4, siendo útil para aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor en BF16 con el modo de razonamiento desactivado:

| Benchmark | Qwen3.5-4B base | Clanker-4B v1.0 | p agrupada |
|---|---:|---:|---:|
| BFCL v4 ampliado (1.200 tareas) | 84,3 % | 86,1 % | 0,030 |
| BFCL v4 subconjunto (300 tareas) | 89,3 % | 91,3 % | 0,238 |
| MMMU visión (100 tareas a 768) | 51,0 % | 58,0 % | 0,065 |
| MAT-500 Hard + MMLU-Pro (180 a 4096) | 75,6 % | 75,0 % | 1,000 |
| HumanEval+ (80 tareas a 4096) | 71,3 % | 72,5 % | 1,000 |

El autor señala además 80,8 % → 83,2 % en las 678 tareas estrictamente disjuntas de BFCL (p = 0,052) y una caída en precisión de múltiples funciones en vivo de 72,5 % a 69,5 %. Gemma 4 E4B obtiene 82,5 % en código de una pasada y 82,5 % en matemáticas/conocimiento duro frente al 72,5 % y 75,0 % de Clanker, con aproximadamente el doble de tamaño de archivo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,82 GB para Q4_K_M y 2,25 GB para IQ3_M, más 0,67 GB del proyector si se usa visión.
- GPU recomendadas: el autor indica que cabe en portátiles con 8-16 GB; no se especifican modelos concretos de GPU de escritorio.
- Consumer GPU: compatible con equipos de 8 GB o más de memoria; la cuantización IQ3_M está pensada para portátiles de 8 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/lucidunitylabs/Clanker-4B-v1.0-GGUF:Q4_K_M`) y llama.cpp (`llama-mtmd-cli`), además de ser compatible con endpoints.
- Throughput: 89 tok/s en mediana con decodificación especulativa z-lab DFlash en Apple M4, 2,4 veces más rápido que la decodificación estándar y sin pérdida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 (300) | MMMU (100) | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Clanker-4B v1.0 | 4,33B | no disponible | 91,3 % | 58,0 % | 72,5 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | ~4,3B | no disponible | 89,3 % | 51,0 % | 71,3 % | según modelo base | Hugging Face |
| Gemma 4 E4B | 8B totales / 4,5B efectivos | no disponible | 89,3 % | 44,0 % | 82,5 % | no disponible en la información | 5,0 GB declarados por el autor |

## Limitaciones y advertencias

- El modo de razonamiento con etiquetas think no se empleó en los benchmarks publicados.
- Solapamiento en BFCL: 522 de las 1.200 tareas coinciden con ejecuciones previas de selección; en las 678 disjuntas la mejora es modesta (80,8 % → 83,2 %, p = 0,052) y la precisión en múltiples funciones en vivo bajó de 72,5 % a 69,5 %.
- Gemma 4 E4B supera a Clanker en código de una pasada (82,5 % frente a 72,5 %) y en matemáticas/conocimiento duro (82,5 % frente a 75,0 %), aunque con el doble de tamaño de archivo.
- La mejora en MMMU se atribuye en parte a menos cortes a 768 tokens (26 frente a 36 del base y 42 de Gemma 4 E4B).
- La longitud de contexto y los idiomas soportados no están documentados; varias evaluaciones se realizaron a 768 o 4.096 tokens.
- La cuantización IQ3_M tiene perplejidad mayor (2,5042) que Q4_K_M (2,4305), con posible pérdida de calidad.
- Sin datos sobre sesgos ni tasa de alucinación publicados; el modelo es un ajuste comunitario de bajo historial de descargas (0 descargas, 0 likes en el momento de la consulta).
- Riesgo de regresión en tool calling con múltiples funciones simultáneas respecto al modelo base, según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/lucidunitylabs/Clanker-4B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmarks y metodología: https://clank.online/benchmarks
- Dataset open-r1/OpenR1-Math-220k (referencia): https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset Team-ACE/ToolACE (referencia): https://huggingface.co/datasets/Team-ACE/ToolACE
