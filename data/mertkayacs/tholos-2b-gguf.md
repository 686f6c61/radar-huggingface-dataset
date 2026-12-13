# mertkayacs/Tholos-2B-GGUF

## Resumen

Tholos-2B es un modelo de lenguaje pequeno (SLM) de 2.516.756.480 parametros disenado especificamente para agentes de IA locales que deben seleccionar y ejecutar herramientas sobre tablas, notas y tareas. Lo desarrolla Eschatia Labs, un laboratorio de investigacion independiente sin animo de lucro, y esta disponible en cuantizaciones GGUF (Q4_K_M y Q8_0) para su uso con Ollama y llama.cpp. Su relevancia radica en que aborda un nicho concreto: el razonamiento de tipo function calling y salida estructurada en entornos on-device, sin depender de la nube.

El modelo parte de los pesos completos de `mertkayacs/Tholos-2B` y ha sido ajustado finamente con el dataset `mertkayacs/tholos-trajectories` para el formato de tarea propietario de la herramienta Tholos (trece herramientas). Segun la model card, supera a MiniCPM5-2B en Tholos-Bench (137/160 frente a 112/160 con Q4_K_M, decodificacion con esquema JSON en llama.cpp y una T4 de Kaggle), aunque solo Tholos-2B fue ajustado para ese formato concreto de tarea.

