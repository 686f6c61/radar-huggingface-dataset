# karthik-a/razor-spark-30b

## Resumen

Razor-Spark 30B es un modelo experimental de generacion de texto desarrollado por el usuario independiente karthik-a, publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta tecnica es poco convencional: no es un transformer monolitico, sino una arquitectura de dos niveles que combina un controlador de 3B parametros (Qwen2.5-Coder-3B-Instruct) con ocho "bancos de memoria" MoE de 30B acoplados mediante proyecciones puente entrenables. El controlador procesa la entrada y, en las capas 16 a 30, inyecta representaciones calculadas por los expertos MoE de 30B mediante una puerta residual con tangente hiperbolica.

El modelo se presenta como especializado en generacion de codigo y razonamiento matematico, con un post-entrenamiento en dos etapas: primero SFT sobre datasets de codigo (LeetCode, MBPP, Magicoder, CodeFeedback, GSM8K) y despues RL con GRPO verificado mediante tests unitarios de Python en sandbox. Una caracteristica distintiva es el modo "attachable": el usuario puede activar o desactivar dinamicamente los bancos de memoria de 30B con `model.set_attached(True/False)`, de modo que el modelo funciona como un 3B rapido o como un sistema hibrido mas costoso.

Es relevante ahora por su enfoque de "cirugia en el espacio de pesos" sobre shards de 30B y por su intento de combinar un modelo pequeno con memorias expertas externas, una linea de investigacion activa en eficiencia de inferencia. Sin embargo, el repositorio pesa 407,8 GB mientras que el safetensors declara 9.298.997.248 parametros totales, una discrepancia que conviene tener en cuenta al evaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: controlador transformer Qwen2.5-Coder-3B + 8 bancos MoE de 30B acoplados por puente residual |
| Parametros totales | 9.298.997.248 (segun safetensors); el autor describe bancos de 30B |
| Parametros activos | No disponible (MoE con 1 experto compartido + 31 enrutados top-2 por banco) |
| Longitud de contexto | No disponible (el controlador base Qwen2.5-Coder-3B-Instruct soporta contexto nativo de 32.768 tokens, no confirmado para el conjunto) |
| Tipos de cuantizacion | Int8 en pesos congelados de los expertos 30B (`LoRAInt8Linear`); LoRA en rank 16; no se documentan GGUF ni otras |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards + LoRA de controlador, puente y MoE LoRA en safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido poco habitual. El controlador es Qwen2.5-Coder-3B-Instruct (hidden_size 2048, 36 capas, 16 cabezas Q y 2 KV, rope_theta 1e6, plantilla ChatML) con un LoRA de rango 16 fusionado. En las capas [16, 18, 20, 22, 24, 26, 28, 30] se conectan ocho bancos MoE de 30B (hidden_size 4096, intermediate_size 2048, 1 experto compartido y 31 enrutados con top-2) mapeados desde los shards de 30B. La conexion usa una puerta residual de la forma `x + tanh(alpha) * mem_down(MoE_30B(mem_up(RMSNorm(x))))`, con proyecciones `mem_norm`, `mem_up`, `mem_down` y `mem_alpha` entrenadas conjuntamente.

El post-entrenamiento tiene dos etapas: SFT de codigo y matematicas con cadena de pensamiento (LeetCode, MBPP, Magicoder, CodeFeedback, GSM8K) y despues RL con GRPO verificado por tests unitarios de Python en un sandbox. El autor menciona una "cirugia directa en el espacio de pesos" de los shards de 30B (v17) con diagnosticos espectrales y de router guardados en `weight_space_diagnostics.json`. No se documentan el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo en Python, Java, Go, C++ y JavaScript, con resultados medidos en HumanEvalPack.
- Razonamiento matematico basico (GSM8K) y resolucion de problemas tipo LeetCode.
- Cadena de pensamiento (CoT) en tareas de codigo y matematicas.
- Modo "attachable": activacion y desactivacion dinamica de los bancos de memoria de 30B mediante `set_attached(True/False)`.
- Conversacion multi-turno con plantilla ChatML.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues limitadas a ingles y codigo.

## Casos de uso

