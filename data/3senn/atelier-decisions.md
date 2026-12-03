# 3SENN/atelier-decisions

## Resumen

Atelier decisions es una familia de modelos pequenos de clasificacion y decision disenada para el navegador open source Atelier. Su funcion es resolver en local, sin enviar datos a ningun servidor, las decisiones rapidas que un navegador necesita tomar: si hay una respuesta pendiente, si un clic compraria o borraria algo, si una entrada es una busqueda o una pregunta, o que habilidad encaja mejor. La familia incluye cuatro variantes: atelier-nano (mmBERT-small, 22 capas, ONNX int8), atelier-mini (Qwen3.5-2B reentrenado como decider, en GGUF para llama.cpp), atelier-step (encoder de nano con tres cabezas para ejecutar un paso de navegador) y atelier-vision (torres de SigLIP 2 para preguntas sobre imagenes).

El modelo principal del repositorio, atelier-mini, parte de Qwen3.5-2B (y Qwen3.5-0.8B en versiones anteriores) y se destila desde pplx-decider-flash-v1.3 de Perplexity, complementado con preguntas numericas, de seguridad y de reglas cuyas respuestas se conocen por construccion. Se distribuye como GGUF con capas Q5_K_M y embeddings de 4 bits, con un readout de 255 codigos y atencion no causal, lo que permite una lectura tipo "decider" en lugar de generacion autoregresiva.

