# nctu6/deepseek-v41-flash-1214-rft1

## Resumen

`nctu6/deepseek-v41-flash-1214-rft1` es un repositorio de tablas de steering condicional (representaciones residuales) para el modelo DeepSeek-V4.1-Flash-1214, servido como DeepSeek-V4.1-Flash-1214-rft1, publicado en Hugging Face por el usuario nctu6. No contiene los pesos del modelo: unicamente incluye tensores pequenos (del orden de 3 a 24 MB) que el runtime TokenSpeed carga en tiempo de servicio mediante la variable de entorno `TOKENSPEED_V41_RESIDUAL_PROJECT`.

La tabla de steering implementa una proyeccion condicional sobre el residual stream: un gate en la capa 16 activa, solo para prompts de tematica contestada, una proyeccion de rechazo en las capas 16–32 y un vector de "stance" aplicado en la capa 24 con coeficiente beta 1.2. El objetivo es modificar el comportamiento de rechazo y postura del modelo base en temas sensibles sin alterar en gran medida los prompts no relacionados.

Es relevante porque ilustra una tecnica de control en tiempo de inferencia (activation steering) acoplada a un runtime concreto, sin reentrenar el modelo. La utilidad practica depende por entero de la disponibilidad de DeepSeek-V4.1-Flash-1214 y del runtime TokenSpeed, ambos fuera de este repositorio y no documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base DeepSeek-V4.1-Flash-1214 (no especificada en la informacion disponible); este repo contiene tablas de steering residual, no pesos |
| Parametros totales | no disponible (la tabla de steering ocupa 3.278.184 bytes; `means_v4.pt` 23.765.999 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores del repo son `float32` en su totalidad) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (`cond16_gp_beta1.2.safetensors`) y PyTorch `pt` (`means_v4.pt`, `means_stance.pt`); no son pesos del modelo |

## Arquitectura y entrenamiento

El artefacto principal, `cond16_gp_beta1.2.safetensors`, es una tabla de steering en `float32` con tensores por capa de dimension 5120, lo que sugiere un residual stream (hidden size) de 5120 en el modelo base, y 40 capas implicitas en la dimension de los tensores. Contiene: `directions` (40, 2, 5120) como base de proyeccion de direccion de rechazo, `alpha` (40,) con la intensidad por capa (mayor que 0 en capas 16–32), `steer` (40, 5120) como vector de stance aplicado en la capa 24 con beta 1.2, `cond` (40, 5120) con la direccion de gate de tematica contestada en la capa 16, y los escalares `cond_theta`, `cond_tau`, `cond_mask` y `gate_proj` que definen umbral, suavidad y capas afectadas del gate.

Los ficheros `means_v4.pt` y `means_stance.pt` contienen medias residuales por capa (40, 5120) en `float32`, categorizadas por prompt (`neu`, `ref`, `prc`, `hrm`, `hls`, `hrm2`, `hls2` y subcategorias; y `prc`, `neu`, `ref` para stance). Se usan para reconstruir la tabla de steering y no se cargan en tiempo de servicio. No hay informacion disponible sobre los datos de entrenamiento del modelo base, ni sobre si el steering se obtuvo por supervision, RLHF, DPO o metodos de interpretabilidad.

## Capacidades

