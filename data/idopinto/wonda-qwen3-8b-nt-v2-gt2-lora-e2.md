# idopinto/Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2

## Resumen

Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2 es un adaptador LoRA sobre Qwen/Qwen3-8B desarrollado por Ido Pinto (junto con Yizhak Yisrael Elboher, Haoze Wu, Nina Narodytska y Guy Katz) en el marco del proyecto WONDA, presentado en el articulo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026, arXiv:2603.15510). El modelo esta especializado en una unica tarea: generar invariantes de bucle para programas C instrumentados, que ayuden al verificador simbolico UAutomizer a demostrar propiedades de asercion de forma mas rapida.

El modelo parte de Qwen3-8B (8.000 millones de parametros, transformer denso) y se afina mediante LoRA (r=128, alpha=64) durante 2 epocas sobre la version V2 del dataset Wonda-Training-Dataset-Full, filtrando invariantes con grado de calidad mayor o igual a 2. Su relevancia radica en que demuestra que un modelo pequeno y abierto puede acelerar tareas de verificacion formal de programas, un dominio tradicionalmente dominado por heuristicas y solvers simbolicos, reduciendo el tiempo de verificacion extremo a extremo de 181,7 s a 166,7 s en el split Hard de InvBench.

No es un modelo de proposito general: la model card advierte explicitamente que esta especializado en esta tarea y no debe usarse como chatbot general. Se distribuye bajo licencia Apache 2.0 y requiere cargar el adaptador LoRA con PEFT sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (r=128, alpha=64) |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles (la model card no los declara; heredados de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA compatible con transformers y PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. El adaptador se entrena con rango r=128 y alpha=64 durante 2 epocas mediante SFT (supervised fine-tuning) con la libreria TRL. El dataset de entrenamiento es Wonda-Training-Dataset-Full (version V2), compuesto por invariantes de bucle curados con un filtro de calidad >= 2, segun la metodologia del paper WONDA. El numero total de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal del trabajo no reside en la arquitectura, sino en la curacion de datos: el paper argumenta que no todos los invariantes son iguales y que filtrar por calidad acelera significativamente la verificacion. El modelo se entrena en modo no-thinking (la model card indica `enable_thinking=False` en el ejemplo de uso) y produce como salida un unico objeto JSON con las claves `marker` y `content`, donde `content` es una expresion booleana valida en C. El prompt de sistema y la plantilla de usuario deben respetarse estrictamente para obtener resultados utiles; el modelo no esta disenado para conversacion libre.

## Capacidades

- Generacion de invariantes de bucle en C para programas instrumentados con marcadores `INVARIANT_MARKER_k()`.
- Salida estructurada en JSON de una linea con las claves `marker` y `content`, envuelta en bloque de codigo `json`.
- Razonamiento especializado sobre expresiones booleanas en C y propiedades de asercion.
- Soporte de modo no-thinking (el modelo se entrena explicitamente sin modo de razonamiento extendido).
- Capacidad multilingue: no disponible; el modelo esta orientado a C y a prompts en ingles segun la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo resuelve una tarea acotada de un solo paso.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Verificacion formal de programas C con UAutomizer: el modelo genera invariantes de bucle que se inyectan en el verificador simbolico para reducir el tiempo de prueba de aserciones; en el split Hard de InvBench reduce el tiempo extremo a extremo de 181,7 s a 166,7 s.
- Integracion en pipelines de CI/CD de verificacion: el modelo puede invocarse como paso previo al solver simbolico para proponer invariantes candidatos y acelerar la validacion de cambios en codigo C critico.
- Generacion asistida de anotaciones para desarrolladores: un ingeniero puede obtener un invariante candidato para un bucle concreto antes de revisarlo manualmente, reduciendo el coste de anotar programas con aserciones.
- Investigacion en verificacion de software: permite reproducir y extender los experimentos del paper WONDA sobre curacion de datos para SLMs en tareas de verificacion.
- Benchmarking de modelos pequenos en tareas formales: sirve como referencia para comparar estrategias de SFT, LoRA y filtrado de datos en dominios de verificacion.
- Generacion de datos sinteticos de invariantes: el modelo puede producir candidatos que, tras validacion con el verificador, alimenten nuevos datasets de entrenamiento.
- Evaluacion de tecnicas de prompting estructurado: su salida JSON estricta lo hace util para estudiar formatos de salida controlados en modelos pequenos.

## Benchmarks y rendimiento

Resultados en el split Hard de InvBench, media de 3 ejecuciones, comparando el modelo base Qwen3-8B con este adaptador (segun la model card y el paper):

| Metrica | Base (Qwen3-8B) | Este modelo |
|---|---|---|
| Correct (%) | 23,8 | 42,8 |
| Speedup rate (%) | 10,8 | 21,7 |
| End-to-end VBP (s) | 181,7 | 166,7 |

Baseline solo con verificador (sin modelo): 193 s. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ya que el modelo esta especializado y no se evalua en esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al partir de Qwen3-8B, en precision bf16 se situa en torno a 16 GB de pesos, y en cuantizacion de 4 bits en torno a 5-6 GB, aunque estos valores son estimaciones basadas en el tamano del modelo base y no datos explicitos de la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, cabria esperar ejecucion en GPU consumer de gama alta (por ejemplo RTX 4090) en cuantizacion, y en A100/H100 en precision completa, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado en la informacion disponible; el adaptador LoRA anade poco peso sobre el modelo base de 8B.
- Opciones de despliegue: transformers con PEFT (`pip install peft` y `transformers` cargan el adaptador automaticamente segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; la unica metrica temporal publicada es el tiempo extremo a extremo de verificacion (166,7 s frente a 181,7 s del base y 193 s del verificador solo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en InvBench Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2 | 8B (base) + LoRA | No disponible | 42,8 % correcto; 21,7 % speedup | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible | 23,8 % correcto; 10,8 % speedup | Apache 2.0 | Hugging Face |
| Verificador UAutomizer solo | No aplica | No aplica | 193 s end-to-end VBP | No disponible | Herramienta simbolica |

No se dispone en la informacion proporcionada de otros modelos comparables especializados en generacion de invariantes de bucle para C.

## Limitaciones y advertencias

- Modelo altamente especializado: la model card advierte que no esta pensado para chat general; usarlo fuera de la tarea de generacion de invariantes producira resultados pobres.
- Dependencia estricta del prompt: requiere el prompt de sistema y la plantilla de usuario de WONDA, con marcadores `INVARIANT_MARKER_k()` y aserciones en el formato esperado.
- Modo no-thinking: el modelo se entrena con `enable_thinking=False`; activar el modo de razonamiento puede degradar la calidad de la salida.
- Riesgo de alucinacion: como todo modelo generativo, puede producir invariantes sintacticamente validos pero no inductivos o incorrectos; la model card recomienda validar con el verificador en el bucle.
- Idioma: no se declaran idiomas soportados; los prompts de la model card estan en ingles y el dominio es C.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe respetarse.
- Caveat de produccion: el rendimiento se ha medido en el split Hard de InvBench con media de 3 ejecuciones; el 42,8 % de invariantes correctos implica que mas de la mitad de las propuestas no son utiles, por lo que se necesita integracion con el verificador para filtrar.

## Enlaces

- Hugging Face: https://huggingface.co/idopinto/Wonda-Qwen3-8B-nt-V2-gt2-LoRA-e2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
