# hosseinhabibi2004/LFM3-1.7B-fa

## Resumen

LFM3-1.7B-fa es una adaptación al persa (farsi) del modelo LiquidAI/LFM3-1.7B, desarrollada por el usuario independiente hosseinhabibi2004. El modelo parte de los pesos del LFM3-1.7B de Liquid AI, amplía el tokenizador con 3.000 tokens persas adicionales y aplica un pipeline de entrenamiento en varias fases: preentrenamiento continuado, ajuste supervisado (SFT) con LoRA y dos etapas de GRPO orientadas a tool calling y al cumplimiento de restricciones en instrucciones persas.

El objetivo es dotar a un modelo pequeño (1.728.869.120 parámetros) de competencia real en persa, tanto en conversación como en llamadas a funciones estilo asistente telefónico, manteniendo intactos los identificadores de token originales para no degradar el rendimiento en inglés. Es relevante porque los modelos abiertos de tamaño reducido rara vez cubren el persa con calidad y, menos aún, con soporte sólido de tool calling en ese idioma.

La arquitectura subyacente es la del LFM3-1.7B de Liquid AI (modelo de lenguaje de la familia Liquid Foundation Models, con código personalizado y requerimiento de `trust_remote_code=True`). El modelo es explícitamente no-thinking: se entrenó con el modo de razonamiento desactivado y debe invocarse siempre con `enable_thinking=False` en la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia Liquid Foundation Models de Liquid AI), requiere `custom_code` |
| Parametros totales | 1.728.869.120 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | persa (fa), ingles (en) |
| Licencia | lfm1.0 (etiquetada como `other` con `license_name: lfm1.0`) |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3-1.7B de Liquid AI y se adapta mediante un pipeline en cinco etapas documentado en la model card. Primero se amplía el tokenizador con los 3.000 tokens persas más frecuentes de un BPE entrenado sobre texto web persa, manteniendo sin cambios todos los identificadores originales (128.033 filas de embedding). Después se realiza un preentrenamiento continuado (CPT) de 40 millones de tokens sobre una mezcla de FineWeb-2 fa, FineWeb2-HQ, Wikipedia en persa, noticias tecnológicas, PDFs educativos (FinePDFs-edu), relatos persas y datos de replay en inglés y en conversación persa.

Sobre esa base se aplica un SFT con LoRA (r=32) de 18,1 millones de tokens y una época, usando Persian-SFT-102K, un conjunto de instrucciones persas con restricciones verificables por código, function calling en inglés (apigen), filas de entrenamiento de `phone-assistant-tools-fa` (x3) con respuestas persas para casos sin llamada y de aclaración, diálogos de herramientas en persa y replay en inglés. Finalmente se ejecutan dos etapas de GRPO con LoRA: una centrada en tool calling (200 pasos x 32 respuestas, recompensa por coincidencia exacta de llamadas) y otra en restricciones de instrucciones persas (200 pasos x 32 respuestas, con verificadores de código, topes de parada, idioma y repetición). Todas las etapas se fusionaron en los pesos finales, y el entrenamiento se ejecutó en una única GPU de 8 GB.

## Capacidades

- Generación de texto conversacional en persa con respuestas breves y directas.
- Seguimiento de restricciones explícitas en persa (por ejemplo, límite de palabras o prohibición de comas), reforzado mediante GRPO con verificadores automáticos.
- Tool calling y function calling con un formato propio: el modelo emite `<tool_call><function=nombre><parameter=clave>valor</parameter></function></tool_call>`, que el tokenizador del repositorio parsea.
- Manejo de casos sin llamada y de aclaración en asistentes telefónicos, con respuestas escritas en persa.
- Capacidad multilingüe limitada a persa e inglés, con replay en inglés para preservar el rendimiento original.
- Modo no-thinking: no se entrena ni se espera razonamiento explícito; debe pasarse `enable_thinking=False`.
- No se documentan capacidades de visión, audio ni agentes multi-paso autónomos.

## Casos de uso

- Asistente telefónico en persa: el modelo está entrenado específicamente con `phone-assistant-tools-fa` para decidir cuándo invocar una función (por ejemplo, consultar el tiempo o agendar una cita) y cuándo responder sin llamada, lo que lo hace adecuado para IVR y bots de voz con backend de funciones.
- Chat de atención al cliente en persa: puede mantener conversaciones multi-turno con respuestas cortas (media de 31 tokens en el panel de asistentes), útil para respuestas concisas en interfaces de mensajería.
- Generación de respuestas con restricciones de formato: gracias al GRPO de instrucciones, cumple límites de longitud y prohibiciones léxicas verificables por código, útil para plantillas de respuesta reguladas.
- Enrutamiento de intenciones con function calling: integrado en pipelines que necesitan mapear lenguaje natural persa a llamadas JSON estructuradas antes de ejecutar acciones en un backend.
- Prototipado en hardware modesto: al haberse entrenado en una GPU de 8 GB y tener 1,7B de parámetros, sirve para experimentación local en persa con cuantización (aunque no se publican GGUF oficiales).
- Educación y respuestas breves en persa: para preguntas factuales simples donde se requiere concisión, con la advertencia de que el modelo puede afirmar datos erróneos con seguridad.
- Replay bilingüe persa-inglés: útil en aplicaciones que alternan ambos idiomas y necesitan conservar el rendimiento del modelo base en inglés.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy; tamaños de muestra pequeños):

