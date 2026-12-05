# 0xemkey/smollm2-360m-robotics-dapt

## Resumen

SmolLM2-360M Robotics DAPT es un checkpoint de preentrenamiento continuo con adaptación de dominio (DAPT, Domain-Adaptive Pretraining) derivado de HuggingFaceTB/SmolLM2-360M, publicado por el usuario 0xemkey. El objetivo declarado es especializar un modelo compacto de 361.821.120 parámetros en el dominio de la robótica mediante preentrenamiento continuo sobre corpus del sector, manteniendo la licencia Apache 2.0 del modelo base.

El artefacto es relevante no por su rendimiento absoluto, sino por lo que documenta: la model card preserva explícitamente un resultado negativo. En el benchmark ART v1 (Protocol A, Original ART v1), tanto el modelo base como este checkpoint obtienen un 0,0 % de Pass@1 (0 de 24 tareas), lo que el autor interpreta como el techo de capacidad de un modelo de 360M en tareas de robótica. La validez sintáctica, además, empeora ligeramente tras el DAPT (79,2 % en el base frente a 70,8 % en el checkpoint ajustado).

Se trata, por tanto, de un experimento reproducible más que de un modelo listo para producción. Su interés reside en la trazabilidad metodológica: el autor publica el protocolo de evaluación, el resultado negativo y el harness de ajuste en un repositorio público, lo que permite a otros investigadores contrastar hipótesis sobre el tamaño mínimo viable para adaptación de dominio en robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, según tags; heredada de SmolLM2-360M) |
| Parámetros totales | 361.821.120 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base SmolLM2-360M soporta 8.192 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de la familia Llama, no verificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a SmolLM2-360M, un transformer decoder-only de la familia Llama con 361,8 millones de parámetros. Sobre este modelo base se aplicó un proceso de preentrenamiento continuo con adaptación de dominio (DAPT) orientado a robótica, según indican los tags `dapt`, `robotics` y `continued-pretraining`. No se especifican en la información disponible el número de tokens adicionales, la composición del corpus de robótica, ni si se aplicaron etapas de RLHF, DPO o instrucción supervisada.

La innovación técnica destacable no es arquitectónica sino metodológica: el autor documenta el protocolo de evaluación (Protocol A — Original ART v1) y conserva el resultado negativo en lugar de ocultarlo. Esto convierte al checkpoint en una referencia útil sobre los límites de capacidad de modelos de menos de 400M en tareas de razonamiento robótico, y permite comparar directamente contra el base sin ajustar bajo el mismo protocolo.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base SmolLM2-360M.
- Preentrenamiento continuo sobre dominio de robótica (el alcance exacto de la especialización no está cuantificado en la model card).
- Evaluación en el benchmark ART v1 (Protocol A), con resultado documentado de 0,0 % Pass@1 y 70,8 % de validez sintáctica.
- Compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` (tags de Hugging Face).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre DAPT en modelos compactos: sirve como punto de comparación controlado frente a SmolLM2-360M para medir el efecto del preentrenamiento continuo en dominios técnicos, con protocolo y resultados publicados.
- Reproducción de resultados negativos: permite a otros equipos replicar el experimento ART v1 y verificar el techo de capacidad de modelos de 360M en robótica antes de invertir en modelos mayores.
- Baseline en pipelines de ajuste: útil como referencia inicial en un harness de tuning (el autor enlaza su repositorio `robotics-llm-tuning-harness`) para calibrar expectativas antes de escalar a 1B-7B.
- Docencia y formación: ejemplo realista de cómo se documenta un experimento de adaptación de dominio con resultado adverso y se preserva la trazabilidad.
- Pruebas de infraestructura de despliegue: por su tamaño (0,7 GB en safetensors), es adecuado para validar pipelines de TGI, endpoints compatibles o cuantización en entornos de CI sin coste de GPU significativo.
- Generación de texto genérica de bajo coste: al heredar el base, puede usarse para tareas simples de completado donde no se requiera precisión técnica, aunque sin ventaja demostrada frente al original.

## Benchmarks y rendimiento

| Modelo | ART v1 Pass@1 | Validez sintáctica |
|---|---:|---:|
| HuggingFaceTB/SmolLM2-360M (base) | 0,0 % (0/24) | 79,2 % (19/24) |
| 0xemkey/smollm2-360m-robotics-dapt | 0,0 % (0/24) | 70,8 % (17/24) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7-0,8 GB de pesos, más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB; en 4 bits, alrededor de 0,2 GB (estimaciones a partir del recuento de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; también cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles de Hugging Face; llama.cpp/Ollama no están confirmados pero serían viables por la arquitectura tipo Llama, previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ART v1 Pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| 0xemkey/smollm2-360m-robotics-dapt | 361,8M | No disponible | 0,0 % (0/24) | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M | 361,8M | 8.192 tokens (según el base) | 0,0 % (0/24) | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B (referencia de escala superior) | 1,7B | 8.192 tokens (según el base) | No evaluado en ART v1 en la información disponible | Apache 2.0 | Hugging Face |

La comparación directa más informativa es contra el propio modelo base, ya que comparten arquitectura, tamaño y protocolo de evaluación. Frente a modelos de mayor escala de la misma familia, no hay datos de ART v1 publicados en la información disponible.

## Limitaciones y advertencias

- Resultado negativo documentado: 0,0 % de Pass@1 en ART v1, idéntico al modelo base, lo que indica que el DAPT no aporta capacidad resolutiva medible en este benchmark a 360M.
- Regresión en validez sintáctica: 70,8 % frente al 79,2 % del base, es decir, el ajuste empeora la corrección formal de las salidas en el protocolo evaluado.
- Sesgos conocidos: no documentados en la model card; al heredar de SmolLM2-360M, arrastra los sesgos del corpus original, no auditados aquí.
- Riesgo de alucinación: alto en tareas técnicas, coherente con un modelo de 360M sin ajuste por instrucciones ni RLHF documentado.
- Limitaciones de idioma: no se especifican idiomas soportados; el base SmolLM2 está orientado principalmente al inglés, pero no se confirma para este checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo no está validado para producción.
- Caveat de producción: no debe desplegarse en sistemas robóticos reales sin evaluación adicional; el propio autor lo presenta como artefacto de investigación con resultado negativo preservado.
- Fecha de creación declarada en Hugging Face (2026-12-01): conviene verificar la vigencia y el contexto temporal del artefacto antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xemkey/smollm2-360m-robotics-dapt
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio del harness de tuning: https://github.com/0xemkey/robotics-llm-tuning-harness