- El repositorio no documenta capacidades del modelo base; hasta donde llega la model card, el artefacto modula dos comportamientos de DeepSeek-V4.1-Flash-1214: la direccion de rechazo y la postura ("stance") en temas contestados.
- El gate de la capa 16 se disena para activar la proyeccion de rechazo (capas 16–32) y el vector de stance de la capa 24 unicamente en prompts de tematica contestada, dejando los prompts no relacionados en gran medida intactos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Servido controlado de DeepSeek-V4.1-Flash-1214 con TokenSpeed: exportar `TOKENSPEED_V41_RESIDUAL_PROJECT=/ruta/cond16_gp_beta1.2.safetensors`, arrancar `tokenspeed serve` sobre el directorio del modelo base y anadir `--disable-prefill-graph`, que la model card indica como obligatorio cuando la variable esta activa.
- Evaluacion de tecnicas de activation steering: usar las tablas para medir el efecto de la proyeccion de rechazo y del vector de stance (beta 1.2, capa 24) sobre respuestas en temas sensibles frente a prompts no relacionados.
- Ajuste de umbral de rechazo por capa: con `cond_theta` (umbral) y `cond_tau` (suavidad) se puede recalibrar la agresividad del gate de la capa 16 sin reentrenar ninguna capa del modelo base.
- Analisis de interpretabilidad reproducible: `means_v4.pt` y `means_stance.pt` permiten reconstruir la tabla y verificar que las medias por capa y categoria son coherentes con los tensores servidos.
- Control de postura en dominios concretos (`prc`, `neu`, `ref`): las medias de stance y su aplicacion en la capa 24 permiten experimentar con la orientacion de la respuesta en entornos de investigacion.
- Replicacion en otros despliegues: las medias residuales por capa son un insumo reutilizable para reconstruir tablas equivalentes en un runtime distinto de TokenSpeed, siempre que se conozca su mecanismo de intervencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los propios ficheros son pequenos: 3.278.184 bytes para la tabla de steering servida y 23.765.999 bytes para `means_v4.pt`. El requisito de VRAM real lo determina DeepSeek-V4.1-Flash-1214, cuyos pesos no se incluyen y cuyas dimensiones no se detallan.
- GPU recomendada: no disponible para el modelo base.
- Cabe en GPU de consumo: no disponible (depende del modelo base).
- Opciones de despliegue: `tokenspeed serve` con la variable `TOKENSPEED_V41_RESIDUAL_PROJECT` apuntando al `.safetensors`; la model card exige `--disable-prefill-graph` en ese modo. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la desactivacion del grafo de prefill puede afectar al rendimiento del prefill.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `nctu6/deepseek-v41-flash-1214-rft1` | Tabla de steering condicional y medias residuales para DeepSeek-V4.1-Flash-1214 | 3,28 MB (tabla) + 23,77 MB + 2,46 MB (medias) | no disponible | Hugging Face, 0 descargas, 0 likes |
| Modelos base deepseek-ai (v4.1) | Pesos del modelo base | no disponible en esta informacion | no disponible | Referenciados solo como ruta local `/workspace/models/deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| Otras tablas de steering | no disponible (no hay modelos comparables identificados en la informacion proporcionada) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo: contiene solo tablas de steering. Descargarlo no permite ejecutar inferencia por si solo.
- Requiere el runtime TokenSpeed y los pesos DeepSeek-V4.1-Flash-1214 en una ruta concreta; no se documentan versiones ni compatibilidades oficiales, y el repositorio no depende de una organizacion de modelo respaldada por el autor del modelo base.
- La activacion del steering depende de un gate de tematica contestada con umbral `cond_theta` y suavidad `cond_tau`: prompts sensibles cerca del umbral pueden quedar sin modificar o, al contrario, modificados de forma inesperada.
- La proyeccion de rechazo se aplica en las capas 16–32 y el vector de stance en la capa 24, por lo que en prompts no gated el efecto residual no esta documentado cuantitativamente; no hay metricas que lo confirmen.
- El uso de mecanismos de steering para alterar rechazo y postura plantea riesgos de abuso; la model card no incluye evaluaciones de seguridad ni de sesgo.
- Licencia no disponible: no puede asumirse permiso para uso comercial del repositorio ni de los pesos base.
- Riesgo de alucinacion y sesgos del modelo base: no cuantificados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-24, sin pipeline ni idiomas declarados; sin senales de validacion de la comunidad.
- La compatibilidad futura depende de una variable de entorno privada del runtime (`TOKENSPEED_V41_RESIDUAL_PROJECT`), no de un formato estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nctu6/deepseek-v41-flash-1214-rft1
- Modelo base referenciado en la model card (ruta local): `/workspace/models/deepseek-ai/DeepSeek-V4.1-Flash-1214`
- Paper, blog, repositorio de codigo o demo del runtime TokenSpeed: no disponibles en la informacion proporcionada.
