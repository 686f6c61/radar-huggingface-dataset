# Convergent-ch/Endas-2.5-Mini

## Resumen

Endas 2.5 Mini es un sistema multi-agente ("Army of Models") desarrollado por Convergent-ch que combina cuatro modelos Quasar de distintos tamanos para resolver peticiones de matematicas, codigo y texto. El componente publicado en este repositorio es el divisor de entrada (input divisor), un fine-tune de Quasar 3.2 Max 800M que lee la peticion del usuario, la descompone en tareas y las enruta al modelo especializado correspondiente: un programador de 2B, un modelo aritmetico de 8,1M y un escritor de 246M.

El sistema no es un unico modelo grande, sino un pipeline orquestado mediante `endas.py` sobre Ollama que suma aproximadamente 3,06B de parametros contando cada peso una sola vez. La innovacion principal es el enrutado explicito por tipos de tarea (`CALC`, `SOLVE`, `CODE`, `TEXT`) combinado con verificacion externa: una calculadora de fracciones exactas valida la aritmetica y un runner de tests valida el codigo generado, de modo que los resultados numericos y el codigo no se reescriben por un modelo.

Es relevante porque demuestra una alternativa practica al escalado de parametros en tareas verificables: con modelos pequenos y verificadores deterministas alcanza 96/100 en aritmetica generada frente a 53/100 de un 2B aislado, y 66/100 en HumanEval frente a 64/100. Su alcance es limitado: solo ingles, 805M de parametros en el divisor y un escritor de 246M que no supera a un modelo unico mas grande en conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Quasar 3.2 Max 800M; familia Llama segun tags) |
| Parametros totales | 805.400.064 (divisor); ~3,06B en el sistema completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (soporte declarado en tags); safetensors en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (divisor); el escritor Endas 2.5 Mini Writer requiere acceso bajo peticion |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El divisor es un fine-tune LoRA de Quasar 3.2 Max 800M con rango 64 aplicado a todas las proyecciones de atencion y MLP, entrenado durante 2 epocas y fusionado en pesos completos bf16. El conjunto de entrenamiento contiene 10.337 planes (1,6M tokens) con etiquetas exactas derivadas de la fuente: problemas de GSM8K train y MetaMathQA para `SOLVE`, peticiones de MBPP train y self-oss-instruct para `CODE`, peticiones cotidianas y de conocimiento de SmolTalk para `TEXT`, preguntas aritmeticas generadas con multiples formulaciones para `CALC`, y peticiones mixtas y preguntas sobre Endas. La perdida de validacion paso de 0,978 antes del entrenamiento a 0,307 despues.

El sistema completo funciona por orquestacion: el divisor emite un plan con una tarea por linea; `CALC` se resuelve con Quasar 3.2-Math-8.1M y se verifica con una calculadora de fracciones exactas que toma el control si el modelo falla; `SOLVE` se aborda por el programador de 2B, que produce una solucion en prosa y un programa Python ejecutado en un subproceso restringido, con una pasada adicional en modo thinking si ambas no coinciden; `CODE` pasa la peticion sin reformular al programador y un test runner valida los ejemplos, con una ronda de correccion; finalmente el escritor de 246M redacta la respuesta y se reinsertan los numeros calculados que haya omitido.

## Capacidades

- Generacion de texto en ingles con enrutado explicito por tipo de tarea (`CALC`, `SOLVE`, `CODE`, `TEXT`).
- Aritmetica verificada: operaciones simples, productos grandes, sumas, porcentajes y parentesis con validacion por calculadora de fracciones exactas.
- Problemas matematicos en prosa (GSM8K, MetaMathQA) resueltos con doble via: prosa y programa Python ejecutado.
- Generacion de codigo con verificacion por test runner y una ronda de correccion sobre ejemplos fallidos.
- Modo thinking en el programador de 2B para desempatar cuando prosa y programa no coinciden.
- Ejecucion de codigo en subproceso aislado (`python -I -S`, limite de 10 s, imports restringidos a modulos matematicos, sin acceso a ficheros, procesos ni red).
- Planificacion multi-tarea: descompone una peticion en varias lineas de plan.
- No dispone de tool calling generico, vision, audio ni capacidades multilingues.

## Casos de uso

- Calculo aritmetico de precision en aplicaciones de facturacion o presupuestos: el divisor envia la operacion a `CALC`, el modelo de 8,1M calcula y la calculadora de fracciones exactas corrige, de modo que el numero final no depende de la generacion de un LLM.
- Resolucion de problemas matematicos escolares o de oposiciones: `SOLVE` obtiene una solucion en prosa y un programa Python que se ejecuta; si ambos coinciden se acepta, y si no se invoca el modo thinking del 2B para decidir.
- Generacion de funciones Python con validacion automatica: `CODE` pasa la peticion al programador de 2B y el test runner comprueba los ejemplos incluidos en la peticion, con una ronda de correccion, lo que permite integrarlo en pipelines donde el codigo debe pasar pruebas antes de aceptarse.
- Asistente de calculo dentro de un flujo de chat tecnico: el divisor separa la parte aritmetica de la parte textual y el escritor de 246M compone la respuesta, reinsertando los numeros calculados que haya omitido.
- Prototipado de orquestacion multi-agente en local: `endas.py` solo requiere Python 3.10+ y un servidor Ollama, sin dependencias adicionales, y los nombres de modelo se configuran con las variables `ENDAS_DIVISOR`, `ENDAS_CODER`, `ENDAS_MATH` y `ENDAS_WRITER`.
- Evaluacion comparativa de enrutado: el repositorio incluye el conjunto de 206 peticiones held-out para medir la precision del plan (195/206), util como referencia para investigar routers de tareas.
- Despliegue en hardware de consumo: el sistema completo corre en una RTX 3060 Ti con respuestas de chat en torno a 6 s, adecuado para demos y entornos de desarrollo sin GPU de datacenter.

