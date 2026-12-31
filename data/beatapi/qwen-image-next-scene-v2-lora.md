# beatapi/qwen-image-next-scene-v2-lora

## Resumen

`beatapi/qwen-image-next-scene-v2-lora` es un adaptador LoRA de edicion de imagen orientado a continuidad de planos en storyboards, desarrollado por BeatAPI y publicado bajo licencia MIT. Se monta sobre el modelo base `Qwen/Qwen-Image-Edit-2509` y convierte una imagen de referencia en el siguiente plano de una narracion, manteniendo identidad del sujeto, vestuario e iluminacion mientras avanza el encuadre de camara y la accion.

El adaptador es la version 2 (checkpoint `step-3000`) de la familia Next-Scene, con rango 16 y pesos en BF16 verificados por SHA-256. Su aporte practico es evitar artefactos de barras negras típicos de la extension de imagen y permitir encadenar fotogramas de salida como entrada del siguiente paso, lo que facilita generar secuencias de varios planos coherentes en ComfyUI.

Su relevancia actual reside en la combinacion de un LoRA ligero (281,47 MB, repositorio de 0,3 GB) con un flujo de trabajo listo para usar de 30 nodos, lo que abarata la produccion de previsualizaciones de cine, animatica y guion grafico sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusion para edicion de imagen (base: Qwen-Image-Edit-2509) |
| Parametros totales | No disponible (LoRA de rango 16 con 1.680 tensores; el modelo base no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en los pesos publicados; no se indican otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`next-scene_lora-v2-3000.safetensors`), pipeline diffusers image-to-image |

## Arquitectura y entrenamiento

Es un LoRA de rango 16 con 1.680 tensores en precision BF16 (281,47 MB), aplicado sobre `Qwen/Qwen-Image-Edit-2509`. El adaptador se activa mediante un prefijo de disparo textual (`Next Scene:`) seguido de una indicacion explicita de movimiento de camara, de modo que la modificacion se concentra en la progresion de plano sin alterar la identidad del sujeto.

El checkpoint publicado corresponde al paso 3000 de la version 2. No se especifican en la informacion disponible el numero de imagenes o tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. El autor indica que los pesos originales de Next-Scene V2 provienen de `lovis93/next-scene-qwen-image-lora-2509` y que BeatAPI los reempaqueta con verificacion SHA-256 y un flujo de ComfyUI V2. La salida del apartado `8abf2306649a...` permite comprobar la integridad del archivo.

## Capacidades

- Edicion de imagen image-to-image para avanzar al siguiente plano de una escena conservando identidad, vestuario e iluminacion.
- Control de camara mediante texto: seguimiento lateral, corte a primer plano, retroceso aereo y otras direcciones especificadas en el prompt.
- Encadenamiento multi-plano: el fotograma de salida se reinyecta como entrada para construir storyboards secuenciales.
- Coherencia de narrativa visual en entornos cinematograficos, con mitigacion de artefactos de barras negras en la extension del encuadre.
- Soporte de flujo de inferencia en dos modos: 28 pasos estandar con CFG 4.0 y ruta rapida de 4 pasos con Lightning LoRA.
- Integracion con ComfyUI mediante un workflow de 30 nodos (`workflow_comfyui.json`) y con la libreria diffusers.
- No se documentan otras capacidades (vision generativa general, tool calling, agentes o procesamiento de audio) para este adaptador.

## Casos de uso

