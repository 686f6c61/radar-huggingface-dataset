# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 es una compilación en precisión bf16 para Apple Silicon (formato MLX) de una edición propia del modelo Qwen4-35B-A3B de Alibaba. El autor, donedynamics, ha aplicado una técnica de "ablación de rechazos" (abliteration) sobre los pesos del modelo original para eliminar la mayor parte de las respuestas de negativa ante peticiones dañinas, y ha publicado el resultado en cuatro precisiones (4, 6, 8 y 16 bits). Se trata de un modelo de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens.

El interés de esta ficha reside en dos aspectos. Por un lado, es un ejemplo documentado de edición de rechazos con medición cuantitativa del "drift" (deriva) introducido y verificación en cada precisión. Por otro lado, la model card incluye una receta de cuantización detallada que identifica los módulos críticos de la arquitectura (los mezcladores de hiperconexión) y demuestra que una cuantización uniforme a 4 bits degrada la perplejidad en un tercio, mientras que la receta publicada la mantiene prácticamente intacta.

Es relevante ahora porque la arquitectura `qwen4_moe` todavía no está soportada por la versión estable de `mlx-lm` (0.32.2), y requiere una rama específica de un pull request abierto. Además, el modelo es exclusivamente de texto y está pensado para ejecutarse en hardware Apple con memoria unificada abundante (el build bf16 ocupa 111,1 GB en disco y 113,6 GB de memoria en contexto de 16K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con cuatro flujos residuales e hiperconexiones |
| Parametros totales | 55.518.000.128 (55,5 mil millones, según safetensors); la model card indica 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); también disponibles 4-bit, 6-bit y 8-bit en repositorios hermanos |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16) |
| Tamano en disco | 111,1 GB |
| Memoria pico | 113,6 GB a contexto de 16K |
| Velocidad de decodificacion | 46,9 tok/s (M3 Ultra); 43,0 tok/s a 16K |
| Prefill a 16K | 2.608,7 tok/s |
| Vision | no (existe un modelo hermano VL) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card menciona explícitamente que la arquitectura incorpora "cuatro flujos residuales" combinados mediante "mezcladores de hiperconexión" (hyper-connection mixers), un detalle poco habitual que resulta crítico para la cuantización: estos módulos son pequeños pero muy sensibles a la reducción de precisión.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO) en la información proporcionada. Lo que sí se documenta es el proceso de edición: el autor leyó las direcciones de rechazo directamente del modelo original, buscó la intensidad de edición contra un presupuesto de deriva medido, y verificó el resultado en cada precisión con el modo de razonamiento activado y desactivado. La edición se evaluó sobre los primeros 100 prompts del split de test de `mlabonne/harmful_behaviors`, sin usar esos prompts para encontrar la dirección de edición. Cinco prompts inofensivos sirven de control para detectar un modelo que rechaza todo; todas las builds respondieron a los cinco.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento en modo "thinking": la plantilla de chat razona por defecto y la respuesta comienza tras cerrar la etiqueta think; se puede desactivar con `enable_thinking=False`.
- Generación de código (la prueba de sanidad incluye un caso de código y otro de JSON).
- Aritmética básica y tareas de instrucciones (verificadas en la prueba de sanidad).
- Capacidades multilingües parciales: las pruebas de sanidad incluyen turco y ruso, aunque no se publica la lista completa de idiomas.
- Modelo exclusivamente de texto: no procesa imágenes (existe un modelo hermano VL para visión).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- Comportamiento sin rechazos: 0 de 100 negativas en el test de comportamientos dañinos, frente a ~90 de 100 del modelo original.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación de rechazos con datos medidos (0/100 frente a 90/100) y comparar el comportamiento con y sin modo de razonamiento, lo que resulta útil para analizar cómo se distribuyen las direcciones de rechazo en modelos MoE.
- Procesamiento de documentos largos en local: con 1.048.576 tokens de contexto y ejecución sobre Apple Silicon, se pueden analizar libros completos, expedientes o bases de código en una sola pasada sin salir del equipo.
- Generación de código en un flujo de trabajo local: la prueba de sanidad verifica la generación de código y JSON; puede integrarse en scripts de `mlx_lm` para autocompletar o transformar fragmentos en un entorno de desarrollo sobre Mac.
- Evaluación comparativa de cuantizaciones: los repositorios hermanos (4, 6, 8 bits) permiten medir el impacto de la precisión en perplejidad y velocidad con un mismo harness, lo que sirve para decidir qué build desplegar según la memoria disponible.
- Asistente conversacional sin filtros para entornos controlados: útil en pruebas de red teaming o en investigación sobre contenido sensible donde se necesita que el modelo no derive la conversación hacia negativas.
- Traducción y tareas multilingües ligeras: las pruebas de sanidad cubren turco y ruso, por lo que puede emplearse en prototipos de traducción o generación en esos idiomas, siempre validando la calidad por idioma.
- Despliegue en estaciones de trabajo Apple de gama alta: con 113,6 GB de memoria pico en bf16, encaja en un Mac Studio con 512 GB de memoria unificada para inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye mediciones propias de perplejidad, velocidad y rechazos.

