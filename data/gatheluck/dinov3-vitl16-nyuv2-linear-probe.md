# gatheluck/dinov3-vitl16-nyuv2-linear-probe

## Resumen

DINOv3 ViT-L/16 frozen-feature probes for NYU Depth V2 es un conjunto de tres cabezales lineales (linear probes) entrenados sobre el encoder congelado DINOv3 ViT-L/16 de Meta para la tarea de estimacion de profundidad monoculo sobre el dataset NYU Depth V2. Lo publica el usuario gatheluck como parte de los materiales del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*, y corresponde a la fila DINOv3 ViT-L/16 de la Tabla Suplementaria 30 de dicho trabajo. No es un modelo generativo ni un modelo de vision-lenguaje: es un artefacto de evaluacion que demuestra el rendimiento de las caracteristicas congeladas de DINOv3 en una tarea densa de regresion.

El modelo resuelve un problema de reproducibilidad: expone los pesos de las tres semillas (0, 1 y 2) del readout de profundidad, junto con la configuracion de tarea, para que terceros puedan reconstruir la evaluacion sin reentrenar. La proyeccion de profundidad lee la rejilla espacial final de patch tokens del encoder y produce un mapa de profundidad. El resultado reportado es un RMSE de profundidad de 0,609 ± 0,001 en tres semillas, una cifra que sirve como referencia de linea base para comparar encoders visuales.

