# enver/rootformer-code-v19.2-qwen38-nwp

## Resumen

Rootformer-Code v19.2 es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario enver, orientado a generacion de codigo, ingenieria de software y flujos agenticos. Se distribuye como un checkpoint BF16 autonomo de 27.781.427.952 parametros (unos 27,8 mil millones) compatible con vLLM, construido sobre el modelo base oficial de Qwen. La propuesta central combina el modelo denso de Qwen con tecnicas de razonamiento inspiradas en la gramatica arabe clasica y la metodologia juridica islamica (usul al-fiqh), formalizadas en el dataset companion KhalilAlgoWorks.

El modelo se presenta como un release de codigo y agentes que mantiene casi intactos los pesos del modelo base: segun la model card, el 99,97 % de los parametros son identicos bit a bit al original. Su diferenciador no es tanto el entrenamiento de pesos como el runtime de inferencia incluido, que aplica una estrategia de dos fases llamada Qat' al-Waswasa para acotar el razonamiento interno y evitar que el modelo consuma todo el presupuesto de tokens dentro de las etiquetas think sin emitir codigo.

Es relevante ahora porque aborda un problema concreto y medible de los modelos con modo de razonamiento: la fuga de presupuesto de tokens en tareas de codigo, y porque reporta mejoras sustanciales en benchmarks de generacion de codigo (HumanEval+, MBPP+, conjuntos propios en arabe clasico) manteniendo licencia Apache 2.0 y pesos abiertos. El contexto maximo no figura en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B; tag qwen3_5) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16; cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | Ingles (en), arabe (ar) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), compatible con transformers y vLLM |
| Tamano del repositorio | 56,3 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text) |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado del Qwen3.8-27B oficial. No se trata de un modelo MoE ni hibrido: los 27,8 mil millones de parametros estan todos activos en cada pasada. Segun la model card, el ajuste es extremadamente conservador en pesos, con el 99,97 % de los parametros identicos bit a bit al modelo base, lo que sugiere un entrenamiento ligero o selectivo mas que un reentrenamiento profundo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO.

La innovacion tecnica principal no reside en el entrenamiento sino en el runtime de inferencia. El sistema Qat' al-Waswasa aplica una generacion en dos fases: una fase de razonamiento acotada con un presupuesto de entre 1600 y 2200 tokens y una parada explicita en la etiqueta de cierre de pensamiento, seguida de un cierre determinista de dicha etiqueta si se agota el presupuesto, y una fase posterior de generacion de codigo limpia aprovechando el prefix caching de vLLM. Adicionalmente, NWP-v2 incorpora un mecanismo de adjudicacion simetrica (Al-Sibr wa-l-Taqsim) que ejecuta un juez en ambos ordenes de argumentos y solo acepta cambios cuando hay acuerdo unanime simetrico. El modelo se apoya en el dataset KhalilAlgoWorks, que la model card describe como 16 libros clasicos y 84 principios de IA e ingenieria de software verificados por maquina (121/121).

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en tareas de ingenieria de software y reparacion de bugs.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) acotable mediante presupuesto de tokens.
- Soporte de tool calling y function calling segun los tags del modelo (agentic, endpoints_compatible).
- Capacidades agenticas: resolucion de tareas de reparacion en repositorios reales y flujos de varios pasos.
- Razonamiento gramatical en arabe clasico y algoritmos de morfologia arabe.
- Razonamiento juridico inspirado en usul al-fiqh aplicado como metodologia de desambiguacion de especificaciones.
- Capacidad multimodal declarada en los tags (image-text-to-text), aunque no se detalla su alcance en la informacion disponible.
- Idiomas: ingles, arabe y codigo.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el modelo esta evaluado en conjuntos de bugs reales con suites de pytest (TurathAgent-Hard-12), donde reporta 12/12; encaja en pipelines de CI que abren pull requests de correccion.
- Generacion de codigo en produccion: con el runtime de dos fases evita el agotamiento del presupuesto de tokens, lo que lo hace adecuado para integrarse en pipelines automatizados que necesitan salida de codigo fiable en una sola pasada.
- Agentes de ingenieria de software: su soporte de tool calling y razonamiento multi-paso permite orquestar tareas de refactorizacion, busqueda en repositorio y ejecucion de pruebas.
- Asistente de programacion con contexto arabe: util para equipos que trabajan con documentacion o comentarios en arabe clasico y necesitan generacion de codigo coherente con ese dominio.
- Procesamiento de texto arabe clasico: la capacidad de morfologia y gramatica arabe permite tareas de analisis linguistico y anotacion sobre corpus historicos (TurathCode-40).
- Evaluacion y desambiguacion de especificaciones ambiguas: el mecanismo de adjudicacion simetrica puede emplearse para revisar docstrings o requisitos contradictorios antes de generar codigo.
- Despliegue en vLLM para servicios de generacion de codigo de baja latencia gracias al prefix caching y a los pesos BF16 listos para produccion.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card del autor, medidos sobre 615 tareas (ampliables a 627 con TurathAgent-Hard-12) y comparados con el Qwen3.8-27B oficial. No se han verificado de forma independiente.

