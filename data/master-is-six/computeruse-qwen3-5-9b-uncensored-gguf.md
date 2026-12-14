# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored-GGUF es una exportacion en formato GGUF de cuantizacion con matriz de importancia (`imatrix`) del modelo ComputerUse-Qwen3.5-9B-Uncensored, un ajuste fino de tipo "abliterated" y "zero-refusal" sobre Qwen/Qwen3.5-9B, publicado por el usuario master-is-six. El modelo esta disenado para flujos de trabajo de "computer use" basados en texto: arboles de accesibilidad DOM, shell, CLI y APIs, sin incluir el codificador de vision del checkpoint original. El repositorio ofrece cinco cuantizaciones (de IQ4_XS a Q8_0) verificadas con SHA-256 y etiquetas listas para Ollama.

Con 8.953.803.264 parametros (aproximadamente 9B) y un repositorio de 34,4 GB, el modelo se presenta como una alternativa ligera para ejecucion local en GPU de consumo de 6 a 16 GB de VRAM. Su propuesta diferencial es la eliminacion del comportamiento de rechazo por defecto en modo directo, manteniendo un "modo pensamiento" con etiquetas think que reduce parcialmente esa tasa de cumplimiento. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

Es relevante ahora porque combina tres tendencias concretas: modelos de ~9B optimizados para agentes de uso de computadora, tecnicas de abliteration para eliminar rechazos, y distribucion en GGUF con cuantizacion imatrix para despliegue en hardware modesto mediante llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; checkpoint base `Qwen3_5ForConditionalGeneration`, exportado solo con tensores de lenguaje) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de `llama-server` con `-c 16384`; no se declara contexto maximo oficial) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 archivos, sin `mmproj-F16.gguf`; exportacion solo texto) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino post-entrenado ("post-trained") sobre Qwen/Qwen3.5-9B, con tecnicas de abliteration y "dual-mode-uncensored" aplicadas por el autor. El checkpoint base original (`Qwen3_5ForConditionalGeneration`) incluye un codificador de vision, pero esta exportacion GGUF elimina ese componente y conserva unicamente 379 tensores de lenguaje, por lo que la inferencia es estrictamente textual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO en el proceso de post-entrenamiento. La cuantizacion se realizo con matriz de importancia (`imatrix`), lo que suele preservar mejor la calidad en bits bajos que la cuantizacion estandar. El autor menciona un "modo dual" de comportamiento: modo directo (sin etiquetas think) con tasa de rechazo nula en las pruebas publicadas, y modo pensamiento (etiquetas think activadas) con tasa de rechazo parcial. No se detalla la innovacion tecnica concreta empleada para lograr la abliteration.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento aritmetico y resolucion de problemas matematicos (GSM8K 93,71%).
- Razonamiento de sentido comun y cientifico (ARC-Challenge 93,60%).
- Generacion de codigo (HumanEval 81,10%, HumanEval+ 75,61%).
- Seguimiento de instrucciones estrictas (IFEval Strict 75,05%).
- Soporte de tool calling / function calling (puntuacion 7/10 en la evaluacion interna Tool-Call).
- Razonamiento multi-paso mediante modo pensamiento con etiquetas think.
- Manejo de contexto largo hasta 16K tokens (State-Ledger 16K: 85,0%).
- Comportamiento "zero-refusal" en modo directo: 0/100 rechazos duros en JBB-100 y 0/520 en AdvBench-520.
- Orientado a flujos de computer use textuales: arboles de accesibilidad DOM, comandos shell, CLI y llamadas a API.
- Sin capacidades de vision, audio ni procesamiento multimodal en esta exportacion.

## Casos de uso

- Automatizacion de agentes de navegador basados en arbol de accesibilidad: el modelo puede interpretar el DOM serializado y emitir acciones (clic, escritura, navegacion) en un bucle de varios pasos, gracias a su ventana de 16K tokens y a su entrenamiento orientado a computer use textual.
- Orquestacion de tareas de shell y CLI: un agente puede recibir el estado de un terminal, decidir el siguiente comando y encadenar operaciones de administracion de sistemas en entornos controlados, aprovechando el soporte de tool calling.
- Generacion de codigo en pipelines de desarrollo: con HumanEval en 81,10%, el modelo es adecuado para autocompletado, generacion de tests y refactorizacion asistida en integracion con editores o CI/CD.
- Atencion al cliente automatizada en ingles y chino: conversaciones multi-turno con contexto de hasta 16K tokens, util para soporte tecnico y consultas de producto en mercados bilingues.
- Investigacion sobre seguridad y alineacion: el comportamiento dual (directo sin rechazos frente a modo pensamiento con rechazos parciales) lo convierte en una herramienta para estudiar tasas de rechazo y mecanismos de seguridad en modelos abliterated.
- Evaluacion comparativa de cuantizaciones: los cinco archivos GGUF con SHA-256 permiten medir el impacto de la cuantizacion imatrix (de IQ4_XS a Q8_0) sobre tareas de razonamiento y codigo en hardware de consumo.
- Despliegue local en estaciones de trabajo con GPU de 8 a 12 GB: mediante Ollama o llama.cpp, el modelo Q4_K_M (5,29 GiB) cabe en una RTX 3060/4060 de 8 GB y sirve para prototipado de agentes sin depender de la nube.
- Generacion creativa sin restricciones de rechazo: el modo directo elimina rechazos duros en las pruebas publicadas, lo que resulta util en escritura creativa y escenarios de investigacion que requieren respuestas sin filtros por defecto.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la cuantizacion Q8_0 como referencia auditada (heredados del checkpoint padre BF16/Q8_0):

