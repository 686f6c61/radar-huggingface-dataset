# KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP es una distribucion cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, adaptada especificamente para Apple Silicon mediante el framework MLX y la herramienta de conversion oMLX. El autor, KeyAI-LLM, publica esta version con cuantizacion de 6 bits (esquema oQ6e) guiada por una matriz de importancia (imatrix), con el objetivo de reducir la degradacion de precision respecto al modelo original en FP16/BF16 y, al mismo tiempo, disminuir el uso de memoria unificada en equipos Mac.

El modelo base es un Mixture-of-Experts (MoE) de tipo vision-language con 35 mil millones de parametros totales que activa aproximadamente 3 mil millones por token, lo que le confiere una eficiencia computacional alta y una baja presion sobre el ancho de banda de memoria. Esta version conserva los modulos de Multi-Token Prediction (MTP) del modelo original, lo que permite acelerar la generacion mediante decodificacion especulativa en runtimes compatibles.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo de Apple (a partir de 36 GB de memoria unificada), algo que con cuantizaciones de 8 bits o superiores resultaria inviable en muchos equipos. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision y modulos MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B en la nomenclatura del modelo |
| Parametros activos | Aproximadamente 3B por token (declarado por el autor) |
| Longitud de contexto | Hasta 128k tokens (mencionado en requisitos de hardware; no confirmado en ficha tecnica) |
| Tipos de cuantizacion | 6 bits (esquema oQ6e con imatrix); no se ofrecen otras variantes en este repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con capacidades de vision-lenguaje (pipeline image-text-to-text). Activa aproximadamente 3 mil millones de parametros por token sobre un total de 35 mil millones, lo que reduce el coste computacional por token manteniendo una capacidad de representacion elevada. Incluye modulos de Multi-Token Prediction (MTP), que permiten predecir varios tokens futuros de forma simultanea y habilitan decodificacion especulativa en runtimes compatibles.

Esta distribucion concreta no ha sido reentrenada: es una conversion y cuantizacion del modelo original realizada con la herramienta oMLX. La cuantizacion oQ6e aplica una matriz de importancia (imatrix) calculada para preservar los pesos criticos de enrutamiento del MoE, las proyecciones de vision y las representaciones asociadas a codigo y razonamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking, con parametros de muestreo recomendados distintos para cada modo.
- Procesamiento de vision-lenguaje: entrada de imagenes junto con texto (image-text-to-text), descripcion de imagenes y tareas multimodales.
- Generacion de codigo y tareas de programacion (etiqueta code en el repo).
- Tool calling y function calling (etiqueta tool-use).
- Capacidades agenticas y razonamiento multi-paso (etiqueta agentic).
- Decodificacion especulativa mediante modulos MTP preservados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de vision por computadora en local: el modelo puede describir y analizar imagenes directamente desde una app de escritorio en Mac, sin enviar datos a la nube, gracias a su pipeline image-text-to-text y a la aceleracion MLX.
- Desarrollo de agentes autonomos en Apple Silicon: con soporte de tool calling y comportamiento agentico, puede integrarse en flujos que consultan APIs, ejecutan comandos y encadenan pasos de razonamiento, aprovechando la decodificacion especulativa MTP para reducir latencia.
- Generacion de codigo en entornos de desarrollo locales: la cuantizacion preserva representaciones de codigo segun el autor, lo que permite usarlo como asistente de programacion en editores o pipelines locales sin depender de servicios externos.
- Procesamiento de documentos con imagenes y texto: extraccion de informacion de capturas, diagramas o formularios combinando entrada visual y textual, util para tareas de automatizacion documental en estaciones de trabajo Mac.
- Prototipado e investigacion en vision-lenguaje: investigadores que necesitan evaluar un MoE multimodal de gran tamano en hardware de consumo pueden usar esta version de 6 bits para experimentos de prompting, evaluacion cualitativa y comparativas.
- Chat conversacional multimodal de contexto largo: con soporte declarado de hasta 128k tokens en configuraciones de 48-64 GB de memoria, puede mantener conversaciones extensas con historial de imagenes y texto.
- Despliegue en escritorio mediante oMLX Desktop: la model card documenta una integracion directa en la aplicacion oMLX Desktop para interfaz grafica con aceleracion nativa y MTP activable.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks del modelo base (Qwen4-35B-A3B) con referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados de benchmarks especificos de esta version cuantizada en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB (contextos estandar y tareas multimodales moderadas).
- Memoria unificada recomendada: 48-64 GB o mas para contextos largos de hasta 128k tokens, procesamiento multi-imagen y alto throughput concurrente.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada; no esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en equipos de consumo Apple de gama alta (Mac Studio, MacBook Pro con 48-64 GB o mas); no cabe en configuraciones de 16-32 GB.
- Opciones de despliegue: mlx-vlm (CLI y API Python), oMLX Desktop, runtime omlx.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que la decodificacion especulativa MTP aporta aceleracion significativa en runtimes compatibles.
- Tamano del repositorio: 48,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP | ~56,8B totales (3B activos) | Hasta 128k (declarado) | 6 bits oQ6e | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales (3B activos) | No disponible | FP16/BF16 | Apache 2.0 | Multiples |
| Versiones GGUF del mismo base | ~56,8B totales (3B activos) | No disponible | 4-8 bits | Apache 2.0 | CPU/GPU (llama.cpp) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 6 bits, aunque guiada por imatrix, puede introducir degradacion de precision frente al modelo original en tareas exigentes; el autor la describe como casi sin perdida, pero no aporta metricas comparativas.
- El modelo esta disenado exclusivamente para Apple Silicon con MLX; no es portable a CUDA, ROCm ni otros backends sin conversion adicional.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano; no se han publicado evaluaciones especificas de fiabilidad.
- El contexto de 128k se menciona solo en la seccion de hardware y no se confirma como limite oficial del modelo base en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B, que conviene revisar.
- El numero de parametros reportado por safetensors (56,8B) difiere de la nomenclatura "35B" del modelo; probablemente refleja el total incluyendo capas de vision y MTP, pero no se aclara en la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-oQ6e-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