| Metrica | LFM3-1.7B base | + CPT | + SFT | + GRPO tools | + GRPO instr. (este modelo) |
|---|---:|---:|---:|---:|---:|
| bpb fa_web (menor es mejor) | 0,980 | 0,786 | 0,791 | 0,794 | 0,797 |
| bpb fa_wiki | 0,886 | 0,748 | 0,750 | 0,751 | 0,754 |
| bpb english | 0,764 | 0,750 | 0,750 | 0,752 | 0,753 |
| MultiBLiMP-fa gramatica | 0,835 | 0,900 | 0,905 | 0,892 | 0,897 |
| MMLU-fa (n=300) | 0,347 | 0,367 | 0,353 | 0,327 | 0,383 |
| IF-fa, todas las restricciones (n=100) | 0,55 | 0,50 | 0,55 | 0,48 | 0,82 |
| tools test (n=100) | 0,33 | 0,12 | 0,45 | 0,53 | 0,54 |
| tools test_unseen (n=99) | 0,212 | 0,192 | 0,232 | 0,343 | 0,343 |
| assistant panel pass (n=24) | 0,667 | 0,542 | 0,542 | 0,583 | 0,583 |
| assistant mean tokens | 124 | 66 | 58 | 67 | 31 |

Notas de la model card: BPB son bits por byte sobre documentos retenidos (100 por conjunto), comparables entre tokenizadores; la gramática corresponde a MultiBLiMP-fa; las muestras son pequeñas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1,73B parámetros, en bfloat16 los pesos ocupan aproximadamente 3,5 GB, por lo que la inferencia en precisión completa requiere alrededor de 4-6 GB de VRAM según longitud de contexto y batch.
- GPU recomendadas: no especificadas. Por tamaño, cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090; también en A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más en bfloat16; el autor entrenó en una GPU de 8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con `transformers==5.20.2`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al requerir código personalizado la compatibilidad con esos motores no está garantizada.
- Latencia y throughput: no disponibles.
- Decodificación recomendada: greedy o temperatura baja (`generation_config.json` incluye `temperature=0.1` y `repetition_penalty=1.1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-fa (este) | 1,73B | no disponible | fa, en | lfm1.0 | Adaptación persa con tool calling y GRPO |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible | en (principalmente) | lfm1.0 | Modelo base; peor en persa (bpb fa_web 0,980 frente a 0,797) |
| Alternativas persas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor advierte que el modelo a menudo afirma datos incorrectos con seguridad; riesgo alto de alucinación en preguntas factuales.
- No apto para consejo médico, legal, financiero ni para sistemas críticos de seguridad.
- No ha recibido entrenamiento de seguridad ni alineación más allá del que tuviera el modelo base.
- Es un modelo no-thinking: debe pasarse `enable_thinking=False`; usarlo de otro modo puede degradar las respuestas.
- Es obligatorio usar el tokenizador del repositorio; cargar el tokenizador original de LFM3 produce resultados incorrectos en persa.
- Requiere `trust_remote_code=True` y una versión concreta de transformers (5.20.2), lo que limita la portabilidad.
- Licencia lfm1.0: conviene revisar sus términos antes de uso comercial, ya que puede imponer restricciones.
- Cobertura idiomática limitada a persa e inglés; el rendimiento en otros idiomas no está documentado.
- Los benchmarks tienen muestras pequeñas (n entre 24 y 300), por lo que la significación estadística es limitada.
- Descargas y adopción muy bajas (0 descargas, 1 like en el momento de la ficha): modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hosseinhabibi2004/LFM3-1.7B-fa
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de herramientas telefónicas en persa: https://huggingface.co/datasets/hosseinhabibi2004/phone-assistant-tools-fa
- Dataset original de herramientas telefónicas: https://huggingface.co/datasets/LiquidAI/phone-assistant-tools
- FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FinePDFs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Persian pretraining dataset: https://huggingface.co/datasets/AIgenius1/persian-pretraining-dataset
- Zoomit Persian pretraining dataset: https://huggingface.co/datasets/AIgenius1/zoomit-persian-pretraining-dataset
- TinyStories-Farsi: https://huggingface.co/datasets/taesiri/TinyStories-Farsi
- Persian-SFT-102K: https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K
- Maux-Persian-SFT-30k: https://huggingface.co/datasets/xmanii/Maux-Persian-SFT-30k
- Aya dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- apigen function calling: https://huggingface.co/datasets/argilla/apigen-function-calling
- dfm13 multilingual tool dialogue fa: https://huggingface.co/datasets/schneiderkamplab/dfm13-multilingual-tool-dialogue-fa
