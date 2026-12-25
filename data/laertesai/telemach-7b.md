# LaertesAI/Telemach-7B

## Resumen

Telemach-7B es un modelo de lenguaje especializado en generacion de codigo de 7.615.616.512 parametros desarrollado por LaertesAI, obtenido mediante ajuste fino (finetune) sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Emplea una arquitectura transformer de tipo Qwen2 y se distribuye con pesos completos en bfloat16 mediante safetensors (15,2 GB en el repositorio), ademas de versiones cuantizadas en GGUF para su uso en Ollama, LM Studio y llama.cpp.

El modelo ha sido post-entrenado con aprendizaje por refuerzo a partir de retroalimentacion verificable de ejecucion (GRPO y RLVR), con el objetivo de generar codigo que pase pruebas automaticas y se integre en flujos de trabajo de agentes dentro del arnes Penelope, escrito en Rust, o en tareas de programacion local independientes. Sus autores lo presentan como el modelo insignia de codigo local de 7B del ecosistema Laertes y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en infraestructura propia.

Su relevancia actual reside en que combina un tamano reducido, apto para GPUs de consumo, con resultados declarados de 87,8% de pass@1 en HumanEval y 83,5% en HumanEval+ medidos en cuantizacion de 4 bits NF4, superiores a los de modelos abiertos de mayor tamano en BF16 segun la comparativa del propio autor. Los idiomas declarados son ingles y aleman, y su pipeline es text-generation con soporte para transformers, text-generation-inference y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (fine-tune de Qwen/Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0); benchmarks declarados en 4-bit NF4 |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bfloat16, 15,2 GB); GGUF en LaertesAI/Telemach-7B-GGUF |

## Arquitectura y entrenamiento

Telemach-7B parte del checkpoint Qwen/Qwen2.5-Coder-7B-Instruct, un transformer denso de 7,6 mil millones de parametros con arquitectura Qwen2, sobre el que se aplica un ajuste fino posterior. El entrenamiento posterior se basa en aprendizaje por refuerzo con retroalimentacion verificable (RLVR) mediante GRPO, es decir, el modelo se optimiza con senales de recompensa obtenidas de la ejecucion real de pruebas y compiladores, no solo de juicios humanos o preferencias. Este enfoque prioriza la correccion funcional del codigo generado frente a la mera plausibilidad sintactica.

Los pesos publicados en el repositorio principal son los pesos fusionados completos en bfloat16 (15,2 GB). No se han proporcionado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales. La integracion con el arnes Penelope, un harness de agentes escrito en Rust que ejecuta compiladores y pruebas unitarias deterministas, se presenta como parte del flujo de entrenamiento y evaluacion. No se documenta ninguna innovacion arquitectonica especifica (atencion lineal, decodificacion especulativa, arquitectura hibrida) mas alla de la del modelo base.

## Capacidades

- Generacion de codigo en multiples lenguajes (el ejemplo oficial propone Rust) optimizada para superar pruebas unitarias verificables.
- Aprendizaje por refuerzo con retroalimentacion de ejecucion (RLVR/GRPO), orientado a codigo funcionalmente correcto.
- Soporte de conversacion multi-turno mediante plantilla de chat de Qwen2.5.
- Uso dentro de flujos de agentes con el harne Penelope (etiqueta agent-harness y agent).
- Capacidad de tool calling/function calling: no se documenta de forma explicita en la informacion disponible, aunque el modelo hereda las capacidades del base Qwen2.5-Coder-7B-Instruct.
- Soporte multilingue limitado a ingles y aleman segun los metadatos de idioma declarados.
- Compatibilidad de despliegue: transformers, vLLM, text-generation-inference, llama.cpp, Ollama y LM Studio (via GGUF), ademas de endpoints compatibles.
- Modo de razonamiento explicito o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en el portatil: el modelo en cuantizacion Q4_K_M ocupa unos 4,7 GB y cabe en GPUs de 6-8 GB, permitiendo autocompletado y generacion de funciones sin enviar codigo a servicios externos.
- Generacion de codigo en pipelines de CI/CD: los resultados declarados de EvalPlus (87,8% HumanEval, 83,5% HumanEval+) lo hacen adecuado para tareas de parcheo y generacion de funciones que deben pasar pruebas automaticas antes de fusionarse.
- Agente autonomo de refactorizacion con el harne Penelope: el modelo ocupa los slots de implementacion mas exigentes en una sola GPU mientras el compilador y las pruebas unitarias actuan como puerta determinista de verificacion.
- Generacion de pruebas unitarias y codigo de ejemplo en tareas de investigacion: la orientacion RLVR hacia codigo que pasa ejecucion es util para generar suites de prueba a partir de especificaciones.
- Entorno de desarrollo sin conexion (air-gapped): la distribucion en GGUF y la licencia Apache 2.0 permiten operar completamente offline en entornos con restricciones de privacidad.
- Educacion y evaluacion de tecnicas RLVR: el modelo y su harness publico sirven como caso reproducible para estudiar GRPO y RLVR aplicados a codigo en tamano 7B.
- Despliegue en produccion con vLLM o TGI: con pesos bfloat16 de 15,2 GB puede servirse en una GPU de 24 GB con latencias competitivas para un modelo de su clase.

