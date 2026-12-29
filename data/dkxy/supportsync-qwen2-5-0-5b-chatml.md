# dkxy/supportsync-qwen2.5-0.5b-chatml

## Resumen

SupportSync 0.5B es un ajuste fino mediante QLoRA de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario dkxy en Hugging Face, orientado a un caso de uso muy concreto: un chatbot de soporte o helpdesk que aprende a delimitar correctamente el final de su turno. El problema que aborda es técnico y bien identificado: cuando se entrena un modelo sobre cadenas de texto plano con etiquetas como "User:" y "Agent:", no existe ningún token especial que marque la frontera del turno del asistente, de modo que el modelo tiende a seguir generando turnos inventados del usuario y respuestas propias adicionales, hablando consigo mismo.

La solución aplicada consiste en formatear todas las conversaciones con la plantilla ChatML de Qwen, envolviendo cada turno con los tokens especiales `<|im_start|>` y `<|im_end|>` (ids 151644 y 151645), y entrenar con `SFTTrainer` de TRL directamente sobre una columna `messages`. El repositorio contiene el modelo fusionado en fp16, el tokenizador con la plantilla ChatML y la model card. Se trata de un modelo de investigación y demostración, no de un agente de soporte listo para producción.

El interés actual reside en que ejemplifica un patrón de corrección de bugs de formato en ajustes finos pequeños: con solo 60 conversaciones sintéticas y 12,8 segundos de entrenamiento en una T4, se elimina por completo la fuga de turnos que presentaba el baseline de texto plano en 10 de 10 prompts de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino QLoRA sobre Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible (la model card no declara el recuento; el nombre del modelo indica 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó `max_sequence_length` de 256 tokens |
| Tipos de cuantizacion | Pesos fusionados en fp16; la model card menciona carga en 4 bits con `BitsAndBytesConfig(load_in_4bit=True)` |
| Idiomas soportados | No disponible (la model card no declara idiomas; el entrenamiento es en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`, `generation_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con QLoRA en cuantización 4-bit NF4 mediante `trl.SFTTrainer`. El adaptador utilizó rango `r=16`, `alpha=32`, dropout 0,05 y `target_modules="all-linear"`. El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 0,0002 y planificador coseno con 10 % de warmup, tamaño de lote efectivo 8 (micro-lote 8 × acumulación de gradiente 1), semilla 42 y una longitud máxima de secuencia de 256 tokens.

Los datos de entrenamiento consistieron en 60 conversaciones sintéticas que cubren 10 intenciones de SupportSync, con 4 turnos cada una y sin datos reales de clientes. La innovación técnica no está en la arquitectura sino en el formato: cada conversación se serializa con `tokenizer.apply_chat_template(messages, tokenize=False)`, de modo que los turnos quedan delimitados por los tokens especiales `<|im_start|>` y `<|im_end|>`, y en inferencia se abre el turno del asistente con `add_generation_prompt=True`. El baseline de texto plano, en cambio, tokenizaba "User", ":" y "Agent" como piezas ordinarias del vocabulario, sin ningún token especial de frontera. La pérdida final registrada del último lote fue 0,4250 y la pérdida media de entrenamiento 1,3363, con un tiempo de ejecución de 12,8 segundos en una NVIDIA Tesla T4 de 15,6 GB en Google Colab.

## Capacidades

- Generación de texto conversacional en formato ChatML, con cierre correcto del turno del asistente mediante `<|im_end|>`.
- Delimitación fiable de turnos: en la comprobación conductual registrada, el modelo se detiene limpiamente en 10 de 10 prompts, frente a 10 de 10 fugas de turno del baseline de texto plano.
- Respuestas a 10 intenciones de soporte predefinidas (por ejemplo, restablecimiento de contraseña), con una respuesta canónica por intención.
- Compatibilidad con `transformers` (`AutoModelForCausalLM`), `text-generation-inference` y endpoints compatibles, según las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento extendido, visión, audio ni modo de pensamiento.
- Capacidades multilingües no documentadas; el entrenamiento y los ejemplos de la model card están en inglés.

## Casos de uso

- Prototipado de chatbots de helpdesk con formato ChatML: el modelo sirve como referencia para validar que la plantilla de chat y los tokens especiales de frontera de turno están bien aplicados antes de escalar a un modelo mayor o a datos reales.
- Pruebas de regresión de pipelines de ajuste fino: permite comprobar en segundos, sobre una T4 o incluso en CPU, si un cambio en la serialización de conversaciones reintroduce fugas de turno del tipo "User: … Agent: …".
- Demostración educativa de QLoRA y SFT con TRL: el run completo (60 conversaciones, 3 épocas, 12,8 s) es reproducible y sirve para enseñar el flujo `apply_chat_template` + `SFTTrainer` + `add_generation_prompt=True`.
- Generación de respuestas de soporte para un conjunto cerrado de intenciones: en un entorno controlado con 10 intenciones conocidas, el modelo responde con la respuesta canónica correspondiente, útil para maquetas de interfaz o pruebas de integración.
- Evaluación comparativa de formatos de chat: el par baseline roto frente a modelo corregido documentado en la model card sirve como caso de estudio para justificar el uso de plantillas con tokens especiales en cualquier proyecto de ajuste fino conversacional.
- Despliegue ligero en entornos con recursos limitados: al ser un modelo de 0,5B en fp16 (repositorio de 1,0 GB), puede cargarse en GPU de consumo o CPU para demos internas y pruebas de humo de endpoints compatibles con TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comprobación conductual interna con decodificación greedy (`do_sample=False`) sobre 10 prompts de prueba, uno por intención, que no constituye un benchmark:

| Comprobación | Baseline de texto plano | Este modelo |
|---|---|---|
| Turnos `User:` inventados tras la respuesta | 10/10 prompts | 0/10 prompts |
| Cierre limpio en `<|im_end|>` sin línea de rol extra | 0/10 prompts | 10/10 prompts |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB y los pesos están en fp16, por lo que la carga completa en fp16 requiere del orden de 1-2 GB de memoria, y en 4 bits con `BitsAndBytesConfig` bastante menos.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el propio entrenamiento se realizó en una NVIDIA Tesla T4 de 15,6 GB en Google Colab.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna (por ejemplo, series RTX 30/40) e incluso en CPU para inferencia en fp16.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (fp16 o 4 bits con bitsandbytes), `text-generation-inference` y endpoints compatibles según las etiquetas del repositorio; no se documenta soporte de GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; solo se conoce el tiempo de entrenamiento (12,8 s para 3 épocas sobre 60 conversaciones en una T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dkxy/supportsync-qwen2.5-0.5b-chatml | No disponible (nombre indica 0,5B) | No disponible (entrenado con 256 tokens) | Ajuste fino QLoRA de Qwen2.5-0.5B-Instruct para delimitar turnos en ChatML | Apache-2.0 | Hugging Face, 70 descargas, 0 likes |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 0,5B (según nombre del modelo) | No disponible en la información proporcionada | Modelo instructivo generalista de Qwen2.5 | Apache-2.0 | Hugging Face |
| Otros ajustes finos de 0,5B para helpdesk | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el modelo base: SupportSync no añade parámetros ni capacidades nuevas, sino que especializa el formato de conversación y restringe el comportamiento a 10 intenciones de soporte. Frente al base, pierde generalidad y gana cierre de turno fiable en el dominio sintético entrenado.

## Limitaciones y advertencias

- Conjunto de datos sintético muy pequeño: 60 conversaciones generadas en 10 intenciones; no es un agente de soporte de producción y no se ha evaluado con clientes reales.
- Cobertura estrecha: las respuestas siguen una respuesta canónica por intención de SupportSync; las preguntas fuera de plantilla pueden responderse mal o no responderse.
- Corrige fronteras de turno, no veracidad: ChatML enseña al modelo dónde detenerse, pero no garantiza exactitud factual ni consejos seguros.
- Un único modelo base: la corrección es agnóstica al modelo, pero estos resultados pertenecen a Qwen/Qwen2.5-0.5B-Instruct.
- Uso de investigación y demostración: revisar las salidas antes de cualquier uso real.
- Las comprobaciones conductuales son pequeñas, de una única ejecución con semilla fija, y pueden variar ligeramente entre versiones de GPU y librerías.
- Licencia Apache-2.0 heredada del modelo base; no se documentan restricciones adicionales para uso comercial, pero el modelo no está validado para producción.
- Idiomas soportados no documentados; el entrenamiento y los ejemplos están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/dkxy/supportsync-qwen2.5-0.5b-chatml
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
