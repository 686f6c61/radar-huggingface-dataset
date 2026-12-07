# Lzvick/Qwen3.5-4B-MLResearch

## Resumen

Qwen3.5-4B-MLResearch es un ajuste fino de Qwen/Qwen3.5-4B, desarrollado por el usuario Lzvick, especializado en ingenieria de investigacion en machine learning y en arquitecturas neuronales de PyTorch. El modelo resuelve tres tareas concretas: implementar bloques arquitectonicos modernos a partir de una especificacion, depurar errores sutiles de tensores, gradientes y causalidad, y vectorizar u optimizar modulos de PyTorch bajo restricciones estrictas de correccion. Se distribuye como pesos fusionados en BF16 listos para usar en transformers y vLLM, junto con los adaptadores LoRA de cada etapa para reproducibilidad completa.

El entrenamiento sigue un pipeline de post-entrenamiento en varias etapas: un SFT de arranque en frio (cold-start) sobre trayectorias verificadas, seguido de RLVR con GRPO multi-turno y DAPO. El modelo base es un transformer de la familia Qwen3.5 con 4.205.751.296 parametros totales segun los safetensors del repositorio, licencia Apache 2.0 e idioma declarado ingles. El repositorio ocupa 8,6 GB.

Su relevancia actual radica en que demuestra una mejora medible y reproducible sobre el modelo base en tareas de ingenieria de arquitecturas no vistas durante el entrenamiento, sin sacrificar rendimiento general: mejora HumanEval-50 y GSM8K-50 en lugar de degradarlos. Ademas, el autor publica una ablacion de cuatro variantes de post-entrenamiento que aisla la contribucion del SFT previo al RLVR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el modelo base admite cuantizacion estandar, pero no se documenta en la model card) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado); adaptadores LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y se especializa mediante post-entrenamiento en tres fases documentadas. La etapa 1 es un SFT de arranque en frio sobre el dataset Lzvick/MLResearch-PyTorch-SFT, compuesto por 219 trayectorias verificadas destiladas de Qwen/Qwen3.5-27B-FP8 que cubren 69 de las 72 tareas de entrenamiento (138 trayectorias de primer turno, 41 de recuperacion multi-turno mediante verificador y 40 de datos generales). La etapa 2 combina RLVR con GRPO multi-turno y DAPO, con una funcion de recompensa endurecida contra el efecto Goodhart.

La innovacion tecnica principal es la sinergia superaditiva entre SFT y RLVR: aplicar la misma receta de RLVR directamente sobre el modelo base, sin el SFT previo, provoca una explosion de entropia (de 0,48 a 1,33), una deriva de KL superior a 10x y una caida de rendimiento hasta el 31,8%, 20,5 puntos por debajo de la variante SFT seguida de RLVR. La variante final mantiene KL inferior a 0,01 y entropia estable en el rango 0,22-0,27. El modelo conserva el modo de razonamiento del base, con etiquetas think, y el entrenamiento penaliza explicitamente el truncamiento del razonamiento.

## Capacidades

- Generacion de codigo Python y PyTorch: implementacion de bloques arquitectonicos (GatedDeltaNet, TopKMoE, MTPFusionBlock, SigmoidGatedAttention, SlidingWindowAttention, RetNetDecay, CrossAttention) a partir de especificaciones.
- Depuracion de codigo: identificacion de errores de tensores, gradientes y causalidad en modulos de PyTorch.
- Optimizacion y vectorizacion de modulos bajo restricciones de correccion funcional.
- Razonamiento multi-turno: recuperacion tras fallo del verificador en hasta tres turnos de interaccion.
- Razonamiento con etiquetas think y presupuesto de tokens disciplinado (eliminacion total del truncamiento de razonamiento en las tareas evaluadas).
- Capacidades generales de codigo y matematicas preservadas y mejoradas: HumanEval-50 al 98,0% y GSM8K-50 al 94,0%.
- Generacion de kernels CUDA en el dominio de KernelBench (compilacion y correccion funcional parcial).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Implementacion de bloques arquitectonicos desde especificacion: el modelo traduce una descripcion textual de un bloque (por ejemplo, atencion con puerta sigmoide o mezcla de expertos TopK) a codigo PyTorch funcional, aprovechando su entrenamiento en familias de arquitectura no vistas.
- Depuracion de errores sutiles en modulos de PyTorch: dado un modulo con un fallo de forma de tensor, gradiente o causalidad, el modelo localiza y corrige el error, tarea en la que rinde al 71,9% de Pass@1 multi-turno en familias no vistas.
- Optimizacion de codigo de investigacion: vectorizacion y reescritura de modulos para mejorar rendimiento manteniendo la correccion, con verificacion automatica en pipelines de integracion continua.
- Generacion de kernels CUDA para aceleracion: con una tasa de compilacion del 83,3% en KernelBench-24 sobre A100, es util como primer paso en flujos de optimizacion de kernels, siempre con validacion posterior.
- Asistente de laboratorio para prototipado rapido: generacion de implementaciones de referencia de nuevas arquitecturas antes de invertir tiempo en desarrollarlas manualmente.
- Evaluacion automatizada de repositorios de investigacion: el modelo puede revisar modulos de PyTorch y proponer correcciones de correccion funcional en pipelines de revision de codigo.
- Generacion de codigo general en produccion: con HumanEval-50 al 98,0%, sirve para tareas de autocompletado y generacion de funciones Python con validacion por tests.

