# flozi00/Qwen4-35B-A3B-Uncensored-LoRA-3d

## Resumen

Qwen4-35B-A3B-Uncensored-LoRA-3d es un adaptador LoRA publicado por el usuario flozi00 en Hugging Face. No se trata de un modelo completo, sino de un adaptador derivado del repositorio `OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA`, que a su vez se apoya en una base Qwen4 de 35 mil millones de parametros totales con 3 mil millones activos (arquitectura MoE, segun la nomenclatura del nombre).

El proposito concreto de esta publicacion es de ingenieria de compatibilidad: adaptar el formato de los tensores del adaptador para que pueda cargarse en el cargador de LoRA fusionado de vLLM para capas MoE. El adaptador original solo entrena `mlp.experts.down_proj` en disposicion 3D, lo que provoca que la conversion interna de vLLM (`_convert_3d_to_2d_moe_lora`) falle porque exige tambien el par fusionado gate/up. Esta copia anade los tensores `mlp.experts.base_layer.lora_{A,B}` como ceros para que la conversion genere `[w1=0, w2=down, w3=0]` y el adaptador cargue sin cambios numericos.

Es relevante para quienes despliegan adaptadores LoRA sobre modelos MoE en vLLM y se encuentran con el error de asercion en `FusedMoEWithLoRA.set_lora`. El repositorio es muy pequeno (0,3 GB) y no incluye pesos base, solo el adaptador. No hay informacion publicada sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (Qwen4-35B-A3B) |
| Parametros totales | 35B en el modelo base (adaptador: no disponible) |
| Parametros activos | 3B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo entrenado desde cero. El modelo base implicito es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, segun la convencion de nombres `35B-A3B`. El adaptador upstream solo entrena la proyeccion descendente de los expertos (`mlp.experts.down_proj`) en formato 3D.

La contribucion de esta version es puramente estructural: se anaden tensores `lora_A` y `lora_B` para la capa base de los expertos inicializados a cero, de modo que la conversion de vLLM a formato 2D fusionado produzca `[w1=0, w2=down, w3=0]`. El resto de tensores son byte a byte identicos al adaptador original. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no verificables en la informacion disponible).
- El adaptador upstream se denomina "Uncensored", lo que sugiere un ajuste orientado a reducir rechazos de contenido, aunque no se detalla la metodologia.
- Soporte de tool calling, agentes, vision o audio: no disponible.
- Capacidades multilingues: no disponible.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Despliegue de adaptadores LoRA sobre MoE en vLLM: sirve como referencia para resolver el fallo de conversion 3D a 2D en `FusedMoEWithLoRA`, anadiendo los tensores gate/up a cero.
- Reproduccion de pipelines de inferencia con adaptadores no oficiales: permite cargar el adaptador `OpenUncensored` en vLLM sin modificar el codigo del motor.
- Investigacion sobre ajuste fino con LoRA en capas de expertos: util para estudiar como afecta entrenar solo `down_proj` frente a entrenar el par gate/up.
- Pruebas de compatibilidad de cargadores: banco de pruebas para validar el comportamiento de `_convert_3d_to_2d_moe_lora` con adaptadores parciales.
- Evaluacion de modelos "uncensored": permite comparar el comportamiento del adaptador original frente al modelo base en tareas de rechazo de contenido.
- Integracion en entornos de investigacion que requieran adaptadores ligeros (0,3 GB) sobre un MoE de 35B sin duplicar pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; requiere ademas el modelo base Qwen4-35B-A3B completo para inferencia.
- VRAM estimada para el modelo base: no disponible con precision; un MoE de 35B totales y 3B activos suele requerir entre 20 y 70 GB segun cuantizacion, pero no hay datos confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM es el motor objetivo explicito de esta conversion (cargador de LoRA fusionado para MoE).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-LoRA-3d (este) | 35B base / 3B activos | no disponible | no disponible | Adaptador LoRA compatible con vLLM MoE |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | 35B base / 3B activos | no disponible | no disponible | Adaptador upstream, solo `down_proj`, falla en vLLM |
| Modelo base Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | Pesos completos, sin ajuste uncensored |

## Limitaciones y advertencias

- No es un modelo autonomo: sin los pesos base de Qwen4-35B-A3B no puede ejecutarse.
- El adaptador solo modifica `down_proj`; las capas gate/up se anaden a cero y no aportan aprendizaje.
- La etiqueta "Uncensored" implica posible reduccion de filtros de seguridad; riesgo elevado de generar contenido danino o inapropiado en produccion.
- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribucion.
- Riesgo de alucinacion y sesgos del modelo base: no documentado.
- Idiomas y contexto no especificados; no apto para planificacion de produccion sin validacion previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- Fecha de creacion futura (2026-12-13) en los metadatos, lo que sugiere datos inconsistentes o de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/flozi00/Qwen4-35B-A3B-Uncensored-LoRA-3d
- Adaptador upstream: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Documentacion de vLLM sobre LoRA en MoE: no disponible en la informacion proporcionada.
