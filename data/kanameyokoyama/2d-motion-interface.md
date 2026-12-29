# KanameYOkoYAMA/2d-motion-interface

## Resumen

2d-motion-interface es un paquete de inferencia publicado por KanameYOkoYAMA que implementa la interfaz 2D de movimiento descrita en el articulo arXiv:2608.15984, "A Plug-and-Play 2D Motion Interface for Real-World Motion Language Models", presentado como oral en el taller HCMIW de ECCV 2026. El modelo genera subtitulos en lenguaje natural de la accion humana a partir exclusivamente de keypoints 2D, sin ninguna etapa de estimacion de pose 3D intermedia.

La pieza central es un MotionGPT (flan-t5-base con 515 tokens de movimiento añadidos, 993,3 MB en safetensors) que permanece congelado, al que se antepone un codificador 2D de 9,6 M de parametros y un adaptador de video real `A_real` de 0,3 M de parametros. El repositorio ocupa 1,0 GB y contiene pesos en fp32 mas el configurador y tokenizador de flan-t5-base, las estadisticas de normalizacion y la configuracion del VQ-VAE.

Su relevancia reside en que elimina la dependencia de estimadores de pose 3D, que son el principal cuello de botella de latencia y la principal fuente de error en los pipelines de motion-language sobre video real. Al ser un bundle solo de inferencia, no es un checkpoint de proposito general y su uso previsto es respaldar la demo Space y los scripts de evaluacion del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MotionGPT: flan-t5-base (encoder-decoder transformer) con 515 tokens de movimiento; VQ-VAE 2D para cuantizar keypoints; adaptador residual `A_real` |
| Parametros totales | No disponible como cifra global. Componentes: `lm.safetensors` 993,3 MB (flan-t5-base + tokens de movimiento), codificador 2D 9,6 M, adaptador 0,3 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp32 (el autor indica que fp16 es innecesario y que flan-T5 es inestable en fp16) |
| Idiomas soportados | No disponibles (flan-t5-base es multilingue en origen, pero el bundle no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`lm.safetensors`, `vqvae.safetensors`, `adapter.safetensors`), config y tokenizer en JSON; estadisticas en `stats.npz` (NPZ) |

## Arquitectura y entrenamiento

El pipeline es una cadena de cuatro etapas: keypoints COCO-17 con confianza, reduccion a COCO-13 (se descartan ojos y orejas), conversion a caracteristicas de 81 dimensiones con confianza y paso por el adaptador `A_real` (residual, oculta de 512, entrada de 81 dimensiones), que produce un vector que se rellena con ceros hasta 263 dimensiones. Ese vector entra en `VQ-VAE.encode`, cuyo cuantizador se toma del checkpoint preentrenado de MotionGPT, y el resultado alimenta la tarea motion-to-text de MotionGPT. Las caracteristicas se centran en la cadera media y se normalizan por escala, de modo que las coordenadas en pixeles funcionan a cualquier resolucion; la entrada debe estar a 20 fps.

El entrenamiento solo afecta al codificador 2D y al adaptador de video real; el modelo de lenguaje de movimiento esta congelado. El repositorio no detalla el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El VQ-VAE se distribuye sin decodificador porque solo se invoca `encode`, y se eliminan las tres copias de embeddings ligadas presentes en el checkpoint de entrenamiento (el `lm_head` queda sin ligar), lo que reduce el paquete de 1,53 GB a 1,03 GB sin cambios numericos. La decodificacion es voraz y usa el clip completo desde el fotograma 0, por lo que los subtitulos son reproducibles: la paridad se verifico byte a byte en los cuatro clips de demo (8/8 exactos, con y sin adaptador) y en 256 de 264 casos sobre los 132 clips reales, con las 8 diferencias atribuidas a ruido de coma flotante GPU frente a CPU.

## Capacidades

- Motion captioning: genera una descripcion textual de la accion humana a partir exclusivamente de keypoints 2D estimados sobre video real.
- Independencia de pose 3D: no requiere ningun estimador de pose 3D en el pipeline, ni en tiempo de entrenamiento ni de inferencia.
- Invariancia a resolucion: las caracteristicas estan centradas en la cadera media y normalizadas por escala, por lo que admiten coordenadas en pixeles sin reescalado previo.
- Entrada estandarizada: consume keypoints COCO-17 con confianza a 20 fps y aplica de forma interna la conversion a COCO-13 y la expansion a 263 dimensiones.
- Salida estructurada: la clase `MotionCaptioner` expone `caption_json`, que devuelve un JSON con el campo `caption`.
- Reproducibilidad: decodificacion voraz determinista sobre el clip completo.
- No dispone de tool calling, modo de razonamiento, vision por imagen, audio ni capacidad de agente; no es un modelo conversacional.

## Casos de uso