La relevancia es acotada pero clara para investigadores: permite verificar el rendimiento de DINOv3 ViT-L/16 en profundidad sin acceso a los checkpoints originales de entrenamiento, y ofrece un punto de comparacion reproducible frente a otros encoders (CLIP, SigLIP, etc.) bajo el mismo protocolo de sonda congelada. El repositorio no incluye el encoder, que debe descargarse por separado desde el checkpoint base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT-L/16 (DINOv3) congelado + cabezal de proyeccion lineal de profundidad (sonda congelada) |
| Parametros totales | no disponible (solo se publican los parametros de la tarea; el encoder se obtiene por separado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; opera sobre imagenes, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | DINOv3 License (campo `license: other`, `license_name: dinov3`) |
| Formato de pesos | safetensors (tres ficheros: `weights/seed-0.safetensors`, `seed-1.safetensors`, `seed-2.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un ViT-L/16 (Vision Transformer Large con patch size 16) de la familia DINOv3, utilizado como extractor de caracteristicas congelado. Sobre la rejilla final de patch tokens se aplica una proyeccion de profundidad que produce el mapa denso de profundidad. El entrenamiento de la sonda se realiza con el encoder congelado, de modo que solo se ajustan los parametros de la tarea; el repositorio incluye unicamente esos parametros y la documentacion asociada.

Se publican tres ejecuciones con semillas 0, 1 y 2, y se reporta el RMSE de profundidad de cada una: 0,608, 0,610 y 0,609 respectivamente, con una media de 0,609 ± 0,001. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de NYU Depth V2, ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de regresion densa). La innovacion tecnica destacable es el propio protocolo de sonda congelada: mide la calidad de las representaciones de DINOv3 sin reentrenar el encoder, lo que permite comparaciones controladas entre encoders.

## Capacidades

- Estimacion de profundidad monoculo densa sobre imagenes de interior, entrenada y evaluada en NYU Depth V2.
- Extraccion de caracteristicas visuales mediante el encoder DINOv3 ViT-L/16 congelado (auto-supervisado).
- Reproduccion de la evaluacion: los tres ficheros safetensors exportados produjeron las mismas salidas que sus checkpoints de origen en tres imagenes de evaluacion reales cada uno.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision-lenguaje, audio ni generacion de texto.

## Casos de uso

- Linea base de investigacion en estimacion de profundidad: usar el RMSE de 0,609 como referencia para comparar nuevos encoders o cabezales bajo el mismo protocolo de sonda congelada sobre NYU Depth V2.
- Reproducibilidad de resultados: cargar los safetensors de cada semilla en el modelo de evaluacion correspondiente y verificar las puntuaciones publicadas antes de citar el articulo.
- Seleccion de encoder para pipelines de vision: evaluar si las caracteristicas congeladas de DINOv3 ViT-L/16 son suficientes para una tarea densa antes de invertir en fine-tuning completo.
- Prototipado de profundidad en robotica de interior: servir como punto de partida para sistemas de navegacion o evitacion de obstaculos en escenas indoor, dado que NYU Depth V2 esta compuesto por interiores.
- Analisis de sensibilidad a la semilla: comparar las tres ejecuciones (0,608 / 0,610 / 0,609) para estimar la varianza del readout y decidir cuantas semillas reportar en publicaciones.
- Docencia y formacion: ejemplo practico de sonda lineal congelada sobre un transformer visual moderno, con pesos y configuracion de tarea disponibles para ejercicios reproducibles.

## Benchmarks y rendimiento

| Modelo / configuracion | Metrica | Resultado |
|---|---|---|
| DINOv3 ViT-L/16, sonda congelada, semilla 0 | RMSE de profundidad (menor es mejor) | 0,608 |
| DINOv3 ViT-L/16, sonda congelada, semilla 1 | RMSE de profundidad (menor es mejor) | 0,610 |
| DINOv3 ViT-L/16, sonda congelada, semilla 2 | RMSE de profundidad (menor es mejor) | 0,609 |
| DINOv3 ViT-L/16, sonda congelada, media de 3 semillas | RMSE de profundidad (menor es mejor) | 0,609 ± 0,001 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numericas con encoders alternativos bajo el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del encoder DINOv3 ViT-L/16 descargado por separado y del tamano de imagen de entrada, no de los pesos de la sonda, que son minimos.
- GPU recomendadas: no disponible en la informacion proporcionada; al tratarse de un ViT-L/16, se requiere una GPU con memoria suficiente para el encoder completo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el flujo previsto es cargar los safetensors en el modelo de evaluacion construido a partir del encoder congelado y la configuracion de tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de estimacion de profundidad ni con otras sondas congeladas sobre encoders alternativos. El propio articulo de referencia (Tabla Suplementaria 30) contiene la comparativa completa, pero sus cifras no se reproducen en la model card.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar el encoder `facebook/dinov3-vitl16-pretrain-lvd1689m` por separado y construir el modelo de evaluacion con la configuracion de tarea.
- Solo se incluyen los parametros de la tarea y la documentacion; el repositorio pesa 0,0 GB y no contiene el encoder.
- Dominio restringido: entrenado y evaluado en NYU Depth V2 (escenas de interior); el rendimiento en exteriores u otros dominios no esta documentado.
- Varianza entre semillas baja (0,608-0,610), pero las puntuaciones completas proceden de las ejecuciones originales; la verificacion de los ficheros exportados se hizo solo sobre tres imagenes de evaluacion por semilla.
- Licencia DINOv3: el uso comercial y la redistribucion estan sujetos a los terminos de la DINOv3 License y a las obligaciones de atribucion del fichero NOTICE; conviene revisarlos antes de cualquier uso en produccion.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si existe riesgo de mapas de profundidad incorrectos en regiones fuera de la distribucion de entrenamiento.
- Sin soporte de texto, multiples idiomas, agentes ni tool calling; no debe evaluarse con metricas de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vitl16-nyuv2-linear-probe
- Encoder base (checkpoint concreto referenciado): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m/tree/ea8dc2863c51be0a264bab82070e3e8836b02d51
- Recursos del proyecto y articulo: https://gatheluck.github.io/VisionModelBaselines/
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Licencia DINOv3: fichero LICENSE del repositorio
- Atribucion: fichero NOTICE del repositorio
- Configuracion de tarea: fichero `task_config.json` del repositorio
