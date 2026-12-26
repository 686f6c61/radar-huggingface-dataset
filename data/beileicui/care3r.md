# BeileiCui/CARE3R

## Resumen

CARE3R es un modelo feed-forward con conciencia de contacto para reconstruccion 3D monocular a partir de secuencias RGB de endoscopia quirurgica. Lo desarrolla el autor BeileiCui y se publica junto con un paper (arXiv:2612.37408) y un dataset especifico, ESD-Contact. El modelo predice profundidad metrica, mapas de puntos, poses de camara y mascaras de instrumentos directamente a partir de un flujo monoculo ordenado, sin necesidad de calibracion previa ni parametros por escena.

La relevancia de CARE3R radica en su caracter contact-aware: los entornos quirurgicos presentan superficies deformables, oclusiones por instrumentos y contactos fisicos directos, condiciones que degradan los metodos de reconstruccion genericos. Al ser un modelo feed-forward, evita la optimizacion por escena (como ocurre con NeRF o Gaussian Splatting) y permite inferencia rapida sobre nuevas secuencias.

El repositorio contiene un unico checkpoint en formato `safetensors` de aproximadamente 4.9 GB, distribuido con una licencia `other` cuyas condiciones finales aun se estan definiendo. La informacion publica no detalla arquitectura interna, numero de parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo feed-forward basado en VGGT-Omega, segun la dependencia declarada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no indicado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en `safetensors`, sin variantes GGUF referenciadas) |
| Idiomas soportados | no disponible (entrada multimodal de imagenes; no es un modelo de texto) |
| Licencia | other (terminos en proceso de finalizacion; uso de investigacion declarado) |
| Formato de pesos | safetensors |
| Pipeline | image-to-3d |
| Tamano del repositorio | 4.9 GB |
| Entradas | secuencias ordenadas de frames RGB endoscopios monoculares |
| Salidas | profundidad metrica, mapas de puntos, poses de camara y mascaras de instrumentos |
| Dependencias | VGGT-Omega (version fijada) y libreria `care3r` |
| Entorno de referencia | Python 3.11, PyTorch 2.5.1, CUDA 12.4 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: no se especifica el numero de capas, dimensiones ocultas, mecanismo de atencion ni los detalles del modulo contact-aware. La unica indicacion tecnica relevante es que el modelo depende de VGGT-Omega con una version fijada, lo cual sugiere una arquitectura derivada o construida sobre el backbone de reconstruccion visual VGGT.

Respecto al entrenamiento, no se publican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en modelos de reconstruccion). El autor publica un benchmark propio, ESD-Contact, y menciona que la documentacion de entrenamiento y evaluacion convencional esta en el repositorio de codigo. No se indican innovaciones tecnicas concretas mas alla del enfoque contact-aware y del caracter feed-forward.

## Capacidades

- Estimacion de profundidad metrica en el marco monocular endoscopico (profundidad con unidades metricas, no solo relativa).
- Reconstruccion 3D mediante prediccion de mapas de puntos (point maps) a partir de secuencias de frames.
- Estimacion de poses de camara por fotograma sin calibracion previa.
- Segmentacion de instrumentos quirurgicos (instrument masks) dentro de la escena.
- Inferencia feed-forward sobre secuencias de video: no requiere optimizacion por escena.
- Modelado de contacto fisico entre instrumentos y tejido (contact-aware), adecuado para escenas quirurgicas deformables.
- Procesamiento de secuencias ordenadas de una unica camara monoculo, coherente con los flujos reales de laparoscopia y endoscopia.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingue.

## Casos de uso

