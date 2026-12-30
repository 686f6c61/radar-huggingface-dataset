# GrayArea-Labs/Gray-Coder-One-14B-LoRA

## Resumen

Gray Coder One (14B, LoRA) es un adaptador LoRA de tipo PEFT para Qwen2.5-Coder-14B-Instruct desarrollado por Gray Area Labs. Su propósito es especializar el modelo base en la generación de código Python para Qiskit 2.x, la biblioteca de IBM para programación de circuitos cuánticos. El adaptador actualiza las capacidades del modelo base, entrenado originalmente sobre una versión anterior de Qiskit, para que produzca código compatible con las APIs actuales (evaluadas sobre Qiskit 2.4.2).

El adaptador tiene un tamaño de repositorio de 0,6 GB, lo que corresponde a los pesos LoRA en safetensors, y se distribuye bajo licencia Apache-2.0, la misma que el modelo base. Se entrenó con aproximadamente 2,4 millones de tokens y unas 6 horas de GPU en dos RTX A6000. Su relevancia radica en que ofrece un rendimiento en Qiskit HumanEval superior al de los modelos especializados publicados por IBM con el mismo modelo base (127 tareas resueltas frente a 102) y comparable al modelo de 24B de IBM (125), con un coste de inferencia menor.

El modelo está orientado a generación de texto conversacional, con soporte de tool calling y plantilla de chat heredados del modelo base, y está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-14B-Instruct |
| Parametros totales | 14B (modelo base); pesos LoRA del adaptador en repo de 0,6 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

Gray Coder One es un adaptador LoRA (rank 64, alpha 128) aplicado sobre todas las proyecciones de atención y MLP de Qwen2.5-Coder-14B-Instruct. El entrenamiento se realizó en dos etapas: primero un ajuste supervisado (SFT) con LoRA sobre el modelo Instruct; después, una ronda de rejection-sampling fine-tuning en la que el modelo de la etapa 1 respondió 16 veces a cada problema de entrenamiento y solo se conservaron las respuestas que pasaron tests ejecutables en un sandbox sin red y una comprobación estática del uso de la API de Qiskit. A partir de esas respuestas se entrenó un adaptador nuevo desde el modelo Instruct; el adaptador publicado es el checkpoint 100 de esa ejecución (semilla 44).

Los datos de entrenamiento combinan datos de GrayDiscovery, datos sintéticos y datos online, no publicados. Se aplicó un filtro de solapamiento contra Qiskit HumanEval y suites internas, descartando ejemplos marcados. El coste fue de aproximadamente 2,4 millones de tokens de entrenamiento y unas 6 horas de GPU en 2× RTX A6000, incluyendo el muestreo. No se menciona RLHF ni DPO; la innovación técnica principal es el bucle de self-training verificado por ejecución para alinear el modelo con Qiskit 2.x.

## Capacidades

- Generación de código Python para Qiskit 2.x: construcción de circuitos, simuladores, primitivas (Sampler, Estimator) y uso de APIs actuales.
- Generación de texto conversacional y resolución de problemas de programación en Python general.
- Soporte de tool calling / function calling y plantilla de chat heredados de Qwen2.5-Coder-14B-Instruct.
- Capacidad de seguimiento de instrucciones y conversaciones multi-turno mediante la plantilla de chat del modelo base.
- Razonamiento sobre código y matemáticas básicas asociadas a la programación de circuitos cuánticos.
- Capacidad multilingüe limitada al inglés según la model card.
- Compatibilidad con el soporte LoRA de vLLM (requiere `--enable-lora --max-lora-rank 64`).

## Casos de uso

- Generación de circuitos cuánticos en producción: un pipeline puede pedir al modelo que escriba circuitos Qiskit 2.x completos y autónomos a partir de una especificación; el adaptador está entrenado para emitir código con imports incluidos y APIs vigentes, reduciendo el fallo por APIs obsoletas.
- Asistente de desarrollo en notebooks cuánticos: integrado en un entorno interactivo, genera y refina código de Qiskit para simulación con Sampler o Estimator y devuelve fragmentos autocontenidos listos para ejecutar.
- Automatización de benchmarks de código cuántico: usar el modelo para generar soluciones a tareas de evaluación tipo Qiskit HumanEval y medir pass@k, aprovechando su buen rendimiento en tareas normales y difíciles.
- Migración de código heredado de Qiskit 1.x/2.0 a 2.4: el adaptador puede reescribir fragmentos que usan APIs antiguas hacia las equivalentes actuales, con revisión humana posterior.
- Educación e investigación: generar ejemplos didácticos de circuitos (GHZ, teleportación, QAOA) con explicaciones y código ejecutable en sandbox.
- Integración en pipelines de CI/CD: validar código cuántico generado ejecutándolo en un sandbox sin red con Qiskit 2.4.2, usando el adaptador para proponer candidatos antes de los tests.
- Prototipado rápido de algoritmos cuánticos: obtener una implementación base de un algoritmo a partir de una descripción y refinarla con el bucle de chat del modelo base.

