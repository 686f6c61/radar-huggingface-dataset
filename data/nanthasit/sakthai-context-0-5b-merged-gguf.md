# Nanthasit/sakthai-context-0.5b-merged-GGUF

## Resumen

SakThai Context 0.5B merged (GGUF) es la version cuantizada en formato GGUF de Nanthasit/sakthai-context-0.5b-merged, un modelo de 494 millones de parametros derivado de Qwen2.5-0.5B-Instruct mediante tecnicas de merge (fucion de pesos). Lo publica el usuario Nanthasit bajo el paraguas del proyecto "house-of-sak" y esta disenado especificamente para tool calling y function calling en entornos de borde (Raspberry Pi, portatiles antiguos y telefonos), con inferencia en CPU.

El problema que resuelve es disponer de un modelo capaz de seleccionar y emitir llamadas a herramientas con un pie de recursos minimo: el unico fichero publicado (Q4_K_M) ocupa 0,40 GB (397.808.352 bytes) y, segun la informacion del autor, alcanza un 5/5 de acierto en seleccion de herramientas en llama.cpp con CPU y 2 hilos. La relevancia actual radica en la popularizacion de agentes locales ligeros que deben ejecutarse sin GPU, y en que el modelo hereda del ecosistema Qwen2.5 el soporte de plantilla Jinja y de chat por turnos.

No se dispone de informacion sobre la longitud de contexto nativa del modelo base: las instrucciones de uso emplean `-c 4096`, pero no se especifica si ese valor es la ventana maxima de entrenamiento. Tampoco hay datos publicados de arquitectura mas alla de la referencia a Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-0.5B-Instruct (merge de pesos); no se detalla si incorpora atencion lineal u otra innovacion |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de ejemplo; no confirmado como maximo de entrenamiento) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp y Ollama); los pesos safetensors corresponden al repositorio base Nanthasit/sakthai-context-0.5b-merged |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct y se construye mediante merge de pesos (la etiqueta "merged" aparece tanto en el nombre como en los tags). El repositorio base, Nanthasit/sakthai-context-0.5b-merged, alberga los pesos completos `model.safetensors`, el tokenizador y los ficheros de evaluacion; este repositorio hermano contiene exclusivamente el fichero comprimido GGUF. No se detallan en la informacion disponible los metodos concretos de merge (por ejemplo, si fue lineal, SLERP o TIES), el numero de tokens de entrenamiento ni la composicion del dataset.

Los datasets referenciados en los metadatos son `Nanthasit/sakthai-combined-v7` (datos de entrenamiento o mezcla) y `Nanthasit/sakthai-bench-v2` (evaluacion). No se indica si se aplico RLHF, DPO u otra fase de alineacion, ni se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El soporte de tool calling se evidencia en los tags (`tool-calling`, `function-calling`, `agent`) y en la evaluacion de seleccion de herramientas reportada en la model card del repositorio principal.

## Capacidades

