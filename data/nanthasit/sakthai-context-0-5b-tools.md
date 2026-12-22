# Nanthasit/sakthai-context-0.5b-tools

## Resumen

SakThai Context 0.5B Tools es un ajuste fino supervisado (SFT) con enmascarado de prompt del modelo Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit (House of Sak) y orientado a la llamada de herramientas y funciones (tool calling) en agentes conversacionales ligeros. Con solo 494 millones de parametros, el modelo esta disenado para ejecutarse en hardware de borde, incluida una Raspberry Pi, con un consumo de memoria de aproximadamente 1 GB.

El modelo resuelve el problema de seleccionar la herramienta correcta y generar argumentos JSON validos en entornos donde no es viable desplegar modelos de mayor tamano. Segun los datos declarados por el autor, alcanza un 91,2 % de precision de seleccion en SakThai Bench v2 (500 filas) con un 0 % de salidas degeneradas en evaluacion multi-intento.

Es relevante ahora porque los SLM (small language models) especializados en tool calling permiten construir agentes funcionales en dispositivos con recursos muy limitados, un nicho en crecimiento para asistentes on-device y automatizacion de bajo coste. El modelo esta marcado como deprecado y sustituido por versiones posteriores de la misma familia (sft-v4 y sft-v8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato safetensors; el autor menciona ejecucion en ~1 GB de RAM) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers); compatible con Ollama segun etiquetas |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only denso de 0,5B parametros, partiendo de los pesos de Qwen/Qwen2.5-0.5B-Instruct. El ajuste se realizo mediante SFT con enmascarado de prompt (prompt-masked SFT) sobre trazas de tool calling procedentes del dataset Nanthasit/sakthai-combined-v7, con el objetivo de que el modelo seleccione la herramienta adecuada y emita argumentos en formato JSON.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el modelo se evaluo con un scorer denominado multiset-selection-v2 sobre SakThai Bench v2, con 500 filas y evaluacion multi-intento para medir salidas degeneradas. Los pesos publicados corresponden a un modelo fusionado (merged), no a un adaptador LoRA.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos en formato JSON.
- Soporte de agentes: disenado para flujos de agente de un solo paso o multi-paso sencillos.
- Respuestas directas sin herramienta cuando la consulta no requiere llamada a funcion (ejemplo en la model card: "Who wrote Romeo and Juliet?").
- Ejecucion en dispositivos de borde y hardware de bajo consumo (~1 GB de RAM).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes on-device en Raspberry Pi: el modelo cabe en ~1 GB de RAM, lo que permite ejecutar un asistente con tool calling en placas de bajo coste sin conexion a la nube.
- Automatizacion de busquedas web: la model card incluye un ejemplo de llamada a herramienta de busqueda ("Search the web for latest AI news"), util para agentes que deciden cuando consultar la web.
- Enrutamiento de herramientas en pipelines de agentes: con un 91,2 % de precision de seleccion declarada, puede actuar como primer nivel de clasificacion de que herramienta invocar antes de delegar en modelos mayores.
- Consultas de datos estructurados: generacion de argumentos JSON para APIs como obtencion del tiempo ("What is the weather in Tokyo?"), con la advertencia de que la precision de argumentos es del 45,7 %.
- Prototipado rapido de agentes en entornos con recursos limitados: su tamano y licencia Apache-2.0 facilitan pruebas en portatiles y contenedores sin GPU.
- Educacion e investigacion sobre tool calling en SLM: sirve como referencia reproducible con benchmark publico (SakThai Bench v2) para estudiar el equilibrio entre precision de seleccion y precision de argumentos en modelos de 0,5B.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (SakThai Bench v2, 500 filas, scorer multiset-selection-v2):

| Metrica | Valor |
|---|---|
| Selection Accuracy | 91,2 |
| Arguments Accuracy | 45,7 |
| Strict Accuracy | 45,7 |
| Held-Out Tool Accuracy | 87,8 |
| Degenerate Outputs | 0 |

La model card tambien menciona un resultado externo de BFCL v3 Non-Live AST (1.240 filas) para la familia SakThai, pero la tabla destacada no asigna un valor BFCL especifico a este modelo 0.5B concreto; los valores mostrados corresponden a otros modelos de la familia (3B: 77,3 %; 1,5B: 65,6 %; 0.5b-merged-v8: 47,6 %).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1 GB de RAM segun el autor, coherente con 494M parametros en fp16/bf16 (~1 GB de pesos) o menos con cuantizacion.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer es suficiente (RTX 3060, RTX 4090, etc.) y tambien CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU y Raspberry Pi.
- Opciones de despliegue: transformers (safetensors), Ollama (etiqueta explicita en la model card), text-generation-inference (etiqueta endpoints_compatible). No se mencionan GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles.
- Parametros de inferencia sugeridos por el autor: temperature 0.01, max_new_tokens 256, top_p 0.9.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools (este) | 0,5B | Pesos completos (merged) | No disponible | 91,2 % | Apache-2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache-2.0 (familia) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache-2.0 (familia) |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3 % | 89,4 % | Apache-2.0 (familia) |

Los datos de BFCL y bench-v2 de los modelos comparables provienen de la tabla publicada por el autor en la model card. Este modelo 0.5B destaca en precision de seleccion (91,2 %) frente a sus hermanos mayores, pero no tiene valor BFCL asignado en la tabla y su precision de argumentos (45,7 %) es baja. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deprecado: la model card lo marca explicitamente como superseded; el autor recomienda usar sakthai-context-0.5b-tools-sft-v4 o sakthai-context-0.5b-tools-sft-v8.
- Precision de argumentos baja: 45,7 % en Arguments Accuracy y Strict Accuracy, lo que implica que aunque selecciona bien la herramienta, los argumentos generados fallan en mas de la mitad de los casos.
- Solo ingles: los metadatos declaran unicamente el idioma en; no hay soporte multilingue documentado.
- Riesgo de alucinacion en respuestas directas: al ser un modelo de 0,5B, la generacion de conocimiento factual (ejemplo "Who wrote Romeo and Juliet?") es poco fiable.
- Longitud de contexto no documentada: se desconoce la ventana efectiva, lo que limita el diseno de conversaciones multi-turno largas.
- Evaluacion no verificada externamente: los resultados del model-index figuran con verified: false en los datos de la busqueda (aunque la model card los marca como true), y proceden del propio autor.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen2.5-0.5B-Instruct conviene revisar tambien los terminos del modelo base.
- Recomendaciones de inferencia muy restrictivas (temperature 0.01): fuera de esos parametros el comportamiento de tool calling puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Version sustituta (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version sustituta (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version 3B de referencia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Version 1.5B de referencia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
