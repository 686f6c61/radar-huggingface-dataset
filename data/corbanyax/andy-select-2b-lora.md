# corbanyax/andy-select-2b-lora

## Resumen

Andy-Select 2B LoRA es un conjunto de adaptadores LoRA (v1, v2 y v3) que convierten el modelo base Qwen/Qwen3.5-2B en un selector de acciones de un solo paso para agentes Android que se ejecutan en el dispositivo. Dado un objetivo, el arbol de accesibilidad de la pantalla y una lista numerada de acciones permitidas, el modelo elige la siguiente accion y estima su confianza mediante puntuacion por log-verosimilitud, de modo que el agente puede actuar o ceder el control al usuario en los pasos dudosos.

Lo desarrolla el usuario corbanyax y se publica bajo licencia Apache-2.0 con el modelo base Qwen3.5-2B, tambien Apache-2.0. La relevancia esta en que un adaptador de 62,6 MB (15,6 millones de parametros entrenables) eleva la precision por paso en AndroidControl del 0,335 del modelo base en Q4_K_M al 0,635 (v1) y 0,655 (v2), superando tambien al Qwen3.5 4B Q4_K_M sin adaptador (0,501) con menos de la mitad del tamano en disco (1,27 GB frente a 2,74 GB).

Es un previsualizacion de investigacion orientada a agentes moviles pequenos y calibrados, no un chatbot general ni un planificador multi-paso. El repositorio contiene los adaptadores PEFT para inspeccionar, fusionar, reexportar o continuar el entrenamiento; la inferencia debe hacerse con los repositorios GGUF fusionados de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B con capas de atencion lineal; r 16, alpha 32, dropout 0, aplicado proyecciones de atencion, entrada/salida de atencion lineal y MLP de las capas decodificadoras |
| Parametros totales | 15,6 millones de parametros entrenables en el adaptador; parametros totales del modelo base fusionado no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores en safetensors; los GGUF publicados incluyen Q4_K_M (v1, v2), Q8_0 (v3) y BF16 |
| Idiomas soportados | Ingles (modelo centrado en ingles y entrenado solo con AndroidControl) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores en safetensors (PEFT); modelos fusionados en GGUF y safetensors |
| Libreria | peft 0.21.2 |
| Modelo base | Qwen/Qwen3.5-2B (revision exacta: 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA del modelo base Qwen3.5-2B, cuyo backbone combina atencion y atencion lineal. Los adaptadores (r 16, alpha 32, dropout 0) se aplican a las proyecciones de atencion, a las entradas y salidas de la atencion lineal y a las proyecciones MLP de las capas decodificadoras del modelo de lenguaje. Cada adaptador tiene 62,6 MB en safetensors y el repositorio incluye un `adapter_config.json`, un `MANIFEST.json` con SHA-256 de cada fichero y el estado del optimizador (`trainer.pt`) para reanudar el entrenamiento.

El entrenamiento se realizo sobre 67.907 pasos de entrenamiento de AndroidControl representados con dos plantillas de prompt distintas (prompt 1 para v1 y prompt 2 para v2/v3), con destilado de etiquetas suaves de un profesor propietario mezcladas con las respuestas oficiales. La v1 corresponde al mejor checkpoint de una ejecucion completa de 1.463 actualizaciones; la v2 es un checkpoint temprano (actualizacion 1.250, ejecucion detenida en 1.720 de 1.835); la v3 usa la misma plantilla de prompt 2 y etiquetas suaves de DeepSeek V4.1 Flash, y su mejor checkpoint alcanza 0,687 de precision en la validacion de AndroidControl (600 pasos). No se menciona RLHF ni DPO.

La fusion y conversion a GGUF requiere un ajuste manual del numero de bloques: tras fusionar, el modelo no tiene capa de prediccion multi-token, pero el conversor escribe `qwen35.block_count = 25` y `qwen35.nextn_predict_layers = 1`, lo que provoca el error `blk.24.attn_norm.weight not found` en llama.cpp. Hay que fijar ambos valores a 24 y 0 en el fichero BF16 antes de cuantizar.

## Capacidades

- Seleccion de acciones Android de un solo paso sobre un conjunto cerrado y numerado de candidatos, puntuada por log-verosimilitud.
- Estimacion de confianza calibrada para decidir si el agente actua o delega en el usuario (temperatura y umbral `tau80` ajustables).
- Lectura de texto: consume el arbol de accesibilidad de la pantalla y el objetivo, sin analisis de pixeles.
- Soporte de tool calling / function calling: no disponible de forma generica; la interfaz es la eleccion de candidatos.
- Razonamiento multi-paso y agentes autonomas: excluido explicitamente por el autor.
- Capacidades multilingues: solo ingles de forma practica; el entrenamiento y la evaluacion se hicieron unicamente sobre AndroidControl.
- Modo de pensamiento (etiquetas think): no disponible.
- Sin capacidades de vision, audio ni generacion de mensajes en la aplicacion de referencia: las restricciones de seguridad las impone la aplicacion, no el modelo.

## Casos de uso

- Agentes Android en el dispositivo: el modelo elige la siguiente accion de una lista cerrada construida por la aplicacion a partir del arbol de accesibilidad, con coste de inferencia minimo (1,27 GB en Q4_K_M) y puntuacion de confianza para derivar al usuario los pasos inciertos.
- Automatizacion de tareas repetitivas en movilidad: dado un objetivo acotado y acciones permitidas, el modelo selecciona el paso siguiente en flujos de configuracion o navegacion, y el agente ejecuta o consulta al usuario segun el umbral `tau80`.
- Investigacion en calibracion de agentes pequenos: el modelo permite reproducir el experimento y ajustar temperatura (T = 0,907 en los GGUF publicados) y umbral para reexportaciones propias.
- Evaluacion comparativa de adaptadores LoRA para seleccion de acciones: los adaptadores v1, v2 y v3 permiten medir el efecto de plantillas de prompt y destilado de etiquetas suaves con el mismo modelo base.
- Prototipos de asistentes moviles supervisados: el modelo puede integrarse como componente de eleccion en una aplicacion que exija confirmacion humana en acciones sensibles (envio de mensajes, borrados, compras, contraseñas o permisos), siguiendo las reglas que aplica la aplicacion.
- Formacion y experimentacion sobre AndroidControl: como referencia reproducible con los scripts indicados y el checkpoint de v3 con 0,687 de precision en validacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en una muestra de 2.003 pasos de test de AndroidControl. Precision por paso con puntuacion de candidatos:

| Modelo | Precision por paso | Tamano |
|---|---|---|
| Qwen3.5 2B Q4_K_M (base, sin adaptador) | 0,335 | 1,28 GB |
| Qwen3.5 4B Q4_K_M | 0,501 | 2,74 GB |
| Andy-Select v1 fusionado Q4_K_M | 0,635 | 1,27 GB |
| Andy-Select v2 fusionado Q4_K_M | 0,655 | 1,27 GB |
| Andy-Select v1 fusionado BF16 | 0,664 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- Un modelo fusionado cuantizado Q4_K_M ocupa 1,27 GB en disco; el BF16 completo no tiene tamano publicado en la informacion disponible.
- Cabe en GPU de consumo: por tamano, cualquier GPU con 4 GB o mas de VRAM deberia alojar la version Q4_K_M (por ejemplo, RTX 3050 8 GB, RTX 3060 12 GB, RTX 4090 24 GB); el autor no publica requisitos verificados.
- Para inferencia en servidor con BF16 se recomienda, de forma estimativa, una GPU con 8 GB o mas de VRAM; el autor no especifica modelos como A100 o H100.
- Opciones de despliegue: llama.cpp y llama-quantize para convertir y cuantizar; los GGUF de la familia incluyen un arranque rapido y `andy_select.py`. No se menciona compatibilidad verificada con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El repositorio de adaptadores incluye `trainer.pt` (pickle de PyTorch) para reanudar entrenamiento; no es necesario para inferencia y solo debe cargarse si se confia en su origen.

## Comparativa con modelos similares

| Modelo | Base / adaptador | Precision por paso (AndroidControl) | Tamano Q4_K_M | Licencia |
|---|---|---|---|---|
| Andy-Select v2 fusionado | Qwen3.5-2B + LoRA v2 | 0,655 | 1,27 GB | Apache-2.0 (adaptador y base) |
| Andy-Select v1 fusionado | Qwen3.5-2B + LoRA v1 | 0,635 | 1,27 GB | Apache-2.0 (adaptador y base) |
| Qwen3.5 4B Q4_K_M | Base sin adaptador | 0,501 | 2,74 GB | Apache-2.0 |
| Qwen3.5 2B Q4_K_M | Base sin adaptador | 0,335 | 1,28 GB | Apache-2.0 |

No se dispone de comparativas con otros modelos 2B o adaptadores de agentes moviles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo lee texto (arbol de accesibilidad), no pixeles; no tiene vision.
- La precision por paso no equivale al exito de la tarea completa.
- Parte de los errores medidos corresponden a ruido en las etiquetas de AndroidControl.
- Entrenado y evaluado unicamente en AndroidControl y centrado en ingles; el rendimiento fuera de ese dominio es desconocido.
- No es un chatbot general ni un planificador multi-paso; no debe usarse para operacion sin supervision.
- La aplicacion Andy impone reglas de seguridad (no enviar mensajes, no borrar, no comprar, no introducir contraseñas, no conceder permisos); el modelo no las garantiza por si mismo.
- La v2 es un checkpoint con parada temprana (1.720 de 1.835 actualizaciones).
- Las reexportaciones no seran identicas byte a byte a los GGUF publicados; hay que recalibrar T y `tau80` en validacion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia Apache-2.0 para el adaptador y el modelo base; conviene verificar los terminos del modelo base proporcionado por el autor en su propia ficha.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/corbanyax/andy-select-2b-lora
- Repositorio GGUF v3: https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- Repositorio GGUF v2: https://huggingface.co/corbanyax/andy-select-v2-2b-GGUF
- Repositorio GGUF v1: https://huggingface.co/corbanyax/andy-select-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Imagen de funcionamiento incluida en el repositorio: `assets/how-it-works.png`
