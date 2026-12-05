# Mast-LLM/Gargantua-Pi

## Resumen

Gargantua Pi es un modelo de lenguaje de 270 millones de parametros derivado de google/functiongemma-270m-it mediante fine-tuning por parte de MastLLM. Forma parte del asistente openTARS y esta disenado especificamente para ejecutarse en placas de bajo consumo como Raspberry Pi, Orange Pi o cualquier ordenador sin tarjeta grafica. Su proposito no es la generacion de texto general, sino la seleccion de herramientas (tool calling) entre cuatro funciones concretas: ejecutar comandos de terminal, buscar en la web, recordar un dato y olvidar un dato.

El modelo se distribuye unicamente en formato GGUF cuantizado a Q8_0 (unos 300 MB), lo que permite cargarlo en memoria y responder en CPU con un rendimiento medido de aproximadamente 9 tokens por segundo en una Orange Pi Zero 2W con cuatro nucleos Cortex-A53 y 1 GB de RAM. La relevancia actual reside en su tamano extremo y su enfoque en function calling local para dispositivos embebidos, un nicho poco cubierto por los modelos frontier.

Esta construido sobre la arquitectura Gemma 3 (heredada del modelo base FunctionGemma) y soporta portugues e ingles. La licencia es Gemma Terms of Use, heredada del modelo base, con obligacion de transmitir los terminos en cualquier redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, heredada de FunctionGemma 270M) |
| Parametros totales | 268.098.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repo) |
| Idiomas soportados | portugues, ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp); no se distribuyen safetensors en el repo |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo base de la familia Gemma 3 orientado a function calling con 268 millones de parametros. MastLLM aplico un fine-tuning sobre datos propios de uso de herramientas para el asistente openTARS, restringido a cuatro funciones: `execute_terminal`, `search_web`, `remember` y `forget`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de despliegue: el modelo se empaqueta en un unico GGUF Q8_0 de 0,3 GB que llama.cpp y Ollama pueden cargar con el renderer y el parser `functiongemma` integrados. El fine-tuning esta orientado a mejorar la seleccion del programa o herramienta correcta en peticiones de comando, un problema que la version anterior resolvia mal (6 aciertos frente a 150 en la version actual sobre 198 peticiones no vistas).

## Capacidades

- Seleccion de herramientas (tool calling) entre cuatro funciones predefinidas: ejecutar comando de terminal, buscar en la web, recordar un hecho y olvidar un hecho.
- Generacion de texto conversacional breve en portugues e ingles.
- Respuesta educada de rechazo cuando la peticion queda fuera de sus capacidades (por ejemplo, mirar la pantalla).
- Integracion con llama.cpp y Ollama mediante renderer y parser `functiongemma`.
- Ejecucion en CPU sin GPU, con el fichero mapeado en memoria.
- No dispone de vision, audio, modo thinking explicito ni razonamiento multi-paso general; su funcion es la seleccion de herramienta.

## Casos de uso

- Asistente de terminal en placas SBC: el modelo recibe la peticion del usuario y decide invocar `execute_terminal` con el comando adecuado, lo que permite controlar una Raspberry Pi u Orange Pi por lenguaje natural sin GPU.
- Busqueda web asistida en dispositivos embebidos: ante una pregunta factual, el modelo selecciona `search_web` y delega la respuesta en el resultado de la busqueda, evitando que el modelo pequeño invente datos.
- Memoria persistente de hechos: el usuario puede pedir "recuerda que la contrasena del router es X" y el modelo invoca `remember`; posteriormente `forget` permite eliminar esa entrada.
- Automatizacion de tareas de administracion en laboratorios o aulas con hardware de bajo coste: el modelo actua como capa de intencion sobre scripts preexistentes, sin necesidad de infraestructura cloud.
- Prototipado rapido de agentes locales: al ser un GGUF de 300 MB, sirve para validar pipelines de function calling en Ollama antes de escalar a modelos mayores.
- Kioscos o dispositivos de voz en los que un modelo mayor no cabe: el modelo resuelve la fase de enrutamiento de intencion y delega la respuesta final en codigo o en la busqueda web.
- Educacion y demostraciones de tool calling: su tamano permite ejecutarlo en portatiles modestos y mostrar el ciclo completo peticion-herramienta-respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor reporta pruebas propias, no comparables con MMLU, HumanEval o GSM8K:

| Prueba | Resultado |
|---|---|
| Seleccion del programa correcto (198 peticiones no vistas) | 150 aciertos |
| Invocacion de terminal en esas peticiones | 196 de 198 |
| Version anterior en la misma prueba | 6 aciertos |
| Throughput en Orange Pi Zero 2W (4x Cortex-A53, 1 GB) | ~9 tokens/s en CPU |

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta pensado para CPU. Con Q8_0 ocupa unos 0,3 GB de RAM.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU x86 o ARM.
- Cabe en GPU consumer (RTX 4090, etc.) sobradamente, aunque no es su objetivo.
- Despliegue: llama.cpp y Ollama con renderer y parser `functiongemma`. El autor proporciona un Modelfile de ejemplo con temperatura 0.1.
- Latencia y throughput: aproximadamente 9 tokens/s en Orange Pi Zero 2W; en hardware x86 el rendimiento sera notablemente superior, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gargantua Pi | 268 M | no disponible | Tool calling en 4 funciones, PT/EN | Gemma Terms of Use | GGUF en HF |
| google/functiongemma-270m-it | 270 M | no disponible | Function calling general | Gemma Terms of Use | HF |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 K (segun familia) | Instrucciones generales, multilingue | Apache 2.0 | HF, GGUF |
| SmolLM2-360M-Instruct | 360 M | 8 K (segun familia) | Instrucciones generales | Apache 2.0 | HF, GGUF |

La comparativa con FunctionGemma es directa porque Gargantua Pi es un fine-tuning del mismo; frente a Qwen2.5-0.5B y SmolLM2-360M, Gargantua Pi sacrifica generalidad y cobertura de idiomas a cambio de un tamano menor y un entrenamiento especifico para cuatro herramientas.

## Limitaciones y advertencias

- No debe usarse como fuente de hechos ni para rutas de ficheros: el propio autor advierte que a este tamano no es fiable y que openTARS resuelve esos datos por codigo o busqueda.
- Cobertura linguistica limitada a portugues e ingles; no se garantiza comportamiento en castellano.
- Solo soporta cuatro herramientas; cualquier function calling fuera de ese conjunto no esta entrenado.
- Riesgo de alucinacion alto en generacion libre de texto, inherente a un modelo de 270 M.
- La licencia Gemma Terms of Use impone obligaciones de redistribucion de los terminos y posibles restricciones de uso comercial; conviene revisarlas antes de produccion.
- No se publican datos sobre sesgos, contexto maximo ni evaluaciones de seguridad.
- La unica cuantizacion publicada es Q8_0; no hay variantes Q4 o Q5 para reducir aun mas el consumo.
- El modelo esta disenado para ejecutar acciones en el dispositivo; en produccion debe acompanarse de confirmacion del usuario antes de ejecutar comandos que modifiquen el sistema.

## Enlaces

- Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-Pi
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Repositorio openTARS Pi: https://github.com/MastLLM/OpenTARS-Pi
- Perfil del autor: https://huggingface.co/Mast-LLM
