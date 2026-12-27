# meefik/Qwen3.8-27B-redline

## Resumen

Qwen3.8-27B-redline es una version cuantizada y reempaquetada del modelo Qwen3.8-27B, distribuida por el usuario meefik para su uso exclusivo con redline, un motor de inferencia disenado especificamente para una unica tarjeta grafica: la AMD Radeon AI PRO R9700 (32 GB). El modelo resuelve el problema de ejecutar un modelo multimodal de 27.000 millones de parametros con una ventana de contexto de hasta 262.144 tokens en una GPU de consumo profesional, mediante cuantizacion trellis-coded con calibracion GPTQ.

La cuantizacion reduce el peso medio a 3,61 bits por parametro: 151 de las 256 unidades seleccionadas por busqueda de anchura se codifican a 4 bits, el resto a 3 bits, y la cabeza de salida y los embeddings a 4 bits. El vision tower se codifica en 8 bits y se incluye como modulo opcional junto con un drafter para decodificacion especulativa basado en incoai/Qwen3.8-27B-DFlash2.

Es relevante porque demuestra un flujo de cuantizacion orientado a hardware concreto (ROCm/RDNA4) que reduce el peso total a unos 12,1 GB para el modelo principal, manteniendo una divergencia KL de 0,0176 frente al modelo original en bf16. No obstante, los ficheros solo funcionan con redline y no cargan en Transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.8-27B, multimodal image-text-to-text) |
| Parametros totales | 27.000 millones (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | Trellis-coded con calibracion GPTQ; 3,61 bits por peso de media (mayoria 3 y 4 bits, vision tower en 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.red` (formato propietario de redline; no compatible con safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3.8-27B (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF o DPO). La model card del repositorio redline solo describe el proceso de cuantizacion y repackaging: las matrices grandes del modelo de texto se codifican con trellis-coded quantization calibrada con GPTQ, con anchuras de 3 y 4 bits elegidas por busqueda sobre 256 unidades; la cabeza de salida y los embeddings se mantienen en 4 bits; el vision tower se codifica en 8 bits. Algunos tensores se rotan, concatenan o rellenan (padding) para ajustarse a los kernels del motor redline, y el tokenizer se empaqueta dentro de `core.red`.

La decodificacion especulativa se apoya en el drafter incoai/Qwen3.8-27B-DFlash2, reempaquetado en `drafter.red`. La model card no detalla la metodologia de entrenamiento del modelo original ni del drafter, ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con vision tower opcional en 8 bits.
- Decodificacion especulativa opcional mediante drafter (`drafter.red`), que acelera la generacion.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8000/v1` con el nombre de modelo `qwen3_8-27b`.
- Razonamiento, codigo y matematicas: no se detallan capacidades especificas en la model card, pero el modelo base es de la familia Qwen3.8 orientada a tareas generales y de codigo.
- Tool calling y uso de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en una unica GPU AMD R9700: el modelo esta disenado para ejecutarse integramente en 32 GB de VRAM con el motor redline, lo que permite desplegar un modelo de 27B en una estacion de trabajo con hardware AMD sin recurrir a clusters.
- Analisis de documentos largos (hasta 262.144 tokens): procesamiento de repositorios de codigo, informes extensos o contratos completos en una sola pasada de contexto, util para resumen, extraccion de requisitos o revision de codigo.
- Asistente de programacion con contexto de repositorio: la ventana de 262k tokens permite cargar multiples ficheros fuente y mantener conversaciones de depuracion sobre un proyecto completo, con la aceleracion del drafter en generacion de codigo (156 tokens/s en modo drafting).
- Procesamiento multimodal de imagenes y texto: con `vision.red` se pueden analizar capturas de pantalla, diagramas o documentos escaneados junto con instrucciones textuales, util para automatizacion de tareas sobre interfaces o extraccion de informacion de imagenes.
- Servicio de chat compatible con OpenAI API para equipos internos: el servidor `redline serve` expone un endpoint compatible que permite conectar clientes existentes (frameworks de agentes, librerias OpenAI) sin adaptar el codigo.
- Evaluacion y validacion de cuantizacion: el fichero `ref.red` y el comando `redline score` permiten reproducir metricas de fidelidad frente al modelo bf16 en 66 documentos fijos, util para equipos que auditan la calidad de la cuantizacion antes de desplegar.
- Generacion de codigo en produccion con lotes: el soporte de 8 conversaciones concurrentes con drafting alcanza 244-288,6 tokens/s totales, adecuado para backends de autocompletado o generacion de codigo en herramientas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona unicamente metricas de fidelidad frente al modelo original en bf16 sobre 66 documentos fijos (codigo, Markdown y prosa):

| Metrica | Valor |
|---|---|
| Divergencia KL (top 512 tokens del original y resto agrupado; menor es mejor) | 0,0176 |
| Mismo token mas probable | 95,2 % |
| Perplejidad relativa al original (1,000 es igual) | 1,0065 |
| Bits por peso | 3,61 |

Rendimiento en una R9700 a 300 W con contexto de 16.000 tokens (tokens por segundo, prosa / codigo):

| Fase | Prosa / codigo |
|---|---|
| Prefill | 3.409 / 3.403 |
| Decode | 43,9 / 43,9 |
| Decode con drafting | 59,0 / 156,0 |
| Decode con drafting, 8 conversaciones (total) | 244,0 / 288,6 |

La propia model card advierte que estas cifras miden cercania al original, no capacidad en tareas concretas, y que el comportamiento de seguridad no se reevaluo tras la cuantizacion.

## Requisitos de hardware

- GPU: AMD Radeon AI PRO R9700 (32 GB) obligatoria; el motor redline esta disenado para una unica tarjeta de esta gama (ROCm, arquitectura RDNA4).
- VRAM: el conjunto de ficheros ocupa 12,1 GB (`core.red`), mas 1,0 GB (`drafter.red`), 0,62 GB (`vision.red`) y 0,59 GB (`ref.red`); con cache KV para contexto largo sera necesario margen adicional, pero no se detallan cifras exactas por longitud de contexto.
- Sistema operativo: Linux con ROCm.
- Restriccion de ecosistema: los ficheros `.red` solo cargan en redline; no son compatibles con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Despliegue: compilar `make -j$(nproc) engine` en el repositorio redline, descargar los ficheros con `hf download` y ejecutar `build/redline serve`.
- Latencia y throughput: prefill de 3.409-3.403 tokens/s, decode de 43,9 tokens/s y decode con drafting de 59,0 tokens/s (prosa) y 156,0 tokens/s (codigo) en una R9700 a 300 W con contexto de 16k; total de 244,0-288,6 tokens/s con 8 conversaciones concurrentes.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas de los modelos comparables en la informacion proporcionada; la comparativa se limita a formato, tamano y compatibilidad.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-redline (este) | 27B (3,61 bits/peso) | 262.144 tokens | `.red` (redline) | Apache-2.0 | Solo R9700 con ROCm/redline |
| Qwen/Qwen3.8-27B (original) | 27B (bf16) | 262.144 tokens (segun esta ficha) | safetensors (estandar) | Apache-2.0 | Multiples GPUs, vLLM/Transformers |
| incoai/Qwen3.8-27B-DFlash2 | No disponible (drafter) | No disponible | No disponible | Apache-2.0 | Usado como drafter en redline |

El modelo original permitiria ejecucion en ecosistemas estandar (vLLM, Transformers) pero con requisitos de memoria muy superiores en bf16 (unos 54 GB solo de pesos). La version redline prioriza un formato compacto y un motor especifico a cambio de perder portabilidad. No hay datos publicados que permitan comparar calidad en tareas frente al original o frente a cuantizaciones GGUF/AWQ de la misma familia.

## Limitaciones y advertencias

- Compatibilidad nula fuera de redline: los ficheros `.red` no se pueden cargar en Transformers, vLLM ni llama.cpp, y el motor requiere Linux, ROCm y una AMD Radeon AI PRO R9700 concreta.
- No es una version oficial de los autores del modelo; la distribucion es de terceros (meefik) y no ha sido validada por el equipo de Qwen.
- Riesgo de alucinacion no evaluado: la cuantizacion a 3,61 bits/peso puede degradar la coherencia en tareas sensibles; la fidelidad medida (95,2 % de mismo token, KL 0,0176) es sobre 66 documentos y no garantiza comportamiento en otros dominios.
- Comportamiento de seguridad no reevaluado tras la cuantizacion, segun la propia model card.
- Sesgos conocidos: no disponibles; dependen del modelo base Qwen3.8-27B, sobre el que no se aporta informacion.
- Idiomas soportados: no disponible; no se confirma cobertura multilingue.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar que el modelo base y el drafter mantengan la misma licencia (la model card indica que ambos son Apache-2.0).
- Requiere repackaging de tensores (rotacion, concatenacion, padding) que modifica los pesos originales; las metricas de `redline score` dependen de reproducir exactamente la compilacion y los ficheros.
- La ventana de contexto de 262.144 tokens es una capacidades declarada del modelo base; no se documenta el consumo de memoria KV ni la degradacion de calidad a longitudes extremas.

## Enlaces

- Hugging Face: https://huggingface.co/meefik/Qwen3.8-27B-redline
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Motor redline: https://github.com/meefik/redline
- Requisitos del motor: https://github.com/meefik/redline#what-you-need
