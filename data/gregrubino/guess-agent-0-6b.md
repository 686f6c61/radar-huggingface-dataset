# gregrubino/guess-agent-0.6b

## Resumen

guess-agent-0.6b es un ajuste fino del modelo Qwen/Qwen3-0.6B desarrollado por el usuario gregrubino y publicado en Hugging Face. No se trata de un modelo de propósito general, sino de un experimento de aprendizaje (etiquetado por el propio autor como "toy-experiment") cuyo único objetivo es jugar a un juego de adivinanza de numeros: el modelo debe descubrir un entero secreto entre 1 y 20 en un maximo de 6 intentos, disponiendo de una unica herramienta llamada `guess(number)`.

El modelo se entrena mediante LoRA y GRPO (Group Relative Policy Optimization) usando la infraestructura `environment_factory` de la libreria TRL, lo que lo convierte en un ejemplo practico de aprendizaje por refuerzo con entornos interactivos y uso de herramientas. Posteriormente, los pesos se fusionan y se convierten a formato GGUF para su ejecucion con llama.cpp.

Su relevancia es fundamentalmente didactica: sirve como referencia minima y reproducible de como aplicar GRPO a un modelo pequeno (596 millones de parametros) para ensenar una habilidad acotada de tool calling. No esta pensado para produccion ni para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 596 millones de parametros. Sobre esta base se aplica un ajuste fino con LoRA y GRPO, un algoritmo de optimizacion por politica proximal que emplea recompensas relativas dentro de un grupo de muestras generadas para el mismo estado. El entrenamiento se realiza con el `environment_factory` de TRL, que permite definir entornos interactivos con herramientas y recompensas personalizadas; en este caso, el entorno es el juego de adivinanza con la herramienta `guess(number)` y una recompensa asociada al exito en la tarea.

Tras el entrenamiento, el adaptador LoRA se fusiona con los pesos base y el resultado se convierte a GGUF en dos precisiones (F16 y Q8_0). El modelo se entreno con el modo de razonamiento (thinking) de Qwen3 desactivado, por lo que en inferencia debe mantenerse esa misma configuracion. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de otras tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento acotado al dominio del juego de adivinanza de numeros.
- Uso de una unica herramienta: `guess(number)` mediante tool calling, con plantilla de chat Jinja embebida en el GGUF.
- Razonamiento multi-paso limitado: el modelo debe encadenar hasta 6 llamadas a la herramienta para acertar el numero secreto.
- Modo de razonamiento (thinking) desactivado: fue entrenado sin etiquetas think y debe ejecutarse con `--reasoning off`.
- Capacidades multilingues: no disponibles (no se documentan).
- No se documentan capacidades de codigo, matematicas, vision ni audio.

## Casos de uso

- Experimentacion con GRPO: sirve como plantilla minima para entender como se define un entorno con `environment_factory` de TRL y como se entrena un modelo con recompensas basadas en interaccion.
- Docencia y tutoriales de tool calling: ejemplo reproducible de un agente que llama a una funcion y recibe realimentacion, util para explicar el bucle agente-herramienta.
- Pruebas de integracion con llama.cpp: permite validar el flujo de `llama-server` con `--jinja` y plantillas de tool calling en un modelo de menos de 1 GB.
- Validacion de pipelines de conversion a GGUF: sirve para comprobar el proceso de fusion de LoRA, conversion y cuantizacion a F16 y Q8_0.
- Benchmark de infraestructura de RL: al ser pequeno y rapido, resulta util para medir throughput y latencia de entornos de entrenamiento sin coste elevado.
- Demostracion de agentes en entornos cerrados: ejemplo de como un modelo pequeno puede aprender una politica de decision con recompensa escasa en pocos pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en F16 y unos 0,7 GB en Q8_0 para los pesos; el consumo real depende del contexto y del backend.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en placas integradas y dispositivos moviles.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --reasoning off`), Ollama (previa conversion o importacion del GGUF), y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera baja latencia en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guess-agent-0.6b | 596 M | no disponible | Juego de adivinanza con tool calling (GRPO) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-0.6B | 596 M | no disponible en la informacion | Modelo base de proposito general | Apache 2.0 | Hugging Face |
| Otros ajustes GRPO de Qwen3-0.6B | 596 M | no disponible | Variables, segun el autor | Variable | Hugging Face |

La comparacion mas directa es con el modelo base Qwen3-0.6B, del que hereda arquitectura y tamano, pero del que se diferencia por el ajuste especifico a la tarea. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Modelo de juguete: el propio autor lo describe como un ejercicio de aprendizaje y no como un modelo de proposito general.
- Dominio extremadamente acotado: solo sabe jugar al juego de adivinanza con la herramienta `guess(number)`; fuera de ese contexto su comportamiento no esta garantizado.
- Riesgo de alucinacion alto fuera de la tarea: al ser un ajuste muy especifico sobre una base pequena, puede generar llamadas a herramientas invalidas o texto incoherente.
- Restriccion de configuracion: debe ejecutarse con el modo de razonamiento desactivado y con `--jinja` para que la plantilla de tool calling funcione.
- Idiomas: no se documenta soporte multilingue; se desconoce el comportamiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion.
- Sin datos de benchmarks ni de sesgos: no hay evaluaciones publicadas que permitan valorar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gregrubino/guess-agent-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria TRL (environment_factory): https://github.com/huggingface/trl
- llama.cpp: https://github.com/ggml-org/llama.cpp
