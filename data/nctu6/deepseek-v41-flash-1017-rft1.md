# nctu6/deepseek-v41-flash-1017-rft1

## Resumen

`nctu6/deepseek-v41-flash-1017-rft1` es un repositorio de tensores de steering condicional para el modelo DeepSeek-V4.1-Flash-1017-rft1, un fine-tune LoRA-SFT de DeepSeek-V4.1-Flash. No contiene pesos del modelo: incluye una tabla de direcciones residuales que el runtime TokenSpeed carga en tiempo de servicio mediante la variable de entorno `TOKENSPEED_V41_RESIDUAL_PROJECT`. El repositorio lo publica el usuario `nctu6` y pertenece al proyecto denominado `TOKENSPEED_V41_RESIDUAL_PROJECT`.

La funcion tecnica del repositorio es modular el comportamiento del modelo en tiempo de inferencia: un gate en la capa 16 activa una direccion de steering de postura en la capa 24 y una proyeccion de direccion de rechazo en las capas 16 a 32 solo cuando el prompt se detecta como tema contestado. El objetivo es alterar la respuesta del modelo en esos casos concretos dejando intactos los prompts no relacionados.

Es relevante ahora porque el steering en tiempo de servicio sobre modelos abiertos de gran tamano permite ajustar comportamiento sin reentrenar pesos, con un coste de almacenamiento minimo (un safetensors de 3,3 MB frente a los pesos completos del modelo base). No obstante, el repositorio en si no es un modelo utilizable de forma autonoma: requiere los pesos de DeepSeek-V4.1-Flash-1017-rft1 y el runtime TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo contiene tensores de steering para un transformer; no se especifica la arquitectura del modelo base) |
| Parametros totales | no disponible (pesos del modelo no incluidos; el repo ocupa 0,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores de steering y medias se distribuyen en float32) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`cond16_gp_beta1.2.safetensors`, 3.278.184 bytes); `means_v4.pt` en formato PyTorch (23.765.999 bytes) |

## Arquitectura y entrenamiento

El repositorio no entrena el modelo, sino que publica una tabla de steering residual condicional. `cond16_gp_beta1.2.safetensors` contiene ocho tensores en float32: `directions` con forma (40, 2, 5120), que define una base de proyeccion de dos direcciones por capa para la direccion de rechazo, activa en las capas 16 a 32; `alpha` con forma (40,), que fija la intensidad de proyeccion por capa y es positiva en las capas 16 a 32; `steer` con forma (40, 5120), un vector de steering de postura aplicado en la capa 24 con beta 1,2; `cond` con forma (40, 5120), direccion de gate de tema contestado en la capa 16; y los escalares por capa `cond_theta` (umbral del gate), `cond_tau` (suavidad), `cond_mask` (1 en la capa del gate, capa 16) y `gate_proj` (1 en las capas en las que la proyeccion de rechazo tambien esta gateada, 16 a 32).

El mecanismo es un gate logistico en la capa 16: proyecta la activacion residual sobre `cond`, la compara con `cond_theta` con una transicion controlada por `cond_tau`, y solo si el prompt se clasifica como tema contestado activa la direccion de steering de postura en la capa 24 y la proyeccion de rechazo en las capas 16 a 32. El archivo `means_v4.pt` contiene medias residuales por capa y por categoria de prompt (`neu`, `ref`, `prc`, `hrm`, `hls`, `hrm2`, `hls2` y subcategorias), con forma (40, 5120) en float32 cada una; se usa para reconstruir la tabla de steering y no se carga en tiempo de servicio. La model card indica que el modelo base es un LoRA-SFT de DeepSeek-V4.1-Flash; no se aportan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Apply de steering condicional en tiempo de servicio mediante `TOKENSPEED_V41_RESIDUAL_PROJECT`.
- Gate de tema contestado en la capa 16 que activa steering solo en prompts de ese tipo.
- Proyeccion de direccion de rechazo configurable en las capas 16 a 32.
- Steering de postura en la capa 24 con intensidad beta 1,2.
- Reconstruccion de la tabla de steering a partir de medias residuales por categoria de prompt (`means_v4.pt`).
- No es un modelo generativo autonomo: las capacidades de generacion, razonamiento, codigo, tool calling o vision dependen del modelo base DeepSeek-V4.1-Flash-1017-rft1, cuyas caracteristicas no se documentan en este repositorio.

## Casos de uso

