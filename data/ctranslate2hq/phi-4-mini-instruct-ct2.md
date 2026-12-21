# CTranslate2HQ/Phi-4-mini-instruct-ct2

## Resumen

Phi-4-mini-instruct-ct2 es la conversion a CTranslate2 del modelo microsoft/Phi-4-mini-instruct, realizada por el usuario CTranslate2HQ. Se trata de un modelo de generacion de texto conversacional de la familia Phi-4 de Microsoft, orientado a instrucciones y con licencia MIT, distribuido en formato CTranslate2 con cuantizacion bfloat16. El repositorio ocupa 7,7 GB.

La relevancia de esta ficha radica en que ofrece una version lista para inferencia eficiente con CTranslate2, una libreria de OpenNMT especializada en despliegue en CPU y GPU con bajo consumo de memoria. La model card documenta una evaluacion parcial (MMLU zero-shot con 200 preguntas aleatorias y decodificacion greedy en CPU) con una precision del 64,5 %.

El modelo base es Phi-4-mini-instruct de Microsoft, un modelo pequeno de la familia Phi-4 disenado para tareas de razonamiento, codigo y conversacion con ventana de contexto amplia. Esta conversion conserva la licencia MIT del original y esta pensada para entornos donde se prioriza el rendimiento en inferencia sobre la flexibilidad de pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4, tag `phi3` en el repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (unica cuantizacion documentada en esta conversion) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido con `ct2-transformers-converter`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta `phi3` asociada al repositorio y de su naturaleza transformer. No se proporcionan datos sobre numero de capas, dimensiones de atencion, mecanismos de atencion (lineal o completa), ni sobre el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO).

La conversion a CTranslate2 se realizo con `ct2-transformers-converter` usando `--quantization bfloat16`, con CTranslate2 4.9.4 y transformers 5.10.0. Se copiaron los ficheros auxiliares de tokenizacion (`added_tokens.json`, `generation_config.json`, `merges.txt`, `special_tokens_map.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`). No se documentan innovaciones tecnicas adicionales en la conversion.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones, segun la naturaleza instruct del modelo base.
- Generacion de codigo y matematicas: no documentado en esta ficha, pero esperable en la familia Phi-4-mini; no disponible como dato verificado en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: ["en"]`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia optimizada mediante CTranslate2 con `device="auto"` y `compute_type="auto"`, con soporte de `generate_batch` y parada por tokens de fin de turno (`<|end|>`, `<|im_end|>`, `<|endoftext|>`).

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno usando la plantilla de chat y deteniendose en los tokens de fin de turno documentados. Es adecuado por su naturaleza instruct y su despliegue ligero con CTranslate2.
- Generacion de codigo en pipelines de desarrollo: puede integrarse en flujos de autocompletado o generacion de fragmentos en ingles; la ausencia de datos verificados sobre tool calling limita su uso como agente autonomo.
- Asistente de documentacion tecnica: generacion de explicaciones y resumenes en ingles con decodificacion greedy o muestreo controlado (`sampling_topk=1` para respuestas deterministas).
- Despliegue en CPU para entornos sin GPU: la evaluacion documentada en CPU con `compute_type="auto"` y una precision MMLU del 64,5 % indica viabilidad en servidores sin acelerador.
- Servicio de inferencia por lotes: `generate_batch` permite procesar multiples prompts en paralelo, adecuado para tareas de clasificacion o generacion masiva en ingles.
- Prototipado de chatbots en local: el formato CTranslate2 con bfloat16 reduce el consumo de memoria frente a pesos en punto flotante de 32 bits, facilitando pruebas en estaciones de trabajo.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de bfloat16 frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| MMLU (zero-shot) | 200 preguntas aleatorias, decodificacion greedy, CPU (`auto`) | 64,5 % de precision |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 7,7 GB en disco con pesos bfloat16, por lo que se requiere al menos esa cantidad de memoria para cargar el modelo completo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la evaluacion documentada se realizo en CPU.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Generator`), con `device="auto"` y `compute_type="auto"`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CTranslate2HQ/Phi-4-mini-instruct-ct2 | no disponible | no disponible | MIT | CTranslate2 (bfloat16) | Hugging Face |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible | MIT | safetensors (original) | Hugging Face |
| Otras conversiones CTranslate2 de la familia Phi | no disponible | no disponible | no disponible | CTranslate2 | no disponible |

La comparativa se limita al modelo base original, ya que no se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`); su uso en castellano no esta verificado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan tasas especificas.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; la model card indica que los terminos del modelo original aplican a esta conversion.
- Cuantizacion unica: solo se ofrece bfloat16; no hay variantes int8, int4 ni GGUF en este repositorio.
- Evaluacion limitada: el unico dato de rendimiento es MMLU zero-shot con 200 preguntas, insuficiente para caracterizar el modelo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario.
- La fecha de creacion del repositorio (2026-12-20) es posterior a la fecha actual de referencia habitual; conviene verificar la integridad del artefacto antes de usarlo en produccion.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en flujos agenticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/Phi-4-mini-instruct-ct2
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
