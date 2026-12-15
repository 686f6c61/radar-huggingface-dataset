# GAshurov/SuperResV13

## Resumen

SuperResV13 (tambien conocido como Artscale) es un modelo de superresolucion de imagen con factor de escala 2x desarrollado por el usuario GAshurov y publicado en Hugging Face bajo licencia Apache 2.0. Esta disenado especificamente para restaurar obras de arte con degradacion leve, combinando una arquitectura de tipo EDSR (Enhanced Deep Super-Resolution) con bloques de atencion por canales residuales y una cabeza PixelShuffle inicializada con ICNR.

El modelo se distribuye en dos variantes de pesos en formato safetensors: una base (`SuperResV13.safetensors`) y una ajustada finamente (`SuperResV13FT.safetensors`) en el paso 17.072, justo antes del final registrado de la segunda epoca. Incluye una linea base fija Lanczos-3 y una integracion mediante nodo personalizado para ComfyUI, lo que facilita su uso en flujos de trabajo de restauracion de imagen.

Su relevancia radica en ser una alternativa ligera y de licencia permisiva para tareas de upscaling 2x en dominios artisticos, donde los modelos genericos de superresolucion suelen introducir artefactos o perder textura pictorica. El repositorio ocupa 0,6 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EDSR-style con 64 bloques residuales de atencion por canales y cabeza PixelShuffle (ICNR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema EDSR (Enhanced Deep Super-Resolution) con 64 bloques residuales que incorporan atencion por canales. La cabeza de reconstruccion utiliza PixelShuffle con inicializacion ICNR para reducir artefactos de tablero de ajedrez en el upscaling 2x. Se incluye una linea base fija Lanczos-3 como referencia durante el proceso de restauracion.

Los datos de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de RLHF/DPO o tecnicas de aumento) no estan disponibles en la informacion proporcionada. La model card indica que la variante fine-tuned corresponde al paso 17.072, justo antes del final registrado de la segunda epoca, pero no detalla hiperparametros, funcion de perdida ni tamano del conjunto de entrenamiento.

## Capacidades

- Superresolucion de imagen 2x sobre entradas con degradacion leve.
- Restauracion de detalle en obras de arte y contenido pictorico.
- Integracion con ComfyUI mediante nodos personalizados (carga de modelo y upscale 2x).
- Procesamiento por tiles configurable para imagenes de gran tamano.
- Linea base fija Lanczos-3 como referencia de comparacion.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Restauracion de ilustraciones y pinturas digitales: el modelo aplica un upscaling 2x sobre obras con degradacion leve, preservando la textura pictorica gracias a los bloques de atencion por canales.
- Digitalizacion de archivo artistico: permite aumentar la resolucion de escaneos de baja calidad antes de su publicacion o impresion, con la linea base Lanczos-3 como control de calidad.
- Preparacion de assets para impresion: al duplicar la resolucion de una imagen 2x se obtienen archivos aptos para formatos de mayor tamano sin recurrir a interpolacion clasica.
- Flujos de trabajo en ComfyUI: el nodo personalizado permite encadenar el upscale con otros procesos (retoque, color grading) dentro de un pipeline de generacion o restauracion.
- Mejora de miniaturas y previews: util para aumentar la resolucion de imagenes pequenas en catalogos, tiendas o galerias web.
- Procesamiento por tiles de imagenes grandes: la configuracion de tiles del nodo de ComfyUI facilita el tratamiento de lienzos de alta resolucion sin agotar la memoria de la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0,6 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se especifica el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; por el tamano del repositorio (0,6 GB) es plausible que quepa en GPUs consumer, pero no hay datos oficiales.
- Opciones de despliegue: ComfyUI mediante nodo personalizado (`comfyui-superres-v13`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencias genericas de la categoria de superresolucion 2x con licencia permisiva podrian considerarse EDSR, Real-ESRGAN o SwinIR, pero no se dispone de datos verificados para establecer una comparativa cuantitativa.

| Modelo | Parametros | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| SuperResV13 | no disponible | 2x | Apache 2.0 | Hugging Face |
| EDSR | no disponible | 2x/3x/4x | no disponible | Referencia academica |
| Real-ESRGAN | no disponible | 2x/4x | no disponible | GitHub |
| SwinIR | no disponible | 2x/3x/4x | no disponible | GitHub |

## Limitaciones y advertencias

- El detalle restaurado puede diferir del original, especialmente con entradas muy degradadas; el modelo no garantiza fidelidad exacta a la imagen fuente.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre el dominio exacto de las obras de arte utilizadas.
- Riesgo de alucinacion visual: al ser un modelo de restauracion, puede inventar texturas o detalles plausibles pero no presentes en la entrada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para produccion.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.
- El modelo solo soporta factor de escala 2x; no hay variantes 3x o 4x documentadas.
- El repositorio no registra descargas ni validacion comunitaria, por lo que su robustez en entornos reales no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/GAshurov/SuperResV13
- Nodo ComfyUI: carpeta `comfyui-superres-v13` dentro del repositorio (instrucciones en `comfyui-superres-v13/README.md`)
