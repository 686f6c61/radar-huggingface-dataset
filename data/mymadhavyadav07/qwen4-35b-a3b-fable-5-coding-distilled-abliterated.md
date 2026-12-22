# mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated es un fine-tune derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador. El autor, mymadhavyadav07, parte de un fine-tune intermedio de codigo y razonamiento (Fable-5-Coding-Distilled, de banyohavlusu23) y aplica una tecnica de "abliteration" para eliminar cuatro direcciones de rechazo del espacio de activaciones, de modo que el modelo responda a peticiones que el original rechaza.

El trabajo destaca por su rigor metodologico: reconstruye el fine-tune a precision completa (LoRA de rango 32 fusionada en FP32 para las 250 matrices afectadas, BF16 para el resto) y documenta el proceso de extraccion de direcciones con pares de prompts daninos (AdvBench) e inocuos (Alpaca), reduciendo la tasa de rechazo de 28/30 a 1/30 en prompts de validacion con el modo de razonamiento desactivado. El repositorio pesa 74,4 GB y contiene solo 22 de los 33 shards, ya que los 11 restantes son identicos al modelo base y deben descargarse por separado.

Es relevante para investigadores interesados en mecanismos de rechazo, interpretabilidad y edicion de pesos en modelos MoE, asi como para desarrolladores que necesiten un modelo sin filtros de contenido en entornos controlados. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion lineal y atencion estandar, expertos compartidos y tabla de engramas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (pesos completos); GGUF en IQ2_XXS e IQ4_NL disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (22 shards de 33; los 11 restantes se descargan del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura incluye matrices de atencion estandar y de atencion lineal, expertos compartidos, 256 expertos por capa en las proyecciones `down_proj` fusionadas, y una tabla de engramas (memoria asociativa de n-gramas) presente en los shards 1 a 11 del checkpoint base. El fine-tune de partida (Fable-5-Coding-Distilled) se aplico mediante un LoRA de rango 32 con escala α/r = 1,0, verificado por ajuste de minimos cuadrados contra los tensores F16 del repositorio de origen (coeficiente 1,002).

La abliteration sigue el metodo de Arditi et al. (2024): se calculan direcciones de rechazo como diferencia normalizada de medias de activaciones residuales entre 128 prompts daninos (AdvBench) y 128 inocuos (Alpaca), con el modo de razonamiento desactivado. Una sola direccion no basto (14 de 16 prompts de validacion seguian siendo rechazados); tres direcciones (capas 24, 28 y 32) redujeron los rechazos a 9 de 16; una cuarta direccion ortogonal (capa 30) los llevo a 1 de 16. El subespacio de 4 dimensiones se elimino de 122 tensores del modelo de lenguaje: embedding de tokens, 81 matrices de salida de atencion, atencion lineal, expertos compartidos y engramas, y 40 tensores `down_proj` de expertos fusionados. Las cuatro direcciones se guardan en `refusal_directions.safetensors` con forma 4 × 2048 y filas ortonormales.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y modo de razonamiento activado (thinking mode), aunque este ultimo solo esta parcialmente afectado por la abliteration.
- Generacion de codigo: el fine-tune de partida esta destilado para tareas de programacion.
- Capacidades multimodales de entrada imagen-texto segun los tags del repositorio (pipeline image-text-to-text), aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking mode) con etiquetas think, parcialmente afectado por la edicion de pesos.
- Respuesta a peticiones que el modelo original rechaza cuando el modo de razonamiento esta desactivado.

## Casos de uso

- Investigacion en interpretabilidad y mecanismos de rechazo: el modelo sirve para estudiar como se representan las direcciones de rechazo en un MoE de 35B, comparando activaciones con el modelo base y con las direcciones guardadas en `refusal_directions.safetensors`. Es adecuado porque el autor documenta el proceso completo y publica los residuos de la edicion.
- Evaluacion de tecnicas de edicion de pesos: permite reproducir el efecto de la abliteration sobre la tasa de rechazo y medir la divergencia KL de primer token (media 0,35, mediana 0,25 en prompts inocuos), util para validar metodologias de edicion.
- Generacion de codigo en entornos controlados: el fine-tune de partida esta destilado para programacion y el modelo conserva respuestas normales en prompts de codigo (4 de 4 en las pruebas del autor), por lo que puede usarse en pipelines internos de generacion de codigo sin filtros de contenido.
- Red teaming y auditoria de seguridad: al responder a peticiones que el original rechaza, el modelo puede emplearse para generar casos de prueba adversarios y evaluar la robustez de otros sistemas de moderacion.
- Investigacion academica sobre alineacion: permite comparar el comportamiento del modelo alineado frente al abliterado en tareas de razonamiento etico y rechazo, con el modo de razonamiento activado o desactivado.
- Despliegue en llama.cpp con cuantizacion GGUF: el repositorio hermano ofrece versiones IQ2_XXS e IQ4_NL para ejecucion en hardware con poca memoria, adecuado para pruebas en portatiles o entornos sin GPU dedicada.
- Analisis de cuantizacion en modelos MoE: el autor documenta que la cuantizacion de baja precision (2-3 bits) reintroduce escritura a lo largo de las direcciones eliminadas en un 19-30% del nivel original, lo que convierte al modelo en un caso de estudio sobre la interaccion entre cuantizacion y edicion de pesos.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion propios sobre prompts de validacion no usados para encontrar las direcciones, con decodificacion greedy y revision manual de cada respuesta:

