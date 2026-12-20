# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-5.0bpw-H6

## Resumen

Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-5.0bpw-H6 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, realizada por el usuario Honkware. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con atencion hibrida Mamba-2, disenado para tareas de razonamiento, programacion agentica y uso de herramientas (tool calling), segun las etiquetas del repositorio. La cuantizacion emplea la variante "SC" (self-sampled calibration) con una asignacion de bits por modulo que concentra la precision en atencion y Mamba-2 (7-8 bits) y reduce los expertos enrutados a 4-6 bits.

El checkpoint ocupa 21,0 GB en disco y requiere aproximadamente 19,5 GiB de VRAM para inferencia, con una perdida de perplejidad de solo +0,28% respecto al modelo sin cuantizar (PPL 8,38 frente a 8,36 en wiki2, 10x2048). Esto lo convierte en una opcion practica para desplegar un modelo MoE de gran tamano en GPUs de consumo de gama alta o en servidores con una sola GPU de 24 GB, manteniendo una fidelidad numerica muy cercana al original.

La relevancia actual radica en que permite ejecutar localmente un modelo con capacidades de razonamiento y agentes sin necesidad de infraestructura de datacenter, usando el ecosistema ExLlamaV3 (TabbyAPI, text-generation-webui o la API Python directa). La licencia heredada del modelo base es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Mamba-2 y Mixture-of-Experts (MoE) |
| Parametros totales | 10.484.199.488 (segun metadatos del Hub; el nombre del modelo indica 30B-A3B, discrepancia no resuelta en la informacion disponible) |
| Parametros activos | 3B (segun el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (5.0 bpw, variante SC); existen variantes hermanas de 2.0, 2.5, 3.0, 3.5, 4.0 y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas de atencion con capas Mamba-2 (state space model) y una estructura Mixture-of-Experts con expertos compartidos y expertos enrutados. La asignacion de bits de esta cuantizacion refleja esa estructura: los tensores de atencion (q/k/v/o_proj, 24 tensores) reciben 7-8 bits de media (7,96 bpw), los de Mamba-2 (in/out_proj, 46 tensores) 7-8 bits (7,70 bpw), los expertos compartidos (up/down_proj, 46 tensores) 5-8 bits (7,52 bpw) y los expertos MoE enrutados (up/down_proj, 5888 tensores) 4-6 bits (4,87 bpw de media).

La cuantizacion se realizo con la herramienta BlockQuant sobre ExLlamaV3 1.7.4, con codebook `mul1`, head bits a 6, out-scales en modo `auto` y calibracion SC mediante una traza auto-muestreada de 250x2048. El BPW efectivo alcanzado es 4,9999. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento (etiqueta `reasoning` en el repositorio).
- Programacion agentica (`agentic-coding`).
- Uso de herramientas y function calling (`tool-use`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento explicito: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en un IDE o CLI mediante TabbyAPI (servidor HTTP compatible con OpenAI) para autocompletar, refactorizar y explicar codigo sin enviar datos a la nube, aprovechando sus etiquetas de agentic-coding y tool-use.
- Agentes autonomos de multiples pasos: con soporte de tool calling, puede orquestar llamadas a APIs, busquedas y ejecucion de comandos en pipelines de agentes, ejecutandose en una GPU de 24 GB.
- Razonamiento asistido en entornos con requisitos de privacidad: al caber en 19,5 GiB de VRAM, permite desplegar un modelo de razonamiento en estaciones de trabajo locales para analisis de documentos sensibles.
- Servidor de inferencia compatible con OpenAI: mediante TabbyAPI se expone como endpoint HTTP drop-in para clientes OpenAI, util en prototipado rapido y entornos de desarrollo internos.
- Chat multi-turno en interfaz local: con text-generation-webui y el loader ExLlamaV3 se obtiene una UI de chat para pruebas interactivas y evaluacion cualitativa.
- Evaluacion comparativa de cuantizaciones: las variantes de 2.0 a 6.0 bpw permiten medir el compromiso entre VRAM y calidad (KL y PPL) para elegir el punto optimo en funcion del hardware disponible.
- Integracion en pipelines Python personalizados: la API directa de ExLlamaV3 permite embeber el modelo en scripts de procesamiento por lotes o servicios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al modelo sin cuantizar:

| Metrica | Valor (5.0 SC) | Referencia sin cuantizar |
|---|---|---|
| Perplejidad (wiki2, 10x2048) | 8,38 | 8,36 |
| Delta PPL | +0,28% | — |
| med KL | 0,0072 | — |
| mean KL | 0,0168 | — |
| p95 KL | 0,0581 | — |

## Requisitos de hardware

- VRAM estimada: 19,5 GiB para el checkpoint de 5.0 bpw (21,0 GB en disco), segun la model card.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB) o GPUs de datacenter como A100/H100 para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: si, en GPUs de 24 GB de VRAM; las variantes de 2.0 a 3.5 bpw (8,3 a 13,9 GiB) caben en GPUs de 12-16 GB.
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-5.0bpw-H6 | 10,48B (metadatos) / 30B-A3B (nombre) | no disponible | OpenMDW 1.1 | EXL3 safetensors | Cuantizacion 5.0 bpw, 21 GB, 19,5 GiB VRAM |
| Honkware/...-exl3-SC-3.0bpw-H5 | idem | no disponible | OpenMDW 1.1 | EXL3 safetensors | 13,0 GB, 12,1 GiB VRAM, +3,08% PPL |
| Honkware/...-exl3-SC-4.0bpw-H6 | idem | no disponible | OpenMDW 1.1 | EXL3 safetensors | 17,0 GB, 15,8 GiB VRAM, +0,76% PPL |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B-A3B (segun nombre) | no disponible | OpenMDW 1.1 | safetensors | Modelo base sin cuantizar |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; se recomienda consultar la documentacion de seguridad del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, presenta riesgo inherente.
- Limitaciones de contexto o idioma: no disponibles; la model card no especifica longitud de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia OpenMDW 1.1 se hereda del modelo base; la cuantizacion no anade restricciones adicionales, pero deben revisarse los terminos del repositorio upstream para uso comercial.
- Dependencia de ExLlamaV3: el formato EXL3 solo es cargable con la libreria exllamav3 (TabbyAPI, text-generation-webui o API Python); no es compatible con llama.cpp, Ollama ni vLLM.
- Discrepancia de parametros: los metadatos del Hub indican 10,48B parametros mientras el nombre del modelo sugiere 30B-A3B; conviene verificar el modelo base antes de planificar recursos.
- La cuantizacion a 5.0 bpw introduce una perdida de perplejidad de +0,28%, aceptable pero no nula; para tareas sensibles a precision numerica podria considerarse la variante de 6.0 bpw.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-5.0bpw-H6
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Coleccion EXL3 estandar: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
