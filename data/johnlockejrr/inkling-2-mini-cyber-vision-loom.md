# johnlockejrr/Inkling-2-Mini-Cyber-vision-loom

## Resumen
Inkling-2-Mini-Cyber-vision-loom es un paquete de distribucion (no un modelo entrenado desde cero) publicado por el usuario johnlockejrr para ejecutar el modelo multimodal Inkling-2-Mini-Cyber en el runtime hrx-loom sobre hardware AMD Strix Halo. Combina los pesos de texto en cuantizacion UD-Q4_K_XL del repositorio base `johnlockejrr/Inkling-2-Mini-Cyber-GGUF` con un proyector multimodal compartido `mmproj-F16.gguf`, empaquetados en el formato propietario `model.json` que consume `loom-serve`.

El objetivo es habilitar inferencia con vision (entrada de imagenes) sobre una GPU integrada AMD mediante el backend `amdgpu://`, incorporando decodificacion especulativa con un drafter (etiqueta `speculative-decoding` y `dflash`) y un modo de razonamiento configurable por peticion (`reasoning_effort`). La especializacion declarada es ciberseguridad, aunque la model card no documenta el dataset de entrenamiento ni los benchmarks que respalden esa orientacion.

La relevancia es acotada: se trata de un artefacto de despliegue para un runtime concreto (hrx-loom 0.3.0) y un SoC concreto (Strix Halo), no de un modelo con paper, evaluacion publica ni ficha tecnica de entrenamiento. El repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere que los pesos reales se resuelven en tiempo de `loom-fetch` desde los origenes del paquete y no se alojan integramente en este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision); vision con ViT tipo CLS, pad-align y fusion de parches 2x2 compatible con `build_patch_merge_permute` de llama.cpp; proyector GELU-ERF |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y mmproj) empaquetados en `model.json` para runtime loom |
| Runtime / libreria | hrx-loom >= 0.3.0 (`loom-serve`) |
| Backend declarado | `amdgpu://` sobre AMD Strix Halo |
| Decodificacion especulativa | Si (drafter incluido en el paquete) |
| Modelo base | johnlockejrr/Inkling-2-Mini-Cyber-GGUF |

## Arquitectura y entrenamiento
La informacion disponible describe la arquitectura de despliegue, no la de entrenamiento. El componente de texto es un GGUF cuantizado en UD-Q4_K_XL procedente del repositorio base; el componente de vision es un ViT con token CLS, alineamiento por padding y fusion de parches 2x2 que replica el permute de llama.cpp, seguido de un proyector con activacion GELU-ERF. El chat usa plantilla Inkling con bloques `<|content_image|>` por parte del mensaje, lo que permite intercalar imagenes y texto en una misma conversacion.

El paquete incorpora decodificacion especulativa mediante un modelo drafter (etiquetas `speculative-decoding` y `dflash`), lo que reduce el coste por token en generacion autoregresiva al validar propuestas del drafter con el modelo principal. Tambien expone inyeccion de esfuerzo de razonamiento (`chat_template_kwargs.reasoning_effort`, con valor `"none"` para respuestas cortas), un mecanismo de control de presupuesto de pensamiento a nivel de peticion.

No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste especifico en ciberseguridad. La etiqueta `modelopt` sugiere el uso de herramientas de NVIDIA ModelOpt en alguna fase de cuantizacion o conversion, pero el detalle no se explicita.

## Capacidades
- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`POST /v1/chat/completions`).
- Entrada de imagenes a traves de partes `image_url` en el formato de mensajes de OpenAI, procesadas por el proyector multimodal F16.
- Razonamiento con esfuerzo configurable: modo de pensamiento activable o desactivable por peticion (`reasoning_effort: "none"`).
- Decodificacion especulativa integrada para acelerar la generacion.
- Especializacion declarada en ciberseguridad (segun etiquetas del autor; sin evaluacion publica disponible).
- Ejecucion en GPU AMD via backend `amdgpu://` con `pool_backing=fixed`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos de los del modelo base (no disponibles).

