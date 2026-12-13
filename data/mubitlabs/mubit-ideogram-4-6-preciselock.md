# MubitLabs/Mubit-Ideogram-4.6-PreciseLock

## Resumen

Mubit-Ideogram-4.6-PreciseLock es un adaptador de tipo SkillBank desarrollado por MubitLabs para el modelo de edicion de imagen Ideogram-4.6-dev de Ideogram AI. No es un modelo completo, sino un fichero de pesos de 32,35 MiB (preciselock_skillbank.safetensors) que se aplica sobre el modelo base mediante la tecnica de programacion en espacio de pesos de Mubit. Su proposito concreto es suprimir la deriva acumulativa que se produce en cadenas de edicion secuencial de imagen de multiples pasos, un problema conocido como drift.

El adaptador actua directamente sobre las salidas crudas del bloque DiT (Diffusion Transformer) del modelo base, con el mecanismo de snapback desactivado, sin congelar ninguna edicion solicitada. Segun la model card, en cadenas de 10 ediciones secuenciales a 1024x1024 reduce la deriva del ancla no editada (Anchor LPIPS) en un 44,9 % de media respecto al modelo base, manteniendo la fidelidad de la edicion solicitada practicamente intacta y con un incremento de latencia de solo 0,003 segundos por paso.

Es relevante porque aborda un problema practico de los pipelines de edicion iterativa: la degradacion progresiva de las regiones que el usuario no quiere modificar. Al publicarse como adaptador Apache-2.0 separado del modelo base, permite evaluar la mejora sin redistribuir pesos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador SkillBank sobre DiT (Diffusion Transformer) con flow matching del modelo base Ideogram-4.6-dev |
| Parametros totales | no disponible (adaptador de 32,35 MiB; el modelo base no reporta parametros en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolucion de trabajo 1024x1024) |
| Tipos de cuantizacion | BF16 en la evaluacion publicada; no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (solo el adaptador); el modelo base requiere la Ideogram 4.6 Non-Commercial License |
| Formato de pesos | safetensors (preciselock_skillbank.safetensors) |

## Arquitectura y entrenamiento

El adaptador se compila mediante programacion en espacio de pesos de Mubit sobre el modelo base Ideogram-4.6-dev, que emplea una arquitectura DiT con formulacion de flow matching para edicion de imagen image-to-image. PreciseLock modifica el comportamiento del DiT en las salidas crudas, sin mecanismo de snapback, de modo que la supresion de deriva se aplica durante la generacion y no como un postproceso o una congelacion de regiones.

La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. La evaluacion publicada se realizo sobre 4 cadenas de edicion secuencial de 10 pasos no vistas durante el desarrollo (40 ediciones acumuladas por modelo), a 1024x1024, con 12 pasos de muestreo en BF16 y semillas identicas entre modelo base y adaptador. Las cuatro cadenas cubren estilizado de retrato editorial, producto de lujo en mesa, poster grafico suizo y salon de estilo escandinavo. La innovacion tecnica destacable es la reduccion de deriva sin coste apreciable de latencia (9,355 s a 9,358 s por paso) y sin sacrificar la direccion de la edicion solicitada.

## Capacidades

- Edicion de imagen image-to-image sobre el modelo base Ideogram-4.6-dev.
- Supresion de deriva en cadenas de edicion secuencial de multiples pasos (evaluado hasta 10 pasos).
- Preservacion del ancla no editada: mejora de Anchor LPIPS y Anchor SSIM frente al base en cada paso evaluado.
- Preservacion de regiones fuera de la mascara de edicion: Outside-Mask SSIM superior al base en los 10 pasos (10/10).
- Mantenimiento de la identidad del sujeto: Subject Identity CLIP de 0,7738 a 0,7821 de media.
- Conservacion de la edicion solicitada: Directional CLIP de 0,1862 a 0,1871 y Target CLIP practicamente igual (0,2265 a 0,2252).
- Sin congelacion de ediciones: no bloquea ni anula las modificaciones pedidas por el usuario.
- Compatibilidad con la libreria diffusers y el pipeline image-to-image.
- No se documentan capacidades de texto, codigo, tool calling, agentes, vision general, audio ni modo thinking; es un adaptador exclusivamente de edicion de imagen.

## Casos de uso

- Edicion iterativa de retratos para estudio: aplicar sucesivos ajustes de estilo, iluminacion y encuadre sobre un retrato sin que el rostro o el fondo no editado se degraden, gracias a la reduccion del 77,5 % de deriva del ancla en el paso 5.
- Retoque de producto en catalogo de e-commerce: encadenar cambios de fondo, angulo y acabado manteniendo intacta la etiqueta y el envase del producto, con Outside-Mask SSIM de 0,9119 de media frente a 0,8935 del base.
- Diseno grafico editorial: refinar posters y composiciones tipograficas en varias rondas sin perder el texto ni los elementos graficos no seleccionados.
- Interiorismo y arquitectura: modificar mobiliario, materiales o iluminacion en renders de interiores conservando paredes, ventanas y estructura entre pasos.
- Pipelines de edicion por lotes: integrar el adaptador en flujos automatizados de 10 o mas ediciones por imagen donde la deriva acumulativa degradaria el resultado final, con un coste adicional de solo 0,003 s por paso.
- Investigacion en edicion generativa: usar el adaptador como referencia reproducible para estudiar tecnicas de control de deriva en modelos DiT con flow matching, ya que se publican metricas JSON y hojas de contacto de evaluacion.
- Prototipado de herramientas de edicion conversacional: construir asistentes que apliquen instrucciones sucesivas del usuario sobre una imagen sin que la calidad se deteriore turno a turno.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 4 cadenas de 10 pasos (40 ediciones, 1024x1024, 12 pasos BF16, semillas identicas):

