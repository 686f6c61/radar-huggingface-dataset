# espressocheese/flipper-one-llm

## Resumen

Flipper One LLM es el repositorio de código de entrenamiento y publicación del asistente embebido para el dispositivo Flipper One, una plataforma basada en el SoC Rockchip RK3576 que ejecuta Kali Linux. El autor, espressocheese, publica aquí los scripts que construyen los modelos del asistente que se ejecutan en el propio dispositivo (on-device), no los pesos finales. El repositorio incluye la generación de datos sintéticos de conversación con tool calling, la validación de muestras, la mezcla de datos SFT, el ajuste fino LoRA y la conversión de pesos para exportar a RKLLM (la ruta de ejecución en la NPU del RK3576).

El problema que aborda es el de dotar a un dispositivo de bolsillo con Linux de un asistente capaz de invocar herramientas reales (shell en un laboratorio aislado, CLI del Flipper Zero, base de conocimiento local) sin depender de la nube. La relevancia está en el enfoque de extremo a extremo: datos sintéticos con un modelo profesor, validación con un segundo modelo, deduplicación de prompts por similitud de embeddings y despliegue en NPU mediante conversión de arquitectura (Granite a Llama) para RKLLM.

La información disponible no especifica arquitectura, número de parámetros, longitud de contexto ni idiomas del modelo resultante; la model card describe el pipeline de entrenamiento y remite a las colecciones de modelos para los pesos, que se licencian por separado (CC BY-NC 4.0 para los fine-tunes). El código de este repositorio es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el pipeline menciona bases tipo Qwen, Llama y Granite, y conversión Granite a Llama para RKLLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se mencionan notas de cuantización en `docs/` y exportación a RKLLM para NPU) |
| Idiomas soportados | no disponible |
| Licencia | código Apache-2.0; pesos de los fine-tunes CC BY-NC 4.0 |
| Formato de pesos | no disponible (los pesos no se incluyen en este repositorio; se contempla exportación a RKLLM) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos ni una arquitectura propia, sino el código que produce los modelos del asistente. El flujo de entrenamiento parte de un generador sintético de conversaciones (`scripts/gen_tool_data.py`) que usa un modelo profesor, hardware simulado y herramientas de shell reales ejecutadas en un laboratorio aislado. Sobre los datos generados se aplica deduplicación de prompts entre rondas mediante similitud de embeddings (`scripts/prompt_index.py`) y una validación de las muestras con un segundo modelo (`scripts/validate_samples.py`). Después, `scripts/build_sft_mix.py` compone la mezcla SFT combinando datos generados, datasets públicos y modos do/teach, y `scripts/train_sft.py` ejecuta el ajuste fino con LoRA.

Para el despliegue en el dispositivo, `scripts/granite_to_llama.py` realiza una conversión de pesos de Granite a Llama orientada a la exportación con RKLLM, que es la vía de ejecución en la NPU del RK3576. El repositorio también incluye la construcción de una base de conocimiento on-device (`build_knowledge.py`, `build_ham_pool.py`) con pools de radioaficionado NCVEC y el texto de 47 CFR Part 97, además de un arnés de evaluación (`eval_harness.py`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Tool calling y function calling: el pipeline gira en torno a definiciones de herramientas (`data/tools/tools.json`) y a la invocación de herramientas reales durante la generación de datos.
- Ejecución de shell en un laboratorio aislado: runtime de shell pensado para un sandbox de laboratorio (contenedor Kali en Podman).
- Control del Flipper Zero mediante CLI: runtime específico para interactuar con el hardware Flipper Zero.
- Consulta a una base de conocimiento local: incluye conocimiento on-device, con pools NCVEC de radioaficionado y 47 CFR Part 97.
- Loop guard: mecanismo de protección frente a bucles en la ejecución de herramientas.
- Modos do/teach: la mezcla SFT incorpora modos de instrucción y de enseñanza.
- Generación de código: la etiqueta `code` del repositorio indica entrenamiento orientado a código, aunque no se detallan lenguajes ni métricas.
- Capacidades multilingües: no disponible.
- Visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Asistente de terminal en el dispositivo: el modelo invoca comandos de shell dentro del sandbox de laboratorio para tareas de diagnóstico y automatización, aprovechando el runtime de shell y el loop guard para evitar ejecuciones descontroladas.
- Control del Flipper Zero por lenguaje natural: el runtime de CLI del Flipper Zero permite al modelo traducir instrucciones del usuario en comandos del dispositivo, útil para sub-GHz, RFID o IR según la configuración.
- Consulta de normativa de radioaficionado: la base de conocimiento con NCVEC y 47 CFR Part 97 permite responder preguntas sobre exámenes y regulación sin conexión a red.
- Formación de nuevos modelos base: los scripts de generación, deduplicación, validación y mezcla SFT permiten reproducir el pipeline con bases Qwen, Llama u otras, según `docs/CUSTOM_MODELS.md`.
- Despliegue en NPU de bajo consumo: la conversión Granite a Llama y la exportación RKLLM habilitan la inferencia en el RK3576 del Flipper One, un escenario de cómputo limitado y sin GPU dedicada.
- Evaluación de asistentes con herramientas: el arnés `eval_harness.py` sirve para medir la fiabilidad de tool calling antes de publicar un fine-tune.
- Investigación en datos sintéticos: el generador con modelo profesor y validación por segundo modelo es reutilizable para estudiar calidad y diversidad de datos sintéticos de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamaño del modelo.
- GPU recomendadas: no disponible; el destino principal es la NPU del RK3576 (Flipper One), no una GPU de servidor.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: RKLLM para la NPU del RK3576; el repositorio asume llama.cpp y los toolkits RKLLM instalados por separado.
- Latencia y throughput: no disponible.
- Entorno de entrenamiento: el repositorio asume una estructura local (`models/`, `data/`, `envs/`) y un laboratorio Podman con contenedor Kali.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye parámetros, contexto ni resultados que permitan comparar este modelo con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni datos de entrenamiento; solo código. Los modelos finales están en las colecciones del autor y sus licencias se documentan por separado.
- Los fine-tunes se publican bajo CC BY-NC 4.0, lo que restringe el uso comercial de los pesos aunque el código sea Apache-2.0.
- Varios scripts asumen una estructura de directorios local concreta y dependencias externas (llama.cpp, RKLLM), por lo que no funcionan de forma autónoma.
- Los objetivos del laboratorio en `lab/targets/` son deliberadamente inseguros; deben ejecutarse solo en una red aislada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas, contexto máximo y límites de cuantización: no disponibles.
- El modelo está orientado a un dispositivo con recursos muy limitados, lo que condiciona el tamaño y las capacidades alcanzables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/espressocheese/flipper-one-llm
- Documentación del asistente: https://espressocheese-flipper-one-assistant-docs.static.hf.space
- Colecciones del autor: https://huggingface.co/espressocheese
- Documentación de modelos personalizados: `docs/CUSTOM_MODELS.md` (en el repositorio)
- Fuentes de datos de entrenamiento: `docs/DATA_SOURCES.md` (en el repositorio)