La ventana de contexto es de 16.384 tokens, el modelo es solo para ingles y la licencia es Apache-2.0, lo que facilita su integracion comercial. El repositorio GGUF ocupa 4,2 GB e incluye los ficheros Q4_K_M (1,56 GB) y Q8_0 (2,68 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin detalle en la informacion) |
| Parametros totales | 2.516.756.480 (2,52 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (1,56 GB), Q8_0 (2,68 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); pesos completos en `mertkayacs/Tholos-2B` |

## Arquitectura y entrenamiento

No se detalla en la informacion proporcionada la arquitectura interna (tipo de transformer, atencion, normalizacion, etc.) ni el numero de tokens de entrenamiento. El modelo base es `mertkayacs/Tholos-2B`, y esta version GGUF es una cuantizacion de esos pesos completos. El ajuste fino se realizo con el dataset `mertkayacs/tholos-trajectories`, orientado a trayectorias de agente: seleccion de herramientas, pasos intermedios y salida estructurada.

La innovacion tecnica destacable es el diseno del formato de prompt y de salida: la plantilla del repositorio preserva el formato de prompt entrenado, los tokens de parada y el contexto de 16.384 tokens. El modelo esta pensado para usarse con decodificacion restringida por esquema JSON (`json_schema` en llama.cpp, `json_object` en Ollama), lo que reduce el riesgo de salidas malformadas en pipelines de agentes. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento multi-paso orientado a agentes.
- Function calling y tool use: el modelo aprendio las trece herramientas del ecosistema Tholos (tablas, notas, tareas).
- Salida estructurada: compatible con decodificacion por esquema JSON en llama.cpp y modo JSON en Ollama.
- Razonamiento de agente con pasos intermedios y validacion de cada paso (el cliente Tholos aplica reglas de aprobacion).
- Capacidad de seguir instrucciones con formato de prompt especifico (plantilla y tokens de parada preservados en el repo).
- Soporte de modo `reasoning_effort: "none"` para clientes directos de Ollama.
- No se documentan capacidades de vision, audio, matematicas avanzadas ni codigo general; el foco es el uso de herramientas.

## Casos de uso

- Agente local de gestion de tareas: el modelo decide que herramienta invocar (crear tarea, actualizar estado, consultar tabla) y devuelve una llamada estructurada validable, lo que permite automatizar flujos personales sin conexion a la nube.
- Asistente de notas on-device: con 16.384 tokens de contexto puede procesar conversaciones y documentos de notas medianos y generar acciones sobre ellos (anadir, etiquetar, buscar) mediante function calling.
- Automatizacion de hojas de calculo y tablas: el modelo traduce instrucciones en lenguaje natural a operaciones estructuradas sobre tablas, adecuado para integrarse en herramientas de productividad locales.
- Pipelines de agentes con salida JSON: gracias al modo `json_schema` de llama.cpp, encaja en sistemas que exigen respuestas parseables y verificables paso a paso, con validacion posterior de cada llamada.
- Despliegue en entornos con privacidad estricta: al ejecutarse en CPU con Q4_K_M (1,56 GB) mediante Ollama o llama.cpp, permite procesar datos sensibles sin salir del dispositivo.
- Prototipado rapido de agentes para desarrolladores: su tamano reducido y su licencia Apache-2.0 permiten iterar localmente en portatiles y estaciones de trabajo sin GPU dedicada, usando el cliente Tholos o llamadas directas a la API de Ollama.
- Evaluacion de formatos de tool calling en investigacion: sirve como referencia de un SLM ajustado especificamente para un formato de herramientas, util para comparar estrategias de decodificacion restringida.

## Benchmarks y rendimiento

Los datos disponibles provienen de Tholos-Bench (160 escenarios) y se comparan con MiniCPM5-2B en el mismo setup. Solo Tholos-2B fue ajustado para este formato de tarea, por lo que la comparacion debe interpretarse con cautela.

| Benchmark / setup | Tholos-2B | MiniCPM5-2B |
|---|---|---|
| Tholos-Bench, Q4_K_M, llama.cpp JSON schema, Kaggle T4 | 137/160 | 112/160 |
| Tholos-Bench, CPU, llama.cpp JSON schema | 134/160 | 117/160 |
| Tholos-Bench, CPU, Ollama JSON mode | 136/160 | 96/160 |
| Escenarios de inyeccion superados (Kaggle T4) | 10/12 | 8/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ocupa 1,56 GB en disco y Q8_0 2,68 GB; el tamano de fichero no equivale a la RAM total en tiempo de ejecucion, por lo que conviene reservar margen adicional para el contexto de 16.384 tokens.
- GPU recomendadas: los benchmarks se ejecutaron en una Kaggle T4; el modelo tambien funciona en CPU. No se especifican requisitos de GPU de gama alta.
- Cabe en GPU de consumo: si, por su tamano (2,52 B de parametros) es apto para GPUs de consumo con suficiente VRAM para la cuantizacion elegida; no se detallan modelos concretos.
- Opciones de despliegue: Ollama (`ollama pull mertkayacs/tholos-2b` o `hf.co/eschatialabs/Tholos-2B-GGUF:Q4_K_M`), llama.cpp (`llama-server` con `--jinja -c 16384`) y el cliente Tholos (`tholos`). Compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tholos-Bench (mejor setup reportado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B (GGUF) | 2,52 B | 16.384 | 137/160 (T4, llama.cpp JSON schema) | Apache-2.0 | Hugging Face, Ollama, Kaggle |
| MiniCPM5-2B | no disponible en la informacion | no disponible | 112/160 (mismo setup T4) | no disponible | no disponible |
| Otros SLM para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con MiniCPM5-2B, y el propio autor advierte que solo Tholos-2B fue ajustado para el formato de Tholos-Bench, lo que limita la equidad de la comparacion.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas de forma declarada.
- Especializado en las trece herramientas de Tholos; otros formatos de tool calling no han sido medidos y pueden degradar el rendimiento.
- Riesgo de alucinacion en la seleccion de herramientas y argumentos: la model card recomienda validar cada llamada y tratar el texto externo como no confiable.
- Requiere mantener las aprobaciones activadas para acciones con consecuencias; no debe usarse como ejecutor autonomo sin supervision.
- La decodificacion restringida (JSON schema u Ollama JSON mode) es parte del flujo esperado; sin ella el rendimiento puede variar.
- El informe tecnico esta pendiente de revision por pares, segun la cita del autor.
- No se documentan sesgos especificos ni evaluaciones de seguridad mas alla de los escenarios de inyeccion.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los pesos base y del dataset de trayectorias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mertkayacs/Tholos-2B-GGUF
- Pesos completos: https://huggingface.co/mertkayacs/Tholos-2B
- Dataset de trayectorias: https://huggingface.co/datasets/mertkayacs/tholos-trajectories
- Benchmark (dataset): https://huggingface.co/datasets/mertkayacs/tholos-bench
- Pagina del benchmark: https://eschatialabs.com/benchmarks/tholos-bench/
- Sitio del proyecto: https://tholos.mertkayacs.com
- Repositorio GitHub: https://github.com/mertkayacs/tholos
- Ollama library: https://ollama.com/mertkayacs/tholos-2b
- Kaggle: https://www.kaggle.com/models/mertilovski/tholos-2b
- Informe tecnico: https://eschatialabs.com/research/tholos-2b-report/
- Eschatia Labs: https://eschatialabs.com
- Autor: https://mertkayacs.com
