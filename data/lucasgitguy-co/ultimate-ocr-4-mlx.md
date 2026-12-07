# Lucasgitguy-co/Ultimate-OCR-4-MLX

## Resumen

Ultimate-OCR-4-MLX es la conversión al formato MLX (Apple Machine Learning framework) del modelo Ultimate-OCR-4, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y lectura de texto manuscrito. Lo desarrolla el usuario independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo parte de una arquitectura de tipo Qwen 3.5 (tag `qwen3_5`) con aproximadamente 853 millones de parámetros totales, lo que lo sitúa en la gama de modelos compactos aptos para ejecución local.

El modelo resuelve la tarea de extracción de texto a partir de imágenes (image-text-to-text), con especial énfasis en manuscritos y documentos escaneados. Se ha afinado sobre conjuntos de datos de OCR reconocidos: Teklia/IAM-line (texto manuscrito en inglés), radhakrishnadeshpande/gnhk-pagelevel (documentos históricos chinos a nivel de página) y nielsr/funsd (formularios escaneados). La versión MLX está pensada para ejecutarse en hardware Apple Silicon mediante la librería mlx-vlm.

Su relevancia actual radica en que ofrece una alternativa ligera y de código abierto para OCR local en Mac, sin dependencia de servicios en la nube, con un tamaño de repositorio de 1,7 GB y pesos en safetensors. Al estar cuantizado en BF16 y convertido con mlx-vlm, prioriza la fidelidad numérica sobre la compresión agresiva, lo que facilita su uso en equipos con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen 3.5 (tag `qwen3_5`) |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (version MLX); existen variantes GGUF con cuantizacion dinamica en el repo hermano Ultimate-OCR-4-GGUF |
| Idiomas soportados | no disponible (los datasets de entrenamiento incluyen ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un image-text-to-text construido sobre una base Qwen 3.5, con un codificador visual y un decodificador de lenguaje acoplados para la tarea de transcripcion de imagenes a texto. La version MLX se ha obtenido convirtiendo los pesos BF16 del modelo original mediante la herramienta mlx-vlm, sin cambios en la arquitectura, solo en el formato de almacenamiento y ejecucion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset mas alla de los tres conjuntos citados (IAM-line, gnhk-pagelevel y funsd).

El autor remite a la model card principal (Ultimate-OCR-4) para los detalles del metodo de entrenamiento y las puntuaciones. En el repositorio se incluyen directorios `calibration/` (conjunto de calibracion, conjunto de validacion, resultados y comandos para las cuantizaciones dinamicas GGUF) y `training/` (explicacion del entrenamiento y guia de fine-tuning), asi como la herramienta lvw-calibrate. No se especifica si hubo RLHF, DPO u otra fase de alineacion.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, formularios y texto impreso.
- Lectura de texto manuscrito, con entrenamiento especifico en el dataset IAM-line.
- Procesamiento de documentos a nivel de pagina (dataset gnhk-pagelevel), incluyendo documentos historicos en chino.
- Extraccion de texto de formularios escaneados (dataset funsd).
- Tarea image-text-to-text conversacional: acepta una imagen y una instruccion textual y devuelve texto.
- Ejecucion local en Apple Silicon mediante mlx-vlm.
- Soporte de tareas configurables mediante el script `mirage_ocr.py` (parametros `--task text`, `--backend mlx`, `--no-mirage`).
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Digitalizacion de notas manuscritas en Mac: el modelo puede transcribir imagenes de notas o apuntes a texto plano ejecutandose localmente con mlx-vlm, lo que evita enviar documentos sensibles a servicios en la nube.
- Extraccion de datos de formularios escaneados: gracias al entrenamiento sobre funsd, puede convertir formularios en texto estructurado para su posterior procesamiento en pipelines de gestion documental.
- Procesamiento de archivos historicos: el entrenamiento con gnhk-pagelevel permite abordar documentos historicos y manuscritos complejos, util en proyectos de digitalizacion de archivos.
- Automatizacion de entrada de datos en macOS: integrado en scripts de Python mediante mlx-vlm, puede alimentar bases de datos o hojas de calculo a partir de capturas o escaneos.
- Prototipado rapido de pipelines OCR: al ser un modelo de ~853 M de parametros y 1,7 GB, permite iterar en local sin infraestructura GPU dedicada, usando el script `mirage_ocr.py` como punto de partida.
- Investigacion en OCR multilingue: al incluir datos en ingles y chino, sirve como base para experimentos de fine-tuning en otros idiomas o dominios con la guia del directorio `training/`.
- Generacion de capas de accesibilidad: transcripcion de imagenes con texto para lectores de pantalla o indexacion de contenido visual en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta version MLX remite explicitamente a la model card principal (Ultimate-OCR-4) para consultar las puntuaciones y el metodo de entrenamiento, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: al tratarse de pesos BF16 de ~853 M de parametros, el modelo ocupa aproximadamente 1,7 GB en disco; en memoria unificada se requiere un margen adicional para el codificador visual y las activaciones, por lo que se recomienda al menos 4-6 GB libres.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; el backend MLX esta disenado especificamente para estos chips.
- Compatibilidad con GPU consumer NVIDIA: no es el objetivo de esta version; para ello existen las variantes GGUF y OpenVINO del mismo modelo base.
- Opciones de despliegue: mlx-vlm (libreria principal), script `mirage_ocr.py` con `--backend mlx`; para otros entornos, las variantes GGUF (llama.cpp/Ollama) y OpenVINO del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-4-MLX | ~853 M | no disponible | Apache 2.0 | safetensors (MLX) | Version MLX para Apple Silicon |
| Ultimate-OCR-4 (original) | ~853 M | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base del que deriva esta version |
| Ultimate-OCR-4-GGUF | ~853 M | no disponible | Apache 2.0 | GGUF | Variante cuantizada para llama.cpp/Ollama |
| Ultimate-OCR-4-OpenVINO | ~853 M | no disponible | Apache 2.0 | OpenVINO | Variante para hardware Intel |

No se dispone de datos de rendimiento comparativo con otros modelos OCR de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en OCR: no es un modelo de proposito general; su uso fuera de tareas de transcripcion de imagenes a texto puede dar resultados pobres.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar caracteres o palabras en imagenes de baja calidad, ruidosas o con caligrafias no representadas en el entrenamiento.
- Cobertura idiomatica limitada: los datasets de entrenamiento citados cubren principalmente ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no especificada: se desconoce el limite maximo de tokens, lo que dificulta planificar el procesamiento de documentos largos.
- Dependencia de Apple Silicon: la version MLX solo se ejecuta en hardware Apple; para otros entornos hay que recurrir a las variantes GGUF u OpenVINO.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las licencias de los datasets de entrenamiento (IAM, gnhk, funsd) si se redistribuye el modelo o se usa en productos derivados.
- No se documentan sesgos especificos, pero al entrenarse con documentos historicos y formularios puede heredar sesgos de esos corpus.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Modelo base original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Variante Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
