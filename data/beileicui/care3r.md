# BeileiCui/CARE3R

## Resumen

CARE3R es un modelo feed-forward de reconstruccion 3D monocular para endoscopia quirurgica que predice profundidad metrica, mapas de puntos, poses de camara y mascaras de instrumentos a partir de secuencias RGB endoscopicas monoculares. Lo desarrolla el equipo encabezado por Beilei Cui, con Huxin Gao y Hongliang Ren como autores de correspondencia, y se presenta en un articulo de ICLR 2027 (arXiv:2612.37408).

El modelo aborda el problema de la reconstruccion 3D en escenas quirurgicas, donde las superficies de tejido son deformables, la iluminacion es limitada y los instrumentos entran en contacto fisico con los tejidos, condiciones que degradan los metodos de reconstruccion convencionales. Su caracteristica diferenciadora es el enfoque "contact-aware", que modeliza explicitamente la interaccion entre instrumentos y tejido. Es relevante ahora porque propone una alternativa feed-forward (sin optimizacion por escena) a los pipelines basados en NeRF o Gaussian Splatting, adecuada para aplicaciones donde la latencia importa.

La arquitectura se construye sobre la dependencia upstream VGGT-Omega, segun indica la model card. El checkpoint se distribuye como un unico archivo `care3r.safetensors` de aproximadamente 4.9 GB en el repositorio, aunque el numero exacto de parametros no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Feed-forward de reconstruccion 3D construida sobre VGGT-Omega (transformador de vision; detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (procesa secuencias ordenadas de fotogramas monoculares) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (modelo de vision; sin capacidades linguisticas declaradas) |
| Licencia | Other (terminos especificos de CARE3R en finalizacion; uso de investigacion; componentes upstream con sus propias licencias) |
| Formato de pesos | safetensors (`care3r.safetensors`, SHA-256: 2a8b0efa6f1c8ef87c598b31b5843a26af2fd36b7d5794e2f95fba89881c7be5) |

## Arquitectura y entrenamiento

CARE3R es un modelo feed-forward que, a partir de una secuencia ordenada de fotogramas RGB de un unico flujo endoscopico monocular, produce de forma conjunta profundidad metrica, mapas de puntos 3D, poses de camara y mascaras de instrumentos quirurgicos. La model card indica que se apoya en la dependencia fijada VGGT-Omega, un backbone de reconstruccion 3D a partir de imagenes, lo que sugiere un transformador de vision compartido que razona sobre multiples vistas; no se publican en la informacion disponible detalles sobre numero de capas, dimensiones ocultas ni mecanismo de atencion empleado.

No se han facilitado datos sobre el volumen de tokens o fotogramas de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO (no aplicables en un modelo de vision puro). El repositorio asociado incluye un dataset propio, ESD-Contact, orientado a evaluar la reconstruccion con contacto instrumento-tejido. La innovacion tecnica destacable es el caracter "contact-aware": el modelo trata explicitamente el contacto entre instrumento y tejido como senal para la reconstruccion, algo poco comun en modelos de profundidad monocular genericos.

## Capacidades

- Estimacion de profundidad metrica a partir de imagenes endoscopicas monoculares.
- Prediccion de mapas de puntos 3D (point maps) por fotograma.
- Estimacion de poses de camara a lo largo de la secuencia.
- Segmentacion de instrumentos quirurgicos como mascaras.
- Reconstruccion 3D feed-forward a partir de secuencias ordenadas de un flujo endoscopico monocular, sin optimizacion por escena.
- Modelado de contacto instrumento-tejido (contact-aware) para mejorar la reconstruccion en zonas de interaccion.
- Exportacion de geometria (`--save-geometry` en la CLI `care3r-infer`).
- No se declaran capacidades de generacion de texto, razonamiento linguistico, codigo, tool calling, agentes ni multilingues; es un modelo de vision puro.

## Casos de uso

- Navegacion quirurgica asistida: el modelo genera mapas de puntos y poses de camara por fotograma a partir del flujo endoscopico, lo que permite construir una representacion 3D de la cavidad en tiempo de ejecucion para guiar al cirujano.
- Localizacion de instrumentos: las mascaras de instrumentos se usan para segmentar y seguir herramientas en el video, facilitando el registro de instrumentos en el campo quirurgico.
- Evaluacion de reconstruccion con contacto: el dataset ESD-Contact y la capacidad contact-aware permiten medir de forma especifica como se comporta la reconstruccion cuando el instrumento deforma o toca el tejido.
- Entrenamiento y validacion de modelos derivados: el checkpoint sirve como base para fine-tuning o comparacion frente a metodos NeRF/Gaussian Splatting en reconstruccion endoscopica.
- Registro de tejidos deformables: la profundidad metrica y los mapas de puntos permiten alinear observaciones entre fotogramas para seguir deformaciones de tejido.
- Investigacion en cirugia robotica y endoscopia: como referencia reproducible en benchmarks academicos de reconstruccion 3D quirurgica.
- Prototipado en pipelines de vision: uso de la CLI `care3r-infer` para generar geometria de salida y evaluar el modelo con secuencias propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint ocupa 4.9 GB en disco en safetensors, por lo que la huella de inferencia sera como minimo de ese orden y aumentara con los fotogramas procesados en memoria.
- Entorno de referencia declarado por el autor: Python 3.11, PyTorch 2.5.1 y CUDA 12.4, lo que implica una GPU NVIDIA.
- GPU recomendadas: no disponibles; al ser un transformador de vision que procesa secuencias Multi-vista, se espera necesidad de VRAM moderada-alta, pero el autor no la cuantifica.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: script propio `care3r-infer` del repositorio de codigo; depende de VGGT-Omega; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables o no reportadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos cuantitativos de modelos comparables en reconstruccion 3D endoscopica quirurgica; la model card solo referencia VGGT-Omega como componente base, sin comparaciones numericas publicadas.

| Modelo | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CARE3R | Reconstruccion 3D monocular endoscopica contact-aware | Secuencias monoculares ordenadas | Other (uso de investigacion) | Checkpoint en Hugging Face, codigo en GitHub |
| VGGT-Omega | Backbone de reconstruccion 3D multi-vista | No disponible en esta ficha | Terminos propios del upstream | Dependencia del proyecto |
| Otros metodos NeRF/3DGS | Reconstruccion 3D por optimizacion | No disponible en esta ficha | Variadas | Variadas |

## Limitaciones y advertencias

- Entrada restringida: el modelo espera fotogramas ordenados de un unico flujo endoscopico monocular; no se documentan capacidades para otras modalidades o entradas.
- Licencia no finalizada: los terminos de CARE3R estan "en finalizacion"; el checkpoint se ofrece para uso de investigacion, con componentes upstream (VGGT-Omega) sujetos a sus propias licencias. Antes de uso comercial es imprescindible revisar NOTICE.md y la carpeta LICENSES/ del repositorio de codigo.
- No se han publicado metricas de rendimiento ni evaluaciones cuantitativas en la informacion disponible; el repositorio registra 0 descargas y 0 likes, por lo que no hay validacion externa observable.
- Riesgo de alucinacion geometrica: al ser un modelo feed-forward de profundidad y mapas de puntos, puede generar geometria plausible pero incorrecta en regiones con baja textura, oclusiones instrumentales o iluminacion deficiente; no se reportan cuantificaciones de este error.
- No dispone de capacidades linguisticas, de agente ni de tool calling; no debe utilizarse en tareas de texto.
- Los datos sobre cuantizacion, VRAM y latencia no se han publicado, lo que dificulta estimar su viabilidad en produccion o en hardware de consumo.
- Uso clinico: no se declara certificacion ni validacion clinica; su aplicacion en cirugia real requeriria evaluacion regulatoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/BeileiCui/CARE3R
- Articulo (arXiv): https://arxiv.org/abs/2612.37408
- Paper en Hugging Face: https://huggingface.co/papers/2612.37408
- Pagina del proyecto: https://beileicui.github.io/CARE3R
- Codigo: https://github.com/BeileiCui/CARE3R
- Dataset ESD-Contact: https://huggingface.co/datasets/BeileiCui/ESD-Contact
