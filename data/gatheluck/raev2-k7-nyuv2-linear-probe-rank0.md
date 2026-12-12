# gatheluck/raev2-k7-nyuv2-linear-probe-rank0

## Resumen

RAEv2 K7 (NYUv2, linear probe, rank 0) es un artefacto de evaluacion publicado por el equipo Vision Model Baselines del usuario gatheluck. No es un modelo generativo ni un estimador de profundidad autonomo: es el conjunto de parametros de una sonda lineal (linear probe) entrenada sobre caracteristicas congeladas de DINOv3-L para la tarea de estimacion de profundidad monoculo en el conjunto NYUv2. El repositorio incluye tres ficheros safetensors (semillas 0, 1 y 2) y un `task_config.json` con hashes del codificador base, claves entrenables y sumas de verificacion.

La relevancia de este artefacto es metodologica: forma parte de un esfuerzo por establecer lineas base reproducibles para modelos de vision, de modo que futuros trabajos puedan comparar arquitecturas (en este caso RAEv2 frente a alternativas) bajo un protocolo fijo de sonda lineal sobre un codificador congelado. El modelo no incluye el decodificador RAEv2 ni el transformer de difusion; solo se evalua la calidad de las representaciones del codificador DINOv3-L a traves de una lectura concreta denominada K7.

El tamano del repositorio es de 0.0 GB segun los metadatos de Hugging Face y no consta ninguna descarga ni interaccion. La licencia es la de DINOv3 (Meta), lo que condiciona fuertemente su uso comercial. No se dispone de informacion sobre idiomas, contexto ni cuantizaciones, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre caracteristicas congeladas de DINOv3-L (ViT-L/16); lectura K7 de parches |
| Parametros totales | No disponible (solo se publican los parametros de la sonda; el codificador se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; depende del codificador DINOv3-L) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | DINOv3 License (Meta); etiquetada como "other" con `license_name: dinov3` |
| Formato de pesos | safetensors (un fichero por semilla: `weights/seed-0.safetensors`, `seed-1`, `seed-2`) |

## Arquitectura y entrenamiento

La sonda lineal opera sobre un codificador DINOv3-L congelado (`facebook/dinov3-vitl16-pretrain-lvd1689m`). La lectura K7 promedia las caracteristicas de parche de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero) y anade la media espacial de la capa 23. Ni el decodificador RAEv2 ni el transformer de difusion intervienen en la inferencia: el artefacto evalua exclusivamente la utilidad de las representaciones del codificador para regresion de profundidad.

El entrenamiento se realizo durante 30 epocas en un run de ocho procesos, con inicializaciones especificas por rango y promedio de gradientes. Cada fichero contiene los parametros guardados por el rango 0 de ese run. Las metricas RMSE registradas son medias de los ocho rangos y, por tanto, no corresponden al rendimiento de la sonda individual exportada. La verificacion de exportacion se hizo con tres imagenes reales por semilla, sin repetir el benchmark completo.

## Capacidades

- Estimacion de profundidad monoculo sobre imagenes del dominio NYUv2 (interiores), como sonda lineal de evaluacion.
- Extraccion de caracteristicas de parche mediante DINOv3-L con la agregacion K7 (capas 11 a 23 mas media espacial de la capa 23).
- Reproducibilidad de lineas base: tres semillas con metricas registradas y sumas de verificacion en `task_config.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision-lenguaje, audio ni capacidades multilingues.
- No incluye modo thinking ni decodificacion especulativa.

## Casos de uso

- Evaluacion comparativa de codificadores: usar la sonda como referencia fija para medir si un nuevo codificador de vision mejora la calidad de representaciones en profundidad bajo el mismo protocolo.
- Reproduccion de experimentos: cargar los safetensors con `task_config.json`, verificar claves entrenables y comparar RMSE con los valores publicados para las semillas 0, 1 y 2.
- Auditoria de artefactos de investigacion: comprobar hashes del codificador base y checksums de los ficheros antes de integrarlos en un pipeline de evaluacion.
- Linea base en articulos academicos: citar el RMSE medio de ocho rangos como referencia para tareas de depth estimation en NYUv2 con codificadores congelados.
- Docencia y formacion: ilustrar como se construye una sonda lineal sobre un ViT congelado y como se interpretan metricas agregadas frente a pesos individuales.
- Validacion de infraestructura: probar el flujo de carga de safetensors y la separacion entre codificador congelado y cabecera entrenable en entornos de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados son los RMSE medios de ocho rangos sobre NYUv2 (menor es mejor). No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks, ya que no es un modelo de lenguaje.

| Semilla | RMSE medio de ocho rangos (m) |
|---:|---:|
| 0 | 0.627282 |
| 1 | 0.653799 |
| 2 | 0.703607 |

Advertencia del autor: el RMSE registrado es la media de ocho rangos con inicializaciones distintas y promedio de gradientes; no es la puntuacion de la sonda individual guardada. La verificacion de exportacion uso tres imagenes reales por semilla y no repitio el benchmark completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para la sonda aislada; el coste dominante es el codificador DINOv3-L (ViT-L/16), que requiere una GPU con memoria suficiente para procesar lotes de imagenes a resolucion de entrada.
- GPU recomendadas: no especificadas por el autor; por el tamano del codificador, se requiere al menos una GPU de gama alta con memoria dedicada (A100, H100 o equivalentes) para lotes de evaluacion.
- Compatibilidad con GPU de consumo: no confirmada; depende del codificador DINOv3-L y del tamano de lote.
- Opciones de despliegue: carga de safetensors con `safetensors.torch.load_file` y el codificador DINOv3 cargado por separado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia contextual, el propio autor menciona RAEv2 y DINOv3-L, pero no se aportan metricas de otras sondas o codificadores para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raev2-k7-nyuv2-linear-probe-rank0 | No disponible (sonda) | No aplica | RMSE 0.627-0.704 (8 rangos) | DINOv3 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El RMSE publicado es una media de ocho rangos y no representa el rendimiento de la sonda individual guardada; no debe citarse como metrica del fichero exportado.
- La verificacion de exportacion se limito a tres imagenes reales por semilla; no se repitio el benchmark completo.
- El artefacto no incluye el codificador, las imagenes ni las anotaciones; es necesario obtener DINOv3-L por separado.
- No es un modelo generativo: no admite prompts, tool calling, agentes ni razonamiento multi-paso.
- El dominio de evaluacion es NYUv2 (interiores); el rendimiento fuera de ese dominio no esta documentado.
- La licencia DINOv3 de Meta puede restringir el uso comercial; es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier despliegue en produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el artefacto no procesa lenguaje.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-nyuv2-linear-probe-rank0
- Codificador DINOv3-L: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Pagina del proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Configuracion de la tarea: `task_config.json` (en el repositorio)
- Licencia DINOv3: `LICENSE` (en el repositorio)
- Aviso legal: `NOTICE` (en el repositorio)
