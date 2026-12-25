# MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF es una colección de archivos GGUF cuantizados del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo Mixture of Experts (MoE) de 31.577.940.288 parámetros diseñado por NVIDIA para tareas de codificación y agentes. Esta versión concreta ha sido producida por MouseWurX mediante el método WickTrim, cuya motivación es reducir el error de cuantización respecto al modelo original frente a las cuantizaciones estándar de llama.cpp, especialmente en rangos de 14 a 17 GB donde no existen archivos oficiales de llama.cpp.

La relevancia práctica es que permite ejecutar localmente un modelo de razonamiento MoE de clase 30B en GPUs de consumo como las de 16 GB de VRAM (introduciendo el archivo de 14,3 GB), con una pérdida de fidelidad menor que las alternativas públicas de tamaño comparable. Los archivos disponibles cubren rangos de 14,3 GB a 22,6 GB e incluyen tipos de cuantización MXFP4, IQ4_NL y Q5_0.

Se trata de un derivado cuantizado, no de un modelo entrenado desde cero: hereda la arquitectura Nemotron H y las capacidades del base model, y añade la metodología WickTrim (mezcla de precisión, imatrix y tipos MXFP4) para minimizar la divergencia respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Nemotron H (según tags `nemotron_h`) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3B (según el sufijo A3B del nombre del modelo) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | MXFP4 (14,3 / 15,2 / 16,0 / 17,0 / 18,0 GB), IQ4_NL (18,9 GB), Q5_0 (22,6 GB); mezcla de precisión y Q2_0 en el método WickTrim |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (tag `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es nvidia/Nemotron-Labs-Cascade-3-30B-A3B, etiquetado como familia `nemotron_h`, con arquitectura MoE y aproximadamente 31.577.940.288 parámetros totales, de los cuales activa alrededor de 3B por token (según la nomenclatura A3B). NVIDIA lo presenta como modelo de codificación y agentes. No se han proporcionado en esta información los detalles de entrenamiento del base model (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que no están disponibles.

Sobre el modelo base, MouseWurX aplica WickTrim, un proceso de cuantización que combina imatrix, mezcla de precisión (mixed-precision) y el tipo MXFP4, buscando minimizar el error de predicción de siguiente token respecto al modelo completo. El autor reporta error medio de 0,125 a 14,3 GB y de 0,032 a nivel del archivo Q5_0 de 22,6 GB, frente a 0,572 y 0,040 respectivamente en las cuantizaciones estándar de llama.cpp. Los archivos son solo de texto.

## Capacidades
- Generación de texto y razonamiento en el dominio de codificación y agentes (según la model card y los tags del modelo base).
- Soporte de agentic coding, es decir, tareas de codificación guiadas por agentes.
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`) y ejecutable con llama.cpp (con soporte de `--jinja` en la línea de comandos).
- Capacidades multilingües: no disponibles.
- Tool calling, function calling y visión: no disponibles en la información proporcionada.

## Casos de uso
- Asistencia de codificación local: ejecutar en una GPU de 16 GB con el archivo de 14,3 GB, usando llama-server con `--jinja` y contexto de hasta 32.768 tokens, para autocompletado y generación de funciones en el entorno de desarrollo del usuario.
- Agentes de codificación en pipelines locales: el modelo base está orientado a "agentic coding"; con un contexto de 32K (p. ej. `-c 32768`) puede mantener el estado de tareas multi-paso sin salir de la máquina.
- Pruebas de evaluación de cuantizaciones: usar los distintos archivos (14,3 GB, 18,9 GB, 22,6 GB) para medir el impacto de la cuantización en tareas de código y comparar la pérdida de calidad frente al modelo original.
- Despliegue en estaciones de trabajo con GPUs de 24 GB o más: usar el archivo IQ4_NL de 18,9 GB o el Q5_0 de 22,6 GB para obtener calidad casi equivalente al modelo completo (error de 0,037 y 0,032 en Wikipedia, respectivamente).
- Integración en herramientas basadas en llama.cpp: mediante `llama-server` se expone una API compatible con endpoints, lo que permite conectar editores, asistentes de código o scripts internos.
- Servicio de chat experimental en local: el modelo es de 3B activos por token, lo que reduce la carga computacional por inferencia, adecuado para probar flujos conversacionales con agentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización (error medio de predicción de siguiente token frente al modelo original) en texto de Wikipedia y en código:

