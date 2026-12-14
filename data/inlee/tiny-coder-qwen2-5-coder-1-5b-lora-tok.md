# inlee/tiny-coder-qwen2.5-coder-1.5b-lora-tok

## Resumen

`inlee/tiny-coder-qwen2.5-coder-1.5b-lora-tok` es un adaptador LoRA desarrollado por el usuario inlee sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` (Apache-2.0). Forma parte del curso educativo "LLM 엔지니어링" (ingeniería de LLM) y su propósito es enseñar a construir un agente de código denominado tiny-coder mediante ajuste fino con PEFT. Además de las matrices LoRA, el autor entrenó las filas de embedding de dos tokens especiales de herramienta (`<tool_call>` y `</tool_call>`), de modo que el modelo aprenda a emitir la etiqueta de llamada a herramienta de forma fiable.

El adaptador es deliberadamente pequeño y educativo: se entrenó con 20 trayectorias de respuesta correcta, 3 épocas y 593 segundos en un dispositivo Apple con backend MPS. El autor advierte explícitamente de que no está pensado para corregir bugs en producción, sino como material didáctico para entender el ciclo completo de ajuste de un agente de código. Es relevante ahora porque ilustra una técnica poco habitual: combinar LoRA con el ajuste de embeddings de tokens especiales para reforzar el formato de tool calling en modelos pequeños.

El modelo base tiene 1.500 millones de parámetros, arquitectura transformer densa y ventana de contexto de 32.768 tokens (según la especificación de Qwen2.5-Coder-1.5B-Instruct). El adaptador ocupa 0,1 GB en el repositorio y se distribuye en formato safetensors compatible con la librería `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros entrenables (r=16, α=32 sobre 7 matrices) más las filas de embedding de 2 tokens |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la información proporcionada (el adaptador se entrenó en bfloat16; el modelo base admite cuantización estándar de Qwen2.5, pero no se detalla) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer denso de 1.500 millones de parámetros especializado en código. El ajuste se realizó con LoRA de rango 16 y α=32, con dropout 0,05, sobre las siete matrices q, k, v, o, gate, up y down. Como innovación destacable, el autor entrenó también las filas de embedding correspondientes a los tokens `<tool_call>` y `</tool_call>`, lo que explica el salto medido en la probabilidad de emitir la etiqueta de llamada a herramienta tras la frase "실패하는 테스트부터 확인합니다." (probabilidad de 0,000 antes del ajuste a 0,998 con el adaptador).

El entrenamiento usó AdamW con learning rate 0,0002, weight decay 0, calentamiento del 10 % seguido de decaimiento coseno, batch de tamaño 1, recorte de gradiente de 1,0, 3 épocas y semilla 0. Los datos consisten en 20 trayectorias de respuesta correcta (`data/trajectories.jsonl`) procedentes del dataset `inlee/tiny-coder-course`; la pérdida se calculó únicamente sobre los turnos del asistente, con 6.204 tokens de 30.930 totales. El entrenamiento se ejecutó en un dispositivo Apple con backend MPS en 593 segundos, en bfloat16. La decodificación en evaluación es voraz (`do_sample=False`) con un máximo de 256 tokens por respuesta.

## Capacidades

