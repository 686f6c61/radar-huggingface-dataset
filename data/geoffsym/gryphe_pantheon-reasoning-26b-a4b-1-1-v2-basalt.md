# geoffsym/Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt

## Resumen

Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt es un paquete de pesos cuantizados del modelo Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2, un fine-tune del modelo multimodal google/gemma-4-26B-A4B-it, empaquetado en el formato propietario Basalt por el usuario geoffsym. El modelo subyacente es un transformer MoE (mixture of experts) de 26.000 millones de parametros totales con 4.000 millones activos por token, capaz de procesar imagen y texto (pipeline image-text-to-text) y con una ventana de contexto de hasta 262.144 tokens segun la configuracion de servicio documentada.

Este paquete es relevante porque aplica una receta de cuantizacion agresiva y especializada (expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8, torre de vision en BF16) que reduce los pesos a 17,16 GiB, permitiendo ejecutar un modelo de 26B MoE con contexto de 256K en una GPU de consumo de 16 GB (RTX 5060 Ti) segun las mediciones del autor. Incluye ademas un drafter de decodificacion especulativa (gemma-4-26B-A4B-it-assistant) que eleva el throughput de decodificacion a 103,5 tokens/s con una tasa de aceptacion del 47,9 %. La contrapartida es una dependencia fuerte del motor Basalt 0.6.0+ y de hardware NVIDIA Blackwell (sm_120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal, derivado de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (4.000 millones) |
| Longitud de contexto | 262.144 tokens (configuracion documentada en el ejemplo de servicio) |
| Tipos de cuantizacion | Pack propietario Basalt: expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8, torre de vision en BF16; KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (pack `Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-NVFP4-F8.basalt`, 18.425.224.900 bytes / 17,16 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de arquitectura MoE multimodal (image-text-to-text) basado en google/gemma-4-26B-A4B-it, con 26B parametros totales y 4B activos por token. Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 es un fine-tune orientado a razonamiento sobre esa base. El paquete de geoffsym no reentrena el modelo: convierte los pesos con la misma receta que jesdga/Gemma-4-Basalt, aplicando NVFP4 a los expertos enrutados, FP8 a atencion, MLP y cabeza, y manteniendo la torre de vision en BF16. Se anade un drafter (google/gemma-4-26B-A4B-it-assistant) para decodificacion especulativa.

La innovacion tecnica principal es la combinacion de cuantizacion mixta por tipo de capa (NVFP4/FP8/BF16) con decodificacion especulativa en un unico pack, lo que permite ejecutar el modelo con contexto de 262.144 tokens y vision dinamica en una GPU de 16 GB. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO en el fine-tune de Gryphe.

## Capacidades

- Generacion de texto y razonamiento, con el enfoque "Reasoning" heredado del fine-tune de Gryphe.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con soporte de vision dinamica (`--vision dynamic`).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante drafter, con tasa de aceptacion del 47,9 % segun mediciones del autor.
- Capacidades de codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible (el campo de idiomas no figura en la model card).

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar hasta 262.144 tokens de contexto combinando texto e imagenes, lo que permite resumir o responder preguntas sobre informes, contratos o papers con figuras en una sola pasada.
- Asistentes de razonamiento en local: gracias al fine-tune orientado a razonamiento y a la cuantizacion NVFP4/FP8, se puede desplegar en una estacion de trabajo con RTX 5060 Ti 16 GB para tareas de analisis y resolucion de problemas sin depender de la nube.
- Procesamiento de capturas y diagramas tecnicos: la torre de vision en BF16 permite extraer informacion de diagramas de arquitectura, graficos o capturas de pantalla y combinarla con contexto textual largo.
- Generacion aumentada por recuperacion (RAG) de alto contexto: los 256K tokens de ventana permiten inyectar muchos fragmentos recuperados en un solo prompt, reduciendo la necesidad de re-ranking agresivo.
- Evaluacion de modelos en pipelines de investigacion: el pack Basalt con drafter integrado sirve para medir throughput y latencia de un MoE 26B-A4B cuantizado en Blackwell con decodificacion especulativa.
- Chat multi-turno con historial largo: la ventana de 262.144 tokens y el KV en FP16 permiten mantener conversaciones extensas con imagenes adjuntas sin truncar el historial.
- Prototipado de agentes multimodales: aunque el soporte de tool calling no esta documentado, el modelo puede integrarse en bucles de agente que combinen vision y contexto largo, siempre que el framework gestione las llamadas.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia (no de calidad de tareas) en una RTX 5060 Ti 16 GB con 64 GB de DDR4, usando Basalt 0.7.3.573.gaaec0942c:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1691,1 | 103,5 | 47,9 % | 11,41 | 11,06 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,41 GiB medidos con contexto de 262.144 tokens, KV en FP16 y vision dinamica; el pack pesa 17,16 GiB en disco, por lo que parte de los pesos se descargan a RAM del sistema (11,06 GiB de RAM en la medicion).
- GPU recomendadas: NVIDIA Blackwell (sm_120) es requisito del motor Basalt 0.6.0+, por lo que se necesita una RTX 50xx (por ejemplo, RTX 5060 Ti 16 GB, que es la GPU usada en las mediciones) o GPUs Blackwell de datacenter.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB segun el autor; no es compatible con GPUs anteriores a Blackwell por la dependencia de sm_120.
- Opciones de despliegue: Basalt (basalt-inference serve) es el unico motor documentado para este pack; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: prefill de 1691,1 t/s y decode de 103,5 t/s a 262.144 tokens de contexto en RTX 5060 Ti 16 GB con el drafter activado (47,9 % de aceptacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt | 26B totales / 4B activos | 262.144 tokens | 103,5 t/s decode en RTX 5060 Ti 16 GB | Apache 2.0 | Pack Basalt en Hugging Face |
| Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 (original) | 26B totales / 4B activos | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos | no disponible | no disponible | no disponible | Pack Basalt en Hugging Face |

## Limitaciones y advertencias

- Dependencia de hardware y motor: requiere Basalt 0.6.0+ y NVIDIA Blackwell (sm_120); no funciona en GPUs Ampere, Ada ni anteriores, ni en otros motores de inferencia.
- Formato propietario: el pack `.basalt` no es compatible con safetensors, GGUF ni otros formatos estandar, lo que limita la portabilidad.
- Idiomas no documentados: la model card no indica los idiomas soportados, por lo que el rendimiento multilingue no se puede verificar.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas para este fine-tune ni para el pack cuantizado; la cuantizacion NVFP4/FP8 puede degradar la precision respecto al modelo original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26B-A4B-it y del fine-tune de Gryphe.
- Caveat de produccion: las mediciones se hicieron con 64 GB de DDR4 y descarga parcial a RAM (11,06 GiB), por lo que el rendimiento real dependera del ancho de banda de memoria del sistema; el soporte de tool calling y agentes no esta documentado.
- Contexto y precision: el KV en FP16 a 262.144 tokens consume VRAM significativa; reducir la precision del KV o el contexto puede ser necesario en GPUs con menos de 16 GB.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt
- Modelo base (fine-tune): https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Receta de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
