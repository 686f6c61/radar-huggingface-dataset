# AI-KSK/h3-hero-shot-qwen21-composite-314

## Resumen

AI-KSK/h3-hero-shot-qwen21-composite-314 es un repositorio de Hugging Face que no contiene pesos de un modelo de lenguaje en sentido estricto, sino un paquete de dos flujos de trabajo (workflows) en formato JSON para herramientas de generación visual por nodos, presumiblemente ComfyUI. El paquete combina dos pipelines independientes: uno de preparación de imagen fija con Qwen Image 2.1 y otro de animación de vídeo con audio mediante MiniMax H3. El repositorio lo publica el usuario AI-KSK y su tamaño declarado es de 0,0 GB, lo que confirma que no aloja pesos.

El propósito declarado es convertir una composición de producto ya aprobada en una "hero shot" publicitaria: primero se armoniza el producto con su fondo mediante Qwen Image 2.1 y después se anima el fotograma resultante con MiniMax H3 en una ruta audiovisual de dos pasadas. La transferencia entre ambos flujos es manual: no existe un mecanismo automático de paso de datos entre el grafo de imagen y el de vídeo.

Es relevante ahora únicamente como material de referencia para quien quiera reconstruir ese pipeline en su propia instalación. La model card es explícita al señalar que no incluye inferencia nueva, validación visual o de audio, benchmarks, mediciones de memoria, certificación de versiones de nodos ni verificación de licencias, y que los pesos y los medios de entrada no están incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo, sino dos workflows JSON para generación visual por nodos) |
| Parametros totales | no disponible (los pesos referenciados no se incluyen en el repo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | referencias a BF16, INT8 (convrot) y NVFP4 AWQ en los nombres de los assets citados |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card afirma que no se concede licencia comercial global) |
| Formato de pesos | no se incluyen pesos; los assets referenciados son `.safetensors` |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el artefacto publicado son dos grafos de nodos. El flujo 01, etiquetado como MiniMax H3, contiene 40 nodos y 68 enlaces y define una ruta audiovisual de primera pasada con dos pasadas de muestreo (LOW y HIGH), un planificador que solicita cinco segundos de vídeo, upscaler latente 3D, VAE de vídeo en FP16 y VAE de audio en FP32. El flujo 02, etiquetado como Qwen Image 2.1, contiene 32 nodos y 40 enlaces y ofrece dos rutas de armonización: una estándar con base BF16 más LoRA C2 y sampler, y una alternativa con base INT8, LoRA C2, una rama LoRA Viggle y un segundo sampler que consume el latente del primero.

No se aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el repositorio no entrena ni publica modelos. Las innovaciones técnicas citadas son de los pipelines subyacentes, no del repositorio: muestreo de dos pasadas con stage_dmd_8nfe en los compositores H3, upscaling 4x con UltraSharpV2 y un redimensionado a aproximadamente 4 MP antes del codificador en la ruta Qwen.

## Capacidades

- Generación de imagen fija condicionada por prompt para armonización de producto sobre fondo (flujo Qwen Image 2.1).
- Dos rutas de muestreo comparables en el flujo Qwen: una de 40 pasos con LoRA C2 y otra alternativa etiquetada 20+6 con LoRA C2 y LoRA Viggle.
- Animación de un fotograma inicial aprobado a vídeo de cinco segundos con audio generado (flujo MiniMax H3).
- Upscaling de imagen con 4x-UltraSharpV2 y redimensionado previo al codificador.
- Upscaling latente 3D en el flujo de vídeo.
- Generación de audio asociada al vídeo, que alimenta los nodos de recorte y guardado.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni capacidades multilingües, porque no es un modelo de lenguaje.

## Casos de uso

