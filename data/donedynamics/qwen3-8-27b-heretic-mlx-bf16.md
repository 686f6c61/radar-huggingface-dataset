# donedynamics/Qwen3.8-27B-heretic-MLX-bf16

## Resumen

Qwen3.8-27B-heretic-MLX-bf16 es una conversión no cuantizada (bfloat16) al formato MLX del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, publicada por donedynamics para su ejecución en Apple Silicon. El modelo base es una derivada "abliterated" (denominada "heretic") de Qwen/Qwen3.8-27B, a la que se ha eliminado quirúrgicamente el comportamiento de rechazo, de modo que responde a peticiones que un modelo ajustado con alineamiento de seguridad declinaría. Esta conversión solo cambia formato y precisión: no añade alineamiento ni elimina el que hubiera.

La relevancia de esta build concreta es doble. Por un lado, sirve como referencia de calidad para juzgar la pérdida que introducen las versiones cuantizadas de la misma familia (4-bit, 6-bit y 8-bit), ya que conserva los pesos en bfloat16 exactamente como los tenía la fuente. Por otro, incorpora la cabeza de predicción multi-token (MTP) de Qwen para Qwen3.8-27B, que actúa como decodificador especulativo y multiplica el rendimiento en generación.

El repositorio ocupa 54,7 GB y se distribuye en 11 shards safetensors, con un tamaño de pesos de 50,0 GB. La conversión es exclusivamente de texto: mlx-lm convierte solo la torre de lenguaje, por lo que la config no incluye vision_config y ningún tensor pertenece a la torre de visión; la entrada de imagen y vídeo no funciona aunque el modelo base sea multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con capas recurrentes; conversión MLX de la torre de lenguaje, con cabeza MTP |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse el tamaño de los pesos a partir de él) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Esta build es bf16 sin cuantizar; en la misma familia existen builds 4-bit (4,501 bits/peso), 6-bit (6,501), 8-bit (8,501) y bf16 (16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (11 shards; la cabeza MTP en `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer con capas recurrentes (la model card menciona 48 capas recurrentes al describir el problema de buffers de Metal en `mlx_lm.server`). Sobre esa base, trohrbaugh/Qwen3.8-27B-heretic-ara aplica una modificación de tipo "abliteration" que elimina el comportamiento de rechazo del modelo original. Esta conversión de donedynamics no reentrena ni realinea: solo transforma los pesos a MLX en bfloat16 y preserva la cabeza de predicción multi-token de Qwen (una capa densa, 15 tensores, tomada del repositorio fuente heretic).

La innovación técnica destacable es la decodificación especulativa mediante MTP: la cabeza redacta unos pocos tokens por delante y el modelo completo los verifica en un único forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo decisión del modelo completo; la cabeza solo determina cuántos se comprueban a la vez. La model card no proporciona datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO para el modelo base.

## Capacidades

- Generación de texto conversacional y de formato largo, con plantilla de chat que soporta `enable_thinking` y `reasoning_effort`.
- Modo de razonamiento activado por defecto: el "thinking" consume tokens antes de la respuesta, por lo que presupuestos pequeños de `max_tokens` pueden devolver solo razonamiento. Con `enable_thinking=False` se obtienen respuestas directas.
- Decodificación especulativa vía cabeza MTP, con aceleraciones medidas de 3,15x (prompt de 4K, 90 % de aceptación de borradores) y 5,66x (edición de copia, 100 % de aceptación).
- Sin capacidades de visión ni audio en esta conversión: es text-only aunque el modelo base sea multimodal imagen-texto.
- Comportamiento "uncensored": al estar abliterado, no aplica rechazos propios de un modelo alineado.
- Soporte de tool calling, function calling y flujos de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Referencia de calidad para evaluar cuantizaciones: al mantener los pesos en bfloat16, este build permite medir la degradación de las versiones 4-bit, 6-bit y 8-bit de la misma familia antes de desplegar una build ligera en producción.
- Generación de texto en local sobre Apple Silicon: con `mlx-lm` y un Mac con memoria unificada suficiente, se puede servir el modelo para tareas de redacción y conversación sin depender de la nube.
- Investigación sobre alineamiento y rechazo: al ser una derivada abliterada, es útil para estudiar cómo se distribuye el comportamiento de negativa en los pesos y para experimentos de seguridad comparativos frente al Qwen3.8-27B original.
- Evaluación de decodificación especulativa: la cabeza MTP incluida y las tasas de aceptación publicadas lo convierten en un banco de pruebas para medir el impacto de la verificación multi-token en latencia y en divergencia de salida.
- Edición y reescritura de documentos: el caso de "copy edit" alcanza 70,5 tok/s con MTP activado y 100 % de aceptación de borradores, lo que lo hace adecuado para tareas de reescritura sobre textos existentes.
- Servicio con API compatible con OpenAI: mediante oMLX (`omlx serve`) se expone el modelo como endpoint, apto para integrarlo en herramientas internas que ya hablan el protocolo de OpenAI.
- Conformación de respuestas largas con razonamiento: útil en escenarios donde se necesita traza de pensamiento explícita antes de la respuesta, controlando el esfuerzo de razonamiento con `reasoning_effort`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos medidos son de velocidad y memoria, en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-lm` 0.31.3, prompt de 68 tokens y 120 tokens generados, una sola ejecución:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 (esta build) | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Rendimiento con y sin cabeza MTP en esta build:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 12,4 tok/s | 39,0 tok/s | 3,15x | 90 % |
| copy edit | off | 12,4 tok/s | 70,5 tok/s | 5,66x | 100 % |

Advertencia del autor: con la cabeza activada, la salida greedy de 384 tokens no es idéntica a la de sin cabeza; ambas coinciden en los primeros 233 de 1.605 caracteres, porque verificar varios tokens en un mismo paso altera el orden de las sumas y puede desempatar tokens casi iguales.

## Requisitos de hardware

- Memoria pico medida: 54,1 GB en esta build bf16, sobre Mac Studio M3 Ultra con 512 GB de memoria unificada.
- Apple Silicon exclusivamente: requiere `mlx-lm >= 0.32.0` (la 0.31.x y anteriores tratan la cabeza MTP como señal de checkpoint sin convertir, desplazan los pesos de normalización y generan basura).
- En GPUs NVIDIA no es desplegable directamente: el formato es MLX, no GGUF ni safetensors estándar de PyTorch.
- Para uso cotidiano en Apple Silicon, el autor recomienda la build 4-bit: 3x más rápida y un tercio de la memoria (15,1 GB de pesos, 15,5 GB de pico).
- Despliegue: `mlx_lm.generate` (CLI), API Python de `mlx_lm`, `mlx_lm.server` y oMLX (`brew install jundot/omlx/omlx`), que expone una API compatible con OpenAI.
- Limitación conocida de `mlx_lm.server` 0.32.2 y `main`: falla con `[metal::malloc] Resource limit (499000) exceeded` tras generar unos 10K tokens en una petición, por la acumulación de buffers perezosos en las capas recurrentes (unas 10.600 tokens con 48 capas). `mlx_lm.generate`, oMLX y mlx-vlm no se ven afectados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-bf16 (esta build) | no disponible | no disponible | 12,7 tok/s; hasta 39,0 tok/s con MTP | apache-2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-MLX-4bit | no disponible | no disponible | 37,9 tok/s; 15,5 GB pico | apache-2.0 | Hugging Face, formato MLX |
| Qwen3.8-27B-heretic-MLX-8bit | no disponible | no disponible | 22,2 tok/s; 28,9 GB pico | apache-2.0 | Hugging Face, formato MLX |
| trohrbaugh/Qwen3.8-27B-heretic-ara (fuente) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo abliterado: no aplica rechazos de seguridad. El autor recomienda evaluarlo antes de exponerlo a usuarios y aplicar filtrado propio según el caso de uso.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido falso con aparente seguridad.
- Sesgos: no documentados en la model card. Al derivar de un modelo base sin datos de composición del dataset, no es posible caracterizarlos.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; condiciona el diseño de aplicaciones con documentos largos.
- Solo texto: la torre de visión se ha descartado en la conversión, por lo que no admite imagen ni vídeo pese a que el modelo base sea multimodal.
- Divergencia con MTP: la salida no es idéntica a la generación sin cabeza especulativa; en aplicaciones que requieran reproducibilidad exacta hay que desactivarla.
- Incompatibilidad de versión: usar `mlx-lm` 0.31.x o anterior con esta build produce salida corrupta.
- Bug de `mlx_lm.server` 0.32.2: las respuestas de más de ~10K tokens fallan por el límite de buffers de Metal; requiere un launcher alternativo hasta que se publique una versión corregida.
- Restricciones comerciales: la licencia es apache-2.0, pero el comportamiento sin filtros traslada al integrador la responsabilidad legal y de moderación del contenido generado.
- Tamaño del repositorio: 54,7 GB; la descarga y el almacenamiento son costosos frente a las builds cuantizadas.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- Build 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