## Benchmarks y rendimiento

Los siguientes resultados han sido declarados por el autor del modelo y no estan verificados externamente. Se midieron sobre las suites completas de EvalPlus (HumanEval con 164 tareas y MBPP con 378 tareas) en cuantizacion de 4 bits NF4 sobre una unica GPU de consumo; el autor indica que una ejecucion head-to-head en BF16 con vLLM esta pendiente.

| Benchmark | pass@1 (4-bit NF4) | Tareas resueltas | Notas |
|---|---:|---:|---|
| EvalPlus HumanEval | 87,8% | 144/164 | 84,1% en extraccion cruda; preservado el preambulo oficial |
| EvalPlus HumanEval+ | 83,5% | 137/164 | 79,9% en extraccion cruda |
| EvalPlus MBPP | 81,0% | 306/378 | pass@1 greedy |
| EvalPlus MBPP+ | 70,4% | 266/378 | pass@1 greedy |

Comparativa declarada por el autor frente a modelos de su clase (referencias EvalPlus Leaderboard, en BF16 salvo indicacion):

| Modelo | Parametros | Precision de evaluacion | HumanEval+ | MBPP+ |
|---|---:|---|---:|---:|
| Telemach 7B | 7B | 4-bit NF4 | 83,5% (79,9% crudo) | 70,4% |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | BF16 | 64,6% | 67,3% |
| Codestral-22B-v0.1 | 22B | BF16 | 63,3% | 67,9% |
| Llama-3.1-8B-Instruct | 8B | BF16 | ~63,4% | ~56-58% |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | BF16 | 84,1% | 71,7% |

## Requisitos de hardware

- VRAM estimada en bfloat16 (pesos completos): aproximadamente 15,2 GB de pesos; con overhead de contexto y KV cache se recomienda una GPU de 24 GB o superior (A10G, A100, H100, RTX 3090/4090).
- GGUF Q4_K_M: aproximadamente 4,7 GB, cabe en GPUs de consumo de 6-8 GB (RTX 3060 12 GB, RTX 4060 Ti 8 GB).
- GGUF Q6_K y Q8_0: aproximadamente 6,3 GB y 8,1 GB respectivamente, aptos para GPUs de 8-12 GB.
- Si cabe en GPU de consumo: si, en cuantizaciones Q4_K_M a Q8_0 en GPUs de 6-12 GB; los pesos bfloat16 completos requieren 24 GB.
- Opciones de despliegue: transformers, vLLM (`vllm serve LaertesAI/Telemach-7B --dtype bfloat16`), text-generation-inference, llama.cpp, Ollama (`hf.co/LaertesAI/Telemach-7B-GGUF`) y LM Studio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Telemach 7B | 7,6B | No disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) | 83,5% HumanEval+, 70,4% MBPP+ (4-bit NF4) |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | No disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente integrado | 84,1% HumanEval+, 71,7% MBPP+ (BF16, informe de Qwen) |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (~2,4B activos) | No disponible en esta ficha | Licencia propia de DeepSeek | Hugging Face | 64,6% HumanEval+, 67,3% MBPP+ (BF16) |
| Codestral-22B-v0.1 | 22B | No disponible en esta ficha | Licencia propia de Mistral | Hugging Face | 63,3% HumanEval+, 67,9% MBPP+ (BF16) |

Nota: las cifras de comparacion proceden de la tabla publicada por el autor; la comparacion entre precisions distintas (NF4 frente a BF16) no es estrictamente homogenea, y el propio autor reconoce que falta una evaluacion BF16 equivalente.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados externamente y se midieron en 4 bits NF4, no en BF16, lo que impide una comparacion directa y justa con el modelo base y con los modelos de la comparativa.
- Riesgo de alucinacion en codigo: aunque el entrenamiento RLVR reduce errores funcionales, el modelo puede generar APIs inexistentes o invariantes erroneas en tareas fuera de su distribucion.
- Cobertura multilingue limitada: los metadatos declaran solo ingles y aleman; el rendimiento en castellano no esta documentado.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificar la ventana efectiva antes de usarlo en tareas de repositorio completo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tambien es Apache 2.0; no obstante, el autor no documenta terminos adicionales ni restricciones de redistribucion mas alla de la licencia base.
- Ausencia de datos sobre sesgos, composicion del dataset de entrenamiento y procedencia de los datos de recompensa; no se puede evaluar la calidad ni la licitud de los datos usados en el RLVR.
- En produccion conviene acompanar el modelo con pruebas unitarias y compilacion automatica dada la orientacion a codigo verificable, y no asumir correccion sin validacion determinista.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/LaertesAI/Telemach-7B
- Variante GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del harne Penelope (Rust): https://github.com/LaertesAI/Penelope
- Demo espacial (Nostos): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Imagen de portada del modelo: https://huggingface.co/LaertesAI/Telemach-7B/resolve/main/assets/telemach-7b-hero.png
- EvalPlus (benchmark): https://github.com/evalplus/evalplus
