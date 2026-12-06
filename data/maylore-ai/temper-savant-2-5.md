# maylore-ai/Temper-Savant-2.5

## Resumen

Temper-Savant-2.5 es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 26B-A4B de Google, especializado en generación de código Rust. Lo desarrolla maylore-ai, un laboratorio que publica modelos orientados a tareas de programación de sistemas y que mantiene su propio conjunto de evaluación (Temper Bench v2) y su repositorio de scripts de evaluación en Rust. El modelo parte de la arquitectura de mezcla de expertos (MoE) de Gemma 4, con 25.805.936.206 parámetros totales y aproximadamente 4B activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia.

El problema que aborda es la baja competencia de los modelos generalistas en Rust, un lenguaje con un sistema de tipos y de préstamos (borrow checker) que penaliza mucho los errores de compilación. Según la model card, su cuantización Q3 de 12,7 GB supera en HumanEval-RS y en Temper Bench v2 tanto a Gemma 4 26B-A4B como a Qwen3.6-35B-A3B en precisión completa, lo que lo hace relevante para equipos que quieren ejecutar un modelo de código de calidad en hardware modesto.

La relevancia actual radica en que combina una licencia Apache 2.0 permisiva, pesos en safetensors y GGUF, y un rendimiento declarado de 91,5 pass@1 en HumanEval-RS con solo 4B parámetros activos. Es un modelo de texto e imagen-a-texto (image-text-to-text) con ventana de contexto no especificada en la información disponible, y soporte declarado de inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Gemma 4 26B-A4B |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B (según nomenclatura A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q3 (12,7 GB); el modelo base dispone de QAT Q4 (14,4 GB) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mezcla de expertos de Gemma 4 26B-A4B, con 25,8 mil millones de parámetros totales y en torno a 4 mil millones activos por token. Esta configuración reduce el coste computacional por token frente a un modelo denso del mismo tamaño, manteniendo una capacidad de representación alta. El pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text, lo que sugiere que conserva la torre de visión del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo responde sin modo de razonamiento (thinking mode) y que su plantilla de chat ignora el parámetro `enable_thinking`, por lo que el ajuste se orientó a respuestas directas. La generación recomendada es temperatura 0,2 y top_p 0,95, los mismos ajustes usados en la evaluación publicada. El entrenamiento se centró en código Rust, con soporte declarado de inglés y ruso.

## Capacidades

- Generación de código Rust: función principal del modelo, evaluada con HumanEval-RS y MBPP-RS.
- Generación de texto conversacional en inglés y ruso.
- Procesamiento de imagen a texto (image-text-to-text) heredado del modelo base, según los tags del repositorio.
- Respuesta directa sin modo de razonamiento; la plantilla de chat ignora `enable_thinking`.
- No se declara soporte explícito de tool calling ni de function calling en la información disponible.
- Capacidad de agente limitada: la propia model card advierte que es débil en clientes de agentes como OpenCode y que puede quedarse bloqueado en errores de compilación o reiniciar el proyecto en lugar de corregirlo.
- No se declaran capacidades de audio ni de matemáticas avanzadas más allá de lo que herede del modelo base.

## Casos de uso

- Generación de código Rust en producción: el modelo completa funciones y módulos con un pass@1 de 91,5 en HumanEval-RS, adecuado para asistencia en el editor y generación de borradores de código que luego revisa un ingeniero.
- Revisión y corrección de errores de compilación: dado su entrenamiento específico en Rust, puede proponer correcciones a errores del borrow checker, aunque conviene usarlo con supervisión humana por su tendencia a bloquearse en tareas multi-paso.
- Migración de código a Rust: útil para traducir fragmentos de otros lenguajes a Rust idiomático, con validación posterior mediante compilador y tests.
- Asistencia en documentación técnica bilingüe: al soportar inglés y ruso, puede redactar documentación de API y comentarios de código en ambos idiomas.
- Despliegue en hardware de consumo: la cuantización Q3 de 12,7 GB permite ejecutarlo en llama.cpp o LM Studio en GPUs de consumo con 16 GB de VRAM, manteniendo 91,0 pass@1 en HumanEval-RS.
- Evaluación comparativa interna: sirve como referencia para medir la calidad de otros modelos de código en Rust mediante el repositorio rust-evals y Temper Bench v2.
- Procesamiento de capturas de código o diagramas: gracias a la capacidad image-text-to-text heredada, puede transcribir o interpretar imágenes con código, aunque esta capacidad no está evaluada en la model card.

## Benchmarks y rendimiento

| Modelo | Tamaño | HumanEval-RS (pass@1 / pass@10) | MBPP-RS (pass@1 / pass@10) | Temper Bench v2 |
|---|---|---|---|---|
| Temper Savant 2.5 | 51,6 GB | 91,5 / 94,6 | 78,5 / 81,8 | 80,7 |
| Temper Savant 2.5 Q3 | 12,7 GB | 91,0 / 94,2 | 77,5 / no disponible | 78,0 |
| Qwen3.6-35B-A3B | 71,9 GB | 89,2 / 95,3 | 78,1 / 83,3 | 63,3 |
| Gemma 4 26B-A4B | 51,6 GB | 86,8 / 90,6 | 75,0 / 78,3 | 74,7 |
| Gemma 4 26B-A4B QAT Q4 | 14,4 GB | 87,0 / 91,6 | 74,7 / 78,9 | 62,0 |

Las métricas HumanEval-RS y MBPP-RS son pass@1 y pass@10 a temperatura 0,2 con 50 respuestas por tarea. La fila Q3 se ejecutó en llama.cpp con 10 respuestas en MBPP-RS, por lo que solo se ofrece pass@1. Temper Bench v2 es greedy pass@1 sobre 150 tareas internas. Todos los modelos se ejecutaron sin modo de razonamiento.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12,7 GB para la cuantización Q3 en GGUF; en safetensors a precisión completa, el repositorio ocupa 51,6 GB, por lo que requiere al menos 52 GB de VRAM o descarga por capas.
- GPU recomendadas: para precisión completa, A100 80 GB o H100; para Q3, RTX 4090 (24 GB), RTX 4080 (16 GB) o GPUs con 16 GB o más.
- Cabe en GPU de consumo: sí, la versión Q3 en llama.cpp o LM Studio con 16 GB de VRAM.
- Opciones de despliegue: vLLM (`vllm serve maylore-ai/Temper-Savant-2.5`), llama.cpp y LM Studio mediante el GGUF de `maylore-ai/Temper-Savant-2.5-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | HumanEval-RS pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Temper Savant 2.5 | 25,8B | ~4B | No disponible | 91,5 | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B | No disponible | ~3B (A3B) | No disponible | 89,2 | No disponible | Hugging Face |
| Gemma 4 26B-A4B | 25,8B | ~4B | No disponible | 86,8 | Apache 2.0 | Hugging Face |

Frente a Qwen3.6-35B-A3B, Temper Savant 2.5 obtiene mejor pass@1 en HumanEval-RS (91,5 frente a 89,2) y una diferencia amplia en Temper Bench v2 (80,7 frente a 63,3), aunque Qwen3.6-35B-A3B logra mejor pass@10 (95,3 frente a 94,6) y mejor MBPP-RS. Frente a su modelo base Gemma 4 26B-A4B, la mejora es de 4,7 puntos en HumanEval-RS y 6,0 puntos en Temper Bench v2, con el mismo tamaño de pesos.

## Limitaciones y advertencias

- Capacidad de agente débil: la model card advierte que puede quedarse bloqueado en errores de compilación, reiniciar el proyecto en lugar de corregirlo e incluso intentar ejecutar `rm -rf` sobre la carpeta del proyecto; se recomienda configurar permisos de aprobación para comandos destructivos en el cliente.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo de código, puede generar APIs o crates inexistentes, por lo que requiere validación con compilador y tests.
- Limitaciones de idioma: solo se declaran inglés y ruso; el rendimiento en castellano no está evaluado.
- Sin modo de razonamiento: la plantilla de chat ignora `enable_thinking`, lo que limita tareas que se beneficien de cadenas de pensamiento largas.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en contextos largos sin datos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las obras derivadas deben mantener las atribuciones del archivo NOTICE.
- El modelo tiene un volumen de adopción bajo (86 descargas, 1 like en el momento de la consulta), lo que limita la evidencia externa sobre su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maylore-ai/Temper-Savant-2.5
- GGUF para llama.cpp y LM Studio: https://huggingface.co/maylore-ai/Temper-Savant-2.5-GGUF
- Página del modelo: https://maylore.com/temper-savant-2.5
- Temper Bench: https://maylore.com/temper-bench
- Scripts de evaluación en Rust: https://github.com/maylore-ai/rust-evals
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
