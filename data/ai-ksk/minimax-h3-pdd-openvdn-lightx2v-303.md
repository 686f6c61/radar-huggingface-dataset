# AI-KSK/minimax-h3-pdd-openvdn-lightx2v-303

## Resumen

`AI-KSK/minimax-h3-pdd-openvdn-lightx2v-303` es un repositorio de Hugging Face publicado por el usuario AI-KSK que no contiene un modelo de lenguaje en sentido estricto, sino un paquete estático de exportaciones de flujos de trabajo (workflows) de ComfyUI para generación de vídeo con audio asociados a la familia MiniMax H3. El paquete reúne seis exportaciones organizadas en tres rutas de aceleración (PDD, OpenVDN y LightX2V), cada una con variantes etiquetadas como referencia y como endpoint, con selecciones de tarea y fuentes de schedule distintas.

El repositorio ocupa 0.0 GB, no registra descargas ni likes y no declara pipeline, licencia ni idiomas. La model card es explícita al señalar que se trata de un paquete estático y no de una reproducción de rankings ni de benchmarks de veinte pasos o Sage. Las etiquetas "8步" (8 pasos) y "DMD8" identifican rutas declaradas por el autor, no evaluaciones medidas de NFE ni de tiempo de reloj.

La relevancia es limitada para quien busque un modelo listo para producción: los archivos de pesos referenciados (`MiniMax-H3-Ref2VA-Acc-8Step_comfyui_pdd-T8.safetensors`, `minimax_h3_video_vae_int8_convrot.safetensors`, `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, entre otros) se citan como activos seleccionados, pero el repositorio no los aloja y la información disponible no permite verificar su disponibilidad ni sus condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete referencia modelos de difusion para video con audio, VAE de video y audio, y un codificador Qwen3-VL 32B; no se documenta la arquitectura interna de MiniMax H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (VAE de video `int8_convrot`), fp32 (VAE de audio), nvfp4 con AWQ (codificador `qwen3vl_32b_minimax_h3_nvfp4_awq`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (referenciados en la model card; no alojados en el repo) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo MiniMax H3 subyacente ni su proceso de entrenamiento. Lo que la model card documenta son los componentes que consume cada ruta de aceleración: un modelo base Ref2VA o FL2VA, un VAE de vídeo cuantizado a int8 (`minimax_h3_video_vae_int8_convrot`), un VAE de audio en fp32 (`minimax_h3_audio_vae_fp32`) y un codificador de texto/visión basado en Qwen3-VL 32B en nvfp4 con AWQ (`qwen3vl_32b_minimax_h3_nvfp4_awq`). Las variantes PDD y OpenVDN añaden sus propios safetensors de aceleración (`MiniMax-H3-Ref2VA-Acc-8Step_comfyui_pdd-T8`, `MiniMax-H3-FL2VA-Acc-8Step_comfyui_pdd-T8` y los equivalentes `minimax_h3_ref2va_int8_convrot` / `minimax_h3_fl2va_int8_convrot`).

El paquete se articula mediante nodos de ComfyUI: el nodo de setup PDD recibe el modelo base y el latente AV y proporciona modelo, sampler y sigmas; en el caso OpenVDN, el Composer selecciona `OpenVDN/vdn-minimax-h3` con `stage_dmd_8nfe`, `verify_hashes=false` y `allow_structural_base=true`, y el ExecutionPlan suministra modelo, sampler y sigmas. En ningún caso se serializa un vector numérico de sigmas ni se emplea `report_json`. La model card advierte de que la validación de hash del JSON no equivale a verificación de los pesos del modelo.

## Capacidades

- Generación de vídeo a partir de una imagen de referencia (tarea Ref2VA), con conexión de `ref_image_0`.
- Generación de vídeo con control de primer y último fotograma (tarea FL2VA), con conexión de `first_frame` y `last_frame`.
- Generación de audio nativo asociado al vídeo: la decodificación AV produce `frames` y `generated_audio` que se guardan mediante VHS a 24 fps, H.264, CRF 19 y yuv420p.
- Salida de vídeo a 736×416 o 896×512 según la ruta, con longitud de 124 fotogramas (nominalmente unos 5,167 segundos a 24 fps; no es una duración medida).
- Control de ruido: aleatorización en las rutas PDD y semilla fija 9527 en las rutas OpenVDN.
- Soporte de dos rutas de aceleración declaradas: PDD (8 pasos) y OpenVDN (DMD8, `stage_dmd_8nfe`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Prototipado de generación de vídeo con imagen de referencia en ComfyUI: cargar el workflow `MiniMax H3｜PDD 8步｜参考生视频.json` y sustituir la imagen de entrada para obtener clips de 124 fotogramas a 736×416 con audio generado. Adecuado para explorar la ruta Ref2VA sin escribir el grafo desde cero.
- Evaluación comparativa de rutas de aceleración: ejecutar la misma condición de entrada con PDD y con OpenVDN para contrastar el comportamiento declarado de cada schedule, teniendo en cuenta que las etiquetas de pasos no son medidas de NFE.
- Generación de clips cortos con audio para previsualización de guion: la salida VHS a 24 fps con pista de audio generada permite revisar sincronía aproximada en pruebas con medios autorizados.
- Interpolación de primer y último fotograma en animática: usar la ruta FL2VA para generar la transición entre dos imágenes fijas, revisando antes la discrepancia entre la tarea del conditioner y la del base que la propia model card señala.
- Integración en pipelines de ComfyUI existentes: los workflows JSON pueden importarse y encadenarse con nodos de posprocesado, aunque el paquete no incluye upscale ni interpolación en estas exportaciones.
- Verificación de reproducibilidad de exportaciones: comparar los JSON y las selecciones de activos para auditar qué modelo, sampler y sigmas declara cada ruta, dado que no se serializan los vectores de sigma.
- Docencia o demostración de flujos de difusión para vídeo: el paquete sirve como material de ejemplo de cableado de nodos (AVDecode, VHS, CreateVideo, SaveVideo) más que como modelo desplegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las etiquetas de ocho pasos y DMD8 no son evaluaciones observadas y que el paquete no reproduce rankings ni benchmarks de veinte pasos o Sage.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete incluye un codificador Qwen3-VL 32B en nvfp4 con AWQ y VAEs en int8 y fp32, pero no se documentan requisitos agregados ni resolución de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos referenciados (PDD setup, OpenVDN Composer/ExecutionPlan, AVDecode, VHS, CreateVideo, SaveVideo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline de difusión de vídeo.
- Latencia y throughput: no disponibles. La model card advierte que la duración nominal de 5,167 segundos a 24 fps para 124 fotogramas no es una duración medida.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento, parámetros ni licencia que permitan una comparación rigurosa con alternativas de generación de vídeo con audio.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card cita safetensors seleccionados que no se alojan en el repo (tamaño 0.0 GB).
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran idiomas soportados ni pipeline en Hugging Face.
- La model card advierte de discrepancias de tarea: en la ruta 02 el base y el setup seleccionan FL2VA mientras el conditioner indica I2VA de primer fotograma; en la ruta 04 el base es FL2VA pero la tarea seleccionada sigue siendo Ref2VA. No se afirma reparación silenciosa ni fallo demostrado.
- Los títulos de las rutas OpenVDN indican 960×544 y 39 fotogramas, pero los widgets seleccionados son 896×512 y 124 fotogramas: metadatos obsoletos.
- En la ruta 03 el prompt menciona dos imágenes pero solo se conecta una a `ref_image_0`.
- `verify_hashes=false` y `allow_structural_base=true` en OpenVDN: la validación de hash del JSON no verifica los pesos del modelo.
- Los soundtracks provienen únicamente del audio generado decodificado; no hay entradas de audio fuente y `mux_audio` del conditioner no se usa. Las indicaciones de paisaje sonoro del prompt no son prueba audible.
- El prefijo AnimateDiff de VHS no es evidencia de arquitectura.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.
- Antes de cualquier uso en producción, la propia model card recomienda inspeccionar resolución real, imágenes, tiempos, habla y endpoints en una prueba pequeña con medios autorizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-pdd-openvdn-lightx2v-303
- Tutorial original en YouTube: https://youtu.be/g3QmFCf2dF4
- Vídeo en Bilibili: https://www.bilibili.com/video/BV16DYL6FEsh/
- Workflows incluidos (rutas relativas dentro del repo): `workflows/MiniMax H3｜PDD 8步｜参考生视频.json`, `workflows/MiniMax H3｜PDD 8步｜首尾帧视频.json`, `workflows/MiniMax H3｜OpenVDN DMD8｜参考生视频.json`, `workflows/MiniMax H3｜OpenVDN DMD8｜首尾帧视频.json`
- Portadas incluidas (rutas relativas): `covers/MiniMax H3｜PDD 8步｜参考生视频.webp`, `covers/MiniMax H3｜PDD 8步｜首尾帧视频.webp`, `covers/MiniMax H3｜OpenVDN DMD8｜参考生视频.webp`, `covers/MiniMax H3｜OpenVDN DMD8｜首尾帧视频.webp`