- Generación de código y llamadas a herramientas mediante el formato `<tool_call>` / `</tool_call>` reforzado en el adaptador.
- Razonamiento de agente en varios pasos: el modelo puede decidir cuándo invocar `run_tests` u otras herramientas dentro de un bucle de resolución de bugs.
- Soporte de tool calling / function calling, reforzado específicamente con el ajuste de embeddings de los tokens especiales.
- Capacidades multilingües limitadas a coreano e inglés.
- Especialización en tareas de corrección de código (HumanEvalFix) en dos modalidades: corrección directa y corrección guiada por agente.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Docencia de ingeniería de LLM: el adaptador sirve como ejemplo reproducible del ciclo completo de ajuste LoRA con refuerzo de tokens especiales, usando el dataset `inlee/tiny-coder-course` y el script `run_eval.py`.
- Experimentos de tool calling en modelos pequeños: permite estudiar cómo el ajuste de filas de embedding afecta la fiabilidad del formato de llamada a herramienta, comparando 0,000 frente a 0,998 de probabilidad de emisión de la etiqueta.
- Corrección automática de bugs en Python con enfoque de agente: el modelo puede encadenar la lectura del código, la propuesta de parche y la ejecución de pruebas, con una tasa de 29/164 en HumanEvalFix en modo agente.
- Corrección directa de código: sin bucle de agente, alcanza 48/164 en HumanEvalFix Python, frente a 35/164 del modelo base sin adaptador.
- Evaluación comparativa de adaptadores: útil como referencia para medir el efecto de un LoRA pequeño sobre un modelo de 1,5B en tareas de código.
- Prototipado educativo de agentes de código en entornos con recursos limitados: el adaptador pesa 0,1 GB y puede cargarse junto al modelo base en una GPU de consumo o incluso en Apple Silicon con MPS.

## Benchmarks y rendimiento

| Benchmark | Modelo base sin adaptador | Con adaptador |
|---|---|---|
| HumanEvalFix Python, corrección directa (164 problemas) | 35/164 | 48/164 |
| HumanEvalFix Python, modo agente (164 problemas) | 0/164 | 29/164 |
| tiny-coder, 8 problemas (prompt v0, parser v2, Mac) | No disponible | 0/8; 8 llamadas a `run_tests`; de 58 llamadas, 52 con etiqueta, 0 con bloque de código y 6 sin llamada |
| Probabilidad de emitir `<tool_call>` tras "실패하는 테스트부터 확인합니다.\n" | 0,000 | 0,998 |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en bfloat16 ocupa aproximadamente 3 GB de pesos; con cuantización de 4 bits bajaría a menos de 1 GB, aunque no se documenta cuantización en la ficha.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: el adaptador se carga con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un LoRA estándar sobre Qwen2.5-Coder podría fusionarse con el modelo base para usar esos motores.
- Latencia y throughput: no disponibles; el autor solo reporta un tiempo de entrenamiento de 593 segundos en MPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `inlee/tiny-coder-qwen2.5-coder-1.5b-lora-tok` | 1,5B (base) + LoRA | 32.768 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) | Adaptador educativo con refuerzo de tokens de tool calling |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` | 1,5B | 32.768 | Apache-2.0 | Hugging Face | Modelo base sin adaptador; 35/164 en HumanEvalFix directo y 0/164 en modo agente |
| `Qwen/Qwen2.5-Coder-7B-Instruct` | 7B | 32.768 | Apache-2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia; no se dispone de métricas comparativas en la información proporcionada |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, salvo los del modelo base sin adaptador.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es educativo y que no está destinado a la corrección real de bugs en producción.
- El rendimiento en la tarea tiny-coder es 0/8 aciertos, con 52 de 58 llamadas emitiendo la etiqueta `<tool_call>` y ninguna generando bloque de código, lo que indica que el modelo aprende el formato pero no resuelve la tarea.
- Riesgo de alucinación en la generación de parches de código: al ser un modelo de 1,5B ajustado con solo 20 trayectorias, la generalización es muy limitada.
- Sesgos conocidos: no documentados, pero el entrenamiento con 20 trayectorias en coreano e inglés puede sesgar el estilo de las respuestas hacia esos idiomas y formatos.
- Limitaciones de idioma: solo coreano e inglés; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja su uso en producción por su carácter educativo.
- El adaptador requiere cargar primero el modelo base Qwen2.5-Coder-1.5B-Instruct; no es un modelo autónomo.
- No se documenta compatibilidad con motores de inferencia de alto rendimiento ni cuantizaciones específicas del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/inlee/tiny-coder-qwen2.5-coder-1.5b-lora-tok
- Dataset del curso: https://huggingface.co/datasets/inlee/tiny-coder-course
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