- Navegacion quirurgica asistida: el modelo estima poses de camara y mapa de puntos en tiempo real sobre el flujo endoscopic, aportando localizacion relativa a un sistema de asistencia quirurgica sin depender de marcadores externos.
- Reconstruccion 3D intraoperatoria: convertir la secuencia monocula en un modelo tridimensional metrico de la cavidad para visualizacion en un monitor 3D o para planificacion en quirófano.
- Deteccion y seguimiento de instrumentos: las mascaras de instrumentos permiten localizar y seguir la posicion de pinzas y bisturies en cada fotograma, util para el control de manipulacion robotica (por ejemplo, en contexto de cirugia robotica).
- Generacion de datos etiquetados para entrenamiento: usar las salidas de profundidad y poses para construir datasets 3D pseudo-etiquetados a partir de videos quirurgicos reales.
- Evaluacion y control de calidad de video endoscopico: detectar deriva de camara, oclusiones o perdida de seguimiento durante grabaciones quirurgicas.
- Investigacion en simulacion y realidad aumentada: integrar reconstrucciones metricas para superponer informacion contextual sobre la imagen CCTV durante procedimientos experimentales.
- Benchmark de reconstruccion quirurgica: servir como modelo de referencia en el conjunto ESD-Contact para comparar metodos de reconstruccion 3D en endoscopia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia un benchmark propio, ESD-Contact, pero los numeros no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. Un checkpoint de 4.9 GB en `safetensors` significa aproximadamente 4.9 GB de pesos a precision completa o 16 bits; la memoria total de inferencia dependera del backbone VGGT-Omega y de la resolucion de los frames de entrada, datos no especificados.
- GPU recomendadas: no se indican. El entorno de referencia declara CUDA 12.4 y PyTorch 2.5.1, lo que implica una GPU compatible con CUDA.
- Consumer GPU: no confirmado. En funcion del modelo base, una GPU con 8-16 GB de VRAM podria ser suficiente a 16 bits, pero no se puede asegurar sin datos del autor.
- Opciones de despliegue: inferencia via CLI `care3r-infer` del repositorio de codigo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CARE3R | Reconstruccion 3D endoscopica feed-forward | no disponible | no disponible | other (en finalizacion) | Hugging Face, checkpoints unico |
| Metodos de optimizacion por escena (NeRF / Gaussian Splatting) | Reconstruccion 3D | no aplica | no aplica | variante (muy distinto) | publico, ampliamente disponible |
| VGGT | Reconstruccion 3D feed-forward generalista | no disponible | no disponible | no disponible | publico (usado como dependencia) |

La comparativa cuantitativa no esta disponible; no se han publicado cifras de rendimiento de CARE3R ni de sus alternativas en la informacion proporcionada. El principal diferenciador de CARE3R frente a metodos genericos de reconstruccion 3D es su enfasis en contacto fisico y escenas quirurgicas.

## Limitaciones y advertencias

- Licencia `other`: los terminos definitivos de distribucion estan en proceso de finalizacion; el autor declara que el checkpoint se ofrece para investigacion. No se confirma permiso de uso comercial.
- No se documenta el dataset de entrenamiento ni su composicion, por lo que no es posible evaluar sesgos de dominio ni generalizacion fuera de endoscopia quirurgica.
- La entrada debe consistir en frames ordenados de una unica secuencia monocula; la latencia y el rendimiento no estan verificados.
- El modelo hereda las licencias de VGGT-Omega y otros componentes upstream; hay que revisar NOTICE.md y LICENSES/ antes de usar en produccion.
- Al ser un modelo feed-forward sobre escenas deformables y con oclusiones por instrumentos, existe riesgo de reconstruccion erronea cuando el campo de vision se pierde, hay cambios de iluminacion extremos o contacto ambiguo.
- No se documentan sesgos conocidos, pero la ausencia de datos sobre el dataset de entrenamiento impide descartarlos.
- Modelo de investigacion en fase temprana: 0 descargas y 0 "likes" en Hugging Face en la fecha de consulta, sin comunidad consolidada ni evidencia de validacion externa.
- No es un modelo de lenguaje y no dispone de soporte para generacion de texto, herramientas, agentes ni capacidades multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeileiCui/CARE3R
- Paper: https://huggingface.co/papers/2612.37408
- Proyecto (project page): https://beileicui.github.io/CARE3R
- Codigo: https://github.com/BeileiCui/CARE3R
- Dataset: https://huggingface.co/datasets/BeileiCui/ESD-Contact
