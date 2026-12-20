# mradermacher/Liquid.Claude5.Thinking.1B-GGUF

## Resumen

`Liquid.Claude5.Thinking.1B-GGUF` es la version cuantizada en formato GGUF del modelo `WithinUsAI/Liquid.Claude5.Thinking.1B`, un modelo de lenguaje conversacional de aproximadamente 1.170 millones de parametros (1,17 B) publicado por el usuario WithinUsAI y convertido a GGUF por mradermacher. Se trata de un fine-tuning sobre una base de la familia Liquid, orientado a razonamiento y trazas de tipo "thinking", entrenado sobre una coleccion de datasets de destilacion derivados de trazas de Claude (Sonnet 4.5/4.6, Opus 4.6/4.7/4.8 y trazas etiquetadas como "Fable 5").

El modelo esta pensado para ejecucion local en hardware modesto: con cuantizaciones Q4_K_M ocupa alrededor de 0,8 GB, lo que permite inferencia en CPU o en GPUs de consumo con muy poca VRAM. Su relevancia practica reside en ofrecer un modelo pequeno con modo de razonamiento (etiquetas think) y capacidad conversacional, distribuido bajo licencia `lfm1.0` y con soporte para endpoints compatibles.

No se dispone de informacion publica sobre arquitectura interna, longitud de contexto, datos de entrenamiento detallados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Liquid; detalles no publicados) |
| Parametros totales | 1.170.340.608 (aproximadamente 1,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |
| Tamano del repo | 10,6 GB (incluye todas las cuantizaciones) |
| Pipeline | no disponible |
| Modelo base | WithinUsAI/Liquid.Claude5.Thinking.1B |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (`WithinUsAI/Liquid.Claude5.Thinking.1B`). Por el nombre y la licencia `lfm1.0`, se infiere que deriva de la familia Liquid Foundation Models, pero no se confirman detalles como tipo de atencion, capas, cabezas o mecanismos híbridos. Tampoco se especifica la longitud de contexto nativa.

El entrenamiento se realizo mediante fine-tuning sobre una coleccion de datasets de destilacion de trazas de razonamiento, segun los metadatos del modelo: `TeichAI/claude-sonnet-4.5-high-reasoning-250x`, `TeichAI/claude-4.5-opus-high-reasoning-250x`, `TeichAI/Claude-Opus-4.6-Reasoning-887x`, `TeichAI/Claude-Sonnet-4.6-Reasoning-1100x`, `TeichAI/lordx64-claude-opus-4.7-max-cleaned`, `armand0e/claude-opus-4.8-pi-traces`, `greghavens/fable-5-coding-and-debugging-traces`, `lordx64/agentic-distill-fable-5-sft`, `armand0e/Fable-5-Chat`, `AlinCiocan/fable-5-claude-code-traces`, `drkylj/prophet-claude-traces` y `atmike/fable-5.1-premium`. No se indica el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "Thinking" y el uso de trazas de razonamiento sugieren un entrenamiento orientado a generar cadenas de pensamiento mediante etiquetas think.

La version GGUF ha sido producida por mradermacher con cuantizaciones estaticas (sin imatrix/weighted quants disponibles en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento con modo "thinking" mediante etiquetas think, segun el nombre del modelo y los datasets de trazas de razonamiento.
- Capacidad de codigo y depuracion, inferida de los datasets de trazas de codigo incluidos en el entrenamiento (no verificada con benchmarks).
- Capacidad agentica y de trazas de tipo Claude Code, inferida de datasets como `fable-5-claude-code-traces` y `agentic-distill-fable-5-sft` (no verificada).
- Soporte de tool calling / function calling: no disponible (no se documenta explicitamente).
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en CPU o GPU de consumo con cuantizaciones Q4_K_M (0,8 GB) para prototipos de chatbot y pruebas de concepto sin depender de la nube.
- Generacion de codigo y depuracion asistida en entornos de desarrollo: al haber sido entrenado con trazas de codigo y debugging, puede emplearse como asistente de autocompletado o explicacion de errores en editores locales, aunque su tamano de 1,17 B limita la calidad frente a modelos mayores.
- Razonamiento paso a paso en tareas de logica o matematicas basicas: el modo "thinking" permite generar cadenas de razonamiento antes de la respuesta final, util para ejercicios educativos o validacion de prompts.
- Experimentacion con destilacion de trazas: investigadores pueden usar este modelo para estudiar como se comporta un modelo pequeno entrenado sobre trazas de modelos grandes (Claude), comparando fidelidad de razonamiento.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece 12 variantes (Q2_K a f16), lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de razonamiento en un modelo de 1,17 B.
- Despliegue en dispositivos con recursos muy limitados (edge, Raspberry Pi, portatiles sin GPU): con Q2_K (0,6 GB) o Q3_K_S (0,7 GB) cabe en memoria de sistemas embebidos y permite inferencia offline.
- Integracion en pipelines de agentes ligeros: si se confirma soporte de tool calling en pruebas propias, podria usarse como agente de bajo coste para tareas acotadas; no obstante, esta capacidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~0,6 GB; Q3_K_S/M/L ~0,7 GB; IQ4_XS y Q4_K_S/M ~0,8 GB; Q5_K_S/M ~0,9 GB; Q6_K ~1,1 GB; Q8_0 ~1,3 GB; f16 ~2,4 GB.
- Con overhead de contexto y KV cache, se recomienda al menos 1,5-2 GB de VRAM para Q4_K_M en contextos moderados (estimacion orientativa; la longitud de contexto no esta documentada).
- GPU recomendadas: cualquier GPU de consumo con >=2 GB de VRAM (GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se documenta soporte especifico para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles. Para un modelo de 1,17 B en Q4_K_M, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Liquid.Claude5.Thinking.1B-GGUF | 1,17 B | no disponible | lfm1.0 | GGUF | Fine-tuning con trazas de razonamiento de Claude; solo ingles |
| Llama 3.2 1B Instruct | 1,24 B | 128 K | Llama 3.2 Community | GGUF, safetensors | Modelo generalista multilingue, ampliamente soportado |
| Qwen2.5 1.5B Instruct | 1,54 B | 32 K | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo y matematicas |
| Gemma 2 2B IT | 2,6 B | 8 K | Gemma Terms | GGUF, safetensors | Modelo de Google, calidad superior por tamano |

La comparativa es orientativa: no hay benchmarks publicados para `Liquid.Claude5.Thinking.1B` que permitan contrastar rendimiento real frente a estas alternativas. La principal diferencia es su entrenamiento especifico en trazas de razonamiento de Claude y su licencia `lfm1.0`, mas restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre trazas de modelos Claude, puede heredar sesgos y estilos de respuesta de esos modelos.
- Riesgo de alucinacion: alto en un modelo de 1,17 B, especialmente en tareas de conocimiento factual y razonamiento complejo. No se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo ingles (`language: en`); la longitud de contexto no esta documentada, por lo que no se debe asumir ventanas largas.
- Restricciones de licencia: licencia `lfm1.0` (Liquid Foundation Model License), etiquetada como "other" en el Hub. Es necesario revisar el archivo LICENSE del modelo base antes de cualquier uso comercial; no se garantiza uso comercial libre.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria; el pipeline no esta definido; no hay benchmarks ni documentacion de arquitectura; el entrenamiento con trazas de terceros (Claude) puede plantear dudas sobre los terminos de uso de los datasets de origen.
- El nombre "Claude5" y las referencias a "Fable 5" en los datasets no implican afiliacion con Anthropic; se trata de un fine-tuning no oficial.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Liquid.Claude5.Thinking.1B-GGUF
- Modelo base: https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B
- Pagina de descargas del autor: https://hf.tst.eu/model#Liquid.Claude5.Thinking.1B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Datasets de entrenamiento (referenciados en metadatos): TeichAI/claude-sonnet-4.5-high-reasoning-250x, TeichAI/claude-4.5-opus-high-reasoning-250x, TeichAI/Claude-Opus-4.6-Reasoning-887x, TeichAI/Claude-Sonnet-4.6-Reasoning-1100x, TeichAI/lordx64-claude-opus-4.7-max-cleaned, armand0e/claude-opus-4.8-pi-traces, greghavens/fable-5-coding-and-debugging-traces, lordx64/agentic-distill-fable-5-sft, armand0e/Fable-5-Chat, AlinCiocan/fable-5-claude-code-traces, drkylj/prophet-claude-traces, atmike/fable-5.1-premium (todos en https://huggingface.co/datasets/)