## Casos de uso
- Analisis de capturas y registros visuales en tareas de seguridad: el modelo acepta imagenes junto a texto, de modo que se le puede enviar una captura de una consola, un panel de alertas o un diagrama de red y pedirle un resumen o una interpretacion en el mismo turno.
- Asistencia en triaje de incidentes sobre estacion de trabajo AMD: al ejecutarse en Strix Halo con `loom-serve`, permite desplegar un asistente local sin dependencia de API en la nube, util para entornos con requisitos de confidencialidad.
- Revision de configuraciones y ficheros de infraestructura: con el modo de razonamiento activado, se le puede pedir que razone paso a paso sobre una configuracion pegada como texto y detecte desviaciones respecto a una linea base.
- Documentacion tecnica con soporte visual: generar explicaciones a partir de diagramas de arquitectura o esquemas de despliegue enviados como imagen, aprovechando el proyector multimodal.
- Prototipado rapido de asistentes conversacionales: la API compatible con OpenAI permite sustituir un endpoint remoto por este servidor local sin reescribir el cliente, util para pruebas de integracion.
- Evaluacion de pipelines de decodificacion especulativa: el paquete incluye drafter y configuracion de `completion_spin_ns`, lo que sirve para medir latencia y throughput en hardware AMD integrado antes de comprometer infraestructura mayor.
- Respuestas de baja latencia en consultas cortas: con `reasoning_effort: "none"` se evita el coste del modo de pensamiento, adecuado para clasificacion o extraccion de datos en linea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de latencia o throughput medidas.

## Requisitos de hardware
- VRAM estimada: no disponible con precision; los pesos de texto estan en UD-Q4_K_XL y el proyector en F16, pero el tamano total del modelo base no se declara. El repositorio figura con 0.0 GB, por lo que los pesos se resuelven en `loom-fetch` desde los origenes del paquete.
- GPU objetivo: AMD Strix Halo (GPU integrada, memoria unificada). El backend declarado es `amdgpu://`.
- Compatibilidad con GPU de consumidor dedicadas (RTX 4090, etc.): no documentada; el paquete esta construido especificamente para el runtime loom sobre AMD.
- Despliegue: `pipx install "hrx-loom[hf]>=0.3.0"`, seguido de `loom-fetch huggingface:johnlockejrr/Inkling-2-Mini-Cyber-vision-loom` y `loom-serve --model=./model.json '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Restriccion operativa: la model card indica servir solo un servidor ligado a GPU en Strix Halo de forma simultanea.
- Latencia y throughput: no disponibles; solo se expone el parametro `completion_spin_ns` para ajustar el bucle de espera de finalizacion.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (runtime loom sobre Strix Halo con vision y cuantizacion UD-Q4_K_XL), ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias
- No es un modelo original: es un paquete de distribucion sobre `johnlockejrr/Inkling-2-Mini-Cyber-GGUF`; las capacidades reales dependen del modelo base, cuyos detalles de entrenamiento no se documentan.
- Ausencia total de benchmarks: no hay evidencia publica del rendimiento en tareas de ciberseguridad, razonamiento o vision.
- Idiomas soportados no declarados: no se puede asumir un comportamiento multilingue correcto sin evaluacion previa.
- Longitud de contexto no declarada: planificar el diseno de prompts sin asumir una ventana concreta.
- Dependencia fuerte de un runtime especifico (hrx-loom >= 0.3.0) y de un SoC concreto (Strix Halo); no es portable a vLLM, TGI, llama.cpp estandar ni Ollama sin trabajo adicional.
- La etiqueta `inference: false` en los metadatos de Hugging Face indica que la inferencia no esta habilitada en el hub; el uso requiere el runtime loom local.
- Riesgo de alucinacion no cuantificado: sin evaluaciones publicadas no hay estimacion de tasa de error en dominios sensibles como seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la procedencia y los terminos del modelo base antes de un despliegue en produccion.
- El repositorio tiene 1 like y 658 descargas: baja validacion por parte de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-vision-loom
- Modelo base (GGUF): https://huggingface.co/johnlockejrr/Inkling-2-Mini-Cyber-GGUF
- Proyector multimodal: `@vision/mmproj-F16.gguf` dentro del repositorio base
- Pagina de apoyo del autor: https://ko-fi.com/johnlockejrr
- Paper, blog o demo oficial: no disponible
