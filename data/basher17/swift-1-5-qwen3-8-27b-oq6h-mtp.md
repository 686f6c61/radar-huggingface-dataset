# Basher17/Swift-1.5-Qwen3.8-27b-oQ6h-mtp

## Resumen

Swift-1.5-Qwen3.8-27b-oQ6h-mtp es una cuantizacion mixta del modelo ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario Basher17. El checkpoint se ha generado con la herramienta oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta sobre los pesos originales para reducir el espacio en disco y la memoria necesaria en inferencia, manteniendo partes del modelo en mayor precision. El resultado es un checkpoint de 22,226 GiB (23,865 GB) que contiene 8.657 millones de parametros logicos, con un promedio efectivo de 22,054 bits por peso.

El modelo base pertenece a la familia Qwen3.5 segun la etiqueta de arquitectura del repositorio, e incorpora un cabezal MTP (multi-token prediction) de 425 millones de parametros y un modulo de vision de 461 millones de parametros, ademas del modelo de lenguaje de 7.772 millones. Esto lo situa como un modelo multimodal con decodificacion especulativa integrada. La nomenclatura "27b" del nombre no coincide con los parametros reales del checkpoint (8.657 millones), por lo que conviene tratar ese dato con cautela.

La relevancia de esta publicacion es acotada: se trata de un artefacto de cuantizacion para el ecosistema MLX (Apple Silicon), sin descargas ni interacciones en el momento de la consulta, y sin model card detallada mas alla de las tablas de cuantizacion. Es util para quien quiera ejecutar el modelo base en hardware Apple con un consumo de memoria reducido, pero no aporta informacion sobre el entrenamiento, los datos o el rendimiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con cabezal MTP y modulo de vision; tag de arquitectura qwen3_5 |
| Parametros totales | 8.657.057.520 (8.657 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 6-bit grupo 64 (18,502% de los pesos), affine 8-bit grupo 64 (15,171%), BF16 (10,393%) y U32 (55,935%); promedio efectivo 22,054 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, libreria mlx |

## Arquitectura y entrenamiento

El checkpoint deriva de ukisai/Swift-1.5-Qwen3.8-27b, etiquetado con la arquitectura qwen3_5. La estructura interna incluye tres componentes diferenciados: un modelo de lenguaje de 7.772 millones de parametros logicos (22.526 GB de almacenamiento), un modulo de vision de 461 millones (0.921 GB) y un cabezal MTP de 425 millones (0.418 GB). La presencia del cabezal MTP sugiere soporte para prediccion multi-token, una tecnica habitual para acelerar la decodificacion mediante verificacion especulativa de varios tokens por paso.

No se dispone de informacion sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones de atencion. La model card del repositorio se limita a documentar el proceso de cuantizacion con oQ (oMLX v0.8.6rc1), incluyendo la distribucion de bits por tipo de tensor. La cuantizacion mixta asigna mayor precision (BF16 y U32) a los tensores mas sensibles y comprime el resto a 6 y 8 bits con grupos de 64, lo que explica el promedio de 22 bits por peso.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5, aunque no se documentan evaluaciones concretas.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 461 millones de parametros, por lo que se espera soporte de entrada de imagenes, sin confirmacion en la model card.
- Prediccion multi-token: el cabezal MTP de 425 millones permite decodificacion especulativa y potencialmente mayor throughput.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 22,226 GiB, por lo que encaja en equipos con memoria unificada de 32 GB o superior, permitiendo ejecutar el modelo sin GPU dedicada.
- Prototipado de asistentes multimodales: la inclusion del modulo de vision permite experimentar con tareas de imagen y texto en local antes de pasar a despliegues mayores.
- Evaluacion de tecnicas de decodificacion especulativa: el cabezal MTP integrado sirve para medir la ganancia de throughput de la prediccion multi-token frente a la decodificacion autoregresiva clasica.
- Investigacion sobre cuantizacion mixta: el repositorio documenta la distribucion exacta de bits por tensor, lo que lo convierte en un caso de estudio para comparar oQ con otras estrategias de cuantizacion.
- Pruebas de calidad tras cuantizacion: util para medir la degradacion de un modelo Qwen3.5 al pasar de BF16 a una mezcla de 6, 8 y 16 bits en un entorno MLX.
- Desarrollo offline y privado: al ejecutarse en local con MLX, permite procesar texto e imagenes sin enviar datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 22,226 GiB solo para los pesos; con cache KV y overhead de ejecucion conviene disponer de al menos 28-32 GB.
- Hardware objetivo: Apple Silicon con MLX (series M1/M2/M3/M4 con memoria unificada de 32 GB o mas); no esta pensado para GPU CUDA.
- GPU consumer: no aplica de forma directa; en NVIDIA habria que reconvertir los pesos, ya que el formato es MLX.
- Opciones de despliegue: MLX y oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ6h-mtp (este) | 8.657 M | no disponible | MLX safetensors, cuantizacion mixta | no disponible | Hugging Face, 0 descargas |
| ukisai/Swift-1.5-Qwen3.8-27b (base) | no disponible | no disponible | safetensors | no disponible | Hugging Face |
| Alternativas Qwen3.5 cuantizadas en MLX | no disponible | no disponible | MLX | variable | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones que lo cuantifiquen.
- La cuantizacion mixta puede degradar la calidad respecto al checkpoint original en BF16, especialmente en tareas sensibles a la precision numerica.
- El nombre incluye "27b", pero los parametros reales son 8.657 millones; conviene no asumir el tamano indicado en el titulo.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar la licencia del modelo base ukisai/Swift-1.5-Qwen3.8-27b.
- El formato MLX limita el despliegue a hardware Apple; no es portable directamente a CUDA.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validacion comunitaria.
- Longitud de contexto e idiomas no documentados; no se debe asumir soporte multilingue sin verificar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Basher17/Swift-1.5-Qwen3.8-27b-oQ6h-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