- Generacion de texto en ingles con orientacion a tareas conversacionales y de agente.
- Seleccion de herramientas y emision de llamadas a funciones (tool calling / function calling), con un acierto reportado de 5/5 en la evaluacion del autor sobre llama.cpp en CPU con 2 hilos (fecha 2026-07-30).
- Soporte de agentes y razonamiento multietapa segun los tags del modelo (`agent`), aunque no se detallan capacidades concretas de planificacion.
- Integracion con el formato de chat de Qwen2.5 mediante plantilla Jinja (`--jinja` en llama-server).
- Ejecucion en CPU y entornos de borde (Raspberry Pi, portatiles antiguos y moviles), con cuantizacion Q4_K_M de 0,40 GB.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.
- No se informa de soporte de vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Atencion al cliente automatizada en dispositivo: un chatbot en un portatil antiguo o Raspberry Pi puede gestionar conversaciones multi-turno en ingles durante hasta 4096 tokens, seleccionando herramientas (consultas de pedido, cambios de estado) sin dependencia de la nube.
- Agentes de automatizacion local: el modelo emite llamadas a funciones JSON para ejecutar acciones sobre sistemas internos (ficheros, APIs locales, tareas domesticas), lo que resulta adecuado por su acierto en seleccion de herramientas y su huella de 0,40 GB.
- Asistentes de voz o chat en moviles: la inferencia en CPU con 2 hilos permite integrar un asistente conversacional con invocacion de herramientas en dispositivos sin GPU dedicada.
- Enrutamiento de intenciones en pipelines de backend: usar el modelo como primer nivel que decide que herramienta o servicio debe invocarse antes de llamar a un modelo mayor, reduciendo coste y latencia.
- Prototipado rapido de agentes con llama.cpp y Ollama: servir el modelo con `ollama run hf.co/...:Q4_K_M` y validar flujos de function calling en local antes de escalar a modelos de mayor tamano.
- Educacion y experimentacion en IA local: ejecutar un modelo instructivo de 0,5 B en un aula o laboratorio con hardware minimo, empleando el fichero unico GGUF y llama-cpp-python desde Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor en la model card del repositorio principal es un 5/5 de acierto en seleccion de herramientas con el fichero Q4_K_M en llama.cpp, CPU-only y 2 hilos (fecha 2026-07-30).

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible; el fichero Q4_K_M ocupa 0,40 GB, por lo que la carga completa en memoria supone aproximadamente 398 MB mas overhead de contexto (4096 tokens).
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU y entornos de borde.
- Idoneidad en GPU de consumo: no se documenta, pero por tamano (0,40 GB cuantizado) cabria en cualquier GPU de consumo; no hay datos publicados de rendimiento en A100, H100, RTX 4090 u otras.
- Opciones de despliegue soportadas: llama.cpp (`llama serve -hf ...` o `llama-server -m ... -c 4096 --jinja`), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-GGUF:Q4_K_M`) y llama-cpp-python (`Llama.from_pretrained` con `n_ctx=4096`, `n_gpu_layers=-1`).
- Latencia y throughput estimados: no disponibles; solo se conoce la condicion de evaluacion con 2 hilos de CPU en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B merged (GGUF) | 494 M | 4096 (valor usado en ejemplos) | GGUF Q4_K_M | Apache 2.0 | Hugging Face, llama.cpp, Ollama |
| Qwen2.5-0.5B-Instruct (modelo base de referencia) | 0,49 B (aproximado) | no disponible en esta ficha | safetensors, GGUF en terceros | Apache 2.0 (según distribucion de Qwen) | Hugging Face y amplio ecosistema |
| Otros modelos 0.5B orientados a tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada para contrastar rendimiento frente a alternativas del mismo tamano o de la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos del merge; al derivar de Qwen2.5-0.5B-Instruct, puede heredar los sesgos del modelo base, pero no hay datos reportados.
- Riesgo de alucinacion: no se evalua; en modelos de 0,5 B este riesgo suele ser elevado y el autor no publica evaluacion de fidelidad.
- Limitaciones de contexto o idioma: el modelo declara exclusivamenteingles; la ventana real de contexto no esta confirmada mas alla del valor 4096 usado en los comandos de ejemplo.
- Restricciones de licencia: Apache 2.0; no hay avisos adicionales de uso comercial en la informacion disponible.
- Caveats para produccion: solo se publica una cuantizacion (Q4_K_M); la evaluacion de tool calling se limita a 5 casos (5/5); el modelo no tiene descargas ni likes registrados en el Hub y la ultima actualizacion es del 2026-12-26, lo que indica un proyecto muy joven y sin validacion externa; conviene verificar la plantilla de chat de Qwen2.5 con `--jinja` para el formato correcto de function calling.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-GGUF
- Fichero Q4_K_M: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-GGUF/resolve/main/sakthai-0.5b-Q4_K_M.gguf
- Repositorio base (pesos safetensors, benchmarks y licencia): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (license apache-2.0 en el repositorio): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-GGUF/blob/main/LICENSE
