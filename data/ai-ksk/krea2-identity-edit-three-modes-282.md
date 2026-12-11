# AI-KSK/krea2-identity-edit-three-modes-282

## Resumen

Krea 2 Identity Edit v1.2 es una LoRA de edicion de imagen orientada a preservar la identidad del sujeto (rostro, peinado, pose, iluminacion) mientras se modifica ropa, accesorios o elementos del entorno. La publica el usuario AI-KSK en Hugging Face dentro de un paquete que no contiene pesos ni la propia LoRA, sino tres grafos de ComfyUI exportados (episodio 282) construidos sobre la misma LoRA: un editor de imagen unica, un editor con mascara y un editor de referencia con dos imagenes. El repositorio ocupa 0,0 GB y solo incluye los JSON de los flujos, tres imagenes promocionales y un manifiesto SHA256.

El modelo base sobre el que opera es `krea2_turbo_fp8_scaled.safetensors` (con alternativa `krea2_raw_bf16`), con un text encoder Qwen3-VL de 4B en fp8 y el VAE `qwen_image_HDR_vae_fp32_comfy`. La LoRA en si es `krea2_identity_edit_v1_2_fp16.safetensors`, aplicada a fuerza 1 en los tres flujos. Se trata, por tanto, de un artefacto de difusion texto-a-imagen con edicion condicionada por instruccion e imagen de referencia, no de un modelo de lenguaje.

La relevancia del paquete es practica: documenta tres patrones de edicion (imagen unica, mascara y doble referencia) con parametros concretos de muestreo (10 pasos, CFG 1, sampler euler, scheduler simple, denoise 1) y un control de fidelidad denominado ref_boost. El autor advierte explicitamente de que no se ejecuto inferencia para este paquete: no hay render, ni tiempos, ni cifras de VRAM, ni comparacion de calidad visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion (modelo base Krea 2 turbo) con LoRA de edicion por identidad; text encoder Qwen3-VL 4B; VAE Qwen-Image HDR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp8_scaled (base turbo), fp16 (LoRA), fp8_scaled (text encoder), fp32 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (referenciados, no incluidos); flujos en JSON de ComfyUI |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna de Krea 2 ni el proceso de entrenamiento de la LoRA. Lo que si se describe es la topologia de inferencia: un pipeline de difusion en ComfyUI donde el text encoder Qwen3-VL 4B procesa la instruccion en lenguaje natural y la imagen de referencia, el modelo base Krea 2 turbo genera latentes y el VAE Qwen-Image HDR los decodifica. La LoRA de identidad se inyecta a traves del nodo `Krea2EditModelPatch`, que ademas expone el parametro ref_boost (el "dial de fidelidad") y el modo de una o dos imagenes.

El nodo `Krea2EditGroundedEncode` se encarga de la codificacion condicionada por la instruccion y la referencia. Los tres flujos comparten muestreo: KSampler a 10 pasos, CFG 1, sampler euler, scheduler simple y denoise 1, coherente con un modelo turbo destilado para pocos pasos. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de decodificacion. La nota del dial de fidelidad indica que 1.0 reproduce el comportamiento de la version v1.1, 4.0 es el preset recomendado y valores muy altos sobre-copian la referencia y rompen las eliminaciones de elementos.

## Capacidades

- Edicion de imagen por instruccion en lenguaje natural preservando la identidad del sujeto (rostro, expresion, peinado, pose e iluminacion).
- Edicion de imagen unica con referencia opcional de segunda imagen (grupo 2 del flujo 01, guardado en bypass).
- Edicion localizada mediante mascara con crecimiento configurable (`GrowMask` expand 6 y taper activado).
- Transferencia de atributos entre dos imagenes: el flujo 03 traslada un conjunto deportivo completo de la imagen B a la persona de la imagen A manteniendo identidad facial y escena original.
- Control granular de fidelidad a la referencia mediante ref_boost (valores documentados: 1.0, 3 y 4).
- Instrucciones con listas explicitas de elementos a preservar (rostro, maquillaje, ropa, fondo, iluminacion).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision analitica, audio ni modo thinking: es un modelo de generacion/edicion de imagen.

## Casos de uso

