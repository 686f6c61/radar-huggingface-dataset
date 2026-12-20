# dag12yi/openee-circuit-qwen

## Resumen

OpenEE Circuit Sandbox Qwen es un modelo de generacion de texto experimental desarrollado por el usuario dag12yi, consistente en un ajuste fino (LoRA) de Qwen/Qwen2.5-0.5B-Instruct orientado a la generacion de comandos de diseno de circuitos dentro del entorno OpenEE Circuit Sandbox. El modelo se distribuye exclusivamente en formato ONNX con cuantizacion de pesos de 4 bits con signo agrupada, pensado para inferencia local en navegador mediante ONNX Runtime Web sobre CPU/WASM.

Con 0,5 mil millones de parametros, el modelo hereda la arquitectura transformer de Qwen2.5 y un contexto nativo de 32.768 tokens (segun las especificaciones de la familia Qwen2.5, no detalladas en la model card). Su relevancia radica en ser un ejemplo de despliegue de un LLM ajustado dentro de un navegador sin servidor, con un payload de inferencia de aproximadamente 294 MB y un grafo ONNX de 287.017.395 bytes.

El modelo es de uso experimental y no forma parte de CommWorld ni de otros laboratorios de OpenEE; el usuario debe optar explicitamente por descargarlo antes de que el navegador lo cargue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5 soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | Pesos de 4 bits con signo agrupada (grouped signed 4-bit), exportado a ONNX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (sandbox.onnx, 287.017.395 bytes) junto con sandbox.json, tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, fijado a la revision `7ae557604adf67be50417f59c2c2f167def9a775`. Sobre esa base se entreno un adaptador LoRA de rango 16 durante dos epocas en Kaggle con una GPU Tesla T4, usando 3.637 ejemplos de comandos de circuito generados y validados de forma sintetica. Los scripts de entrenamiento y exportacion se encuentran en el repositorio de OpenEE bajo `tools/openee-ai`.

Tras el ajuste fino, el modelo se exporto a ONNX con cuantizacion de pesos de 4 bits con signo agrupada para reducir el tamano del grafo a 287.017.395 bytes y el payload total de inferencia a unos 294 MB. La inferencia se ejecuta en el navegador con ONNX Runtime Web sobre CPU/WASM, lo que permite ejecucion local sin servidor; la primera peticion requiere conexion de red y los recursos pueden quedar retenidos en Cache Storage del navegador.

## Capacidades

- Generacion de texto conversacional orientada a comandos de diseno de circuitos.
- Generacion de comandos estructurados para el entorno OpenEE Circuit Sandbox.
- Ejecucion local en navegador mediante ONNX Runtime Web (CPU/WASM).
- Inferencia sin servidor, con descarga opt-in de los activos del modelo.
- Soporte multilingue: no disponible (no se especifica en la model card).
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de comandos de circuito en el navegador: el modelo interpreta peticiones en lenguaje natural del usuario y genera comandos que OpenEE valida antes de editar o simular el circuito, aprovechando la inferencia local con ONNX Runtime Web.
- Edicion asistida de esquematicos: el usuario describe cambios (anadir componentes, conectar nodos) y el modelo propone comandos que se comprueban en el editor de circuitos antes de aplicarse.
- Prototipado educativo de circuitos: al ejecutarse en el navegador con un payload de unos 294 MB, permite practicar diseno de circuitos sin infraestructura de servidor ni costes de API.
- Sandbox offline tras la primera carga: los activos pueden quedar en Cache Storage, lo que permite reutilizar el modelo en sesiones posteriores sin volver a descargarlo.
- Generacion de comandos para simulacion con ngspice: el modelo produce comandos que alimentan el flujo de validacion y simulacion, aunque no sustituye al solver ni a la validacion electrica.
- Integracion en herramientas web de diseno electronico: al distribuirse como ONNX con cuantizacion de 4 bits, puede incrustarse en aplicaciones web que ya usen ONNX Runtime Web para otras tareas de inferencia.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Exportacion ONNX en navegador |
|---|---|---|
| Conjunto independiente (36 ejemplos manuscritos, coincidencia exacta de salida completa) | 31/36 | 30/36 |
| Prompts de grafo independientes (12 ejemplos) | No disponible | 12/12 |

Estas evaluaciones son comprobaciones de desarrollo de alcance reducido, no benchmarks amplios de lenguaje ni de correccion electrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto; la inferencia se ejecuta en CPU/WASM del navegador con un payload de unos 294 MB.
- GPU recomendadas: no disponibles; el despliegue documentado es en CPU via ONNX Runtime Web.
- Cabe en GPU consumer: si, al tratarse de un modelo de 0,5 mil millones de parametros cuantizado a 4 bits, aunque no es el escenario documentado.
- Opciones de despliegue: ONNX Runtime Web (CPU/WASM) en navegador; tambien podria ejecutarse con ONNX Runtime en servidor, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenEE Circuit Sandbox Qwen | 0,5B (base Qwen2.5) | No disponible (base: hasta 32.768) | Apache-2.0 | ONNX 4-bit | Ajuste fino para comandos de circuito, inferencia en navegador |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | Hasta 32.768 tokens | Apache-2.0 | Safetensors, GGUF, etc. | Modelo base generalista de chat |
| Otros modelos de 0,5B para tareas de dominio | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo experimental: no se usa en CommWorld ni en otros laboratorios de OpenEE y requiere opt-in explicito del usuario.
- Riesgo de malinterpretar peticiones: la model card advierte que el modelo puede entender mal las solicitudes y que los resultados generados deben revisarse en el editor de circuitos.
- No sustituye la validacion electrica ni al solver ngspice; OpenEE valida comandos y conexiones antes de editar o simular.
- Evaluaciones muy reducidas (36 y 12 ejemplos) que no constituyen un benchmark amplio de lenguaje ni de correccion electrica.
- Idiomas soportados no especificados; el comportamiento multilingue no esta documentado.
- Datos de entrenamiento sinteticos: los 3.637 ejemplos fueron generados y validados automaticamente, lo que puede limitar la generalizacion a casos reales.
- La primera peticion requiere conexion de red para descargar los activos del modelo.
- Licencia Apache-2.0: se debe consultar LICENSE y NOTICE.txt para la atribucion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dag12yi/openee-circuit-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio OpenEE (scripts en `tools/openee-ai`): no disponible como URL en la informacion proporcionada
