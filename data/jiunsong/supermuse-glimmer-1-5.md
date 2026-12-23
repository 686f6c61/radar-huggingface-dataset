# Jiunsong/SuperMuse-Glimmer-1.5

## Resumen

SuperMuse-Glimmer-1.5 es un ajuste fino multimodal (image-text-to-text) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario Jiunsong. Se trata de un experimento de post-entrenamiento en inglés orientado a resolución de problemas generales, código Python, transformaciones de datos y uso de herramientas (tool use), realizado íntegramente en una única NVIDIA DGX Spark. El modelo conserva la arquitectura y el tokenizador del padre y no requiere adaptadores LoRA en tiempo de inferencia, ya que los adaptadores se fusionaron en los pesos BF16.

El checkpoint tiene 29.776.626.688 parámetros (aproximadamente 30B), se distribuye en 12 shards de safetensors en BF16 (75 GB de repositorio) y mantiene la pila de visión y el proyector del modelo original. La etiqueta "Uncensored" del nombre es solo una denominación de publicación: el autor indica explícitamente que no cambió los pesos ni evaluó el comportamiento de rechazo, y que el entrenamiento no se dirigió a eliminar negativas.

Su relevancia radica en que documenta de forma inusualmente transparente un proceso completo de SFT con LoRA de rango 16 seguido de RL con policy gradient relativo a grupo, con métricas de desarrollo y comparativas frente al modelo padre. Es un checkpoint experimental, no una mejora general demostrada: en la prueba de elección restringida empató con el padre (285/320) y en generación real obtuvo 143/159 frente a 145/159 del padre, con las dos pérdidas debidas a respuestas truncadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia muse_glimmer; detalles internos no disponibles |
| Parámetros totales | 29.776.626.688 (~30B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors); GGUF (builds publicados, incluido Q4_K_M con 262 matrices Q8_0 retenidas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (12 shards BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del padre Muse-Glimmer-1.5-30B, incluyendo el decodificador de texto, la torre de visión y el proyector multimodal. El checkpoint fusionado contiene 1.436 tensores esperados, verificados en estructura y formas con Transformers 5.27.1 y PyTorch 2.14.0+cu132; tras la fusión, 40 de esos tensores cambiaron, todos en el decodificador de texto, y los 1.396 restantes coinciden con el padre. La inferencia requiere un motor compatible con la codificación de posición de visión de Glimmer 1.5.

El entrenamiento consta de dos fases. La SFT ejecutó 147 pasos de AdamW sobre 1.260 prompts distintos con LoRA de rango 16 (alpha 32) aplicado a las proyecciones Q, V, O, MLP up y down de las capas de texto 44 a 51; embeddings, cabeza de salida, normalizaciones y pila de visión permanecieron congelados. La tasa de aprendizaje máxima fue 0,00006 con warmup de diez pasos y decaimiento coseno, con pérdida supervisada promediada por ejemplo sobre tokens de respuesta y EOT, incluyendo marcado de herramientas. Los datos incluyeron 256 soluciones de entrenamiento de GSM8K con cálculos reformateados, 87 ejemplos de MBPP sanitizado con pruebas de referencia, 419 ejemplos de BIG-bench en diez tareas y 498 ejemplos procedimentales de instrucción, salida de código, herramientas y datos.

La fase de RL usó policy gradient relativo a grupo desde el checkpoint SFT: seis continuaciones cortas muestreadas del vocabulario completo a temperatura 1,22 condicionadas en la cabecera de respuesta final, sobre 480 prompts de razonamiento numérico, trazado de código, lógica y operaciones de tabla (320 pedían dos enteros). La recompensa favorecía respuestas exactas con crédito parcial por campo y formato; el límite de generación fue de ocho tokens, por lo que no se entrenan trazas de razonamiento largas. Se actualizó con AdamW a 0,000006, lotes de 12 prompts, weight decay 0,005 y clipping de norma de gradiente en 0,25; 337 grupos con variación de recompensa contribuyeron a 40 actualizaciones. El checkpoint publicado usa solo las primeras 20 actualizaciones de RL (240 prompts, 1.440 respuestas muestreadas, 181 grupos informativos). En total hay 10.452.992 parámetros entrenables y semillas 1515 (SFT) y 1516 (RL).

## Capacidades

- Generación de texto en inglés con modo de razonamiento heredado del padre y ajustes por defecto sin cambios.
- Razonamiento numérico y problemas cortos de matemáticas (GSM8K en entrenamiento).
- Generación y trazado de código Python (MBPP sanitizado en entrenamiento, tareas de code tracing en RL).
- Transformaciones de datos y operaciones de tabla.
- Tool calling y marcado de herramientas (el marcado se incluye en la pérdida supervisada).
- Salida estructurada en JSON.
- Capacidades multimodales de imagen a texto mediante la torre de visión y el proyector heredados; las pruebas de imagen del autor usan el proyector GGUF en llama.cpp.
- Razonamiento multi-paso limitado: el RL solo entrena continuaciones de hasta ocho tokens, no cadenas largas.
- Multilingüe: no disponible; el modelo está etiquetado solo para inglés.

## Casos de uso

- Resolución de problemas matemáticos de nivel escolar: el modelo fue ajustado con soluciones de GSM8K reformateadas y RL sobre razonamiento numérico, por lo que es adecuado para generar respuestas con cálculo intermedio en inglés.
- Asistente de programación Python: los 87 ejemplos de MBPP con pruebas de referencia y las tareas de trazado de código lo hacen útil para generar funciones pequeñas y explicar la ejecución paso a paso.
- Salida estructurada para integración con APIs: el ajuste específico en JSON (28/28 en desarrollo frente a 6/28 del padre) lo hace adecuado para extraer campos y devolver objetos JSON en pipelines automatizados.
- Orquestación de herramientas: el marcado de herramientas pasó de 0/8 en el padre a 8/8 en desarrollo, lo que permite integrarlo en flujos de function calling con un parser de marcado.
- Transformación de tablas y datos: las operaciones de tabla del conjunto de RL lo orientan a tareas de limpieza, agregación y reformateo de registros.
- Clasificación y respuesta de opción múltiple en inglés: en MMLU y ARC-C mantiene el rendimiento del padre (54/64 y 48/48 en desarrollo), suficiente para tareas de conocimiento general con elección restringida.
- Análisis de imágenes con preguntas en inglés: al conservar la torre de visión y el proyector del padre, puede describir y responder preguntas sobre imágenes usando llama.cpp con el proyector GGUF.

## Benchmarks y rendimiento

Comparativa de desarrollo publicada por el autor (puntuaciones sobre el máximo de cada conjunto):

| Candidato | MMLU /64 | ARC-C /48 | Problemas cortos /96 | JSON /28 | Marcado de herramientas /8 | Compuesto |
|---|---:|---:|---:|---:|---:|---:|
| base | 55 | 48 | 34 | 6 | 0 | 0.72416 |
| half | 54 | 48 | 32 | 28 | 6 | 0.74891 |
| sft | 54 | 48 | 37 | 28 | 8 | 0.76505 |
| rl1 | 54 | 48 | 38 | 28 | 8 | 0.76838 |
| rl2 | 54 | 48 | 37 | 28 | 8 | 0.76536 |
| route8 | 54 | 48 | 37 | 28 | 8 | 0.76527 |
| route17 | 54 | 48 | 36 | 28 | 8 | 0.76204 |

El compuesto de desarrollo usa 244 prompts con pesos MMLU 32 %, ARC 23 %, problemas cortos 30 % y el promedio de exp(-NLL medio de respuesta) para JSON y herramientas 15 %. En la prueba de elección restringida el modelo empató con el padre en 285/320. En generación real con los límites indicados, el padre superó 145/159 y el BF16 ajustado 143/159, ambas pérdidas por respuestas truncadas; en el conjunto compartido menor, las cuatro variantes pasaron los mismos 33/35 ítems.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB en BF16 para los 29,8B parámetros más el proyector de visión; las builds GGUF Q4_K_M reducen el requisito a un rango no especificado por el autor, pero compatible con GPU de consumo de 24 GB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA DGX Spark; para inferencia BF16 se necesitan GPU de 80 GB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: cabe en RTX 4090 (24 GB) usando GGUF cuantizado; no cabe en BF16.
- Opciones de despliegue: Transformers 5.27.1 o superior con soporte de codificación de posición de visión de Glimmer 1.5; llama.cpp con el proyector GGUF para pruebas de imagen; builds GGUF publicadas por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5 | ~30B | no disponible | Apache 2.0 | Hugging Face (BF16 y GGUF) | Ajuste experimental sobre Muse-Glimmer 1.5 30B |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | no disponible | no disponible | Hugging Face | Modelo padre; mejor en generación real (145/159 frente a 143/159) |
| Muse-Glimmer 1.5 30B (checkpoint SFT sin RL) | ~30B | no disponible | Apache 2.0 | Hugging Face (variante del mismo autor) | Compuesto 0.76505 frente a 0.76838 de rl1 |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: el autor indica que no es una mejora general demostrada y que el compuesto de desarrollo mejoró mientras la prueba de elección restringida empató con el padre.
- Sesgos conocidos: no disponibles; el modelo solo está etiquetado en inglés y no se documenta evaluación de sesgos.
- Riesgo de alucinación: no evaluado específicamente; el RL solo premia respuestas exactas en conjuntos cerrados y no mide calibración.
- Limitaciones de contexto e idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en la información proporcionada, lo que conviene verificar antes de producción.
- La etiqueta "Uncensored" no implica eliminación verificada de rechazos ni cambios de pesos; el comportamiento de rechazo no se evaluó.
- El RL entrena continuaciones de hasta ocho tokens, por lo que no se garantiza calidad en cadenas de razonamiento largas.
- Requiere un motor compatible con la codificación de posición de visión de Glimmer 1.5; motores desactualizados pueden producir resultados incorrectos en imagen.
- Los conjuntos de entrenamiento, RL, desarrollo y prueba comparten plantillas y operaciones similares; la comprobación de duplicados solo verifica coincidencias exactas de 2.476 cadenas normalizadas.
- En generación real el ajuste fue ligeramente inferior al padre (143/159 frente a 145/159), con pérdidas por truncamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5
- Builds GGUF: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Notas de compatibilidad del padre: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/GETTING_STARTED.md
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP sanitizado: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset BIG-bench: https://huggingface.co/datasets/tasksource/bigbench
