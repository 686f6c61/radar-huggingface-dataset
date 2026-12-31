# beatapi/qwen-image-edit-2511-multiple-angles-lora

## Resumen

`beatapi/qwen-image-edit-2511-multiple-angles-lora` es un adaptador LoRA de control de camara multiangulo para el modelo de edicion de imagen `Qwen/Qwen-Image-Edit-2511`. Lo publica el usuario beatapi y su autoria original corresponde a los pesos de `fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA`, reempaquetados con verificacion SHA-256 y un flujo de trabajo listo para importar en ComfyUI. El adaptador anade una gramatica estructurada de 96 poses de camara (8 azimuts x 4 elevaciones x 3 distancias) mediante un token de instancia `<sks>`.

El problema que resuelve es el control preciso del punto de vista en edicion de imagen: permite rotar productos o personajes a angulos concretos (por ejemplo, de una vista frontal a una vista trasera de 180 grados) preservando la geometria del sujeto, algo relevante para catalogos de comercio electronico, validacion de assets 3D y generacion de hojas de personaje consistentes.

El adaptador ocupa 281,47 MB en precision BF16, con rango 16 y 1.680 tensores, y se distribuye bajo licencia Apache-2.0 en formato safetensors compatible con la libreria diffusers. El repositorio completo pesa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusion Qwen-Image-Edit-2511 |
| Parametros totales | No disponible (adaptador de 1.680 tensores, rango 16; el modelo base no se detalla) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (los prompts del ejemplo estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (281,47 MB, BF16, SHA-256 prefijo `42426ded4e25...`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 con 1.680 tensores que se carga sobre el pipeline `QwenImageEditPlusPipeline` del modelo base `Qwen/Qwen-Image-Edit-2511`. La innovacion principal es la definicion de una gramatica de camara estructurada de 96 poses: el prompt debe formatearse como `<sks> [azimut] [elevacion] [distancia]`, con 8 azimuts (`front view`, `front-right quarter view`, `right side view`, `back-right quarter view`, `back view`, `back-left quarter view`, `left side view`, `front-left quarter view`), 4 elevaciones (`low-angle shot` a -30 grados, `eye-level shot` a 0 grados, `elevated shot` a +30 grados, `high-angle shot` a +60 grados) y 3 distancias (`close-up`, `medium shot`, `wide shot`).

No se documentan en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de refinamiento como RLHF o DPO, que por otra parte no son habituales en adaptadores LoRA de difusion. Los ajustes de inferencia recomendados son fuerza de LoRA entre 0,85 y 1,0 (1,0 para giros estrictos de 90 y 180 grados, 0,8 para desplazamientos sutiles), 28 pasos con CFG 4,0, planificador `euler` con `simple`, y resolucion de entrada de 1024x1024 o 1328x1328.

## Capacidades

- Edicion de imagen a imagen con control de camara en 96 poses estructuradas (8 azimuts x 4 elevaciones x 3 distancias).
- Rotacion controlada de sujetos: giros de 90 y 180 grados con fuerza de LoRA 1,0.
- Preservacion de la geometria de productos y personajes entre vistas.
- Control de angulo de vision vertical: desde contrapicado de -30 grados hasta picado de +60 grados.
- Control de encuadre por distancia: primer plano, plano medio y plano general.
- Integracion nativa con diffusers (`QwenImageEditPlusPipeline`) y con ComfyUI (archivo `workflow_comfyui.json` incluido).
- Etiquetado por token de instancia `<sks>` para activar el comportamiento del adaptador.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni audio.

## Casos de uso

- Catalogos de comercio electronico: generar vistas de 3/4, traseras y laterales de un producto a partir de una unica foto, usando prompts como `<sks> front-right quarter view elevated shot medium shot`, para completar galerias de producto sin sesion fotografica adicional.
- Verificacion de assets 3D: renderizar la vista trasera o lateral de un modelo para comprobar coherencia geometrica con `<sks> back-left quarter view eye-level shot wide shot`, reduciendo el trabajo manual de revision.
- Fichas de personaje consistentes: producir hojas de rotacion (turnaround) con azimuts fijos a 45 grados de separacion para animacion, videojuegos o ilustracion, manteniendo la identidad del personaje entre poses.
- Empaquetado y publicidad: planos heroicos en contrapicado (`low-angle shot close-up`) de envases o packaging para piezas de marketing, con control fino del angulo vertical.
- Prototipado de escenas con ComfyUI: importar el flujo `workflow_comfyui.json` y encadenar pasos de edicion para explorar angulos alternativos de una misma imagen de referencia antes de elegir el definitivo.
- Documentacion tecnica y manuales: generar vistas picadas o laterales de componentes mecanicos a partir de una foto frontal, utiles para ilustrar guias de montaje o reparacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 281,47 MB en BF16; el requisito real de VRAM lo determina el modelo base `Qwen/Qwen-Image-Edit-2511`, cuyo peso no se detalla en la informacion proporcionada.
- No se indican GPU recomendadas ni estimaciones de latencia o throughput en la informacion disponible.
- No se documenta si el pipeline completo cabe en GPU de consumo; el autor recomienda resoluciones de 1024x1024 o 1328x1328, lo que sugiere que el uso local exige una GPU con VRAM suficiente para modelos de difusion de gran tamano.
- Opciones de despliegue documentadas: diffusers (`QwenImageEditPlusPipeline` con `load_lora_weights`) y ComfyUI (copiar el `.safetensors` a `ComfyUI/models/loras/` e importar `workflow_comfyui.json`).
- Alternativa sin GPU local: API en la nube de BeatAPI (`https://api.beatapi.io`, modelos `qwen-image-2.1` y `qwen-image-3.5`), que segun la model card permite generacion y edicion con multiples referencias a 1K-2K.

## Comparativa con modelos similares

| Modelo | Tipo | Control de camara | Licencia | Disponibilidad |
|---|---|---|---|---|
| `beatapi/qwen-image-edit-2511-multiple-angles-lora` | LoRA sobre Qwen-Image-Edit-2511 | 96 poses (8 azimuts x 4 elevaciones x 3 distancias) | Apache-2.0 | Hugging Face (diffusers, ComfyUI, API BeatAPI) |
| `fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA` | LoRA original del mismo adaptador | 96 poses (mismo esquema) | No disponible en la informacion proporcionada | Origen de los pesos; no se detalla disponibilidad |
| `Qwen/Qwen-Image-Edit-2511` | Modelo base de edicion de imagen | Sin control de camara estructurado documentado | No disponible en la informacion proporcionada | Hugging Face (requerido por el LoRA) |

No se dispone de datos comparativos de rendimiento ni de otros adaptadores equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgo, evaluaciones de calidad ni benchmarks en la informacion disponible.
- El adaptador exige respetar la gramatica exacta de prompt (`<sks> [azimut] [elevacion] [distancia]`); prompts fuera de ese formato probablemente no activen el control de camara.
- El autor advierte que un encuadre limpio del sujeto y resoluciones de 1024x1024 o 1328x1328 mejoran la consistencia geometrica en vistas traseras; resoluciones menores o sujetos mal recortados pueden degradar el resultado.
- La fuerza de LoRA debe ajustarse (1,0 para giros de 90/180 grados, 0,8 para cambios sutiles); valores fuera de rango pueden producir artefactos o rotaciones incompletas.
- Los prompts de ejemplo estan en ingles; no se documenta el comportamiento con prompts en castellano ni el multilingue.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar los avisos de atribucion al autor original (`fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA`) y al reempaquetador.
- No se detallan los terminos de licencia del modelo base `Qwen/Qwen-Image-Edit-2511`, que hay que consultar por separado para uso en produccion.
- El repositorio no registra descargas ni valoraciones (0 descargas, 0 likes) en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/qwen-image-edit-2511-multiple-angles-lora
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- LoRA original: https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA
- API en la nube Qwen Image 2.1: https://beatapi.io/qwen-image-2-1-api
- API en la nube Qwen Image 3.5: https://beatapi.io/qwen-image-3-5-api
- Panel de claves de API: https://beatapi.io/dashboard/apikeys
