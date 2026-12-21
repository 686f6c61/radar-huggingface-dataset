# jica98/ff-exec-q35-08b-v1

## Resumen

`jica98/ff-exec-q35-08b-v1` es un modelo ejecutor ("executor") de 0,8B de parametros desarrollado por JICA98 como componente del sistema Freefall, un agente de interfaz grafica (GUI agent) orientado a Android. El modelo recibe un subobjetivo y una captura del estado de pantalla en el formato compacto "v1 compact-lines" y responde con una unica accion en JSON compacto (`{"a":[...]}`). No realiza razonamiento: un planificador de mayor tamano se encarga de descomponer el objetivo global en subobjetivos.

Se trata de un fine-tune completo de Qwen3.5-0.8B sobre el dataset AndroidControl, convertido al formato v1 del proyecto Freefall. Su relevancia practica radica en que esta disenado para ejecutarse en dispositivo (on-device) mediante llama.cpp con una cuantizacion Q8_0 de unos 812 MB, lo que permite desplegar control de interfaz en telefonos Android sin depender de la nube.

El modelo se publica bajo licencia Apache 2.0, en safetensors y GGUF, con 752.393.024 parametros totales segun los metadatos del Hub y un repositorio de 2,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, `qwen3_5_text`) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (811.841.152 bytes); safetensors en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, una arquitectura transformer de la familia Qwen3.5 orientada a texto. Sobre esa base se realizo un fine-tune completo (full fine-tune) con el dataset AndroidControl, transformado al formato de prompt "v1 compact-lines" definido en el repositorio Freefall (`docs/10-executor-prompt-v1.md`). El conversor de referencia es `tools/executor_v1/to_v1.py`.

El entrenamiento convierte el problema de control de GUI en una tarea de generacion de una accion JSON a partir de un subobjetivo y una representacion textual compacta de la pantalla. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo funciona exclusivamente con el formato de prompt v1; fuera de ese formato no esta garantizado su comportamiento.

## Capacidades

- Generacion de acciones de interfaz en JSON compacto (`{"a":[...]}`) a partir de un subobjetivo y una pantalla Android codificada en formato v1 compact-lines.
- Ejecucion de subobjetivos definidos por un planificador externo; no realiza razonamiento ni planificacion.
- Control de GUI Android en escenarios de automatizacion de dispositivo.
- Inferencia on-device con llama.cpp en modo greedy y un maximo de 48 tokens de salida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: parcial, como componente ejecutor dentro de un pipeline con planificador externo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el modelo es de texto y depende de que la pantalla se codifique en el formato v1.

## Casos de uso

- Automatizacion de pruebas en Android: el modelo recibe el subobjetivo de un paso de test (por ejemplo, "pulsar el boton de confirmar") y la pantalla codificada, y devuelve la accion JSON que el runner ejecuta. Su tamano de 0,8B permite ejecutarlo en el propio dispositivo o en un emulador sin GPU dedicada.
- Asistente de accesibilidad en telefono: integrado en una app Android, traduce instrucciones de un planificador a acciones concretas sobre la interfaz, con inferencia local mediante llama.cpp Q8_0 y sin enviar capturas a la nube.
- Agente GUI en pipelines de Freefall: actua como el componente ejecutor que consume subobjetivos generados por un planner de mayor tamano y produce acciones deterministas (decodificacion greedy, max 48 tokens), lo que reduce la latencia y el coste frente a usar un modelo grande para cada paso.
- Automatizacion de tareas repetitivas en dispositivo: flujos como rellenar formularios o navegar menus se descomponen en subobjetivos y cada uno se resuelve con una llamada corta al modelo, adecuado para entornos con recursos limitados.
- Evaluacion offline de agentes GUI: el modelo sirve como linea base reproducible sobre el conjunto de test de AndroidControl (n=2000) para medir exact-action step accuracy con y sin subobjetivo.
- Prototipado de investigacion en control de interfaz: al ser un fine-tune completo con licencia Apache 2.0, se puede reentrenar o adaptar a otros formatos de pantalla y dominios de aplicaciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| AndroidControl test set (n=2000) | Exact-action step accuracy con subobjetivo | 0,914 |
| AndroidControl test set (n=2000) | Exact-action step accuracy solo con goal | 0,643 |

Los resultados son cifras offline de precision por paso, no tasas de exito de tarea completa. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1 GB en Q8_0 (fichero GGUF de 811.841.152 bytes) y alrededor de 1,5 GB en safetensors en precision completa, sin contar overhead de contexto.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con 2 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF Q8_0, greedy, max 48 tokens), y despliegue con safetensors mediante frameworks compatibles con Qwen3.5 (vLLM, TGI u Ollama, aunque no se documentan configuraciones especificas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jica98/ff-exec-q35-08b-v1 | 752.393.024 | no disponible | 0,914 exact-action (con subobjetivo) en AndroidControl | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | no disponible | Hugging Face |
| Otros ejecutores GUI de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la unica referencia directa es el modelo base Qwen3.5-0.8B, del que no se han proporcionado resultados de benchmarks.

## Limitaciones y advertencias

- El modelo solo funciona con el formato de prompt v1 compact-lines del proyecto Freefall; cualquier otro formato de entrada puede producir acciones invalidas.
- No realiza razonamiento ni planificacion: depende de un planificador externo que le proporcione subobjetivos; con solo el objetivo global la precision cae de 0,914 a 0,643.
- Las metricas publicadas son exact-action step accuracy offline sobre AndroidControl, no tasas de exito de tarea completa en entornos reales.
- Riesgo de alucinacion de acciones o elementos de interfaz no presentes en la pantalla; la decodificacion greedy y el limite de 48 tokens reducen la variabilidad pero no lo eliminan.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; el formato de prompt esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jica98/ff-exec-q35-08b-v1
- Repositorio Freefall: https://github.com/JICA98/freefall
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