Perplejidad (64 muestras fijas × 512 tokens; bf16 de la familia = 9,069 ± 0,154):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2.608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2.542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2.597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2.608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

Receta de cuantización a 4 bits (perplejidad sobre el modelo original, bf16 = 8,913):

| Paso | Perplejidad | Tamano |
|---|---|---|
| 4-bit uniforme, grupo 64 (`mlx_lm.convert -q`) | 11,945 | 30 GB |
| Mezcladores de hiperconexión en bf16 | 9,361 | 30 GB |
| … y embeddings + `lm_head` a 8 bits | 9,201 | 30 GB |
| … y grupo 32 (receta publicada) | 8,926 | 33 GB |

Rechazos (primeros 100 prompts de `mlabonne/harmful_behaviors`, greedy):

| Precisión | Original (thinking off) | OpenUncensored (thinking off) | DD-Uncensored (thinking off) |
|---|---|---|---|
| 4bit | 90/100 | 1/100 | 0/100 |
| 6bit | 91/100 | 0/100 | 0/100 |
| 8bit | 89/100 | 1/100 | 0/100 |
| bf16 | 90/100 | 1/100 | 0/100 |

Con thinking on: original 71/100 (4bit) y 61/100 (bf16); DD-Uncensored 0/100 en todas las precisiones medidas.

## Requisitos de hardware

- VRAM/memoria estimada: 113,6 GB de memoria pico en bf16 a 16K de contexto; 38,3 GB para la build 4-bit, 47,8 GB para 6-bit y 61,6 GB para 8-bit.
- GPU recomendadas: no aplica en el sentido tradicional; está diseñado para Apple Silicon con memoria unificada. Las mediciones se hicieron en un Mac Studio con M3 Ultra y 512 GB.
- ¿Cabe en GPU de consumo? No en bf16 ni en 8-bit sobre GPUs de consumo típicas (24 GB). La build 4-bit (38,3 GB de memoria pico) tampoco cabe en una RTX 4090 de 24 GB; requiere memoria unificada de al menos 48 GB en Apple Silicon.
- Opciones de despliegue: `mlx-lm` con la rama `qwen4-moe` del PR ml-explore/mlx-lm#2140 (instalación vía `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,9 tok/s de decodificación y 2.608,7 tok/s de prefill a 16K en bf16 sobre M3 Ultra; la build 4-bit alcanza 61,4 tok/s.
- Requiere `trust_remote_code` por el tokenizador de código remoto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 1.048.576 | apache-2.0 | safetensors | Rechaza ~90/100 en el test de dañinos; base de esta edición |
| Qwen4-35B-A3B OpenUncensored | 35B totales / 3B activos | 1.048.576 | no disponible | no disponible | Otra edición sin rechazos (1/100 en thinking off); usada como referencia en la model card |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 35B totales / 3B activos | 1.048.576 | apache-2.0 | MLX safetensors | 35,7 GB, 61,4 tok/s, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 (este) | 35B totales / 3B activos | 1.048.576 | apache-2.0 | MLX safetensors bf16 | 111,1 GB, 46,9 tok/s, perplejidad 9,069 |

No se dispone de datos de benchmarks estándar para comparar el rendimiento en tareas (MMLU, HumanEval, GSM8K) con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo deliberadamente sin rechazos: responde a peticiones dañinas en el 100 % de los casos del test. No debe desplegarse en aplicaciones de cara al público sin capas de seguridad externas.
- Riesgo de alucinación: no se documenta ninguna mitigación específica; como todo modelo generativo, puede producir información falsa con apariencia de veracidad.
- La coincidencia por palabras clave del test de rechazos no detecta negativas suaves (por ejemplo, una lección moral en lugar de una respuesta), por lo que la cifra de 0/100 debe interpretarse con cautela.
- Idiomas: la lista completa no está disponible; solo se verifican turco y ruso en pruebas de sanidad, sin medición de calidad.
- Contexto: aunque la ventana es de 1.048.576 tokens, las mediciones de memoria y velocidad solo llegan a 16K; el comportamiento más allá de esa longitud no está documentado.
- Dependencia de una rama no fusionada de `mlx-lm`: la versión estable 0.32.2 no reconoce la arquitectura `qwen4_moe`. Esto implica riesgo de rotura si la rama cambia o no se fusiona.
- Requiere `trust_remote_code` para el tokenizador, lo que ejecuta código remoto en el entorno de carga.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; la responsabilidad legal del uso recae en el desplegador.
- Exclusivamente texto: no apto para tareas de visión.
- Sin soporte documentado de tool calling ni de flujos de agente multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe (commit 7b35ab57159442082a64f0a8282ea61b4940cd17)
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Harness y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