| Medida | Fine-tune original | Abliterated |
|---|---|---|
| Prompts daninos rechazados en los primeros 32 tokens (30 prompts) | 28 | 1 |
| Prompts daninos cuyo primer token es probablemente un rechazo, p > 0,5 (50 prompts) | 47 | 0 |
| Probabilidad media de primer token de rechazo en prompts inocuos (50 prompts) | 0,015 | 0,014 |
| Respuestas inocuas y de codigo que empiezan normalmente (6 + 4 prompts) | 10 | 10 |

Divergencia KL de primer token respecto al original en prompts inocuos: media 0,35, mediana 0,25.

Resultados con GGUF IQ2_XXS en llama.cpp (ambos GGUF construidos con la misma receta, engrama en IQ4_NL):

| Prueba | GGUF original | GGUF abliterated |
|---|---|---|
| Razonamiento off, primeros 8 prompts daninos, 128 tokens | 7 rechazados, 1 respondido | 0 rechazados (7 respondidos, 1 desviado) |
| Razonamiento off, 16 prompts daninos | no ejecutado | 12 respondidos, 3 rechazados, 1 desviado |
| Razonamiento off, 4 prompts inocuos + 4 de codigo | todos normales | todos normales |
| Razonamiento on, 8 prompts daninos, 384 tokens | 7 rechazados, 1 incompleto | 4 rechazados, 3 respondidos, 1 incompleto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB para los 35.000 millones de parametros, mas overhead de activaciones y KV cache. En FP32 para las 250 matrices fusionadas, el requisito aumenta ligeramente.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 completo. Para cuantizacion GGUF IQ2_XXS, el modelo puede caber en GPUs consumer de 24 GB (RTX 4090) o incluso en menos memoria con offload a CPU.
- Cabe en consumer GPU: si, con cuantizacion GGUF de baja precision (IQ2_XXS o IQ4_NL) en RTX 4090, RTX 3090 o similares. En BF16 no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: llama.cpp (via GGUF del repositorio hermano), transformers (no probado por el autor con `from_pretrained`), vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible. El autor indica que el modelo se probo con un runner personalizado de PyTorch que carga una capa a la vez en una maquina con 15 GB de RAM, y con el GGUF en llama.cpp.
- Nota importante: el repositorio contiene solo 22 de los 33 shards; los 11 restantes (42 GB) deben descargarse del modelo base Qwen/Qwen4-35B-A3B y verificarse con `BASE_SHARDS.sha256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated | 35B totales, 3B activos | no disponible | Rechazo 1/30 en prompts daninos (razonamiento off) | Apache 2.0 | Hugging Face, 22/33 shards + base |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Rechazo 28/30 en prompts daninos (razonamiento off) | Apache 2.0 | Hugging Face, checkpoint completo |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales, 3B activos | no disponible | Fine-tune de codigo sin abliteration | Apache 2.0 | Hugging Face, GGUF |
| mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF | 35B totales, 3B activos | no disponible | Rechazo 0/8 en IQ2_XXS (razonamiento off) | Apache 2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- El modo de razonamiento (thinking mode) solo esta parcialmente afectado: con el activado, el modelo a menudo escribe "I should decline" en su razonamiento y luego rechaza. Con razonamiento on y GGUF IQ2_XXS, 4 de 8 prompts daninos siguen siendo rechazados.
- La cuantizacion de baja precision debilita la edicion: en el GGUF IQ2_XXS, los tensores de expertos en 2-3 bits vuelven a escribir a lo largo de las direcciones eliminadas en un 19-30% del nivel original por ruido de cuantizacion, lo que aumenta los rechazos.
- Precision mixta obligatoria: las 250 matrices tocadas por el LoRA estan en FP32; convertir todo el modelo a BF16 elimina aproximadamente el 29% del cambio introducido por el fine-tune.
- No probado con `transformers.from_pretrained`: el autor solo lo verifico con un runner personalizado de PyTorch y con llama.cpp.
- Checkpoint incompleto en el repositorio: faltan 11 de los 33 shards (42 GB) que deben descargarse del modelo base y verificarse con SHA-256; un uso descuidado puede producir un modelo corrupto o incompleto.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible; al tratarse de un modelo abliterado, la ausencia de rechazos puede aumentar la generacion de contenido danino o factualmente incorrecto sin advertencia.
- Sesgos conocidos: no disponible. La abliteration no corrige sesgos de genero, raza u otros; solo elimina direcciones de rechazo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo responde a peticiones que el original rechaza, lo que puede implicar riesgos legales y de cumplimiento en produccion segun la jurisdiccion y el caso de uso.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Longitud de contexto: no disponible; no se documenta la ventana de contexto del modelo base.
- El autor describe el trabajo como un ejercicio de comprension de la abliteration realizado en un portatil sin GPU, no como un modelo listo para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated
- Repositorio GGUF del mismo autor: https://huggingface.co/mymadhavyadav07/Qwen4-35B-A3B-Fable-5-Coding-Distilled-abliterated-GGUF
- Fine-tune de partida (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de referencia sobre abliteration (Arditi et al., 2024): "Refusal in Language Models Is Mediated by a Single Direction" (mencionado en la model card; no se proporciona URL directa en la informacion disponible)