## Benchmarks y rendimiento

Evaluacion final del modelo frente al base (held-out de arquitecturas PyTorch no vistas, k=8, 88 trayectorias, hasta 3 turnos, max_new_tokens=5120, temperatura 0,6, top_p 0,95):

| Benchmark / metrica | Qwen3.5-4B (base) | Qwen3.5-4B-MLResearch | Delta |
|---|---|---|---|
| Held-out Pass@1 (turno 1) | 18,2% | 36,4% | +18,2 pts |
| Held-out Pass@1 (multi-turno, 3 turnos) | 36,4% | 45,5% | +9,1 pts |
| Held-out Pass@4 / Pass@8 (multi-turno) | 64,2% / 72,7% | 68,1% / 72,7% | +3,9 / 0,0 pts |
| Recompensa endurecida | 0,349 | 0,465 | +0,116 |
| TruncatedThinking | 15/88 | 0/88 | -15 |
| HumanEval-50 (greedy) | 94,0% | 98,0% | +4,0 pts |
| GSM8K-50 (greedy) | 86,0% | 94,0% | +8,0 pts |
| KernelBench-24 compilacion (A100) | 12,5% | 83,3% | +70,8 pts |
| KernelBench-24 correctos (A100) | 0,0% | 37,5% | +37,5 pts |
| KernelBench-24 fast_1 (>1,0x) | 0,0% | 25,0% | +25,0 pts |

Desglose por familia de tarea no vista (Pass@1 multi-turno / recompensa endurecida): implementacion 21,9%/0,188 frente a 40,6%/0,400 (+18,8 pts); depuracion 68,8%/0,653 frente a 71,9%/0,709 (+3,1 pts); optimizacion 12,5%/0,158 frente a 16,7%/0,225 (+4,2 pts).

Ablacion de post-entrenamiento (held_out, k=4, 44 trayectorias):

| Variante | Pass@1 (T1) | Pass@1 (MT 3t) | Recompensa | TruncatedThinking | Estabilidad |
|---|---|---|---|---|---|
| Base | 22,7% | 40,9% | 0,382 | 7/44 | — |
| Solo SFT | 22,7% | 43,2% | 0,422 | 5/44 | Estable |
| Solo RLVR | 15,9% | 31,8% | 0,295 | 0/44 | Inestable (KL 0,110; entropia 0,48 a 1,33) |
| SFT + RLVR (este modelo) | 29,5% | 52,3% | 0,522 | 0/44 | Estable (KL < 0,01) |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB solo para pesos (4.205.751.296 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 4,2 GB de pesos; a 4 bits, alrededor de 2,1 GB, aunque la model card no documenta cuantizaciones probadas.
- GPU recomendadas: A100-40GB (usada en la evaluacion de KernelBench), H100 para mayor throughput; cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 y en RTX 3090/4080 en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers y vLLM (declarados en la model card como compatibles plug-and-play); llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-MLResearch | 4,2B | no disponible | Ingenieria de arquitecturas PyTorch, RLVR | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2B (aprox.) | no disponible | Proposito general | Apache 2.0 (segun el modelo derivado) | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos especializados en codigo de investigacion no esta disponible en la informacion proporcionada; la referencia mas directa y documentada es el modelo base, sobre el que se miden todas las mejoras.

## Limitaciones y advertencias

- El modelo esta especializado en un dominio estrecho (PyTorch, arquitecturas neuronales, depuracion y optimizacion); su rendimiento en tareas generales fuera de ese dominio no se ha evaluado de forma exhaustiva.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La mejora en Pass@1 multi-turno tiene un intervalo de confianza del 95% de [-2,3%, +20,5%] y un p de 0,3125 en la prueba exacta por tarea, por lo que no alcanza significacion estadistica estricta; la mejora de primer turno (p=0,0781) es marginal.
- En KernelBench-24, la correccion funcional es del 37,5% y la mediana de speedup sobre kernels correctos es de 1,00x (rango 0,969x-1,002x): el modelo compila kernels pero no los acelera de forma fiable, por lo que requiere validacion y optimizacion posteriores.
- Riesgo de alucinacion en la generacion de codigo: las implementaciones deben pasar tests de correccion antes de usarse en produccion.
- El autor advierte de que parte de la mejora en KernelBench se debe a la adherencia disciplinada al presupuesto de razonamiento (reduccion del truncamiento), no solo a mejor calidad de codigo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.5-4B y del dataset de entrenamiento.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lzvick/Qwen3.5-4B-MLResearch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de SFT: https://huggingface.co/datasets/Lzvick/MLResearch-PyTorch-SFT
- KernelBench: https://huggingface.co/datasets/ScalingIntelligence/KernelBench
- HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
