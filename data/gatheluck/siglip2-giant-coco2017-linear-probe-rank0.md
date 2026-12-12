# gatheluck/siglip2-giant-coco2017-linear-probe-rank0

## Resumen

SigLIP 2 Giant COCO 2017 Linear Probe es un conjunto de cabezales de deteccion de objetos entrenados sobre el codificador de vision congelado SigLIP 2 Giant (variante `siglip2-giant-opt-patch16-384`). Lo publica el equipo Vision Model Baselines (cuenta `gatheluck`) como parte de una iniciativa de baselines reproducibles para modelos de vision. No es un modelo generativo ni un modelo de lenguaje: es un detector de objetos completo (feature pyramid, region proposal network y cabezales ROI) que anade capacidad de deteccion sobre un encoder multimodal congelado.

El artefacto resuelve un problema concreto de evaluacion: proporciona pesos de sonda lineal ya entrenados para que otros investigadores puedan reproducir y comparar el rendimiento de deteccion de SigLIP 2 Giant sin reentrenar. Se publican tres semillas (0, 1 y 2) con Box AP muy consistente entre ellas (35,47-35,58 en escala 0-100), lo que permite estimar la varianza del procedimiento. El repositorio pesa solo 0,2 GB porque excluye el encoder, las imagenes y las anotaciones.

Es relevante ahora porque los baselines de deteccion sobre encoders congelados son cada vez mas comunes para evaluar la calidad de las representaciones visuales de modelos fundacionales. Este paquete incluye un `task_config.json` con hashes del encoder base, claves entrenables y checksums, ademas de una verificacion de exportacion que compara cajas, puntuaciones y etiquetas entre el probe original y el exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector sobre encoder congelado: feature pyramid + region proposal network + cabezales ROI (sonda lineal) |
| Parametros totales | no disponible (solo se publican los parametros entrenables del cabezal; el encoder se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (para los parametros del cabezal y la documentacion; materiales upstream bajo sus propios terminos) |
| Formato de pesos | safetensors (`weights/seed-0.safetensors`, `seed-1.safetensors`, `seed-2.safetensors`) |

## Arquitectura y entrenamiento

El detector combina un encoder de vision congelado (SigLIP 2 Giant, variante OPT patch16 a 384 px) con un cabezal entrenable compuesto por una feature pyramid, una region proposal network y cabezales de region of interest. Solo se entrenan los parametros del cabezal; el encoder permanece fijo y debe cargarse por separado desde `google/siglip2-giant-opt-patch16-384`. El entrenamiento se realizo durante 12 epocas sobre COCO 2017, en un run de ocho procesos, y cada fichero contiene los parametros guardados por el rango 0.

La metrica reportada es Box AP en escala 0-100 promediada sobre umbrales IoU de 0,50 a 0,95. Se publican tres semillas con resultados muy estables: 35,487406 (semilla 0), 35,469966 (semilla 1) y 35,576378 (semilla 2). El autor advierte que estas son metricas del run original y que la comprobacion de exportacion se hizo con tres imagenes reales por semilla, sin repetir el benchmark completo. La carga se realiza con `safetensors.torch.load_file` y se valida que las claves del estado coincidan con `config["trainable_keys"]` del `task_config.json`.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras, puntuaciones y etiquetas de clase.
- Evaluacion reproducible de representaciones visuales: permite medir la calidad del encoder SigLIP 2 Giant en deteccion sin reentrenar.
- Tres semillas independientes para estimar la variabilidad del procedimiento de sonda.
- Verificacion de integridad via `task_config.json` (hashes del encoder base, claves entrenables y checksums de ficheros).
- Compatible con el ecosistema safetensors y con la arquitectura del encoder base de Google.
- No soporta generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento.

## Casos de uso

- Evaluacion de encoders fundacionales: cargar el encoder SigLIP 2 Giant congelado y el cabezal de una semilla para obtener Box AP en COCO 2017 y comparar la calidad de las representaciones frente a otros encoders.
- Reproduccion de baselines en investigacion: usar los tres probes publicados para replicar el experimento y estimar la varianza entre semillas en lugar de depender de un unico run.
- Punto de partida para fine-tuning: emplear el cabezal entrenado como inicializacion en tareas de deteccion sobre dominios propios, descongelando selectivamente capas del encoder.
- Validacion de pipelines de exportacion: el `task_config.json` y la comprobacion de cajas, puntuaciones y etiquetas sirven para verificar que un pipeline de serializacion produce resultados identicos al run original.
- Deteccion de objetos en prototipos: para aplicaciones que ya usan SigLIP 2 Giant como encoder, este cabezal anade deteccion sin necesidad de un segundo modelo de vision.
- Docencia y formacion: ejemplo minimalista de sonda lineal sobre encoder congelado con metricas, semillas y checksums documentados, util para explicar protocolos de evaluacion rigurosos.

## Benchmarks y rendimiento

| Semilla | Box AP (escala 0-100, IoU 0,50-0,95) |
|---|---|
| 0 | 35,487406 |
| 1 | 35,469966 |
| 2 | 35,576378 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (AP50, AP75, AP por tamano).

## Requisitos de hardware

- VRAM estimada: no disponible para el cabezal aislado (0,2 GB en disco); el consumo real depende del encoder SigLIP 2 Giant, que debe cargarse aparte y es el componente dominante.
- GPU recomendadas: no disponible en la informacion proporcionada; el encoder Giant requiere previsiblemente GPUs de gama alta (A100, H100) para inferencia comoda a 384 px.
- Cabe en GPU de consumo: no disponible; depende del encoder, no del cabezal.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` sobre la arquitectura del encoder base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (SigLIP 2 Giant COCO linear probe) | Detector sobre encoder congelado | no disponible (cabezal; encoder aparte) | no aplica | Box AP 35,47-35,58 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar por separado el encoder `google/siglip2-giant-opt-patch16-384`; sin el, los pesos del cabezal no son utilizables.
- Las metricas son del run original; la comprobacion de exportacion solo uso tres imagenes por semilla, por lo que no constituye una revalidacion completa del benchmark.
- Solo se entreno sobre COCO 2017; el rendimiento en otros dominios, resoluciones o distribuciones de clases no esta documentado.
- No incluye el encoder, las imagenes ni las anotaciones en el repositorio; quien lo use debe obtener esos materiales bajo sus propios terminos.
- La licencia MIT cubre los parametros del cabezal y la documentacion; los materiales upstream (encoder SigLIP 2, COCO) mantienen sus licencias originales, que pueden restringir el uso comercial.
- No hay informacion sobre sesgos, tasas de error por clase ni comportamiento en imagenes fuera de distribucion.
- El repositorio no registra descargas ni likes, por lo que no hay senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-coco2017-linear-probe-rank0
- Encoder base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Pagina del proyecto: https://gatheluck.github.io/VisionModelBaselines/
- Configuracion de la tarea: `task_config.json` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Aviso legal: `NOTICE` (en el repositorio)