- Generacion de funciones y algoritmos en Python: el modelo esta entrenado con LeetCode y MBPP y puede producir funciones con complejidad temporal indicada, como el ejemplo `two_sum` de la model card.
- Traduccion de codigo entre lenguajes (Python a Java, Go o C++): dispone de evaluacion en HumanEvalPack multilingue, aunque el rendimiento en Go y C++ es bajo.
- Asistencia en entornos de desarrollo con restricciones de memoria: en modo detached funciona como un 3B ligero para autocompletado y en modo attached se activa la memoria experta para tareas complejas.
- Experimentacion en investigacion sobre arquitecturas attachable-memory: el codigo y los pesos permiten reproducir el esquema de puente residual y los diagnosticos de router.
- Generacion de tests unitarios y razonamiento paso a paso sobre problemas de programacion, aprovechando el entrenamiento con GRPO verificado por sandbox.
- Prototipado de pipelines de evaluacion de codigo: el `eval_scorecard.json` y `weight_space_diagnostics.json` sirven como referencia para comparar variantes.
- Fine-tuning experimental sobre el controlador: al ser Apache 2.0 y usar LoRA de rango 16, es viable adaptar el controlador a dominios concretos sin tocar los bancos de 30B.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (v17, sobre shards de 30B "curados" y con LoRA fusionado, en tareas estrictamente reservadas):

| Benchmark | Baseline previo | Post-cirugia v17 | Delta |
|---|---:|---:|---:|
| Python (HumanEvalPack, 30 tareas) | 19/30 (63,3 %) | 22/30 (73,3 %) | +10,0 % |
| Java (HumanEvalPack, 30 tareas) | 17/30 (56,7 %) | 19/30 (63,3 %) | +6,6 % |
| Go (HumanEvalPack, 30 tareas) | 6/30 (20,0 %) | 7/30 (23,3 %) | +3,3 % |
| Python MBPP (split test, 50 tareas) | 29/50 (58,0 %) | 30/50 (60,0 %) | +2,0 % |
| C++ (HumanEvalPack, 30 tareas) | 13/30 (43,3 %) | 12/30 (40,0 %) | -3,3 % |
| JavaScript (HumanEvalPack, 30 tareas) | 17/30 (56,7 %) | 13/30 (43,3 %) | -13,4 % |

En una evaluacion anterior (v15, un solo lenguaje) el autor registro OpenAI HumanEval 29/30 (96,7 %) y OpenAI GSM8K 18/30 (60,0 %). Estos resultados no son directamente comparables con los de v17 por usar conjuntos distintos y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 407,8 GB y los expertos estan en Int8, por lo que la carga completa requiere hardware de clase servidor con varias GPU.
- GPU recomendadas: no especificadas por el autor. Por el volumen de pesos, se necesita al menos un nodo multi-GPU (A100 80 GB o H100 80 GB) para el modo attached completo.
- En GPU de consumo: el modo detached (solo controlador Qwen2.5-Coder-3B) cabe en una RTX 4090 o incluso en GPUs de 8-12 GB con cuantizacion, pero el modo attached no cabe en una sola GPU de consumo.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"` es el unico camino documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica su integracion en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Razor-Spark 30B | 9,3B declarados (bancos 30B) | No disponible | Apache 2.0 | Controlador 3B + memorias MoE 30B attachable | Hugging Face, transformers |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Transformer denso de codigo | Hugging Face, ampliamente soportado |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | Apache 2.0 | Transformer denso de codigo | Hugging Face, vLLM, llama.cpp |
| DeepSeek-Coder-V2-Lite | 16B (2,4B activos) | 128.000 tokens | Licencia propia | MoE denso de codigo | Hugging Face, vLLM |

La comparativa es orientativa: los datos de contexto y parametros de Razor-Spark no estan confirmados y sus benchmarks no son directamente equiparables a los de los modelos citados.

## Limitaciones y advertencias

- Discrepancia entre el tamano declarado (9,3B parametros en safetensors) y el repositorio (407,8 GB) y la descripcion de bancos de 30B: conviene verificar la integridad de los pesos antes de usarlo en produccion.
- Resultados de benchmarks autoinformados por el autor, con conjuntos pequenos (30 tareas) y sin verificacion independiente; la diferencia entre v15 (96,7 % en HumanEval) y v17 (73,3 %) sugiere inconsistencia metodologica.
- Rendimiento bajo en Go (23,3 %), C++ (40,0 %) y JavaScript (43,3 %), con retroceso en JavaScript y C++ tras la cirugia.
- Solo soporta ingles y codigo; no se documentan capacidades multilingues naturales.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados.
- Requiere `trust_remote_code=True` y codigo personalizado, con el riesgo de seguridad que implica ejecutar codigo del autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen2.5-Coder-3B-Instruct (tambien Apache 2.0) y de pesos de 30B cuyo origen exacto no se detalla.
- Riesgo de alucinacion en codigo no verificado: los tests unitarios del entrenamiento no garantizan correccion en dominios fuera del dataset.
- Fecha de creacion futura (2026-11-23) en los metadatos, lo que puede indicar manipulacion o error en la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/karthik-a/razor-spark-30b
- Qwen2.5-Coder-3B-Instruct (controlador base): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- HumanEvalPack (bigcode): https://huggingface.co/datasets/bigcode/humanevalpack
- MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