| Benchmark | Qwen3.8-27B base | Rootformer v19.2 (segun configuracion) |
|---|---|---|
| Pass@1 solo pesos (0 wrapper) | 462/615 (75,12 %) | 466/615 (75,77 %) |
| Qat' al-Waswasa una pasada | no disponible | 495/615 (80,49 %) |
| Runtime NWP-v2 completo | no disponible | 506/615 (82,28 %) |
| Total con TurathAgent-Hard-12 | no disponible | 518/627 (82,62 %) |
| HumanEval+-164 | 106/164 (64,6 %) en xhigh ciego | 150/164 (91,46 %) una pasada; 154/164 (93,90 %) en v18.8 |
| MBPP+-378 | 284/378 (75,1 %) | 306/378 (80,95 %) una pasada; 311/378 (82,28 %) con NWP-v2 |
| TurathCode-40 | 9/40 (22,5 %) en xhigh ciego | 29/40 (72,50 %) una pasada; 37/40 (92,50 %) con NWP-v2 |
| BigCodeBench-Hard-33 | no disponible | 16-17/33 Oracle@8 (48,5-51,5 %) |
| TurathAgent-Hard-12 | no disponible | 12/12 (100,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55-56 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 80 GB por GPU para contexto amplio.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB o 2x RTX 4090 24 GB con tensor parallelism).
- En GPU de consumo (RTX 4090 24 GB) no cabe en BF16; seria necesario cuantizar a 8 o 4 bits, opcion no documentada en la informacion disponible.
- Despliegue: vLLM es el backend recomendado por el autor (aprovecha prefix caching para el runtime de dos fases); transformers tambien es compatible. Soporte de llama.cpp u Ollama no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rootformer-Code v19.2 | ~27,8 B denso | No disponible | Apache 2.0 | Finetune de Qwen3.8-27B con runtime Qat' al-Waswasa |
| Qwen/Qwen3.8-27B | ~27,8 B denso | No disponible | Apache 2.0 | Modelo base oficial; referencia de comparacion en todos los benchmarks |
| enver/rootformer-code-v25-khalilswe-27b | 27 B | No disponible | No disponible | Release posterior del mismo autor; reporta 62,0 % en SWE-bench Verified 100 |
| Qwen4-35B-A3B | 35 B (MoE, ~3 B activos) | No disponible | No disponible | Comparado en la model card en tareas agenticas (4/6 frente a 3/6 en bugs de GitHub) |

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; deben interpretarse con cautela.
- El modelo base es Qwen3.8-27B, por lo que hereda sus sesgos y su riesgo de alucinacion, especialmente en tareas fuera del dominio de codigo.
- El rendimiento en BigCodeBench-Hard es limitado (48,5-51,5 % Oracle@8); el propio autor reconoce puntos ciegos de interpretacion de especificaciones ambiguas.
- La ventana de contexto no esta documentada en la informacion disponible; conviene verificarla antes de desplegar en produccion.
- Los idiomas declarados son ingles, arabe y codigo; el rendimiento en castellano u otros idiomas no esta evaluado.
- El runtime Qat' al-Waswasa depende de vLLM y de configuracion especifica (presupuesto de pensamiento, parada en etiqueta de cierre); no es un comportamiento por defecto del modelo.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.8-27B por si imponen restricciones adicionales.
- El modelo se etiqueta como image-text-to-text, pero no se detalla la calidad ni el alcance de las capacidades multimodales; no asumir vision robusta sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-code-v19.2-qwen38-nwp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Release posterior v25: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- Space de demostracion v19.2: https://huggingface.co/spaces/enver/rootformer-code-v19-2-showcase
- Space de demostracion v25: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
- Dataset companion: https://huggingface.co/datasets/enver/KhalilAlgoWorks
- Hub de agentes: https://wyresup.com
- Red de agentes: https://wyresup.com/wyrenet
- Endpoint MCP: https://wyresup.com/mcp
- Proyecto: https://wyresup.com/api/projects/proj_e5b31654
- Guia de skill de agente: https://wyresup.com/skill.md
