# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-8bit es una derivacion no oficial de la comunidad, publicada por GCSA-AiLab, del modelo base XHToken/Spark-X2.5-4B. Se distribuye como un unico fichero de pesos en formato MLX cuantizado a 8 bits (aproximadamente 4,372 GiB en disco) y esta pensada para ejecutarse en el stack de inferencia MLX de Apple. El nombre indica que incorpora una modificacion de tipo "abliterix" (variante de abliteration) orientada a alterar el comportamiento de rechazo del modelo base.

El modelo se presenta como material para investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue compatibles, no como un lanzamiento oficial del proveedor del modelo base. La model card advierte explicitamente de que los ajustes experimentales sobre el comportamiento de rechazo pueden modificar las salvaguardas originales y que no garantizan una mayor precision ni capacidades equivalentes.

No se han publicado en la informacion disponible datos sobre arquitectura interna, longitud de contexto, composicion del entrenamiento ni resultados de benchmarks, por lo que esta ficha recoge unicamente los datos verificables de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `spark2_5` (arquitectura de texto personalizada; requiere runtime con soporte de codigo custom). Detalle interno no disponible |
| Parametros totales | No disponible (el nombre indica 4B; el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | MLX safetensors (1 fichero de pesos, ~4,372 GiB) |
| Libreria | mlx |
| Modelo base | XHToken/Spark-X2.5-4B |
| Pipeline | text-generation |
| Tamano del repo | 4,7 GB |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `spark2_5`, una arquitectura de texto personalizada que exige un runtime capaz de cargar codigo custom; el autor recomienda revisar dicho codigo antes de la carga. No se especifica si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni se detallan el numero de capas, dimensiones o mecanismo de atencion.

El repositorio es una exportacion cuantizada a 8 bits (etiquetada en la card como "Abliterix v24 trial 3") de un derivado del modelo base XHToken/Spark-X2.5-4B. La modificacion "abliterix" es un ajuste experimental sobre el comportamiento de rechazo. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modificacion experimental del comportamiento de rechazo respecto al modelo base (abliterix).
- Capacidades de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (la card ofrece documentacion en varios idiomas, pero no especifica idiomas soportados por el modelo).
- Modo de razonamiento explicito o etiquetas think: no disponible.

## Casos de uso

- Investigacion de comportamiento de modelos: el ajuste abliterix permite estudiar como cambia la tasa de rechazo y la distribucion de respuestas frente al modelo base en un entorno controlado de evaluacion.
- Evaluacion comparativa de salvaguardas: util para medir el impacto de tecnicas de abliteration sobre la seguridad y la calidad de las respuestas, comparando contra XHToken/Spark-X2.5-4B.
- Experimentos de despliegue en Apple Silicon: al estar en formato MLX 8 bits, sirve para probar pipelines de inferencia local en macOS con el runtime MLX.
- Prototipado de asistentes conversacionales de bajo coste en local, siempre que se validen las salidas y se anada una capa de moderacion propia.
- Pruebas de regresion de calidad tras cuantizacion: permite evaluar cuanto degrada la cuantizacion a 8 bits respecto a los pesos originales en tareas de generacion de texto.
- Banco de pruebas de runtime custom: util para validar que un backend con soporte de la arquitectura `spark2_5` carga y ejecuta correctamente el modelo antes de integrarlo en un pipeline mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y tampoco ofrece comparaciones de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa ~4,372 GiB en disco para los pesos en 8 bits; la memoria en tiempo de ejecucion es superior y depende del runtime MLX.
- GPU recomendadas: no disponibles. El formato MLX esta orientado a Apple Silicon (SoC M-series); no se documenta compatibilidad con GPU NVIDIA.
- Cabe en GPU consumer: no confirmado. Por tamano de pesos (4,372 GiB) seria compatible con equipos Apple Silicon con memoria unificada suficiente, pero el autor no lo garantiza.
- Opciones de despliegue: runtime MLX con soporte de la arquitectura `spark2_5` y codigo custom. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit | No disponible (nombre: 4B) | No disponible | MLX safetensors 8 bits | Apache-2.0 | Derivado comunitario con abliterix, solo MLX |
| XHToken/Spark-X2.5-4B | No disponible (nombre: 4B) | No disponible | No disponible | Apache-2.0 | Modelo base oficial del que deriva |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX | No disponible | No disponible | MLX (precision original) | Apache-2.0 | Version sin cuantizar del mismo derivado |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Derivado no oficial: no es un lanzamiento del proveedor del modelo base y no cuenta con su respaldo.
- Salvaguardas alteradas: el ajuste abliterix modifica el comportamiento de rechazo y puede reducir las protecciones del modelo base; es obligatorio validar las salidas y aplicar medidas de seguridad propias.
- Riesgo de alucinacion: la card advierte de que las salidas pueden ser inexactas y que una menor tasa de rechazo no implica mayor precision ni capacidades intactas.
- Codigo custom: la arquitectura `spark2_5` requiere runtime con soporte especifico; hay que revisar el codigo antes de cargar el modelo.
- Compatibilidad limitada: solo se publica la variante MLX 8 bits; no hay pesos GGUF ni safetensors estandar para otros backends.
- Contexto e idiomas: no documentados, por lo que no se pueden planificar cargas de trabajo que dependan de una ventana concreta o de soporte multilingue verificado.
- Licencia: Apache-2.0 heredada; al redistribuir hay que conservar avisos de copyright y atribucion. El uso debe cumplir la legislacion aplicable y no debe destinarse a actividades ilegales o daninas.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Guia original del derivado (version sin cuantizar): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/blob/79899c2cec6f2b97c311574354f0749180b646a5/README.md
- Ficheros fuente del derivado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/tree/79899c2cec6f2b97c311574354f0749180b646a5