## Benchmarks y rendimiento

Cada prueba ejecuta los mismos problemas en Endas 2.5 Mini y en Quasar 3.0 2B aislado, ambos con Ollama y temperatura 0. El 2B responde la pregunta en bruto en modo no-thinking; en GSM8K tambien se ejecuto con thinking.

| Test | Endas 2.5 Mini | Quasar 3.0 2B solo | 2B con thinking |
|---|---:|---:|---:|
| Aritmetica: 100 problemas generados (productos grandes, sumas, porcentajes, parentesis) | 96/100 | 53/100 | - |
| GSM8K, problemas de test 100-199 | 77/100 | 73/100 | 68/100 |
| HumanEval, primeras 100 tareas (codigo ejecutado contra los tests) | 66/100 | 64/100 | - |
| Planes: 206 peticiones held-out, mismos tipos de tarea en el mismo orden | 195/206 | - | - |

El autor senala que solo la diferencia en aritmetica es claramente significativa; con 100 problemas, una diferencia de 2 a 5 puntos esta dentro del ruido. Los primeros 100 problemas de GSM8K se usaron para elegir la ruta de problemas en prosa, por lo que la evaluacion emplea los problemas 100-199. La primera version de la ruta de codigo, en la que el divisor reformulaba la peticion, obtuvo 55/100.

## Requisitos de hardware

- VRAM estimada para el divisor de 805M: en torno a 1,6 GB en bf16 (2 bytes por parametro) y aproximadamente 0,5-0,9 GB en cuantizaciones GGUF de 4-8 bits; el sistema completo suma un 2B, un 246M y un 8,1M adicionales.
- GPU recomendadas: no se especifican modelos de datacenter; el autor reporta ejecucion en una RTX 3060 Ti.
- Cabe en GPU de consumo: si, segun el dato del autor en RTX 3060 Ti; el tamano del repo (2,5 GB) es compatible con GPUs de 8 GB o superiores.
- Opciones de despliegue: Ollama (flujo documentado con `ollama create` y Modelfile), llama.cpp mediante GGUF, transformers con safetensors y text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`). vLLM no aparece en la informacion disponible.
- Latencia y throughput: respuesta corta de chat en torno a 6 s en RTX 3060 Ti; los problemas en prosa tardan mas porque requieren varias llamadas a modelos y, en ocasiones, una pasada de thinking. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Endas 2.5 Mini (sistema) | ~3,06B totales (divisor 805M, coder 2B, math 8,1M, writer 246M) | no disponible | Aritmetica 96/100; GSM8K 77/100; HumanEval 66/100 | Apache 2.0 en el divisor; escritor bajo peticion | Hugging Face, Ollama |
| Quasar 3.0 2B | 2B | no disponible | Aritmetica 53/100; GSM8K 73/100 (68/100 con thinking); HumanEval 64/100 | no disponible | Hugging Face |
| Endas 2.5 Mini Writer | 246M | no disponible | No evaluado de forma independiente | acceso bajo peticion | Hugging Face, bajo peticion |
| Quasar 3.2-Math-8.1M | 8,1M | no disponible | No evaluado de forma independiente; validado por calculadora | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos a la familia Quasar en la informacion proporcionada.

## Limitaciones y advertencias

- Chat: el escritor de 246M produce respuestas fluidas pero a veces inventa detalles o se repite; las respuestas conversacionales no superan a las de un modelo unico mas grande.
- Velocidad: una respuesta corta de chat tarda unos 6 s en RTX 3060 Ti; los problemas en prosa requieren varias llamadas y, ocasionalmente, una pasada de thinking.
- Peticiones mixtas: una peticion con varias preguntas a veces recibe un solo tipo de tarea en el plan.
- Idioma: solo ingles; el divisor se entreno con peticiones en ingles.
- Ejecucion de codigo: el runner no es un sandbox real, es una precaucion (subproceso `python -I -S`, limite de 10 s, imports restringidos, bloqueo de ficheros, procesos y red); debe usarse solo con peticiones de confianza.
- Licencia: el divisor es Apache 2.0, pero el escritor Endas 2.5 Mini Writer es un fine-tune de Quasar 3.2-246M con acceso bajo peticion, lo que condiciona el uso comercial del sistema completo.
- Riesgo de alucinacion: concentrado en la parte textual generada por el escritor; los numeros calculados y el codigo se reinsertan sin reescritura, pero el texto de acompanamiento puede contener afirmaciones no verificadas.
- Significancia estadistica: las diferencias de 2-5 puntos en GSM8K y HumanEval estan dentro del ruido con 100 problemas, segun el propio autor.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar cargas con ventanas largas sin medirla empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Convergent-ch/Endas-2.5-Mini
- Modelo base: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Escritor: https://huggingface.co/Convergent-ch/Endas-2.5-Mini-Writer
- Programador: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Modelo aritmetico: https://huggingface.co/Convergent-ch/Quasar-3.2-Math-8.1M
