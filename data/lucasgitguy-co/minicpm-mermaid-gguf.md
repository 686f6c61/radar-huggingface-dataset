# Lucasgitguy-co/minicpm-mermaid-gguf

## Resumen

MiniCPM-V 4.7 1B Mermaid es una adaptación del modelo de visión-lenguaje MiniCPM-V, publicada por el usuario Lucasgitguy-co, especializada en la conversión de imágenes de diagramas en código Mermaid. Se distribuye exclusivamente en formato GGUF y está pensada para inferencia local de visión-lenguaje: el repositorio contiene un modelo de lenguaje cuantizado Q4_K_M (0,672 GB) y un proyector visual en F16 (1,109 GB) que deben cargarse conjuntamente para procesar imágenes.

El modelo parte de una base MiniCPM-V de aproximadamente 1.780 millones de parámetros totales, una escala propia de la gama compacta de MiniCPM-V orientada a ejecución en hardware de consumo. La especialización declarada es la transcodificación de diagramas a Mermaid, un caso de uso concreto dentro de la generación image-text-to-text.

Su relevancia práctica radica en el tamaño reducido del artefacto (3,6 GB de repositorio) y en la licencia Apache 2.0, que facilita su integración en herramientas de documentación y pipelines de desarrollo. La model card, sin embargo, no documenta datos de entrenamiento, procedimiento ni resultados de evaluación, por lo que la calidad declarada no está respaldada por métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en MiniCPM-V 4.7 (transformer multimodal con proyector visual); detalles internos no disponibles |
| Parametros totales | 1.780.767.008 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector visual) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-Q4_K_M.gguf, mmproj-model-f16.gguf, bundle minicpm-mermaid-bundle.gguf) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un vision-language model derivado de MiniCPM-V 4.7, con una arquitectura de dos artefactos: un modelo de lenguaje cuantizado en Q4_K_M y un proyector visual (mmproj) en F16 que se carga por separado mediante llama.cpp. Esta separacion es habitual en los despliegues GGUF multimodales y permite sustituir o recuantizar cada componente de forma independiente. No se detalla el tipo de atencion, el numero de capas ni la dimension oculta.

Respecto al entrenamiento, la model card indica explicitamente que los datos de entrenamiento, el procedimiento y los resultados de benchmark no estan documentados en los artefactos inspeccionados. Se mencionan recursos relacionados del mismo autor (un dataset de diagramas texto-imagen y otro de texto en ingles y neerlandes) y una carpeta `training/` con instrucciones de ajuste fino, pero no se establece que esos datasets correspondan exactamente al split de entrenamiento de este checkpoint. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de codigo Mermaid a partir de imagenes de diagramas (caso de uso declarado y verificado por el autor en una imagen de tipo flowchart).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Generacion de texto descriptivo asociado a la imagen de entrada.
- Ejecucion local mediante llama.cpp con el binario `llama-mtmd-cli`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision ampliada o audio: no disponible.

## Casos de uso

- Documentacion tecnica automatizada: convertir capturas de diagramas de arquitectura en bloques Mermaid insertables en un README o en una wiki, usando la imagen como entrada y el codigo como salida.
- Migracion de diagramas heredados: procesar imagenes exportadas de herramientas de dibujo propietarias y regenerar el diagrama en Mermaid para versionarlo en Git junto al codigo.
- Asistencia en pull requests: integrar el modelo en un flujo de revision que detecte imagenes de diagramas adjuntas y proponga su equivalente en texto Mermaid para revisores.
- Generacion de material didactico: a partir de figuras de apuntes o libros, producir el codigo Mermaid correspondiente para reconstruir el diagrama de forma editable.
- Prototipado en local sin GPU dedicada: al ocupar 1,781 GB en total, puede ejecutarse en equipos de consumo con llama.cpp, lo que permite pruebas de concepto sin infraestructura en la nube.
- Extraccion de estructura en pipelines de datos: usar la salida Mermaid como representacion intermedia parseable de grafos y flujos presentes en imagenes, para su posterior procesamiento programatico.
- Distribucion empaquetada: el bundle de un solo fichero (1,781 GB) simplifica la descarga y el despliegue en entornos con conectividad limitada, descomprimiendolo con `gguf_bundle.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala que los resultados de evaluacion no estan documentados y que los ejemplos de carga son orientativos, no una medicion de calidad. El unico dato cualitativo es que el autor verifico el 2026-11-16 que el par descomprimido genera codigo Mermaid correcto sobre una imagen de flowchart.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8 GB para los pesos en Q4_K_M mas el proyector F16, con overhead adicional del runtime para el contexto y las imagenes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelos como RTX 3060, RTX 4060 o superiores son suficientes. Para despliegues con concurrencia, A100 o H100 no aportan ventaja significativa dado el tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`) con soporte de MiniCPM-V 4.7 y su arquitectura de proyector; el bundle no es ejecutable directamente por llama.cpp y requiere descompresion previa. La model card advierte que Ollama y LM Studio seleccionan los ficheros separados, no el bundle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B Mermaid (este) | 1.780 M | No disponible | GGUF | Apache 2.0 | Diagramas a Mermaid |
| MiniCPM-V base (upstream) | Gama compacta MiniCPM-V | No disponible | Multiples | Segun version upstream | Vision-lenguaje general |
| Alternativas especializadas en diagramas a codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad mas alla de una comprobacion manual sobre una imagen.
- La model card no documenta datos de entrenamiento ni procedimiento, lo que impide evaluar sesgos de dataset o riesgo de sobreajuste al dominio de diagramas.
- Riesgo de alucinacion en la sintaxis Mermaid: el modelo puede generar codigo sintacticamente invalido o inventar relaciones no presentes en la imagen; se recomienda validacion automatica de la salida.
- Soporte limitado al ingles segun la model card; el rendimiento en castellano no esta documentado.
- Longitud de contexto desconocida, lo que dificulta planificar entradas con muchas imagenes o prompts largos.
- El bundle de un solo fichero no es ejecutable por llama.cpp y requiere el script `gguf_bundle.py`; los ejemplos de carga no fueron probados como parte de la actualizacion de documentacion.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar la atribucion upstream y los avisos de terceros al redistribuir.
- El repositorio tiene un volumen de descargas bajo (371) y un unico like, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-gguf
- Coleccion de modelos Mermaid: https://huggingface.co/collections/Lucasgitguy-co/mermaid-models-6aec32e19fcffdc51361686e
- Dataset de diagramas texto-imagen: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-diagram-text-images
- Dataset de texto ingles/neerlandes: https://huggingface.co/datasets/Lucasgitguy-co/mermaid-text-en-nl
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Informe tecnico: docs/paper.md y docs/paper.pdf dentro del repositorio
- Guia de uso: docs/USAGE.md dentro del repositorio
