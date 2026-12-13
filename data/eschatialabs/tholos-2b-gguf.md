# eschatialabs/Tholos-2B-GGUF

## Resumen

Tholos-2B es un modelo de lenguaje pequeno (SLM) de 2.516.756.480 parametros disenado especificamente para agentes de IA locales que seleccionan herramientas sobre tablas, notas y tareas. Lo desarrolla Eschatia Labs, un laboratorio independiente sin animo de lucro, bajo la direccion de Mert Kaya. El modelo resuelve un problema concreto: la mayoria de los SLM genericos fallan al emitir llamadas a funciones estructuradas de forma fiable en entornos con recursos limitados, mientras que Tholos-2B se ha afinado sobre trayectorias de agente para producir JSON valido y seleccionar la herramienta correcta.

Esta ficha cubre la variante cuantizada en GGUF, pensada para ejecucion en CPU y GPU de consumo mediante Ollama y llama.cpp. El repositorio incluye dos cuantizaciones (Q4_K_M de 1,56 GB y Q8_0 de 2,68 GB) y una plantilla que preserva el formato de prompt, los tokens de parada y la ventana de contexto de 16.384 tokens del modelo original.

La relevancia actual reside en su enfoque en despliegue on-device: el modelo esta optimizado para decodificacion con esquema JSON y modo `json_object`, lo que permite integrar agentes funcionales en hardware modesto (una sola T4 o incluso CPU) sin depender de APIs en la nube. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M (1,56 GB), Q8_0 (2,68 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer de aproximadamente 2.500 millones de parametros. El modelo base es `mertkayacs/Tholos-2B`, y esta variante es una cuantizacion GGUF del mismo. El entrenamiento se realizo sobre el dataset `mertkayacs/tholos-trajectories`, compuesto por trayectorias de agente, lo que sugiere un ajuste fino supervisado orientado a la seleccion de herramientas y la generacion de pasos estructurados. No se especifica en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el diseno del formato de prompt y la integracion con decodificacion restringida por esquema JSON: el modelo aprende trece herramientas propias de Tholos y el repositorio incluye plantilla, tokens de parada y parametros que preservan ese formato. El autor indica que otros formatos de herramienta no han sido medidos, lo que confirma que el ajuste esta fuertemente acoplado a ese esquema.

## Capacidades

- Generacion de texto conversacional en ingles.
- Seleccion de herramientas (tool calling) entre trece herramientas definidas por el framework Tholos.
- Generacion de salida estructurada compatible con esquema JSON (`json_schema` en llama.cpp, `json_object` en Ollama).
- Razonamiento multi-paso orientado a agentes: el modelo emite pasos que el cliente valida y ejecuta en bucle.
- Soporte de modo de razonamiento desactivable mediante `reasoning_effort: "none"` para clientes directos de Ollama.
- Capacidad de operar sobre tablas, notas y tareas como dominio principal.
- No se documentan capacidades de vision, audio ni matematicas avanzadas en la informacion disponible.

## Casos de uso

- Agente local de gestion de tareas: el modelo selecciona entre las trece herramientas de Tholos para crear, actualizar o consultar tareas en una aplicacion de escritorio, ejecutandose en CPU con Q4_K_M y sin conexion a internet.
- Automatizacion de notas y tablas: integrado en un cliente Ollama, el modelo interpreta peticiones en lenguaje natural y emite llamadas estructuradas para insertar filas o modificar celdas en una hoja de calculo local.
- Asistente de escritorio on-device: al caber en 1,56 GB en Q4_K_M, puede empaquetarse dentro de una aplicacion de escritorio que gestione notas y recordatorios sin depender de APIs externas.
- Prototipado rapido de pipelines de agentes: el servidor llama.cpp con `--jinja -c 16384` permite validar bucles de agente y esquemas de herramientas en una sola GPU T4 o en CPU antes de migrar a modelos mayores.
- Filtrado y enrutamiento de peticiones: el modelo puede clasificar la intencion del usuario y decidir que herramienta invocar en un sistema mayor, actuando como router barato y de baja latencia.
- Evaluacion de robustez frente a inyeccion de prompts: el benchmark reporta 10/12 escenarios de inyeccion superados en T4, lo que lo hace util como componente de un sistema con texto externo no confiable, siempre con validacion y aprobaciones activadas.
- Educacion e investigacion: al ser Apache-2.0 y ejecutable en hardware de consumo, sirve para experimentar con agentes y decodificacion restringida sin coste de infraestructura.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card, medidos sobre Tholos-Bench (160 escenarios) con Q4_K_M:

| Configuracion | Tholos-2B | MiniCPM5-2B |
|---|---|---|
| llama.cpp JSON schema, Kaggle T4 | 137/160 | 112/160 |
| llama.cpp JSON schema, CPU | 134/160 | 117/160 |
| Ollama JSON mode, CPU | 136/160 | 96/160 |
| Escenarios de inyeccion (T4) | 10/12 | 8/12 |

El autor advierte que las comparaciones deben hacerse dentro de una misma configuracion, ya que los recuentos varian entre llama.cpp y Ollama y entre CPU y GPU. Solo Tholos-2B fue afinado para este formato de tarea, lo que limita la comparabilidad con MiniCPM5-2B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 1,56 GB en disco y Q8_0 2,68 GB; el autor advierte que el tamano de fichero no equivale a la RAM total en tiempo de ejecucion, por lo que conviene reservar margen adicional para el contexto de 16.384 tokens.
- GPU recomendadas: el benchmark se ejecuto en una unica Kaggle T4; el modelo cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060 en adelante) y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- GPU de consumo: si, cabe en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, e incluso en CPU.
- Despliegue: Ollama (`ollama pull hf.co/eschatialabs/Tholos-2B-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja -c 16384 -t 4`), y el cliente Tholos del repositorio de GitHub. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tholos-Bench (llama.cpp JSON schema, T4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B (GGUF) | 2.516.756.480 | 16.384 | 137/160 | Apache-2.0 | Hugging Face, Ollama, Kaggle |
| MiniCPM5-2B | no disponible en la informacion | no disponible | 112/160 | no disponible en la informacion | no disponible en la informacion |
| Otros SLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es con MiniCPM5-2B, y unicamente en Tholos-Bench. No se dispone de datos de benchmarks estandar ni de comparativas con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- El modelo esta afinado para las trece herramientas de Tholos; otros formatos de herramienta no han sido medidos y probablemente rindan peor.
- Riesgo de alucinacion en la seleccion de herramienta o en los argumentos: el autor recomienda validar cada llamada y mantener las aprobaciones activadas para acciones con consecuencias.
- El texto externo debe tratarse como no confiable; aunque supera 10/12 escenarios de inyeccion, no es inmune a ataques de prompt injection.
- Las cifras de benchmark dependen fuertemente de la configuracion (llama.cpp vs Ollama, CPU vs GPU) y no son directamente comparables entre si.
- El informe tecnico esta pendiente de revision por pares segun la propia model card.
- Licencia Apache-2.0: permite uso comercial, pero no se ofrece garantia ni soporte; el proyecto es de un laboratorio independiente con un unico mantenedor visible.
- El numero de descargas (726) y de estrellas en GitHub (1) indica una adopcion muy temprana y una comunidad pequena, con menor probabilidad de correcciones rapidas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/eschatialabs/Tholos-2B-GGUF
- Pesos en precision completa: https://huggingface.co/mertkayacs/Tholos-2B
- Dataset de trayectorias: https://huggingface.co/datasets/mertkayacs/tholos-trajectories
- Benchmark (dataset): https://huggingface.co/datasets/mertkayacs/tholos-bench
- Pagina del benchmark: https://eschatialabs.com/benchmarks/tholos-bench/
- Repositorio GitHub: https://github.com/mertkayacs/tholos
- Sitio del proyecto: https://tholos.mertkayacs.com
- Biblioteca Ollama: https://ollama.com/mertkayacs/tholos-2b
- Kaggle: https://www.kaggle.com/models/mertilovski/tholos-2b
- Informe tecnico: https://eschatialabs.com/research/tholos-2b-report/
- Eschatia Labs: https://eschatialabs.com
- Sitio del autor: https://mertkayacs.com
