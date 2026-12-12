# fesvhtr/phygenhand-minimax-h3-v3b-point-tokens-sanity

## Resumen

PGH MiniMax-H3 v3-B point tokens (sanity run) es un adaptador de tokens de estado de punto (point-state token adapter) desarrollado por el usuario fesvhtr sobre el modelo base MiniMaxAI/MiniMax-H3, orientado a la tarea de image-to-video. El adaptador consta de un encoder, compuertas (gates) por bloque y una LoRA aplicada a filas de tokens, con un total de 189,7 millones de parametros, y fue entrenado mediante DiffusionNFT.

Se trata, segun la propia model card, de una ejecucion de comprobacion (sanity run) y no de un modelo utilizable: solo se completaron 50 pasos de entrenamiento sobre 6 condiciones en 4 GPU H200, las compuertas permanecen practicamente a cero (media de 5,6e-3) y no se observa ninguna mejora medible. Ademas, las prompts de caja y varilla de esta ejecucion no coinciden con sus fotos de primer fotograma, lo que invalida cualquier evaluacion cualitativa.

El interes del artefacto es, por tanto, metodologico mas que practico: documenta un experimento de adaptacion sobre MiniMax-H3 con un estado intermedio reproducible (state dict del adaptador y configuracion de entrenamiento con su sha256), pero no debe emplearse en produccion ni como referencia de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer de difusion (MiniMax-H3); encoder, compuertas por bloque y LoRA en filas de tokens |
| Parametros totales | 189,7 M (adaptador); el modelo base no se distribuye en este repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`step-50-adapter.safetensors`) |
| Tamano del repo | 0,8 GB |
| Metodo de entrenamiento | DiffusionNFT |
| Paso de entrenamiento publicado | 50 |

## Arquitectura y entrenamiento

El adaptador se acopla a MiniMax-H3, un modelo de generacion de video condicionado por imagen (pipeline image-to-video). La componente anadida es un `PointTokenAdapter` compuesto por un encoder, compuertas por bloque y una LoRA restringida a filas de tokens, con 189,7 M de parametros. El entrenamiento utiliza DiffusionNFT, un esquema de ajuste por preferencias o recompensa aplicado a modelos de difusion, en lugar de un ajuste supervisado clasico.

La ejecucion documentada es deliberadamente minima: 50 pasos sobre 6 condiciones, distribuidos en 4 GPU H200. Las compuertas por bloque presentan una media de 5,6e-3, es decir, practicamente sin activacion, lo que explica la ausencia de mejora medible. La model card indica ademas que las prompts de caja y varilla no se corresponden con las fotos de primer fotograma de esta ejecucion, un desajuste entre condicion visual y texto que compromete la senal de entrenamiento. No se especifican volumen de tokens, composicion del dataset ni detalles del reward o del proceso de optimizacion.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video), heredada del modelo base MiniMax-H3, condicionada por el adaptador de tokens de punto.
- Control mediante puntos de estado (point-state tokens) sobre la escena, segun la nomenclatura del adaptador.
- Ajuste fino ligero sobre el modelo base, sin redistribuir los pesos originales.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni modo thinking.
- Capacidades multilingues: no disponibles.
- Vision, audio o cualquier otra modalidad distinta de image-to-video: no disponible.

## Casos de uso

- Investigacion sobre adaptadores de difusion: el artefacto sirve como punto de partida reproducible para estudiar el comportamiento de compuertas por bloque y LoRA en filas de tokens durante el ajuste con DiffusionNFT, comparando el estado a 50 pasos con ejecuciones mas largas.
- Reproduccion de experimentos: el `training_config.json` con sha256 permite verificar la configuracion exacta de esta ejecucion y reutilizarla como linea base en nuevos entrenamientos.
- Depuracion de pipelines de image-to-video: util para comprobar la integracion tecnica del adaptador con MiniMax-H3 (carga del state dict, formas de los tensores, compatibilidad de bloques) antes de lanzar entrenamientos reales.
- Analisis de senal de entrenamiento: las compuertas cercanas a cero y el desajuste entre prompts y primeros fotogramas permiten documentar fallos tipicos (condicionamiento incorrecto, pasos insuficientes) en metodologias de ajuste por recompensa.
- Docencia y formacion: ejemplo real de sanity run con sus metricas y limitaciones explicitas para ilustrar buenas practicas de validacion en modelos generativos.
- No apto para produccion: no debe emplearse en generacion de video comercial, atencion al cliente, sintesis de contenido ni ninguna aplicacion final, dado que el propio autor lo declara no utilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay mejora medible en esta ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base MiniMax-H3, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: el entrenamiento documentado se realizo en 4 GPU H200; para inferencia no se especifican modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador de difusion para video, requeriria el pipeline del modelo base.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 0,8 GB, correspondiente al state dict del adaptador y a la configuracion de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGH MiniMax-H3 v3-B point tokens (sanity run) | 189,7 M (adaptador) | no disponible | sin mejora medible declarada | no disponible | Hugging Face, 0 descargas |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |
| Otros adaptadores sobre MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas comparables en la misma categoria dentro de la documentacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un sanity run y no un modelo utilizable; no debe desplegarse en produccion.
- Las compuertas estan practicamente a cero (media 5,6e-3), por lo que el adaptador apenas modifica el comportamiento del modelo base.
- No hay mejora medible tras 50 pasos de entrenamiento; el ajuste es insuficiente.
- Desajuste entre las prompts de caja y varilla y las fotos de primer fotograma de esta ejecucion, lo que invalida la evaluacion cualitativa.
- Licencia no disponible: no puede asumirse permiso de uso comercial.
- Idiomas soportados no documentados.
- El codigo y el analisis asociados residen en un repositorio privado, lo que limita la reproducibilidad externa.
- Riesgo de alucinacion y sesgos: no evaluados en esta ejecucion; sin datos.
- Solo se publica el estado a 50 pasos; no hay checkpoints intermedios ni finales.

## Enlaces

- Hugging Face: https://huggingface.co/fesvhtr/phygenhand-minimax-h3-v3b-point-tokens-sanity
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio de codigo PGH: privado, no accesible publicamente (referencias internas `scripts/v3/train/` y `docs/v3b_sanity_1521512.md`)