| Metrica (media pasos 1-10) | Base Ideogram-4.6-dev | Mubit PreciseLock | Delta |
|---|---:|---:|---|
| Anchor LPIPS vs. paso 0 (menor mejor) | 0,1482 | 0,0816 | -44,9 % |
| Outside-Mask SSIM vs. paso 0 (mayor mejor) | 0,8935 | 0,9119 | +0,0184 (10/10 victorias) |
| Full-Image LPIPS vs. paso 0 (menor mejor) | 0,3079 | 0,2871 | -0,0208 |
| Subject Identity CLIP vs. paso 0 (mayor mejor) | 0,7738 | 0,7821 | +0,0082 |
| Edit Target CLIP (mayor mejor) | 0,2265 | 0,2252 | -0,0013 |
| Edit Target DeltaCLIP (mayor mejor) | 0,0472 | 0,0471 | -0,0001 |
| Edit Directional CLIP (mayor mejor) | 0,1862 | 0,1871 | +0,0009 |
| Latencia de inferencia por paso (menor mejor) | 9,355 s | 9,358 s | +0,003 s |

Hitos por paso: en el paso 5 el Anchor LPIPS cae de 0,0797 a 0,0179 (-77,5 %, 4,44x menos deriva), el Anchor SSIM sube de 0,9817 a 0,9903 y el Subject Identity CLIP de 0,7759 a 0,8052. En el paso 9 el Anchor LPIPS cae de 0,3144 a 0,1560 (-50,4 %) y el Outside-Mask SSIM sube de 0,7859 a 0,8391. No se publican resultados de benchmarks estandar de generacion de imagen (FID, CLIP score global, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base Ideogram-4.6-dev, que debe cargarse completo junto con el adaptador de 32,35 MiB (coste de memoria del adaptador despreciable).
- GPU recomendadas: no especificadas en la model card; la evaluacion se ejecuto en BF16 a 1024x1024 con 12 pasos de muestreo, lo que requiere una GPU con suficiente memoria para el modelo base completo.
- Cabe en GPU de consumo: no disponible; no se documenta el consumo de memoria del base.
- Opciones de despliegue: libreria diffusers (pipeline image-to-image); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: 9,358 s por paso de muestreo en la configuracion evaluada (frente a 9,355 s del base), es decir, aproximadamente 112 s por imagen de 12 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Deriva en edicion secuencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-Ideogram-4.6-PreciseLock | Adaptador SkillBank sobre DiT | 32,35 MiB (adaptador) | 1024x1024 | Anchor LPIPS medio 0,0816 (10 pasos) | Apache-2.0 (adaptador) | Hugging Face |
| Ideogram-4.6-dev (base) | DiT con flow matching | no disponible | 1024x1024 | Anchor LPIPS medio 0,1482 (10 pasos) | Non-Commercial | Hugging Face |
| Otros adaptadores de control de deriva para Ideogram-4.6 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas equivalentes de otros autores para la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere descargar y ejecutar el modelo base ideogram-ai/Ideogram-4.6-dev, sujeto a la Ideogram 4.6 Non-Commercial License, que prohibe el uso comercial del modelo base aunque el adaptador sea Apache-2.0.
- La evaluacion se limita a 4 cadenas de 10 pasos y 4 dominios concretos (retrato editorial, producto de lujo, poster suizo, interior escandinavo); el comportamiento en otros dominios, resoluciones o longitudes de cadena no esta documentado.
- El paso 10 muestra la menor mejora relativa (-19,3 % en Anchor LPIPS, 1,24x), lo que sugiere que la supresion de deriva se atenua en cadenas muy largas.
- En algunos pasos el Directional CLIP del adaptador es inferior al base (pasos 1, 5 y 8), lo que indica que la fidelidad a la edicion solicitada puede variar ligeramente paso a paso.
- No se documentan sesgos conocidos, tasas de alucinacion visual, limitaciones de idioma ni comportamiento con texto en imagen; esa informacion no esta disponible.
- El repositorio tiene 0,0 GB de tamano reportado y solo publica el fichero del adaptador, la hoja de contacto de evaluacion y las metricas JSON; no se redistribuyen pesos del modelo base.
- La fecha de creacion del repositorio (2026-12-10) y el reducido numero de descargas (103) y likes (6) implican poca validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Ideogram-4.6-PreciseLock
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Licencia del modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
- Plataforma Mubit: https://beta.mubit.ai
- Metricas de evaluacion: results/exp_i4_precise_lock.json (dentro del repositorio)
- Hoja de contacto visual: assets/exp_i4_10step_drift_grid.png (dentro del repositorio)
