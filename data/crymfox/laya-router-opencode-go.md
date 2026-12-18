# crymfox/laya-router-opencode-go

## Resumen

`laya-router-opencode-go` es un modelo de clasificacion y enrutamiento desarrollado por el usuario de Hugging Face `crymfox`, afinado sobre el checkpoint multilingue de Laya (`convaiinnovations/laya-multilingual`), cuyo encoder es `jhu-clsp/mmBERT-base` (ModernBERT, 322M parametros, licencia MIT). Su tarea es concreta: dado un prompt de usuario, seleccionar el unico modelo de un catalogo fijo de 27 opciones de OpenCode Go que deberia responderlo, mediante una eleccion K-way con descripciones de modelos orientadas a capacidades (sin politica de coste ni de cuota en las etiquetas).

El modelo forma parte de Laya, un motor de decision local: el enrutamiento se ejecuta en el dispositivo, sin servicio alojado. Es relevante ahora porque propone un enfoque de seleccion de modelos basado en capacidades frente a politicas de coste, y porque su evaluacion reporta una precision de eleccion de 0,6886 en 167 filas reservadas, frente a 0,0659 del checkpoint base (aleatorio = 1/27 = 0,0370). El autor advierte de que algunas entradas del catalogo han dejado el endpoint en vivo (por ejemplo `hy3`, eliminado el 2026-12-07), por lo que la seleccion debe validarse contra el catalogo activo en tiempo de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (mmBERT-base) con cabeza de clasificacion K-way sobre 27 opciones |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la pregunta de entrenamiento usa `head_max_len=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo base multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del checkpoint `convaiinnovations/laya-multilingual` (revision `d271d5625fc09acfb6e28398584275fdbec9134f`, 2026-12-02), que a su vez se apoya en el encoder `jhu-clsp/mmBERT-base` (ModernBERT, 322M, MIT). La tarea se formula como una eleccion K-way sobre un catalogo fijo de 27 modelos de OpenCode Go, con descripciones de modelo orientadas a capacidades y la pregunta de enrutamiento correspondiente (`questions.json`, `head_max_len=512`).

El entrenamiento se realizo el 2026-12-04 en Kaggle con 2xT4 gratuitas, usando la herramienta `laya-train`, perdida RLCD, 24 epocas y un conjunto de profesor de 552 filas repartidas en 23 categorias. No se reportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Seleccion de modelo: dado un prompt, elige una de 27 opciones de un catalogo fijo de OpenCode Go.
- Enrutamiento orientado a capacidades: las etiquetas describen para que es bueno cada modelo, sin incluir politica de coste ni de cuota.
- Ejecucion local: el enrutamiento corre en el dispositivo a traves del servidor HTTP de Laya, sin servicio alojado.
- Multilingue: hereda el caracter multilingue del checkpoint base `laya-multilingual` y del encoder mmBERT.
- Integracion con Laya: se sirve con `POST /v1/systemone` usando `"model": "router"` y el contenido de `questions.json` como campo `questions`.
- No se reportan capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de peticiones en un stack local de Laya: el modelo recibe el prompt del usuario y devuelve el modelo del catalogo que debe atenderlo, permitiendo despachar la peticion al endpoint adecuado sin consultar un servicio externo.
- Seleccion de modelo por capacidades en pipelines de agentes: cuando el criterio es "que modelo es mejor para esta tarea" y no el coste, el router elige entre las 27 opciones segun las descripciones de capacidades.
- Control de catalogo en produccion: el autor recomienda validar la eleccion contra el catalogo activo en tiempo de servicio, de modo que el router puede usarse como capa de decision previa a un gate que descarte modelos retirados (como `hy3`).
- Evaluacion y comparacion de politicas de enrutamiento: el modelo sirve como referencia capability-first frente a la variante `laya-router-opencode-go-frugal`, orientada a cuota, para medir diferencias de precision y consumo de allowance.
- Despliegue en contenedor con el stack compose de Laya: se monta el directorio del checkpoint en `/models/router` y se registra con `LAYA_EXTRA_MODELS`, con `LAYA_PRELOAD=1` para construir el modelo al arranque y evitar la carga perezosa en la primera peticion.
- Clasificacion de prompts en 23 categorias: el conjunto de entrenamiento cubre 23 categorias, por lo que el modelo puede emplearse para etiquetar o agrupar prompts antes de decidir el modelo destino.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia |
|---|---|---|
| Precision de eleccion en 167 filas reservadas | 0,6886 | Base: 0,0659; aleatorio: 0,0370 (1/27) |
| ECE en filas reservadas | 0,1605 | no disponible |
| Comprobacion en vivo con 29 prompts frente a la politica del profesor | 86,2% (25/29) | Base: 2/29 |
| Modelos distintos elegidos en la comprobacion en vivo | 16 | Sin colapso reportado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 321.908.998 parametros en safetensors y un repositorio de 2,0 GB, la inferencia en precision completa requiere del orden de 1,3 GB solo para pesos, mas overhead de activaciones.
- GPU recomendadas: el autor entreno en Kaggle con 2xT4 gratuitas; no se especifican GPU recomendadas para inferencia.
- GPU de consumo: por tamano (322M) es compatible con GPU de consumo, aunque no se detalla cuales.
- Opciones de despliegue: servidor HTTP de Laya (`laya-serve`), con montaje del checkpoint en `/models/router` y registro via `LAYA_EXTRA_MODELS`; `LAYA_PRELOAD=1` para carga al arranque. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-router-opencode-go | 321.908.998 | no disponible | Enrutamiento K-way sobre 27 modelos (capability-first) | apache-2.0 | Hugging Face, 55 descargas |
| laya-router-opencode-go-frugal | no disponible | no disponible | Enrutamiento sobre 12 modelos (allowance-first, 4,16x menos consumo de allowance) | no disponible | Hugging Face (mismo autor) |
| convaiinnovations/laya-multilingual | no disponible | no disponible | Checkpoint base multilingue de Laya | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | 322M | no disponible | Encoder multilingue ModernBERT (MIT) | MIT | Hugging Face |

## Limitaciones y advertencias

- El catalogo de 27 modelos puede quedar desactualizado: el autor indica que algunas entradas han salido del endpoint en vivo (por ejemplo `hy3`, eliminado el 2026-12-07) y recomienda validar la eleccion contra el catalogo activo en tiempo de servicio.
- Precision limitada: 0,6886 en 167 filas reservadas y ECE de 0,1605, lo que indica calibracion imperfecta de las probabilidades.
- El modelo esta disenado para una unica tarea (eleccion K-way sobre el catalogo de OpenCode Go); no es un modelo generativo general.
- No se reportan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma especificas.
- Licencia apache-2.0: permite uso comercial, pero el modelo base `convaiinnovations/laya-multilingual` no tiene licencia indicada en la informacion disponible, lo que conviene verificar antes de produccion.
- Dependencia de la herramienta y el formato de Laya: requiere la pregunta de entrenamiento (`questions.json`) y el endpoint `/v1/systemone`; no se documenta uso fuera de ese stack.
- El modelo se entreno con un conjunto de profesor de solo 552 filas y 23 categorias, lo que limita la cobertura de casos fuera de esa distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crymfox/laya-router-opencode-go
- Variante frugal: https://huggingface.co/crymfox/laya-router-opencode-go-frugal
- Repositorio Laya: https://github.com/NandhaKishorM/laya
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Checkpoint Laya: https://huggingface.co/convaiinnovations/laya
- Encoder mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
