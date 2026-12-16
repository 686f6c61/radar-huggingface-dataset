# lili090123/DeepSeek-V4-Pro-Qwen3.5-9B

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B es un ajuste fino orientado a razonamiento del modelo Qwen3.5-9B, publicado por el usuario lili090123 en Hugging Face. Se trata de un modelo destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect, con senal supervisada concentrada en matematicas y resolucion de problemas STEM. El checkpoint completo ocupa 19,3 GB en el repositorio y contiene 9.653.104.368 parametros segun los metadatos del Hub.

La relevancia del modelo radica en su enfoque de destilacion: transfiere patrones de descomposicion de problemas y razonamiento multi-paso de un profesor de gran escala a un modelo de 9B parametros desplegable en hardware de consumo. La model card indica que el entrenamiento se realizo sobre aproximadamente 250.000 muestras centradas en matematicas y razonamiento cientifico, e incluye evaluaciones mediante rutas de despliegue concretas como vLLM con NVFP4 y llama.cpp con MTP-Q8_0.

El modelo se publica bajo licencia Apache 2.0, soporta seis idiomas (ingles, chino, coreano, japones, espanol y ruso) y esta etiquetado para generacion de texto, razonamiento, uso de herramientas, llamadas a funciones y capacidades de imagen-texto a texto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo principal; se mencionan variantes GGUF MTP y NVFP4 en el repo asociado |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repo asociado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 9B parametros, y se somete a un proceso de destilacion desde DeepSeek-V4-Pro en modo Max Effect. La model card menciona tecnicas de post-entrenamiento que incluyen SFT, RL y GSPO (Group Sequence Policy Optimization), asi como soporte para MTP (Multi-Token Prediction), una innovacion de decodificacion especulativa que permite predecir varios tokens por paso y reducir la latencia de inferencia.

El conjunto de entrenamiento se centra en aproximadamente 250.000 muestras de matematicas y STEM. La model card destaca que, pese a no recibir datos SFT especificos de programacion, el modelo muestra pequenas mejoras en programacion y uso de herramientas, lo que sugiere transferencia entre dominios. Tambien se menciona la evaluacion mediante rutas de despliegue vLLM NVFP4 y llama.cpp MTP-Q8_0, lo que indica que el autor verifico el rendimiento en entornos de produccion reales.

## Capacidades

- Generacion de texto y razonamiento multi-paso con descomposicion estructurada de problemas.
- Resolucion de problemas matematicos y cientificos (STEM) gracias al entrenamiento especifico en ese dominio.
- Soporte de tool calling y function calling, segun las etiquetas del repositorio.
- Capacidades de agente y razonamiento multi-paso, con etiquetas de reasoning y distillation.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Capacidades de imagen-texto a texto (pipeline image-text-to-text), aunque el repo principal no incluye el proyector de vision; la model card remite a un repo asociado para el proyector.
- Modo de razonamiento con etiquetas think, segun la etiqueta reasoning del repositorio.
- Soporte de MTP (Multi-Token Prediction) para decodificacion especulativa en las variantes GGUF.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas paso a paso y explicar el razonamiento, aprovechando las 250.000 muestras de entrenamiento en matematicas y STEM para ofrecer soluciones estructuradas en entornos educativos.
- Generacion de codigo asistida en pipelines de CI/CD: aunque el entrenamiento no fue especifico en codigo, la transferencia entre dominios y el soporte de tool calling permiten integrarlo en flujos de revision de codigo o generacion de tests.
- Agentes de automatizacion con llamadas a funciones: las etiquetas de tool-use y function-calling indican que el modelo puede invocar APIs externas, lo que lo hace adecuado para asistentes que consultan bases de datos o servicios web.
- Analisis de documentos cientificos: la ventana de contexto no esta documentada, pero el enfoque STEM y el razonamiento multi-paso lo hacen util para resumir y extraer conclusiones de articulos tecnicos.
- Atencion al cliente multilingue: el soporte de seis idiomas permite desplegar un asistente conversacional que atienda consultas en espanol, ingles, chino, coreano, japones y ruso con un unico modelo.
- Prototipado rapido en hardware de consumo: con 9B parametros y variantes GGUF MTP-Q8_0, el modelo puede ejecutarse en GPU consumer como la RTX 4090 para experimentacion local sin depender de infraestructura en la nube.
- Evaluacion de razonamiento en entornos de investigacion: la destilacion desde DeepSeek-V4-Pro permite estudiar como se transfieren patrones de razonamiento de modelos grandes a modelos compactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones mediante vLLM NVFP4 y llama.cpp MTP-Q8_0, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K u otros conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.653.104.368 parametros, en precision FP16 se requeririan aproximadamente 19,3 GB de VRAM, y en cuantizacion Q8_0 alrededor de 10-11 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una RTX 4090 (24 GB) o superior seria adecuada en FP16, y GPUs con 12-16 GB en cuantizacion Q8_0 o inferior.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 y GPUs con 16 GB o mas en cuantizacion; no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM (con NVFP4), llama.cpp (con MTP-Q8_0), transformers, text-generation-inference y Unsloth, segun las etiquetas y la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B | 9.653.104.368 | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-9B (base) | 9B (aproximado) | No disponible | No disponible | Hugging Face (unsloth/Qwen3.5-9B) |
| DeepSeek-V4-Pro | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al profesor de destilacion, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; como modelo destilado de un profesor, puede heredar errores del profesor en dominios fuera de matematicas y STEM.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita a en, zh, ko, ja, es y ru.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda verificar los terminos del modelo base Qwen3.5-9B.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicacion reciente sin validacion comunitaria; el proyector de vision no esta en el repo principal y se remite a un repo asociado; no hay benchmarks publicados que respalden las afirmaciones de rendimiento.
- La model card menciona colaboracion con un ingeniero de hardware (Kyle Hessling), pero no se detallan los terminos de esa colaboracion.

## Enlaces

- Hugging Face: https://huggingface.co/lili090123/DeepSeek-V4-Pro-Qwen3.5-9B
- Repo asociado con variantes GGUF MTP y proyector de vision: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B-MTP-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
