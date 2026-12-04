# CastlePeak/AnySpaceTime

## Resumen

AnySpaceTime es un modelo de síntesis de vistas novedosas (novel view synthesis) en espacio-tiempo, desarrollado por CastlePeak. A partir de un conjunto de observaciones RGB calibradas y con marca temporal, el modelo genera una imagen objetivo en una pose de cámara y un instante concretos. Resuelve el problema de renderizar escenas dinámicas desde cualquier punto de vista y cualquier momento dentro del rango temporal de referencia, algo que los modelos de NVS estáticos no abordan.

Técnicamente no es un modelo de lenguaje, sino un sistema de visión por computador construido sobre el modelo base facebook/lagernvs_general_512, del que se distribuye como adaptador (adapter). Sobre las características espaciales del codificador pretrained de LagerNVS, AnySpaceTime añade una rama Motion Basis que adapta esas características al instante objetivo y un renderizador con adaptadores LoRA que sintetiza la vista solicitada. El checkpoint liberado trabaja con 8 imágenes de contexto RGB calibradas a 512 × 512 píxeles.

La relevancia del modelo está en su carácter feed-forward: no requiere optimización por escena en tiempo de inferencia, sino que produce el render en una pasada a partir de las observaciones de entrada. Permite tres modos de operación: fijar el tiempo y variar la cámara (bullet-time), fijar la cámara y variar el tiempo, o variar ambos. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache-2.0, aunque el checkpoint base LagerNVS tiene sus propios términos de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre LagerNVS (codificador espacial pretrained + rama Motion Basis + renderizador con LoRA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 8 imagenes RGB de contexto a 512 × 512 |
| Tipos de cuantizacion | no disponible (inferencia en BF16) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (el checkpoint base LagerNVS se rige por sus propios terminos) |
| Formato de pesos | model.pt (PyTorch) |

## Arquitectura y entrenamiento

AnySpaceTime se construye sobre facebook/lagernvs_general_512, un modelo pretrained de síntesis de vistas novedosas. El codificador de LagerNVS extrae características espaciales de las imágenes de contexto calibradas. Sobre esas características actúa una rama Motion Basis que las adapta al tiempo objetivo de la consulta, y un renderizador con adaptadores LoRA genera la imagen en la pose de cámara solicitada. La relación con el modelo base es de tipo adapter: el checkpoint distribuido contiene la rama Motion Basis y los adaptadores del renderizador, y requiere el checkpoint base para la inferencia.

La entrada son 8 imágenes RGB calibradas de 512 × 512, cada una con su matriz de cámara a mundo (c2w) en convención OpenCV de 4 × 4, intrínsecos de píxel [fx, fy, cx, cy] y un escalar de tiempo normalizado. Las consultas especifican la misma información de cámara y tiempo. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo. La inferencia se ejecuta en BF16 sobre GPU NVIDIA y produce un PNG por consulta, con exportación opcional a MP4 mediante FFmpeg.

## Capacidades

- Síntesis de vistas novedosas en escenas dinámicas: genera una imagen en una pose de cámara y un instante especificados a partir de observaciones calibradas y con marca temporal.
- Modo bullet-time: mantiene el tiempo fijo y varía la cámara para producir secuencias de cámara en órbita.
- Variación temporal con cámara fija: renderiza la evolución de la escena en el mismo punto de vista.
- Variación conjunta de cámara y tiempo: consultas arbitrarias en el espacio-tiempo dentro del rango de referencia.
- Render feed-forward: una sola pasada de inferencia por consulta, sin optimización por escena.
- Exportación de secuencias: salida PNG por consulta y MP4 opcional con --video-fps.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del pipeline de NVS descrito.

## Casos de uso

- Reconstrucción de escenas dinámicas para investigación: dado un conjunto de 8 cámaras calibradas con timestamps, generar vistas intermedias para estudiar la evolución temporal de una escena y validar métodos de NVS dinámico.
- Producción de vídeo bullet-time: fijar el instante y generar una trayectoria de cámara alrededor de la escena, exportando la secuencia a MP4 con --video-fps 24 para su uso en montaje o demos.
- Interpolación temporal de capturas: con varias cámaras sincronizadas, renderizar fotogramas intermedios entre los instantes de referencia para aumentar la tasa de fotogramas de una grabación.
- Previsualización de escenas para VFX y animación: generar vistas desde cámaras virtuales dentro del rango temporal capturado antes de un render final de mayor coste.
- Telepresencia y captura volumétrica: reconstruir un punto de vista arbitrario de una escena dinámica a partir de un rig de 8 cámaras calibradas, útil en sistemas de captura multi-cámara.
- Docencia y reproducción de experimentos: el modelo sirve como referencia reproducible de NVS espacio-temporal feed-forward, con código de inferencia y guía de instalación públicos.
- Evaluación comparativa de métodos de NVS: usar las salidas del modelo como baseline en experimentos académicos sobre escenas dinámicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16, según indica la guía de inferencia del repositorio.
- VRAM estimada: no disponible. El repositorio ocupa 0,7 GB, pero el consumo real depende del checkpoint base LagerNVS y del pipeline de render.
- GPU recomendadas: no disponibles de forma explícita; el requisito documentado es una GPU NVIDIA compatible con BF16.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Despliegue: script inference.py del repositorio oficial (Python, entorno Linux/CUDA). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnySpaceTime | Adaptador NVS espacio-temporal feed-forward | 8 imagenes RGB calibradas 512 × 512 con tiempo | Imagen en pose y tiempo de consulta | Apache-2.0 (base con terminos propios) | Hugging Face (CastlePeak/AnySpaceTime) |
| facebook/lagernvs_general_512 | NVS pretrained (modelo base) | Imagenes calibradas | Vista novedosa estatica | Terminos propios de acceso | Hugging Face (acceso bajo solicitud) |
| Alternativas de NVS dinamico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de parámetros, contexto ni rendimiento de modelos comparables de NVS dinámico, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El checkpoint liberado espera exactamente 8 imágenes de contexto RGB calibradas a 512 × 512; otras configuraciones no están soportadas según la model card.
- Las consultas temporales dinámicas están pensadas para interpolación dentro del rango temporal de referencia; no se garantiza extrapolación fuera de ese rango.
- Requiere calibración de cámara precisa (matriz c2w y intrínsecos) y normalización coherente de tiempos entre contexto y consultas; errores en estos datos degradan el render.
- La inferencia exige descargar y autenticarse para el checkpoint base facebook/lagernvs_general_512, sujeto a solicitud de acceso y a sus propios términos de licencia, distintos de la Apache-2.0 del adaptador.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling y no tiene capacidades multilingües.
- Riesgo de alucinación visual: como todo método generativo de NVS, puede producir contenido plausible pero inexistente en regiones ocluidas o poco observadas.
- Sesgos: no documentados en la información disponible.
- Para uso comercial, la licencia Apache-2.0 del adaptador no cubre el checkpoint base, cuyos términos deben revisarse por separado.
- No se han publicado benchmarks en la información disponible, por lo que el rendimiento cuantitativo frente a alternativas no puede verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CastlePeak/AnySpaceTime
- Checkpoint base LagerNVS: https://huggingface.co/facebook/lagernvs_general_512
- Página del proyecto y demos: https://robotpeak.github.io/AnySpaceTime/
- Código y guía de inferencia: https://github.com/RobotPeak/AnySpaceTime#inference
- Guía de instalación: https://github.com/RobotPeak/AnySpaceTime#installation