- Edicion de producto con modelo humano: sustituir un envase por un tubo de clean-beauty manteniendo la cara, la sonrisa, la pose y la iluminacion de la modelo, tal como plantea el prompt guardado en el flujo 01. Adecuado porque la LoRA esta disenada precisamente para conservar identidad mientras cambia el objeto.
- Retoque de moda y e-commerce: cambiar prendas o accesorios sobre una foto existente sin rehacer la sesion. El flujo 01 con ref_boost 4 permite introducir cambios de vestuario preservando el encuadre original.
- Transferencia de outfit entre imagenes: llevar un conjunto completo de una imagen de referencia (imagen B) a una persona en una escena propia (imagen A) con el flujo 03 en modo dos imagenes, util para catalogos y probadores virtuales.
- Edicion localizada de accesorios: anadir gafas de sol de ojo de gato con el flujo 02 y una mascara ajustada con GrowMask, manteniendo maquillaje, peinado y fondo intactos. Apropiado cuando solo debe cambiar una region pequena.
- Correccion de elementos no deseados en retratos: el dial de fidelidad documenta que valores moderados permiten eliminaciones; con ref_boost cercano a 3-4 se puede quitar un objeto sin arrastrar la identidad del sujeto.
- Prototipado de variantes creativas en estudio: generar varias propuestas de estilismo sobre la misma persona para revision interna antes de una sesion fotografica real, reutilizando el mismo grafo y cambiando solo el prompt de instruccion.
- Integracion en pipelines de ComfyUI para produccion de contenido: los flujos son JSON exportados y pueden versionarse con el manifiesto SHA256 incluido, lo que facilita la reproducibilidad del grafo (no de los pesos, que no se distribuyen aqui).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto inferencia para este paquete: no hay render, ni tiempos, ni cifras de VRAM, ni comparacion de calidad visual.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica cifras y el paquete no incluye pesos que permitan medirla.
- GPU recomendadas: no disponible. Depende del modelo base Krea 2 turbo en fp8 y del text encoder Qwen3-VL 4B, pero no se documenta el perfil de memoria.
- Compatibilidad con GPU de consumo: no confirmada. La presencia de un text encoder de 4B en fp8 y un VAE en fp32 sugiere requisitos propios de pipelines de difusion de imagen, pero sin datos verificables.
- Opciones de despliegue: ComfyUI es el unico entorno documentado, con nodos personalizados `Krea2EditGroundedEncode` y `Krea2EditModelPatch` mas `KSampler`, `LoadImage`, `GrowMask` y `SaveImage`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Resolucion de entrada recomendada por las notas del flujo 03: alrededor de 1 MP, y como maximo ~1,5 MP para entradas con dos personas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de edicion por identidad, por lo que no es posible establecer una comparacion con cifras verificables.

## Limitaciones y advertencias

- El repositorio no contiene pesos, LoRA ni medios de entrada: solo flujos JSON, portadas y un manifiesto SHA256. No es ejecutable por si mismo.
- No se ejecuto inferencia para el paquete; cualquier expectativa de calidad, velocidad o consumo es una extrapolacion no verificada.
- Licencia no declarada: no hay base explicita para uso comercial. Hay que resolver la licencia del modelo base Krea 2, de la LoRA y del text encoder Qwen3-VL por separado antes de producir.
- Las dependencias citadas (nodos personalizados, versiones de safetensors) no garantizan versiones instaladas, hashes ni soporte de hardware; deben resolverse en el entorno propio.
- El dial de fidelidad advierte de que valores muy altos sobre-copian la referencia y rompen las eliminaciones de elementos; 4.0 es el preset recomendado y 1.0 replica v1.1.
- En el editor con mascara, un GrowMask demasiado ajustado produce costuras visibles y uno demasiado amplio edita zonas no deseadas; no hay ninguna afirmacion de precision de mascara.
- El comportamiento en modo dos imagenes depende de la implementacion exacta de `Krea2EditModelPatch` y debe verificarse con material propio.
- Los prompts, imagenes y referencias guardados son contenido de demostracion del autor; las notas de los nodos describen intencion, no comportamiento medido.
- Riesgo de sesgo y de alucinacion visual: no documentado en la informacion disponible, pero inherente a los modelos de difusion entrenados con datos no descritos.
- Los enlaces de RunningHub incluyen un codigo de invitacion que puede beneficiar al autor.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/krea2-identity-edit-three-modes-282
- Tutorial en video: https://youtu.be/CU1UKxjWBRo
- Video en Bilibili: https://www.bilibili.com/video/BV1bJgy6eEei/
- RunningHub internacional, flujo 01: https://www.runninghub.ai/post/2080144267242422274?inviteCode=rh-v1111
- RunningHub China, flujo 01: https://www.runninghub.cn/post/2079889925343891458/?inviteCode=rh-v1111
- Civitai, flujo 01: https://civitai.com/models/3033050
- RunningHub internacional, flujo 02: https://www.runninghub.ai/post/2080144274498277378?inviteCode=rh-v1111
- RunningHub China, flujo 02: https://www.runninghub.cn/post/2079889918284877826/?inviteCode=rh-v1111
- Civitai, flujo 02: https://civitai.com/models/3033052
- RunningHub internacional, flujo 03: enlace truncado en la informacion disponible