La relevancia actual reside en su enfoque on-device: modelos de 54 MB a 1.3 GB que responden en decenas o cientos de milisegundos en CPU convencional, con licencia Apache 2.0 y soporte multilingue en ingles, neerlandes, aleman, frances y espanol. Es un ejemplo practico de destilacion de un modelo mayor hacia clasificadores especializados que caben en el navegador y preservan la privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | atelier-nano: encoder transformer (mmBERT-small, 22 capas); atelier-mini: Qwen3.5-2B con atencion no causal y readout de 255 codigos; atelier-step: encoder de nano con tres cabezas; atelier-vision: dos torres SigLIP 2 |
| Parametros totales | 1.881.825.088 (safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 ONNX con tabla de embeddings de 4 bits (nano); GGUF Q5_K_M con embeddings de 4 bits (mini); q8 ONNX (vision) |
| Idiomas soportados | multilingual, en, nl, de, fr, es |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, GGUF, safetensors (checkpoints), PyTorch (.pt) |

## Arquitectura y entrenamiento

La familia combina cuatro arquitecturas segun la tarea. atelier-nano es un encoder mmBERT-small de 22 capas, exportado a ONNX int8 con tabla de embeddings de 4 bits (54 MB). atelier-mini parte de Qwen3.5-2B (Qwen3.5-0.8B en v0.4 y v0.5) y se lee con atencion no causal y un readout de 255 codigos, empaquetado como GGUF para llama.cpp (1.3 GB). atelier-step reutiliza el encoder de nano con tres cabezas que responden en una sola pasada: click/type/done/blocked, que control y que valor del planner va en cada campo (55 MB). atelier-vision usa las dos torres de SigLIP 2 con adaptadores entrenados: una imagen se convierte en vector una vez y cada respuesta posible es un texto corto contra el que se compara, de modo que un nuevo uso es una nueva pregunta, no un nuevo modelo (260 MB).

El entrenamiento se basa en destilacion desde pplx-decider-flash-v1.3 (con comprobacion contra pplx-decider-v1.3) y en preguntas numericas, de seguridad y de reglas con respuestas computadas o conocidas por construccion. atelier-step aprendio de acciones registradas de Mind2Web y de flujos generados en cinco idiomas; atelier-vision, de fotos de Open Images con etiquetas verificadas por humanos y de botones, documentos y paginas dibujados con sus respuestas. Los datasets declarados incluyen AmazonScience/massive, allenai/WildChat-1M, osunlp/Mind2Web, glaiveai/glaive-function-calling-v2, google/Synthetic-Persona-Chat, knowledgator/gliclass-v2.0 y MoritzLaurer/synthetic_zeroshot_mixtral_v0.1. Cada version se guarda completa bajo `releases/<version>/` con un `MANIFEST.json` que lista tamano y SHA-256 de cada fichero.

## Capacidades

- Clasificacion de decisiones de navegador: respuesta pendiente, clic con consecuencia (comprar o borrar), distincion entre busqueda y pregunta, y seleccion de habilidad.
- Respuesta a preguntas numericas y de seguridad con respuestas conocidas por construccion.
- Ejecucion de un paso de navegador en una pasada: tipo de accion (click, type, done, blocked), control objetivo y asignacion de valores del planner a cada campo.
- Preguntas sobre imagenes y busqueda por descripcion mediante emparejamiento imagen-texto (atelier-vision).
- Soporte multilingue en ingles, neerlandes, aleman, frances y espanol.
- Inferencia on-device en CPU sin envio de datos a servidores.
- Regla de fallback: cuando el modelo no esta seguro, decide la regla de Atelier.
- No se documentan capacidades de generacion abierta de texto, tool calling general ni razonamiento multi-paso fuera del flujo de navegador.

## Casos de uso

- Navegacion asistida on-device: atelier-step ejecuta pasos como "ordena esto" o "rellena este formulario" en unos 0.08 s sobre dos hilos de CPU, con un modelo de lenguaje para los casos en que no esta seguro.
- Clasificacion de intencion en buscadores y barras de direccion: atelier-nano distingue busqueda de pregunta en unos 10 ms por consulta, integrable directamente en el navegador.
- Deteccion de acciones destructivas o de compra: el modelo evalua si un clic compraria o borraria algo antes de ejecutarlo, como capa de seguridad de bajo coste.
- Gestion de notificaciones y respuestas pendientes: decide si una respuesta esta esperando al usuario, con contexto de conversacion, sin salir del dispositivo.
- Analisis de imagenes y busqueda visual: atelier-vision responde preguntas sobre una captura o pagina en unos 0.3 s por imagen, util para localizar botones o interpretar documentos.
- Asistencia a usuarios con requisitos de privacidad: al ejecutarse en local (54 MB a 1.3 GB), encaja en entornos donde no se permite enviar contenido de paginas a la nube.
- Enrutado de habilidades en agentes de navegador: selecciona que habilidad del sistema corresponde a una peticion antes de invocar un modelo mayor.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| atelier-nano: latencia por pregunta | ~10 ms en CPU convencional (ONNX Runtime) |
| atelier-mini v0.6: latencia por pregunta | 0.33-0.71 s en CPU |
| atelier-mini v0.5: latencia por pregunta | 0.14-0.33 s en CPU |
| atelier-step: latencia por paso | ~0.08 s en dos hilos de CPU |
| atelier-vision: latencia por imagen | ~0.3 s en dos hilos de CPU |
| atelier-vision: acierto en preguntas retenidas | 91 % |
| atelier-vision: acierto cuando decide | 95 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- atelier-nano: 54 MB, ejecutable en cualquier CPU convencional con ONNX Runtime; sin requisito de GPU.
- atelier-mini: 1.3 GB en GGUF Q5_K_M con embeddings de 4 bits; cabe en CPU y en GPU consumer con holgura (por ejemplo, RTX 3060 o superior), aunque esta disenado para CPU.
- atelier-step: 55 MB (360 MB con checkpoint), dos hilos de CPU suficientes.
- atelier-vision: 260 MB, dos hilos de CPU suficientes.
- Despliegue: ONNX Runtime para nano, step y vision; llama.cpp para mini.
- Throughput: no disponible mas alla de las latencias por consulta indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atelier-decisions (mini) | 1.881.825.088 en repo; 1.3 GB GGUF | no disponible | Clasificacion/decision on-device destilada de pplx-decider | Apache 2.0 | Hugging Face, GitHub |
| Qwen3.5-2B (modelo base) | 2B | no disponible | LLM generativo | no disponible en la informacion | Hugging Face |
| mmBERT-small (modelo base de nano) | no disponible | no disponible | Encoder multilingue | no disponible en la informacion | Hugging Face |
| SigLIP 2 base patch16-256 (base de vision) | no disponible | no disponible | Vision-lenguaje | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelos especializados en decisiones acotadas; no son LLM generativos de proposito general y no deben usarse para generacion abierta de texto.
- Cuando el modelo no esta seguro, la decision recae en la regla de Atelier, lo que puede introducir comportamiento determinista no aprendido.
- Las respuestas de entrenamiento se conocen por construccion; el rendimiento fuera de las familias de preguntas cubiertas puede degradarse.
- Idiomas limitados a ingles, neerlandes, aleman, frances y espanol; otros idiomas no estan soportados.
- No se han publicado evaluaciones de sesgo ni de alucinacion en la informacion disponible.
- La longitud de contexto no esta documentada, lo que dificulta planificar entradas largas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (Qwen3.5, mmBERT-small, SigLIP 2) y de los datasets empleados.
- El repositorio mezcla pesos, datos de entrenamiento y checkpoints; el tamano total (5.3 GB) exige descargar solo las carpetas necesarias.

## Enlaces

- Hugging Face: https://huggingface.co/3SENN/atelier-decisions
- GitHub del proyecto: https://github.com/3SENN/atelier-decisions
- Repositorio del navegador Atelier: https://github.com/3SENN/atelier
- Modelo maestro de destilacion: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo de comprobacion: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