- Previsualizacion de storyboard en produccion audiovisual: a partir de un fotograma de referencia y un prompt con prefijo `Next Scene:`, el LoRA genera el plano siguiente manteniendo la continuidad de vestuario e iluminacion, lo que acelera la comunicacion entre guionistas y direccion de fotografia.
- Animatica de bajo presupuesto: con un fotograma por plano y el workflow de ComfyUI, se construye una secuencia animada a 1024×1024 o 1280×720 sin repetir el trabajo de disenar cada encuadre.
- Publicidad y e-commerce con continuidad de producto: se encadena un plano abierto del producto y se pide un primer plano del mismo articulo con cambios de camara, preservando el diseno y los colores.
- Iteracion rapida de planos en preproduccion: gracias a la ruta de 4 pasos con Lightning LoRA, se pueden generar decenas de variantes de encuadre por sesion para explorar decisiones de camara.
- Generacion de keyframes coherentes en pipelines de video a imagen: el LoRA sirve como etapa intermedia que produce los keyframes que luego alimentan un interpolador o un modelo de video.
- Reencuadre narrativo de material existente: tomando una imagen fija de archivo se generan planos derivados (primeros planos, planos generales) para montajes o presentaciones sin volver a rodar.
- Prototipado en la nube: el autor ofrece un ejemplo de API para ejecutar la generacion secuencial a 1K–2K sin GPU local, util para equipos que solo quieren validar el concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos del LoRA ocupan 281,47 MB en BF16; el requisito real de VRAM lo determina el modelo base Qwen-Image-Edit-2509, cuyos requisitos concretos no se detallan en la informacion disponible.
- GPU recomendadas: no disponible. El tamaño del adaptador permite cargarlo en cualquier GPU que ya ejecute el modelo base.
- Compatibilidad con GPU de consumo: no disponible por falta de datos del modelo base; el adaptador por si solo no anade requisitos apreciables.
- Despliegue: ComfyUI (workflow de 30 nodos incluido), diffusers y API en la nube del autor (BeatAPI).
- Latencia y throughput: no disponibles. La unica referencia temporal es el esquema de inferencia del workflow, con 28 pasos estandar o 4 pasos con Lightning LoRA y CFG 4.0.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rango / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beatapi/qwen-image-next-scene-v2-lora | LoRA de edicion de imagen | Qwen-Image-Edit-2509 | Rango 16, 281,47 MB | MIT | Hugging Face (0 descargas) |
| lovis93/next-scene-qwen-image-lora-2509 | LoRA de edicion de imagen | Qwen-Image-Edit-2509 | No disponible | No disponible | Hugging Face, pesos originales citados por el autor |
| Qwen/Qwen-Image-Edit-2509 | Modelo base de edicion de imagen | Propio | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no especifica sesgos conocidos, composicion del dataset ni riesgos de alucinacion; deben evaluarse en el uso real sobre el modelo base.
- El adaptador depende completamente de Qwen-Image-Edit-2509: sin ese modelo base no funciona, y sus limitaciones de contexto, idioma y resolucion se heredan.
- El LoRA esta especializado en continuidad de planos; fuera de ese dominio (edicion generica, tareas de texto o razonamiento) no se documenta su comportamiento.
- La fuerza recomendada (0,7–0,8) busca equilibrar identidad y movimiento de camara; valores fuera de ese rango pueden degradar la coherencia del sujeto o producir artefactos.
- Los prompts deben comenzar con el prefijo `Next Scene:` y una direccion de camara explicita; omitirlo puede reducir la calidad de la transicion.
- La licencia MIT del adaptador no aclara de forma automatica las condiciones del modelo base sobre el que se aplica; conviene revisar la licencia de Qwen-Image-Edit-2509 antes de un uso comercial en produccion.
- El repositorio registra 0 descargas y 0 likes en la fecha de la ficha, por lo que no existe validacion comunitaria amplia.
- La model card incluye codigo de ejemplo para una API de pago de terceros y enlaces promocionales; no forman parte del modelo y no deben interpretarse como requisitos tecnicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/qwen-image-next-scene-v2-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Pesos originales citados: https://huggingface.co/lovis93/next-scene-qwen-image-lora-2509
- API del autor (Qwen Image 2.1): https://beatapi.io/qwen-image-2-1-api
- API del autor (Qwen Image 3.5): https://beatapi.io/qwen-image-3-5-api
- Panel de claves de API: https://beatapi.io/dashboard/apikeys
