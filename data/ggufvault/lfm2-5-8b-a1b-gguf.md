# ggufvault/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B es un modelo de lenguaje de tipo MoE (mixture of experts) desarrollado por LiquidAI, con 8,47 mil millones de parametros totales y una arquitectura `Lfm2MoeForCausalLM` (`lfm2_moe`) orientada a despliegue en el borde (edge). Esta ficha corresponde a la version cuantizada en GGUF publicada por ggufvault, que ofrece ficheros estaticos K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listos para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base, LiquidAI/LFM2.5-8B-A1B, ofrece una ventana de contexto de hasta 128.000 tokens, soporte multilingue en ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol) y una plantilla de chat ChatML compatible con razonamiento y con llamadas a herramientas (tool calling). Su relevancia actual radica en combinar un tamano de parametros moderado con una arquitectura MoE y una ventana de contexto muy amplia, lo que permite ejecutar tareas conversacionales y agenticas en hardware de consumo o en entornos con recursos limitados.

La ficha se centra en la distribucion GGUF cuantizada; los datos de entrenamiento, benchmarks y detalles de arquitectura interna del modelo original no estan documentados en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (`lfm2_moe`), MoE |
| Parametros totales | 8.467.856.832 (8,47B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (125K segun insignia) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |
| Tamano del repositorio | 27,3 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), lista para `--jinja` |
| Tokens EOS | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.2, top_k=80, repetition_penalty=1.05 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Lfm2MoeForCausalLM` (identificador `lfm2_moe`), una variante de mezcla de expertos (MoE) de la familia LFM2 de LiquidAI. El numero total de parametros asciende a 8,47B, aunque no se dispone del dato de parametros activos por token ni del numero de expertos o su configuracion de enrutamiento en la informacion proporcionada. La ventana de contexto maxima es de 128.000 tokens.

Esta version concreta es una cuantizacion estatica K-Quant generada con llama.cpp a partir del modelo base LiquidAI/LFM2.5-8B-A1B, que a su vez deriva de LiquidAI/LFM2.5-8B-A1B-Base. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La plantilla de chat ChatML incluida esta marcada como "Thinking-Ready", lo que sugiere soporte de modo de razonamiento, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Soporte de tool calling / function calling mediante formato especifico (`<tool_call>` con nombre y argumentos JSON) y plantilla Jinja2 embebida en el GGUF.
- Plantilla de chat ChatML compatible con modo de razonamiento ("Thinking-Ready") y etiquetas think, segun la model card.
- Capacidad de procesar imagenes en la plantilla de chat (la macro `parse_content` maneja elementos de tipo `image` con la etiqueta `<image>`), aunque no se confirma si el modelo base tiene vision multimodal.
- Conversaciones multi-turno con ventana de contexto de hasta 128.000 tokens.
- Compatible con flujos de agentes multi-paso gracias al soporte de tool calling y contexto largo.
- No se documentan capacidades de codigo, matematicas, audio ni otras especiales en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 128.000 tokens de ventana, manteniendo el hilo de la conversacion y el historial del cliente sin truncar.
- Asistentes locales en el borde: al estar cuantizado en GGUF y ser ejecutable en llama.cpp, Ollama o LM Studio, es adecuado para desplegar un asistente conversacional en portatiles o equipos de sobremesa sin GPU dedicada de gama alta.
- Agentes con llamadas a herramientas: el soporte de tool calling con formato JSON permite integrar el modelo en pipelines donde deba invocar APIs, consultar bases de datos o ejecutar acciones estructuradas.
- Traduccion y atencion multilingue: con ocho idiomas soportados, puede usarse para traduccion, resumen o clasificacion de documentos en entornos multilingues (por ejemplo, atencion en arabe, chino o japones).
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos.
- Chatbot de soporte interno con razonamiento: la plantilla "Thinking-Ready" y las etiquetas think permiten activar modos de razonamiento para tareas que requieren pasos intermedios antes de responder.
- Prototipado rapido en investigacion: al ser un GGUF ligero y compatible con multiples runtimes, sirve para experimentar con arquitecturas MoE y evaluar comportamiento conversacional sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 8,47B parametros totales, las cuantizaciones Q4_K_M y Q5_K_M suelen ocupar del orden de 5-7 GB en disco/RAM, y Q8_0 en torno a 9-10 GB, pero estos valores son estimaciones basadas en el tamano de parametros y no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es apto para GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 en cuantizaciones bajas, y para A100/H100 en cuantizaciones altas o con contexto largo.
- Cabe en GPU de consumo: si, previsiblemente en cuantizaciones Q4_K_M y Q5_K_M en GPUs con 8-12 GB de VRAM, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (la libreria declarada es transformers). Compatible con `--jinja` para la plantilla de chat.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, la familia LFM2 de LiquidAI y otros modelos MoE de tamano similar (por ejemplo, variantes de 7-8B con arquitectura MoE) son las alternativas naturales, pero no se aportan cifras para comparar parametros activos, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-8B-A1B (GGUF) | 8,47B | 128.000 | other | Hugging Face (ggufvault) |
| Alternativas MoE 7-8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "other": no se detallan los terminos exactos en la informacion disponible, por lo que es necesario revisar la licencia del modelo base LiquidAI/LFM2.5-8B-A1B antes de uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas factuales o con contexto largo.
- El modelo es una cuantizacion: las versiones Q4_K_M y Q5_K_M pueden degradar ligeramente la calidad respecto al modelo base en tareas sensibles.
- El soporte de vision no esta confirmado: la plantilla de chat maneja imagenes, pero no se especifica si el modelo base es multimodal.
- No se dispone de informacion sobre parametros activos, lo que dificulta estimar el coste computacional real por token.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Repositorio i1-GGUF (cuantizaciones ponderadas): https://huggingface.co/ggufvault/LFM2.5-8B-A1B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
