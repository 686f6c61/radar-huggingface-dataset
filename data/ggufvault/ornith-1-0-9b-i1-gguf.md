# ggufvault/Ornith-1.0-9B-i1-GGUF

## Resumen

Ornith-1.0-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, publicado por el usuario ggufvault a partir del modelo base ornith-ai/Ornith-1.0-9B. Se trata de un modelo de generacion de texto y vision (pipeline image-text-to-text en los tags, con plantilla conversacional ChatML) que emplea la arquitectura `Qwen3_5ForConditionalGeneration`, segun los metadatos de la model card. El repositorio ofrece cuantizaciones no lineales del tipo IQ (IQ4_NL e IQ4_XS) generadas con llama.cpp e iMatrix, orientadas a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 8.953.803.264 parametros en pesos completos (aproximadamente 8,95 mil millones, es decir, ~9B) y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales conocidas. La relevancia de esta ficha radica en que permite ejecutar un modelo de ~9B con capacidades conversacionales, de razonamiento y de vision en hardware de consumo mediante cuantizacion de 4 bits, manteniendo tensores criticos (embeddings y salida) en Q8_0 para preservar calidad.

El repositorio tiene un tamano de 12,8 GB, coherente con un paquete que incluye varias cuantizaciones del modelo de 9B. No se dispone de informacion sobre el numero de descargas ni de likes (ambos en 0 en el momento de la consulta), ni de resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, segun metadatos de la model card) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / i1-GGUF); los K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con plantilla Jinja2 ChatML embebida en `tokenizer.chat_template`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, una familia de transformers condicionales orientada a generacion de texto e imagen-texto. La model card indica que el modelo soporta contenido multimodal: la plantilla Jinja2 incluye tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, asi como `<|video_pad|>`, lo que sugiere capacidad de procesar imagenes y potencialmente video. La plantilla conversacional es ChatML (etiqueta "Qwen / Thinking-Ready"), con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte de tool calling mediante bloques `<tool_call>` y `<function=...>`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. La unica informacion de entrenamiento disponible corresponde al proceso de cuantizacion: la calibracion se realizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantizacion emplea proteccion de tensores de salida y embeddings en Q8_0 y un perfil de proteccion `sota_protect` con corpus de referencia `bartowski_v6`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Capacidad multimodal de imagen-texto (pipeline image-text-to-text) y posible soporte de video segun los tokens de la plantilla.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Modo "thinking-ready" segun la etiqueta de la plantilla (no se detalla el mecanismo exacto).
- Razonamiento y matematicas: el corpus de calibracion incluye GSM8K, lo que sugiere entrenamiento o evaluacion en tareas de razonamiento matematico.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML en entornos de escritorio mediante Ollama o LM Studio, sin depender de la nube, gracias a su licencia MIT y a las cuantizaciones de 4 bits que reducen el requisito de VRAM.
- Atencion al cliente automatizada: el soporte de tool calling permite integrar el modelo en flujos que consultan APIs o bases de datos (por ejemplo, estado de pedidos) mediante el formato `<tool_call>`, manteniendo el contexto de la conversacion.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o pipelines de CI/CD para sugerencias de codigo y explicaciones, aprovechando el corpus de calibracion con instrucciones Python y el soporte de function calling.
- Analisis de imagenes y documentos con texto: al ser un modelo image-text-to-text, puede describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellos en un flujo conversacional.
- Razonamiento matematico y resolucion de problemas paso a paso: el modo "thinking-ready" y la calibracion con GSM8K lo hacen adecuado para asistencia educativa o verificacion de calculos en entornos sin conexion.
- Agentes autonomos de varios pasos: la combinacion de tool calling, plantilla conversacional y capacidad de razonamiento permite construir agentes que encadenan llamadas a herramientas (busqueda, calculo, acceso a ficheros) en despliegues locales.
- Prototipado rapido de aplicaciones de IA generativa: con licencia MIT y formatos GGUF compatibles con multiples runtimes, es util para equipos que quieren validar ideas sin costes de API ni restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `eval-results`, pero no incluye tablas ni cifras de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~9B en cuantizacion IQ4_NL o IQ4_XS (aproximadamente 4,5-5,5 GB de pesos), se estima un uso de VRAM de entre 6 y 8 GB incluyendo cache KV y overhead, dependiendo de la longitud de contexto (no se especifica la longitud de contexto del modelo).
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090; en entornos de servidor, A100, H100 o L40S para mayor throughput y contexto.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando cuantizaciones IQ4; con Q8_0 o Q6_K (repositorio separado) se requeriria mas VRAM (aproximadamente 10-12 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es posible usar el formato transformers si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible (no se proporcionan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.0-9B-i1-GGUF (este) | ~8,95B | no disponible | MIT | GGUF (IQ4_NL, IQ4_XS) | Multimodal image-text-to-text, tool calling, ChatML |
| Ornith-1.0-9B (base) | ~8,95B | no disponible | MIT | safetensors (presumible) | Modelo original sin cuantizar; referencia para calidad |
| ggufvault/Ornith-1.0-9B-GGUF | ~8,95B | no disponible | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismas capacidades, cuantizaciones K-Quants estandar |
| Modelos Qwen3.5 de ~9B | no disponible | no disponible | no disponible | no disponible | La arquitectura declarada es Qwen3_5ForConditionalGeneration; no se dispone de datos comparativos concretos |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se proporcionan evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento o datos factuales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta indicada y los idiomas soportados no estan disponibles; no se puede garantizar un buen rendimiento multilingue.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de incluir el aviso de copyright y la licencia.
- Caveats para produccion: las cuantizaciones IQ4 reducen la precision respecto al modelo base; para tareas sensibles a la calidad se recomienda evaluar Q8_0 o el modelo original. La model card no incluye benchmarks que permitan estimar la degradacion por cuantizacion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente sin validacion comunitaria amplia.
- La plantilla Jinja2 embebida es extensa (7.593 caracteres) y requiere `--jinja` en llama.cpp para su uso correcto; algunos runtimes pueden no soportar todas las funciones de la plantilla.
- El modelo base es de terceros (ornith-ai) y la informacion sobre su entrenamiento y evaluacion no esta disponible en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Open WebUI: https://openwebui.com
