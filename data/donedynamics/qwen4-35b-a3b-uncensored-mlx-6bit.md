# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una edición "abliterated" (sin mecanismos de rechazo) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería mlx-lm. El modelo sigue una arquitectura MoE (mezcla de expertos) con 35B parámetros declarados y 3B activos por token, y una ventana de contexto de 1.048.576 tokens.

El interés de esta ficha no está en el modelo base, sino en el trabajo de medición que acompaña a la cuantización: el autor publica la tasa de rechazo medida en cada precisión (4, 6, 8 bits y bf16), tanto con el modelo original como con la edición sin censura, y demuestra que la edición se conserva tras cuantizar. Además, documenta una receta de cuantización específica para esta arquitectura que evita la degradación de perplejidad que provoca la cuantización uniforme a 4 bits.

Se trata de un modelo solo texto (sin visión), con licencia Apache 2.0, distribuido en safetensors dentro de un repo de 45,2 GB. Su relevancia actual es doble: por un lado, es una de las primeras conversiones MLX de la arquitectura qwen4_moe; por otro, el soporte de mlx-lm para dicha arquitectura todavía está en un pull request abierto, lo que condiciona su despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), solo texto |
| Parámetros totales | 55.518.000.128 (según safetensors); 35B declarados en la model card |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | 6 bits (6,5 bits por peso); la familia incluye 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 3B parámetros activos por token sobre un total declarado de 35B. La arquitectura interna se identifica como qwen4_moe e incorpora "hyper-connection mixers" que combinan cuatro flujos residuales; estos módulos son especialmente sensibles a la cuantización. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esa información no está disponible en la documentación proporcionada.

La innovación técnica destacable es la receta de cuantización. La cuantización uniforme a 4 bits con grupo 64 hace subir la perplejidad de 8,913 a 11,945. Mantener los hyper-connection mixers en bf16 la baja a 9,361; poner embeddings y lm_head a 8 bits la deja en 9,201; y usar grupo 32 en el resto la sitúa en 8,926, prácticamente idéntica al bf16. Las variantes de 6 y 8 bits son uniformes porque ya igualan al bf16. El modelo base es una edición "abliterated" que elimina las respuestas de rechazo mediante una intervención sobre los pesos, no mediante fine-tuning con datos.

## Capacidades

- Generación de texto conversacional y de instrucciones en formato chat.
- Modo de razonamiento ("thinking mode") activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`.
- Razonamiento aritmético y matemático básico (verificado en las pruebas de sanidad).
- Generación de código y salida estructurada en JSON (verificado en las pruebas de sanidad).
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen turco y ruso.
- Modelo solo texto: no procesa imágenes; para visión existe una variante VL separada.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo varía la tasa de rechazo según la precisión de cuantización, con datos medidos sobre 100 prompts del conjunto mlabonne/harmful_behaviors.
- Evaluación de cuantización en Apple Silicon: sirve como caso de estudio de cómo una receta selectiva (mixers en bf16, embeddings a 8 bits, grupo 32) preserva la perplejidad frente a la cuantización uniforme.
- Generación de texto creativo sin filtros: para proyectos que requieren respuestas directas sin mecanismos de rechazo, con la advertencia de los riesgos asociados.
- Asistencia de código en local: el modelo genera código y JSON correctamente en las pruebas de sanidad, y puede ejecutarse en un Mac Studio con 512 GB de memoria unificada.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar corpus extensos en una sola pasada, aunque el consumo de memoria crece con el contexto (47,8 GB a 16K tokens).
- Pruebas comparativas de precisión: al existir builds de 4, 6, 8 bits y bf16 con el mismo harness, permite comparar velocidad, memoria y calidad en una misma máquina.
- Despliegue en estaciones de trabajo Apple: integrable en flujos de mlx-lm para prototipado rápido en macOS sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos que sí se publican son de rendimiento y perplejidad, en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamaño | Decodificación | Decodificación @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

La perplejidad se mide sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar son ruido. La tasa de rechazo con thinking desactivado es de 0/100 en todas las precisiones para la edición DD-Uncensored, frente a 90/100 del modelo original en 4 bits y 91/100 en 6 bits.

## Requisitos de hardware

- VRAM/memoria: 47,8 GB de memoria pico a 16K tokens de contexto; el repo ocupa 45,2 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada; las mediciones se hicieron en un M3 Ultra con 512 GB.
- GPU de consumo: no está pensado para GPU NVIDIA; es un build MLX para Apple Silicon. En un Mac con memoria unificada suficiente (64 GB o más) podría caber, aunque no se documentan pruebas en configuraciones menores.
- Despliegue: mlx-lm, con la rama qwen4-moe del PR ml-explore/mlx-lm#2140 instalada desde el commit 7b35ab57159442082a64f0a8282ea61b4940cd17, más tiktoken y xgrammar. Requiere `trust_remote_code` por el tokenizer.
- Latencia y throughput: 53,6 tok/s en decodificación y 2538,2 tok/s en prefill a 16K tokens, según las mediciones del autor.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decodificación | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored MLX 6bit | 35B (3B activos) | 1.048.576 | 53,6 tok/s | 9,033 | Apache 2.0 | MLX, requiere PR |
| Qwen4-35B-A3B-Uncensored MLX 4bit | 35B (3B activos) | 1.048.576 | 61,6 tok/s | 9,098 | Apache 2.0 | MLX, requiere PR |
| Qwen4-35B-A3B-Uncensored MLX bf16 | 35B (3B activos) | 1.048.576 | 47,0 tok/s | 9,035 | Apache 2.0 | MLX, requiere PR |
| Qwen4-35B-A3B (original) | 35B (3B activos) | 1.048.576 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo "uncensored" y "abliterated": no incorpora mecanismos de rechazo, lo que implica riesgos claros si se despliega sin filtros externos.
- El soporte de mlx-lm para la arquitectura qwen4_moe aún no está en la versión estable (0.32.2); hay que instalar una rama concreta de un PR abierto, lo que añade fragilidad al despliegue.
- El tokenizer es código remoto y exige `trust_remote_code`, con el riesgo de seguridad que ello conlleva.
- La model card reconoce que la coincidencia por palabras clave en la medición de rechazos no detecta rechazos suaves (una lección en lugar de una respuesta), por lo que las cifras de 0/100 pueden ser optimistas.
- El modo thinking está activado por defecto; con `max_tokens` pequeño puede devolver solo razonamiento y ninguna respuesta.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados oficialmente.
- Las mediciones de rendimiento son de una sola ejecución en una única máquina y el propio autor las describe como orientativas, no como una suite de benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos traslada al desplegador toda la responsabilidad sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- Pull request de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