## Benchmarks y rendimiento

Resultados en Qiskit HumanEval (265 tareas: 134 normales y 131 difíciles), evaluados con GrayBench en sandbox sin red y Qiskit 2.4.2, decodificación greedy (máx. 1.536 tokens nuevos, repetición penalty 1.05):

| Modelo | Normal /134 | Hard /131 | Total /265 |
|---|---:|---:|---:|
| Qwen2.5-Coder-14B-Instruct (base) | 58 | 24 | 82 |
| IBM Qwen2.5-Coder-14B-Qiskit | 64 | 38 | 102 |
| IBM Mistral-Small-3.2-24B-Qiskit | 76 | 49 | 125 |
| Gray Coder One (este adaptador) | 77 | 50 | 127 |

Otros datos reportados:

| Metrica | Gray Coder One | Base Qwen2.5-Coder-14B-Instruct |
|---|---:|---:|
| HumanEval+ | 86,0 | 87,2 |
| MBPP+ | 74,3 | 73,5 |

- Frente a IBM Qwen2.5-Coder-14B-Qiskit: +25 tareas (IC 95% agrupado por familia: +3,4 a +15,7 puntos porcentuales; p = 0,005; p de Holm ajustado = 0,010).
- Frente a IBM Mistral-Small-3.2-24B-Qiskit: +2 tareas, sin diferencia significativa (p = 0,92).
- Media de tres semillas de entrenamiento: 124,3 tareas; cada semilla superó al modelo de 14B de IBM.
- Subconjunto de 183 tareas fuera de familias con tests débiles: 86 frente a 76 de IBM 14B, no significativo (p = 0,18).

Estos resultados provienen del harness propio del autor y no son comparables con números de otras model cards; los modelos de IBM se orientan a Qiskit 2.0 y 2.1.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en bf16 ocupa alrededor de 0,6 GB; el modelo base de 14B en bf16 requiere aproximadamente 28 GB de VRAM, en int8 en torno a 14-16 GB y en int4 en torno a 8-10 GB (estimación orientativa según el tamaño del modelo base; no figura en la model card).
- GPU recomendadas: 2× RTX A6000 (configuración usada para entrenamiento); para inferencia en bf16, A100 40/80 GB, H100, L40S o RTX A6000.
- Consumo: cabe en GPU de consumo en cuantizaciones int4/int8 (por ejemplo RTX 4090 de 24 GB en bf16 con margen justo o en cuantización inferior); no se han publicado cifras específicas.
- Despliegue: transformers + PEFT (con opción de `merge_and_unload()`), vLLM con soporte LoRA (`--enable-lora --max-lora-rank 64`); no se mencionan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Qiskit HumanEval /265 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gray Coder One (LoRA) | 14B base + adaptador | No disponible | 127 | Apache-2.0 | Hugging Face (adaptador) |
| IBM Qwen2.5-Coder-14B-Qiskit | 14B | No disponible | 102 | No disponible en la informacion | Hugging Face |
| IBM Mistral-Small-3.2-24B-Qiskit | 24B | No disponible | 125 | No disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-14B-Instruct | 14B | No disponible en la informacion | 82 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Evaluado principalmente en Qiskit HumanEval; no se han medido resultados en otros benchmarks de programación cuántica.
- Las cifras principales son pass@1 con decodificación greedy y una sola muestra por tarea.
- La semilla publicada se eligió tras ver las puntuaciones de las tres semillas, por lo que los resultados esperables se acercan a la media de 124,3 tareas.
- Algunas tareas de Qiskit HumanEval tienen tests que aceptan respuestas incorrectas; en el subconjunto de 183 tareas fuera de esas familias la ventaja sobre IBM 14B no es significativa (p = 0,18).
- El código generado puede invocar APIs que hayan cambiado o ser ejecutable pero incorrecto; se recomienda revisión y pruebas antes de ejecutarlo, especialmente en hardware cuántico real o servicios de pago.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad; el filtro de solapamiento contra benchmarks no está disponible para auditoría externa.
- Etiquetado solo en inglés; capacidades multilingües no evaluadas.
- No se evaluó el riesgo de uso indebido.
- Número reducido de descargas y likes (0 en el momento de la consulta) y fecha de publicación reciente (29 de diciembre de 2026): poca validación externa disponible.
- Licencia Apache-2.0, compatible con uso comercial tanto del adaptador como del modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/GrayArea-Labs/Gray-Coder-One-14B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Modelo de IBM con el mismo base: https://huggingface.co/Qiskit/Qwen2.5-Coder-14B-Qiskit
- Organización Gray Area Labs (GitHub): https://github.com/GrayArea-Labs
- Harness de evaluación GrayBench: https://github.com/GrayArea-Labs/GrayBench
- Cita: Greene, Wyatt (2026), "Gray Coder One: Updating a 14B Code Model to Current Qiskit with Execution-Verified Self-Training", Gray Area Labs; paper en preparación.
