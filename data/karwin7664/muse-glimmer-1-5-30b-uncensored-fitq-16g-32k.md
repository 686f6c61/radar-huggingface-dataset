# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k es un checkpoint cuantizado del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 en Hugging Face. Se trata de una derivacion cuantizada con el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), disenado para reducir el modelo original de 30B parametros a un presupuesto de 16 GiB de VRAM manteniendo una ventana de contexto de 32.000 tokens.

El checkpoint ocupa 13,86 GB en disco con una tasa efectiva de 2,93 bits por peso (bpw), lo que permite ejecutar un modelo de 30B en GPUs de gama profesional con 16 GB de memoria, como la NVIDIA RTX A4000 (sm_86). El formato FITQ 1.0 es hardware-neutral: el mismo archivo funciona en CUDA sm_70+ y Apple Metal sin reconversion especifica por arquitectura.

Su relevancia radica en que demuestra una via practica para desplegar modelos grandes con cuantizacion agresiva en hardware de consumo y profesional, manteniendo el pipeline image-text-to-text (multimodal) heredado del modelo base. No obstante, la informacion disponible sobre el modelo original es limitada y no hay datos publicados de benchmarks ni de composicion del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 2,93 bpw efectivos; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (.fitq), hardware-neutral para CUDA sm_70+ / sm_80+ / sm_86 / sm_89 / sm_90 / sm_100 / sm_120 y Apple Metal |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B-Uncensored. El checkpoint derivado emplea el formato FITQ 1.0, un esquema de cuantizacion por trellis (trellis quantization) que asigna un presupuesto de memoria fijo (16 GiB de VRAM) y una longitud de contexto determinada (32k) para calcular la asignacion de bits por peso. El resultado es una tasa efectiva de 2,93 bpw y un tamano de archivo de 13,86 GB.

La conversion se realizo en la infraestructura EPYC2 FITQ Model Factory, sobre 3x Tesla V100 (sm_70), usando el fork publico wjsghk7664/fitq-Volta derivado de Morrowmake/fitq (Apache 2.0). Segun la model card, el formato es determinista y bit-exacto respecto a la especificacion FITQ 1.0, y la integridad del archivo se verifica mediante SHA-256 (fitq verify PASS). No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversacional).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Ventana de contexto de 32.000 tokens, adecuada para documentos largos y conversaciones extensas.
- El nombre del modelo base indica un ajuste "Uncensored", es decir, sin las restricciones tipicas de rechazo de contenido; esto no implica capacidades tecnicas adicionales verificadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Despliegue en GPU profesional de 16 GB: el checkpoint cabe en una RTX A4000 (16 GB) con KV cache en q8 y contexto de 32k, lo que permite servir un modelo de 30B en estaciones de trabajo sin GPUs de datacenter.
- Procesamiento de documentos largos con imagenes: al conservar el pipeline image-text-to-text y 32k de contexto, puede usarse para extraer informacion de PDFs escaneados, informes con graficos o capturas de pantalla junto con texto.
- Asistente conversacional local: la ventana de 32k y el pipeline conversacional permiten mantener dialogos largos con memoria de contexto amplia en entornos sin conexion.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia reproducible (SHA-256 verificado, formato determinista) para estudiar el impacto de 2,93 bpw en la calidad de un modelo de 30B.
- Evaluacion de portabilidad hardware-neutral: al ser el mismo archivo ejecutable en CUDA sm_70+ y Metal, permite comparar rendimiento entre Ampere, Ada, Hopper, Blackwell, Volta y Apple Silicon sin reconvertir pesos.
- Prototipado de aplicaciones multimodales en entornos con presupuesto de VRAM limitado: util para equipos que quieren validar flujos image-text-to-text antes de escalar a hardware mayor.
- Generacion de contenido sin filtros de rechazo: el ajuste "Uncensored" del modelo base lo hace apto para escenarios de investigacion donde se requiere evitar respuestas evasivas, con las cautelas legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluacion multimodal, ni comparaciones cuantitativas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GiB (presupuesto objetivo del checkpoint), con KV cache en q8 y contexto de 32k.
- GPU de referencia: NVIDIA RTX A4000 16 GB (sm_86).
- GPUs compatibles segun la especificacion FITQ 1.0: CUDA sm_70 (Volta V100), sm_80 (A100), sm_86 (RTX 30 / A4000), sm_89 (RTX 40 / Ada), sm_90 (H100), sm_100 y sm_120 (Blackwell / RTX 50), ademas de Apple Metal.
- Cabe en GPU de consumo: si, en aquellas con 16 GB o mas de VRAM (por ejemplo RTX 4080/4090 de 16-24 GB, RTX 5080/5090). No cabe en GPUs de 8-12 GB.
- Opciones de despliegue: runtime FITQ (libreria fitq); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de sus alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el checkpoint se distingue por su formato FITQ 1.0 hardware-neutral y su presupuesto fijo de 16 GiB para un modelo de 30B con contexto de 32k, frente a cuantizaciones habituales como GGUF Q4 o AWQ que suelen requerir reconversion o runtimes especificos por arquitectura.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k | 30B | 32k | Apache 2.0 | FITQ 1.0 (.fitq) |
| Modelo base Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | Apache 2.0 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 2,93 bpw es agresiva y puede degradar la calidad respecto al modelo base sin cuantizar; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El modelo base lleva el ajuste "Uncensored", lo que implica ausencia de filtros de rechazo y mayor riesgo de generar contenido inapropiado, sesgado o danino; requiere moderacion adicional en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados no especificados; no se puede garantizar un rendimiento multilingue concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el checkpoint hereda las condiciones del modelo base; conviene revisar el archivo LICENSE del repositorio.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado recientemente; no hay validacion comunitaria ni reportes de calidad.
- El runtime FITQ es menos extendido que llama.cpp, vLLM u Ollama; la integracion en pipelines de produccion puede requerir trabajo adicional.
- La model card esta parcialmente redactada en coreano y no documenta la arquitectura ni el entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