| Archivo | Tamano (GB) | Error Wikipedia (WickTrim) | Error Wikipedia (llama.cpp estándar) |
|---|---|---|---|
| WICK-14GB-R-MXFP4 | 14,3 | 0,125 | 0,572 |
| WICK-15GB-R-MXFP4 | 15,2 | 0,113 | no disponible |
| WICK-16GB-R-MXFP4 | 16,0 | 0,098 | no disponible |
| WICK-17GB-R-MXFP4 | 17,0 | 0,078 | no disponible |
| WICK-18GB-R-MXFP4 | 18,0 | 0,053 | 0,075 |
| WICK-19GB-R-IQ4_NL | 18,9 | 0,037 | 0,040 |
| WICK-23GB-R-Q5_0 | 22,6 | 0,032 | 0,032 |

Error más bajo indica mayor fidelidad al modelo original. En código, el error reportado va de 0,054 a 14,3 GB hasta 0,012 a 22,6 GB en WickTrim, frente a 0,246 y 0,013 en llama.cpp estándar.

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada: entre 14,3 GB y 22,6 GB solo para pesos, según el archivo; hay que reservar memoria adicional para contexto y caché KV.
- GPU de 16 GB: recomendada la versión 14,3 GB (la model card indica que es "la de las tarjetas de 16 GB").
- GPU de 17-18 GB: opciones de 15,2 a 18,0 GB.
- GPU de 24 GB (p. ej. RTX 3090, RTX 4090): caben los archivos de 18,9 GB (IQ4_NL) y 22,6 GB (Q5_0), con margen para contexto reducido.
- GPUs de centro de datos (A100, H100): pueden cargar el archivo Q5_0 de 22,6 GB con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-server) y cualquier aplicación basada en llama.cpp; los archivos usan tipos Q2_0 y MXFP4, por lo que la versión de llama.cpp debe soportar el modelo y esos tipos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
Comparativa con otros archivos GGUF del mismo modelo base, según los datos de la model card en error de Wikipedia y código a tamaños aproximadamente equivalentes:

| Archivo | Tamano (GB) | Error Wikipedia | Error codigo |
|---|---|---|---|
| WickTrim WICK-19GB-R-IQ4_NL | 18,9 | 0,037 | 0,015 |
| Xylolabs IQ4_NL_M | 18,9 | 0,040 | 0,017 |
| WickTrim WICK-18GB-R-MXFP4 | 18,0 | 0,053 | 0,024 |
| Xylolabs IQ4_XS | 17,9 | 0,081 | 0,035 |
| mradermacher i1 IQ4_XS | 18,0 | 0,118 | 0,054 |
| WickTrim WICK-17GB-R-MXFP4 | 17,0 | 0,078 | 0,032 |
| Xylolabs Q3_M | 17,0 | 0,105 | 0,045 |
| FiskQ MXFP4 | 17,1 | 0,099 | 0,054 |
| netprojects LayerFit Q2_0_L | 16,0 | 0,158 | 0,055 |

No hay archivos GSQ-RCO de este modelo conocidos por el autor, por lo que no se puede comparar con esa metodología. ISTA DASLab y Unsloth no tienen archivos de este modelo según la model card.

## Limitaciones y advertencias
- Solo texto: la model card indica explícitamente que estos archivos no soportan modalidades distintas de texto (sin visión ni audio).
- Sesgos: no disponibles; son heredados del modelo base en la medida en que la cuantización los conserva.
- Riesgo de alucinación: no documentado para este derivado; aplican las limitaciones del modelo base.
- Idiomas: no disponibles.
- Licencia: OpenMDW-1.1; deben revisarse las condiciones de uso comercial en el enlace de licencia antes de desplegar en producción.
- Compatibilidad: requiere una versión de llama.cpp que soporte el modelo y los tipos Q2_0 y MXFP4; sin ello no será posible cargar los archivos.
- Contexto: el ejemplo usa `-c 32768`; si se supera la VRAM disponible debe reducirse el contexto.
- Tamaño de repositorio de 151,9 GB: requiere espacio en disco considerable si se descargan varios archivos.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Informe técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Repositorio de código: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Xylolabs GGUF: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- mradermacher i1-GGUF: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
- FiskQ GGUF: https://huggingface.co/0xref/Nemotron-Labs-Cascade-3-30B-A3B-FiskQ-GGUF
- netprojects GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