- Etiquetado automatico de videos de ejercicio y deporte: a partir de los keypoints que ya extrae un estimador 2D estandar, el modelo produce descripciones textuales del movimiento para indexar y buscar clips sin anotacion manual.
- Analisis de video de vigilancia y seguridad: detectar y describir acciones en grabaciones reales donde la reconstruccion 3D es inviable o demasiado costosa, usando solo keypoints 2D a 20 fps.
- Rehabilitacion y seguimiento fisioterapeutico: generar informes textuales del rango de movimiento observado en sesiones grabadas, aprovechando que la normalizacion por escala permite comparar entre resoluciones y distancias de camara.
- Anotacion de datasets de movimiento: producir subtitulos automaticos para nuevos clips y ampliar corpus de entrenamiento motion-text sin pasar por un estimador de pose 3D.
- Prototipado de interfaces gestuales: integrar la interfaz en demos interactivas que conviertan la accion del usuario en texto para un modulo posterior, con un coste de unos 1 s por subtitulo en CPU.
- Verificacion de pipelines de motion-language: usar el paquete como referencia de paridad (los scripts del proyecto comparan byte a byte) al evaluar o actualizar modelos de captioning de movimiento.
- Demo educativa de Vision-Language: mostrar de extremo a extremo COCO-17, adaptador, VQ-VAE y T5 con un modelo en fp32 que corre en CPU, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como datos de rendimiento solo se documenta la paridad de decodificacion (8/8 captions exactos en los cuatro clips de demo y 256/264 en los 132 clips reales) y un tiempo de aproximadamente 1 s por subtitulo en CPU.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 1,03 GB en fp32; no hay cifras publicadas de memoria pico, solo la referencia de que un subtitulo tarda aproximadamente 1 s en CPU, lo que implica que el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 2 GB de memoria libre deberia alojar el paquete completo en fp32; no hay medidas publicadas para A100, H100 ni RTX 4090.
- GPU de consumo: si cabe, aunque el autor no publica cifras de latencia en GPU.
- Opciones de despliegue: PyTorch 2.9.0 y transformers 4.57.1 (version verificada); el bundle se carga con `snapshot_download` de huggingface_hub y la clase `MotionCaptioner` del Space de demo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la decodificacion voraz y el flujo con VQ-VAE externo no encajan en esos servidores.
- Latencia y throughput: aproximadamente 1 s por clip en CPU; sin mediciones de GPU.
- Precision: fp32 obligatorio en la practica, ya que el autor descarta fp16 por inestabilidad de flan-T5.
- Advertencia de entorno: subir de version de transformers puede alterar la decodificacion voraz, por lo que hay que repetir la comprobacion de paridad tras cualquier actualizacion.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2d-motion-interface | subtitulado de movimiento desde keypoints 2D | flan-t5-base + 9,6 M (codificador) + 0,3 M (adaptador) | no disponible | MIT | Hugging Face y GitHub |
| MotionGPT (original) | motion-language sobre pose 3D (HumanML3D) | no disponible en la informacion | no disponible | MIT | GitHub, checkpoint preentrenado |
| Estimadores de pose 3D + captioner | pipeline en dos etapas: pose 3D y luego descripcion | no disponible | no disponible | dependiente de cada componente | no disponible |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento cuantitativo frente a estas alternativas; la diferencia documentada es arquitectonica: este paquete evita la etapa de pose 3D que exigen los modelos de movimiento 3D como MotionGPT.

## Limitaciones y advertencias

- Es un paquete solo de inferencia, no un checkpoint de proposito general: el autor declara explicitamente que no esta pensado para otros usos que no sean la demo Space y la evaluacion.
- Requiere un estimador de keypoints COCO-17 con confianza aguas arriba; la calidad de los subtitulos depende de la calidad de esos keypoints.
- Entrada restringida a 20 fps y al esquema COCO-13 tras el recorte de ojos y orejas.
- El repositorio no dispone de decodificador VQ-VAE, por lo que no puede generar movimiento, solo describirlo.
- El autor no documenta sesgos, dominios de entrenamiento ni cobertura geografica de los datos; el riesgo de alucinacion en las descripciones no esta cuantificado en la informacion disponible.
- Solo se ha validado en 132 clips reales; el vocabulario de acciones cubierto fuera de ese conjunto no esta documentado.
- Sensibilidad a la version: transformers distinta de 4.57.1 o torch distinta de 2.9.0 puede cambiar los subtitulos.
- Dependencias con licencias propias: MotionGPT (MIT), HumanML3D (MIT), flan-t5-base (Apache-2.0); MotionGPT advierte de que las licencias de SMPL, SMPL-X, PyTorch3D y de los datasets afectan al uso aguas abajo.
- No se redistribuye ningun dato de movimiento de AMASS ni de HumanML3D, cuyas politicas de distribucion prohiben la reemision; el repositorio solo contiene pesos y estadisticas agregadas.

## Enlaces

- Hugging Face: https://huggingface.co/KanameYOkoYAMA/2d-motion-interface
- Articulo: https://arxiv.org/abs/2608.15984
- Pagina del proyecto: https://irajisamurai.github.io/2D-Motion-Interface/
- Codigo: https://github.com/irajisamurai/2D-Motion-Interface
- Taller HCMIW (ECCV 2026): https://hcmiw.github.io/hcmiw-eccv2026/
- MotionGPT: https://github.com/OpenMotionLab/MotionGPT
- HumanML3D: https://github.com/EricGuo5513/HumanML3D
- flan-t5-base: https://huggingface.co/google/flan-t5-base