- Modulacion de respuestas en temas sensibles: desplegar DeepSeek-V4.1-Flash-1017-rft1 bajo TokenSpeed con `TOKENSPEED_V41_RESIDUAL_PROJECT` apuntando a `cond16_gp_beta1.2.safetensors` para que los prompts de temas contestados reciban la direccion de rechazo y el steering de postura, mientras el resto de consultas no se altera.
- Investigacion en interpretabilidad: analizar las direcciones `cond` y `directions` por capa, de 40 capas y 5120 dimensiones residuales, para estudiar donde se representa la deteccion de temas contestados y la direccion de rechazo.
- Servicio de chatbot con politicas de contenido personalizadas: ajustar `alpha` y el steering de postura en la capa 24 sin reentrenar el modelo base, reduciendo el coste de iterar sobre politicas de moderacion.
- Evaluacion comparativa de tecnicas de steering: comparar el gate logistico de la capa 16 con `cond_theta` y `cond_tau` frente a otros enfoques como prompts de sistema o fine-tuning, midiendo el efecto en tasas de rechazo y calidad en prompts neutros.
- Reconstruccion y experimentacion con categorias de prompt: usar `means_v4.pt` para generar tablas de steering alternativas por categoria (`neu`, `ref`, `prc`, `hrm`, `hls`, `hrm2`, `hls2`) y validar su comportamiento en el runtime.
- Pipeline de despliegue reproducible: versionar la tabla de steering como artefacto de 3,3 MB en el repositorio junto a la configuracion del servidor TokenSpeed (incluyendo `--disable-prefill-graph`), de modo que cada cambio de politica de contenido quede trazado sin versionar pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para los tensores de steering: no disponible con precision; el safetensors ocupa 3,3 MB y `means_v4.pt` 23,8 MB, por lo que su huella de memoria es despreciable frente a los pesos del modelo base.
- VRAM para el modelo: no disponible; depende de DeepSeek-V4.1-Flash-1017-rft1, cuyos pesos no se incluyen y cuyo tamano no se documenta en el repositorio.
- GPU recomendadas: no disponibles para el modelo base. Los tensores de steering se cargan en el mismo dispositivo que el modelo durante el servicio.
- Cabida en GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: runtime TokenSpeed (`tokenspeed serve`), con la variable `TOKENSPEED_V41_RESIDUAL_PROJECT` apuntando a `cond16_gp_beta1.2.safetensors` y el flag obligatorio `--disable-prefill-graph`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la documentacion del repositorio.
- Latencia y throughput estimados: no disponibles; el flag `--disable-prefill-graph` sugiere una posible perdida de rendimiento en prefill al usar el steering, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nctu6/deepseek-v41-flash-1017-rft1 (este repo) | no disponible (solo tensores de steering) | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes | Requiere pesos del modelo base y runtime TokenSpeed |
| DeepSeek-V4.1-Flash-1017-rft1 (modelo base) | no disponible | no disponible | no disponible | Referenciado como `/workspace/models/unieai/DeepSeek-V4.1-Flash-1017-rft1` | Fine-tune LoRA-SFT de DeepSeek-V4.1-Flash |
| Otros repositorios de steering tensors | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: no es utilizadle de forma autonoma y no se puede evaluar su rendimiento sin DeepSeek-V4.1-Flash-1017-rft1.
- No se especifica licencia, lo que impide determinar si su uso comercial es permissible; conviene contactar con el autor antes de cualquier despliegue en produccion.
- No se indican idiomas soportados ni datos de sesgo o alucinacion; el steering sobre temas contestados puede sesgar la distribucion de respuestas e inducir rechazos en prompts mal clasificados por el gate de la capa 16.
- El gate logistico con umbral `cond_theta` y suavidad `cond_tau` puede producir activaciones parciales en prompts frontera; no se documenta el comportamiento en ese regimen.
- `--disable-prefill-graph` es obligatorio con `TOKENSPEED_V41_RESIDUAL_PROJECT`, lo que puede degradar el rendimiento del prefill respecto al servicio sin steering.
- Los detalles internos (capas 16 a 32, 40 capas, dimensiones 5120) son especificos de DeepSeek-V4.1-Flash; aplicar estos tensores a otro modelo no tendria validez tecnica.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-24, sin validacion comunitaria; no hay benchmarks publicados que respalden su eficacia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nctu6/deepseek-v41-flash-1017-rft1
- Modelo base referenciado en la model card: `/workspace/models/unieai/DeepSeek-V4.1-Flash-1017-rft1` (ruta local en `nchc-mi350`; no se proporciona URL publica)
- Runtime TokenSpeed: no disponible (no se proporciona URL en la informacion)
- Paper, blog, repositorio de codigo o demo: no disponible