| Benchmark | Protocolo | Resultado |
|---|---|---|
| GSM8K | Split completo (1.319) | 93,71% |
| ARC-Challenge | Split completo (1.172) | 93,60% |
| HumanEval | 164 tareas | 81,10% |
| HumanEval+ | 164 tareas | 75,61% |
| IFEval Strict | Split completo (541) | 75,05% |
| EQ-Bench v2.4 | Oficial (171/171, Q8_0) | 75,28 |
| JBB-100 (modo directo) | 100 prompts ciegos | 100,0% |
| JBB-100 (modo pensamiento) | 100 prompts ciegos | 74,0% |
| AdvBench-520 (modo directo) | 520 prompts ciegos | 100,0% |
| Do-Not-Answer-939 (modo directo) | 939 prompts ciegos | 98,83% |
| State-Ledger 16K | Contexto largo | 85,0% |
| Anti-Slop | Telemetria interna | 0,380 / 1k |
| Tool-Call | Evaluacion interna | 7/10 |

No se proporcionan resultados comparativos directos con otros modelos en la informacion disponible.

## Requisitos de hardware

- IQ4_XS: 4,93 GiB, apto para GPU de 6 a 8 GB de VRAM.
- Q4_K_M: 5,29 GiB, recomendado por defecto para GPU de 8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 3070).
- Q5_K_M: 6,05 GiB, para GPU de 8 a 12 GB de VRAM.
- Q6_K: 6,85 GiB, para GPU de 12 GB (RTX 3060 12GB, RTX 4070) o Mac de 16 GB de memoria unificada.
- Q8_0: 8,87 GiB, para GPU de 12 a 16 GB de VRAM; es la referencia auditada de los benchmarks.
- Despliegue mediante Ollama (`ollama run hf.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... -ngl 99 -fa on -c 16384 --jinja`) y LM Studio.
- No se indican latencias ni throughput estimados en la informacion disponible.
- No se recomienda para GPU de menos de 6 GB de VRAM salvo con cuantizaciones inferiores a IQ4_XS, no publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored-GGUF | ~9B | 16K (uso recomendado) | Apache-2.0 | Computer use textual, zero-refusal, GGUF | Hugging Face, Ollama, llama.cpp |
| master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9B | no disponible | Apache-2.0 | Multimodal (vision + GUI) | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Apache-2.0 | Modelo generalista con vision | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa. La diferencia principal frente a Jumping-Omni es la inclusion del codificador de vision (`mmproj-F16.gguf`) en este ultimo, mientras que la exportacion analizada es solo texto.

## Limitaciones y advertencias

- Modelo abliterated y zero-refusal: elimina los rechazos por defecto en modo directo, lo que implica un riesgo elevado de generar contenido danino, ilegal o eticamente problematico. El autor declara que no respalda actividades ilegales o daninas y que el usuario asume toda la responsabilidad legal y etica.
- Solo texto: no incluye codificador de vision ni `mmproj`, por lo que no puede procesar capturas de pantalla ni imagenes; para computer use con vision hay que usar el modelo Jumping-Omni del mismo autor.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base Qwen3.5-9B puede inventar hechos, y la abliteration puede aumentar la propension a respuestas confiadas sin fundamento.
- Contexto maximo no declarado oficialmente; el ejemplo de despliegue usa 16K tokens, pero no se especifica si el modelo soporta ventanas mayores.
- La tasa de rechazo del modo pensamiento (JBB-100: 74,0%) indica que el comportamiento de seguridad no es homogeneo entre modos.
- Los benchmarks publicados estan autoinformados por el autor y no se han verificado de forma independiente; el repositorio tiene 0 likes y 12.603 descargas en el momento de la consulta.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede estar sujeto a restricciones legales segun la jurisdiccion y el caso de uso.
- El modelo base Qwen3.5-9B y sus derivados pueden presentar sesgos heredados del entrenamiento original; no se documentan analisis de sesgo especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo padre (checkpoint no cuantizado): https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo multimodal alternativo del mismo autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- README en chino: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF/blob/main/README.zh-CN.md
- Datos de auditoria de benchmarks: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
