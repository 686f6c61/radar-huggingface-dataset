# AI-KSK/minimax-h3-cn2-video-control-315

## Resumen

`AI-KSK/minimax-h3-cn2-video-control-315` es un repositorio de la plataforma Hugging Face que no contiene pesos de un modelo en el sentido habitual, sino un conjunto de cinco flujos de trabajo (workflows) en formato JSON para ComfyUI, orientados a la generacion y el control de video con audio nativo sobre el supuesto modelo MiniMax H3. El autor, AI-KSK, publica estos grafos como material de referencia para reproducir rutas de ControlNet Union 2.0, edicion local con segmentacion y generacion de video con audio integrado. El repositorio ocupa 0,0 GB y no incluye pesos, medios de entrada ni artefactos VDN.

La relevancia de esta ficha es limitada desde el punto de vista de evaluacion de modelos: no hay model card tecnica del modelo MiniMax H3 en si, ni especificaciones de arquitectura, parametros o contexto. Lo que si aporta el repositorio es documentacion operativa sobre como se encadenan nodos, que archivos de pesos espera cada ruta y que limitaciones declara el propio autor (asignaciones de puertos incorrectas, ramas duplicadas, comprobaciones de audio no verificadas).

Por tanto, esta ficha describe el contenido real del repositorio y marca de forma explicita todos aquellos datos que no estan disponibles, sin inferir especificaciones que la informacion proporcionada no contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows JSON, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como especificacion de modelo; los workflows referencian artefactos int8, nvfp4 awq, fp16, fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | JSON (workflows de ComfyUI); los pesos referenciados son `.safetensors` pero no se incluyen |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-11-01 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

No disponible. El repositorio no documenta la arquitectura del modelo MiniMax H3 ni datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. Lo unico que se puede afirmar es que los workflows hacen referencia a un modelo de video con audio nativo y a un codificador de texto identificado como `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, lo que sugiere el uso de un Qwen3-VL de 32B en version cuantizada NVFP4/AWQ como torre de texto, pero esta inferencia procede del nombre de archivo y no de una especificacion publicada en la informacion disponible.

Los grafos describen una intencion de dos pasadas (two-pass) apoyada en los compositores VDN de `OpenVDN/vdn-minimax-h3` y en `stage_dmd_8nfe`, con planes de refinamiento que almacenan 4. El autor advierte que estos planes no equivalen a un muestreador ordinario de doce pasos ni a un nombre verificado de LoRA destilada. Los artefactos de carga comun citados son el VAE de video en fp16, el VAE de audio en fp32 y un upscaler latente 3D en fp16.

## Capacidades

- Generacion de video a partir de texto e imagen de referencia, segun la ruta 03 (generacion general con audio nativo).
- Control estructural de video mediante ControlNet Union 2.0, con preprocesado tipo Scribble512 redimensionado hacia el puerto de control de video (ruta 01).
- Edicion local y repintado (inpainting) asistido por segmentacion sobre video de origen (ruta 04 y parte de la ruta 05).
- Audio nativo generado por el modelo, con rutas separadas de decodificacion y guardado de audio generado frente a audio de origen.
- Inyeccion de latentes de audio codificados manualmente, incluida la codificacion de voces separadas con mascara de ruido cero (ruta 02).
- Condicionamiento por imagen de referencia multiple (dos referencias activas en la ruta 03) y por primer y ultimo fotograma (presentes pero desactivados en la configuracion guardada).
- Upscaling aprendido configurado a x2 sobre controles de baja resolucion (960x544 en horizontal) hacia resoluciones cercanas a 1080p.
- No disponible: soporte de tool calling, function calling, agentes o razonamiento multi-paso, por tratarse de un repositorio de workflows de generacion de video y no de un modelo de lenguaje conversacional.

## Casos de uso

- Reproduccion de una ruta de control estructural: cargar el JSON 01 en ComfyUI, sustituir el video de origen y revisar la rama activa (MODE70=1) antes de encolar, para generar video controlado por estructura con audio nativo.
- Edicion local de video con segmentacion: usar la ruta 04 para delimitar una region con mascara y repintarla manteniendo el resto del fotograma, util en postproduccion de planos con objetos no deseados.
- Generacion de video con audio integrado para prototipos: la ruta 03 permite partir de dos imagenes de referencia y un prompt para obtener un clip de diez segundos con audio nativo, adecuado para pruebas de concepto creativas.
- Digital humano con audio de entrada: la ruta 02 combina una imagen de referencia con latentes vocales codificados manualmente, lo que sirve para experimentar con sincronizacion labial, aunque el autor no verifica que se logre.
- Base de estudio de grafos ComfyUI: los 457 registros de nodo documentados permiten analizar como se conectan cargadores de VAE, upscalers latentes y planes de refinamiento en un pipeline de video.
- Plantilla para auditoria de rutas de audio: la ruta 02 separa audio de origen y audio generado en cadenas de decodificacion distintas, lo que facilita comprobar en produccion que rama alimenta cada guardado.
- Referencia para integracion de cuantizaciones: los nombres de artefactos (int8 convrot, nvfp4 awq, bf16, fp16) sirven como guia de que variantes de pesos espera cada nodo al montar el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se incluye verificacion de instalacion, GPU, velocidad, sincronizacion labial, preservacion de voz ni licencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no publica requisitos de GPU ni mediciones de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el uso de un codificador de texto de 32B en NVFP4/AWQ y de VAEs de video y audio sugiere requisitos elevados, pero no hay cifras verificadas.
- Opciones de despliegue: ComfyUI con los nodos y modelos referenciados (`OpenVDN/vdn-minimax-h3`, `stage_dmd_8nfe`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de MiniMax H3 que permitan compararlo con otros modelos de generacion de video, y el repositorio en si no es un modelo sino una coleccion de workflows. Como referencia de categoria, los grafos dependen de ControlNet Union 2.0 y de un codificador Qwen3-VL de 32B, pero no se aportan metricas comparativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo, medios de entrada ni artefactos VDN; solo workflows JSON y portadas seleccionadas.
- Las portadas seleccionadas no son resultados de inferencia verificados, segun el propio autor.
- La ruta 01 contiene una rama duplicada mayoritariamente desactivada con asignaciones erroneas: el nodo 208 mapea una conexion de baja altura a `audio_mode` y un cargador de imagen a un puerto de referencia de video.
- En la ruta 01 la vista previa de mascara permanece conectada aunque las entradas de inpainting esten desactivadas.
- En la ruta 02 las salidas de audio generado decodificado no estan conectadas; el audio original seleccionado alimenta ambos recortes, lo que no demuestra paso bit a bit, sincronizacion labial ni preservacion de voz.
- En la ruta 03 la nota que describe un video de referencia cargado no coincide con las entradas activas guardadas; las notas de 1080P apuntan a 1920x1088 y no a un recorte fijo de 1920x1080.
- Los ajustes de reconciliacion y auditoria de audio son politicas solicitadas, no pruebas superadas.
- Los planes de refinamiento almacenan 4 y no equivalen a un muestreador ordinario de doce pasos ni a un LoRA destilado verificado.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion de los workflows o de los pesos referenciados.
- Riesgo de sesgo y alucinacion: no evaluable sin model card del modelo subyacente ni resultados de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-cn2-video-control-315
- Referencia de compositores VDN citada en la model card: `OpenVDN/vdn-minimax-h3` (no se proporciona URL directa)
- Referencia de etapa citada: `stage_dmd_8nfe` (no se proporciona URL directa)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo o demos adicionales.
