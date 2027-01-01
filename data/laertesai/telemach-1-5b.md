# LaertesAI/Telemach-1.5B

## Resumen
Telemach-1.5B es un modelo de lenguaje especializado en generacion de codigo de 1.500 millones de parametros, desarrollado por LaertesAI. Parte del modelo base Qwen2.5-Coder-1.5B-Instruct y ha sido ajustado mediante tecnicas de post-entrenamiento con retroalimentacion verificable (GRPO/RLVR), es decir, aprendizaje por refuerzo guiado por la ejecucion de pruebas unitarias y compiladores. Su objetivo es actuar como un trabajador local de implementacion rapida dentro de un arnés de agentes (Penelope), reduciendo el uso de tokens en la nube en tareas de construccion de modulos de codigo verificadas.

El modelo mantiene la arquitectura Qwen2 densa de su base y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y cuantizaciones GGUF para su uso en Ollama, LM Studio, llama.cpp y vLLM. Con 2,9 GB en BF16 y aproximadamente 1,0 GB en cuantizacion Q4_K_M, esta disenado para ejecutarse en equipos de consumo, portatiles y GPUs de baja VRAM. Su relevancia actual radica en que supera a su modelo base en todos los conjuntos de evaluacion EvalPlus oficiales, con mejoras de entre +2,4 y +5,3 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q8_0, Q4_K_M); BF16 en safetensors |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Telemach-1.5B es un modelo transformer denso derivado por ajuste fino de Qwen2.5-Coder-1.5B-Instruct. La innovacion principal reside en su post-entrenamiento: el autor emplea GRPO (Group Relative Policy Optimization) junto con RLVR (Reinforcement Learning with Verifiable Rewards), una metodologia en la que las recompensas provienen de retroalimentacion verificable como pruebas unitarias y mensajes del compilador. Este enfoque refuerza la correccion funcional del codigo generado en lugar de optimizar unicamente la similitud superficial con datos de referencia.

El modelo se integra en el arnés de agentes Penelope, escrito en Rust, que descompone tareas de desarrollo en unidades de codigo enfocadas y comprobables, delegando la implementacion local al modelo y verificando cada salida con pruebas deterministas. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni otros detalles del proceso de ajuste.

## Capacidades
- Generacion de codigo en multiples lenguajes, optimizada para tareas EvalPlus (funciones sinteticas y competitivas).
- Finalizacion automatica de codigo (autocomplete) y ediciones acotadas en entornos IDE.
- Capacidades conversacionales heredadas del modelo base instruct.
- Integracion con arneses de agentes de codigo como Cline, Roo Code, Continue.dev y OpenCode.
- Soporte de despliegue mediante Ollama, LM Studio, llama.cpp y vLLM.
- Generacion de texto general (pipeline text-generation) en ingles y aleman.
- Compatibilidad con endpoints vLLM y text-generation-inference.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Autocompletado de codigo en IDE: el modelo puede actuar como servidor de autocompletado local configurado en Continue.dev con roles de chat, edicion y autocompletado, aprovechando su tamano reducido para latencias bajas en portatiles sin GPU dedicada.
- Implementacion de modulos dentro de un arnés de agentes: Penelope descompone una tarea de desarrollo en slotes de codigo verificables y Telemach 1.5B implementa cada uno localmente, validando con pruebas unitarias antes de integrar el resultado.
- Edicion acotada en agentes de codigo como Cline o Roo Code: el modelo se conecta via Ollama en localhost:11434 para resolver ediciones puntuales por archivo, reduciendo el envio de contexto a servicios en la nube.
- Construccion de modulos con verificacion determinista: en el caso documentado de un DAG de tres modulos (models -> storage -> service), el modelo local cubre 8 de 8 slotes locales con un ahorro del 91,4% de tokens en la nube frente a la solucion monolitica con modelo en la nube.
- Evaluacion comparativa de generacion de codigo en entornos academicos: los resultados EvalPlus publicados permiten reproducir la evaluacion con evalplus.evaluate --backend vllm --greedy en conjuntos HumanEval y MBPP completos.
- Prototipado offline en entornos sin conexion: al distribuirse en GGUF Q4_K_M (~1,0 GB), puede ejecutarse en CPUs o GPUs de baja VRAM para generar funciones y pruebas en entornos con restricciones de conectividad o privacidad.
- Preparacion de bases de codigo con soporte de servidor HTTP local: mediante llama-server con --ctx-size 16384 puede exponerse un endpoint local para integrarse con otros clientes de desarrollo.

