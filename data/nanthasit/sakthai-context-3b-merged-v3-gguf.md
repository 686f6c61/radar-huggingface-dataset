# Nanthasit/sakthai-context-3b-merged-v3-GGUF

## Resumen

SakThai Context 3B merged v3 (GGUF) es la version cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v3, un modelo de 3.085.938.688 parametros orientado a generacion de texto con enfasis en tool calling y function calling. Lo desarrolla el usuario Nanthasit (House of Sak) y se obtiene fusionando el checkpoint Nanthasit/sakthai-context-3b-tools-sft-v3 sobre la base Qwen2.5-3B-Instruct. El repositorio contiene unicamente los pesos comprimidos; los pesos completos en safetensors, el tokenizador y los archivos de evaluacion residen en el repositorio principal.

El modelo esta pensado para ejecutarse en entornos locales con poca memoria mediante llama.cpp y Ollama, con dos cuantizaciones disponibles (Q4_K_M de 1,93 GB y Q8_0 de 3,29 GB). La model card documenta una ventana de contexto operativa de 4096 tokens en los ejemplos de despliegue y un pipeline de text-generation en ingles. Su relevancia radica en ofrecer capacidades de agente y llamada a funciones en un tamano de 3B parametros ejecutable en CPU o en GPU de consumo, aunque con una licencia restringida a uso no comercial.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio; los datos no documentados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-3B-Instruct (no se detalla configuracion interna) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de la model card (limite maximo nativo no disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | GGUF (safetensors en el repositorio principal) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, que actua como base. Sobre esa base se aplico un ajuste supervisado para herramientas (checkpoint Nanthasit/sakthai-context-3b-tools-sft-v3) y posteriormente una fusion de pesos para producir el checkpoint merged v3. El repositorio cuantizado no aporta detalles sobre la configuracion de capas, cabezas de atencion ni dimensiones ocultas.

Los datos de entrenamiento proceden del dataset Nanthasit/sakthai-cycle-suite-v1, segun los metadatos del Hub. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras). El proceso de cuantizacion a GGUF emplea los formatos estandar Q4_K_M y Q8_0 de llama.cpp.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Tool calling y function calling, segun las etiquetas del repositorio y el ejemplo de chat completion del autor.
- Soporte para flujos de agente, con las etiquetas "agent" y "tool-calling" declaradas.
- Razonamiento multi-paso derivado de la base Qwen2.5-3B-Instruct, aunque no se documenta explicitamente ningun modo de razonamiento.
- Capacidad multilingue limitada al ingles segun el campo language.
- No se documentan capacidades de vision, audio ni modos de pensamiento.

## Casos de uso

- Agente local de llamada a funciones: el modelo puede recibir esquemas de funciones y emitir llamadas estructuradas, integrándose en un orquestador en Python mediante llama-cpp-python con n_ctx de 4096 tokens.
- Asistente de escritorio en CPU: la cuantizacion Q4_K_M (1,93 GB) permite ejecutar un asistente conversacional en portatiles sin GPU dedicada usando Ollama o llama-server.
- Automatizacion de tareas con herramientas en entornos sin conexion: al ejecutarse con llama.cpp localmente, es adecuado para flujos que no pueden enviar datos a APIs externas (por ejemplo, pruebas internas y prototipos de investigacion).
- Prototipado rapido de agentes: su tamano reducido y la disponibilidad de Q8_0 permiten iterar sobre disenos de prompts de herramientas en una GPU de consumo.
- Servicio de chat ligero autoalojado: con llama-server y --jinja se expone una API compatible con OpenAI sobre un modelo de 3B con soporte de chat.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q4_K_M y Q8_0 del mismo checkpoint, lo que permite medir el impacto de la cuantizacion en la precision de las llamadas a funciones en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio principal (Nanthasit/sakthai-context-3b-merged-v3) para consultar benchmarks, limites y detalles de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q4_K_M y unos 3,5 GB con Q8_0, mas el margen para la ventana de 4096 tokens.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (por ejemplo, RTX 3050 o superiores); para Q8_0 se recomienda al menos 6 GB para mayor holgura.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM para Q4_K_M; con Q8_0 conviene disponer de 6 GB o mas.
- Opciones de despliegue: llama.cpp (llama serve y llama-server con --jinja), Ollama (ollama run hf.co/...), llama-cpp-python y, segun la model card, endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B merged v3 GGUF | 3,09B | 4096 (en ejemplos) | Tool calling / agente | Qwen Research (no comercial) | GGUF en HF |
| Qwen2.5-3B-Instruct | 3,1B | Hasta 32 768 tokens segun especificacion Qwen (no verificado en esta fuente) | Chat y funcionamiento general | Qwen Research (no comercial) | HF (safetensors, GGUF en terceros) |
| SakThai Context 3B merged v3 (safetensors) | 3,09B | No disponible | Tool calling / agente | Qwen Research | HF |

La comparativa con otros modelos de 3B orientados a tool calling no esta disponible en la informacion proporcionada. El principal diferencial frente a la base Qwen2.5-3B-Instruct es el ajuste y fusion para tareas de llamada a funciones; el contexto documentado en los ejemplos es menor que el de la base.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial. Para produccion comercial es necesario revisar los terminos de la licencia y contactar con Qwen.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5-3B-Instruct, puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion en generaciones abiertas y en argumentos de llamadas a funciones; no se documentan tasas de error.
- Idioma: solo ingles segun los metadatos; el nombre "sakthai" sugiere relacion con tailandes, pero no se declara soporte de ese idioma.
- Contexto operativo de 4096 tokens en los ejemplos; conversaciones mas largas requieren truncado o resumen.
- El repositorio GGUF tiene 0 descargas y 0 likes y se creo el 26 de diciembre de 2026: no hay validacion comunitaria ni informes de calidad.
- Los archivos de evaluacion y benchmarks residen en el repositorio principal; los datos de rendimiento de las cuantizaciones no estan publicados.
- El repositorio cuantizado no incluye los pesos safetensors completos, el tokenizador ni los archivos de evaluacion; para uso con transformers hay que acudir al repositorio principal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF
- Repositorio principal (pesos safetensors, benchmarks y evaluacion): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Checkpoint SFT base: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Fichero Q4_K_M: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF/resolve/main/sakthai-3b-v3-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF/resolve/main/sakthai-3b-v3-Q8_0.gguf
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper o blog del modelo: no disponible.