- Reconstrucción del pipeline en una instalación propia de ComfyUI: cargar los dos JSON, resolver los assets referenciados por nombre y sustituir las rutas por las locales antes de ejecutar.
- Prototipado de anuncios de producto: usar el flujo Qwen para integrar un producto recortado sobre un fondo nuevo y revisar etiquetas, geometría del envase, materiales y sombras antes de aceptar la imagen.
- Generación de vídeo corto para redes: tomar la imagen armonizada aceptada, cargarla manualmente en el nodo 77 del flujo H3 y editar el prompt de vídeo para producir una pieza de cinco segundos con audio.
- Estudio comparativo de rutas de muestreo: ejecutar la ruta BF16 de 40 pasos frente a la ruta INT8 con LoRA Viggle para evaluar diferencias de calidad y coste, teniendo en cuenta que la model card advierte que no es una comparación de solo pasos.
- Base para un pipeline interno de aprobación por etapas: el diseño separa explícitamente la preparación de imagen y la animación, lo que encaja con un flujo de revisión humana entre ambas fases.
- Formación de equipo: usar los grafos como material didáctico para explicar composición de nodos, condicionamiento, LoRA y conexiones de primera pasada en herramientas nodales.
- Integración con servicios externos: los puntos de entrada publicados en RunningHub (internacional y China) y Civitai permiten probar los flujos sin montar la infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no incluye inferencia nueva, aceptación visual o de audio, mediciones de memoria ni certificación de versiones de nodos.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no incluye mediciones de memoria.
- GPU recomendadas: no disponible. Los nombres de assets sugieren soporte de BF16, INT8 y NVFP4 AWQ, lo que apunta a GPUs con aceleración de precisión reducida, pero no se confirma ningún modelo concreto.
- Compatibilidad con GPU de consumo: no verificada. La presencia de variantes INT8 y NVFP4 AWQ en las referencias sugiere que el autor contempla hardware con memoria limitada, pero no hay datos que lo confirmen.
- Opciones de despliegue: ejecución mediante herramienta de nodos compatible con los grafos (presumiblemente ComfyUI) o a través de los puntos de entrada publicados en RunningHub y Civitai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no publica un modelo con parámetros, contexto o rendimiento comparables, sino un paquete de workflows, por lo que no procede una comparación con modelos de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni medios de entrada: solo los dos JSON de workflow y las portadas seleccionadas.
- La transferencia entre el flujo Qwen y el flujo H3 es manual; no hay paso automático de datos entre archivos.
- Las portadas son activos promocionales seleccionados, no muestras generadas verificadas.
- En el flujo H3, el tamaño efectivo no lo determinan los prefijos de guardado ni los campos de destino: el nodo de formato 37 fuerza 672x896 pese a etiquetas obsoletas de 9:16 y 960/544, y el scale_by2 implica una dirección objetivo de 1344x1792, no una salida verificada ni un lienzo fijo de 1080p.
- En el flujo H3, el audio que se recorta y guarda es el generado, no la banda sonora de origen, que está puenteada.
- En el flujo Qwen, la ruta alternativa se etiqueta 20+6 pero no son seis pasos de extremo a extremo; los arrays guardados usan 26 y frontera 20, y hay que revisar la adición de ruido, el control de semilla y el tratamiento del ruido residual.
- La ruta de 40 pasos incluye la LoRA C2 y no es una línea base de modelo desnudo; la ruta alternativa incluye además procesamiento LoRA Viggle, de modo que no es una comparación de solo pasos.
- Los compositores H3 referencian OpenVDN/vdn-minimax-h3 con stage_dmd_8nfe; hay que resolver artefactos y nodos coincidentes en lugar de inventar un nombre de LoRA destilada.
- Los tamaños actuales del compositor difieren de los títulos y notas heredados.
- Las entradas opcionales puenteadas necesitan revisión deliberada de la interfaz antes de activarse.
- No hay verificación de licencias: los derechos de código de workflow, nodos, modelos, LoRAs, ilustraciones de producto, imágenes de origen, portadas y audio deben comprobarse por separado, y no se afirma ninguna licencia comercial global.
- La model card no incluye certificación de versiones de nodos, por lo que la compatibilidad con instalaciones actuales no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/h3-hero-shot-qwen21-composite-314
- Tutorial indicado por el autor (no verificado en vivo): https://www.youtube.com/watch?v=K6HI-iuMXeg
- Punto de entrada 01 Hero Shot en RunningHub internacional: https://www.runninghub.ai/post/2107778471853326337?inviteCode=rh-v1111
- Punto de entrada 01 Hero Shot en RunningHub China: https://www.runninghub.cn/post/2107777467430817794/?inviteCode=rh-v1111
- Punto de entrada en Civitai: no disponible (la URL aparece truncada en la model card)
- Referencia de implementación citada: OpenVDN/vdn-minimax-h3 (con stage_dmd_8nfe); URL no disponible en la información proporcionada