## Benchmarks y rendimiento
Los datos siguientes proceden del model-index oficial declarado por el autor (no verificados). Se obtuvieron con evalplus.evaluate --backend vllm --greedy sobre los conjuntos completos HumanEval (164 tareas) y MBPP (378 tareas), en comparacion directa con el modelo base Qwen2.5-Coder-1.5B-Instruct.

| Benchmark | Qwen2.5-Coder-1.5B-Instruct (base) | Telemach 1.5B | Diferencia |
|---|---:|---:|---:|
| HumanEval (164) pass@1 | 70,1% (115/164) | 73,2% (120/164) | +3,1 pts |
| HumanEval+ (164) pass@1 | 65,9% (108/164) | 68,3% (112/164) | +2,4 pts |
| MBPP (378) pass@1 | 68,5% (259/378) | 72,5% (274/378) | +4,0 pts |
| MBPP+ (378) pass@1 | 59,8% (226/378) | 65,1% (246/378) | +5,3 pts |

En la evaluacion de Penelope sobre un DAG de tres modulos, la configuracion hibrida con 8/8 slotes cubiertos localmente por Telemach 1.5B pasa 3/3 con 4.890 tokens en la nube y 2.544 tokens locales, frente a 56.977 tokens en la nube del baseline monolitico, lo que supone un ahorro del 91,4%. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada en BF16: ~2,9 GB de pesos, por lo que cabe en GPUs de consumo con 4 GB o mas.
- VRAM estimada en GGUF Q4_K_M: ~1,0 GB, ejecutable en CPU y en GPUs integradas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 4060, RTX 4090); para entornos de servidor, A100 y H100 son suficientes pero sobredimensionadas para 1,5B.
- Cabe en GPU de consumo: si, en toda la gama de GPUs de consumo recientes, y tambien en CPU para cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (ollama run hf.co/LaertesAI/Telemach-1.5B-GGUF:Q8_0 o Q4_K_M), llama.cpp, LM Studio, vLLM (vllm serve LaertesAI/Telemach-1.5B --dtype bfloat16), text-generation-inference y llama-server con --ctx-size 16384.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
Comparacion con alternativas mencionadas por el autor en la model card; los datos de terceros provienen de la propia model card y no se han verificado de forma independiente.

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Telemach 1.5B | 1,5B denso | no disponible | 68,3% | 65,1% | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B denso | no disponible | 65,9% | 59,8% | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B denso | no disponible | ~63,4% (segun model card) | ~56-58% (segun model card) | Llamma 3.1 Community | Hugging Face |
| Codestral-22B-v0.1 | 22B denso | no disponible | 63,3% (segun model card) | no disponible | Mistral AI Non-Production | Hugging Face |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE | no disponible | 64,6% (segun model card) | no disponible | DeepSeek Model License | Hugging Face |

Las cifras de comparacion con Llama-3.1, Codestral y DeepSeek-V2-Lite provienen de la propia model card del autor y no se han verificado de forma independiente; las de Qwen2.5-Coder-1.5B-Instruct son las declaradas en el mismo documento.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos; al heredar el modelo base Qwen2.5-Coder-1.5B-Instruct, puede reproducir sesgos de sus datos de entrenamiento originales.
- Alucinacion: el modelo puede generar APIs, importaciones o fragmentos de codigo plausibles pero incorrectos; la propia model card recomienda usar verificacion determinista (pruebas unitarias, compilador) en lugar de confiar en la primera salida.
- Alcance limitado: disenado para generacion local rapida e implementacion de funciones o modulos concretos dentro de un arnes con verificacion de pruebas, no como sustituto autonomo de modelos de frontera en refactorizaciones abiertas de varios repositorios.
- Contexto e idioma: no se publica longitud de contexto en la informacion disponible, y los idiomas soportados se limitan a ingles y aleman; el rendimiento en castellano no esta evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen deben respetarse segun sus propios terminos.
- Cifras no verificadas: los benchmarks EvalPlus y las comparativas con terceros estan declarados en el model-index sin marca verified y proceden de evaluaciones ejecutadas por el autor.
- Caveat de produccion: el ahorro del 91,4% de tokens en la nube se obtuvo en un experimento concreto (DAG de tres modulos) con el arnés Penelope; extrapolar ese porcentaje a otros flujos de desarrollo no esta justificado por los datos disponibles.
- No se documentan la longitud de contexto, el tipo y numero de tokens de entrenamiento, ni resultados de evaluciones de robustez o seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/LaertesAI/Telemach-1.5B
- Variante GGUF: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Version 7B: https://huggingface.co/LaertesAI/Telemach-7B
- Repositorio Penelope: https://github.com/LaertesAI/Penelope
- Demo en navegador de Nostos-0.6B-Tool-Calling: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
