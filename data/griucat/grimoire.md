# griucat/grimoire

## Resumen

Grimoire es un ajuste fino (fine-tune) del modelo LiquidAI/LFM2.5-350M desarrollado por el usuario griucat. Su proposito es convertir una frase en lenguaje natural (por ejemplo, "the eruption in pompei") en una secuencia de llamadas a herramientas (tool calls) con nombres como `scene`, `style`, `field`, `tiles`, `particles`, `motion`, `adjust` u `overlay`, que una pequena secuencia de comandos incrustada en una pagina web aplica para reestilizarla visualmente.

El modelo se distribuye en formato ONNX cuantizado q4f16 para ejecutarse directamente en el navegador mediante Transformers.js, con soporte para WebGPU o WASM. El repositorio ocupa aproximadamente 0,3 GB, lo que lo hace viable como componente de cliente sin necesidad de servidor. Esta pensado para el sitio web griu.dev, donde actua como motor de interpretacion de instrucciones de estilo.

Al estar basado en LFM2.5-350M, hereda la arquitectura y la licencia del modelo original (LFM Open License v1.0), pero el ajuste fino especializa su comportamiento en la generacion de tool calls estructuradas para un conjunto cerrado de acciones de restilizado web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de LiquidAI/LFM2.5-350M) |
| Parametros totales | No disponible (modelo base de 350M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16 ONNX |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (Transformers.js) |

## Arquitectura y entrenamiento

Grimoire es un fine-tune de LiquidAI/LFM2.5-350M, un modelo de 350 millones de parametros de la familia LFM2.5 de LiquidAI. La model card no detalla la arquitectura interna del modelo base ni los hiperparametros del ajuste fino, por lo que no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El entrenamiento se realizo sobre el dataset griucat/grimoire, que contiene pares de peticiones en lenguaje natural y las correspondientes secuencias de tool calls. Las herramientas disponibles en el ajuste son `scene`, `style`, `field`, `tiles`, `particles`, `motion`, `adjust` y `overlay`. El modelo se exporta a ONNX en cuantizacion q4f16 para su ejecucion en navegador con Transformers.js, lo que implica una innovacion practica: inferencia local en cliente con WebGPU o WASM sin dependencia de un servidor.

## Capacidades

- Generacion de tool calls estructuradas a partir de una frase en lenguaje natural.
- Interpretacion de peticiones de estilo visual para paginas web.
- Ejecucion en navegador mediante Transformers.js (WebGPU o WASM).
- Salida orientada a un conjunto cerrado de ocho herramientas de restilizado.
- Modelo conversacional y de generacion de texto (pipeline text-generation).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Restilizado de paginas web bajo demanda: el modelo recibe una frase como "the eruption in pompei" y devuelve tool calls que un script aplica para cambiar escena, estilo, campos, particulas, movimiento y superposiciones. Es adecuado porque el ajuste fino especializa la salida en el esquema exacto de herramientas.
- Personalizacion visual en el cliente: al ejecutarse con Transformers.js en WebGPU o WASM, permite ofrecer temas y efectos sin enviar peticiones a un servidor, reduciendo latencia y coste de infraestructura.
- Prototipado de interfaces generativas: desarrolladores pueden integrar el modelo en demos o sitios personales para explorar interacciones de estilo controladas por lenguaje natural.
- Educacion y divulgacion: sirve como ejemplo practico de fine-tuning de un modelo de 350M para una tarea de tool calling cerrada y desplegable en navegador.
- Automatizacion de tareas de diseno ligero: genera secuencias de ajustes (`adjust`, `overlay`, `motion`) aplicables a plantillas web sin intervencion manual.
- Experimentacion con cuantizacion ONNX q4f16: util para evaluar el rendimiento de modelos pequenos en WebGPU/WASM y comparar latencia frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB en cuantizacion q4f16 ONNX, por lo que el modelo cabe en memoria de navegador y en GPU integradas.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecutarse en navegador con WebGPU o WASM, por lo que cualquier GPU compatible con WebGPU es candidata.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 350M en q4f16 (0,3 GB), es viable en GPU integradas y dedicadas de gama baja.
- Opciones de despliegue: Transformers.js (WebGPU o WASM) en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| griucat/grimoire | No disponible (base 350M) | No disponible | LFM Open License v1.0 | Hugging Face, ONNX q4f16 |
| LiquidAI/LFM2.5-350M | 350M | No disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos de 350M para tool calling | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al generar tool calls sobre un conjunto cerrado de herramientas, puede producir llamadas invalidas o parametros incorrectos.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: LFM Open License v1.0; es necesario revisar los terminos del modelo base para uso comercial.
- Caveat para produccion: el modelo esta especializado en un esquema concreto de ocho herramientas y en el sitio griu.dev; su uso fuera de ese contexto requerira reentrenamiento o validacion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/griucat/grimoire
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/griucat/grimoire
- Sitio donde se usa: https://griu.dev
