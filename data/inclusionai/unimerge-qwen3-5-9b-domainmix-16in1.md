# inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-9B-DomainMix-16in1 es un checkpoint multimodal de 9.653 millones de parametros (~9,65B) publicado por inclusionAI que fusiona 16 especialistas de codigo abierto —5 LLM generales, 5 MLLM generales, 3 LLM verticales y 3 MLLM verticales— todos ellos fine-tuneados desde el mismo checkpoint base, Qwen/Qwen3.5-9B. La fusion se realiza con la tecnica propietaria CalibFlow (lambda_gen=1.0, 2-Pass) y produce un unico checkpoint en bfloat16 sin necesidad de servir 16 modelos separados.

El modelo resuelve un problema practico de despliegue: consolidar capacidades muy dispersas (razonamiento, matematicas, codigo, instrucciones, grounding de GUI, OCR, traduccion, medicina, e-commerce, multilingue) en un solo artefacto de ~9,65B de parametros que conserva el rendimiento de los especialistas. Segun la model card, mantiene el 101,15% de la retencion general en el conjunto Common-8 y absorbe el 99,33% del rendimiento especializado agregado, con una mejora de +13,58 puntos porcentuales en razonamiento con modo thinking a 16K.

Es relevante ahora porque demuestra que el model merging calibrado puede sustituir a un enrutador multi-modelo en produccion con un unico endpoint compatible con la API de transformers, bajo licencia Apache 2.0 y con pesos en safetensors. El pipeline declarado es image-text-to-text, por lo que cubre tanto texto como vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, pipeline image-text-to-text) |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (se evalua con 16K en modo thinking) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusion de pesos (model merging) de 16 especialistas derivados del mismo checkpoint base Qwen/Qwen3.5-9B. Los especialistas cubren cuatro cuadrantes: LLM general (Ornith-1.5-9B, Qwen3.8-9B-Distill, Qwen3.5-9B-GRPO-ifeval-v0-think-step200, Qwythos-9B-v2, OmniCoder-9B), MLLM general (Sico-GUI-9B, clairic-flash, UI-Mate-9B, VISTA-9B, ZoomGain-9B), LLM vertical (Index-Translate-9B, HuatuoGPT-3-9B, MedChain-R1-9B) y MLLM vertical (AfriqueQwen3.5-9B-50Langs-Instruct-v1, RynnBrain1.1-9B, WeMM-Ecom-9B).

La innovacion tecnica es el metodo CalibFlow con lambda_gen=1.0 y dos pasadas, que calibra la fusion para preservar simultaneamente el rendimiento general del modelo base y la absorcion de las capacidades especializadas de cada experto. La model card reporta absorcion del 99,73% en LLM general, 100,19% en LLM vertical, 98,76% en MLLM general y 98,92% en MLLM vertical. No se detallan en la informacion disponible los datos de entrenamiento originales de cada especialista, ni el uso de RLHF o DPO en el proceso de fusion.

## Capacidades

- Generacion de texto y razonamiento general, con modo thinking evaluado a 16K tokens.
- Razonamiento matematico y resolucion de problemas (benchmarks MATH-500 y GSM8K en los especialistas fusionados).
- Generacion de codigo y evaluacion en LiveCodeBench y HumanEval+.
- Seguimiento de instrucciones (IFEval) y razonamiento complejo (BBH, ARC-Challenge).
- Capacidades multimodales: comprension de imagen y texto, grounding de interfaces graficas (ScreenSpot-Pro), OCR (olmOCR-Bench) y salida estructurada.
- Traduccion y cobertura multilingue (especialista Index-Translate-9B y AfriqueQwen3.5-9B-50Langs-Instruct-v1).
- Dominio medico y sanitario (HuatuoGPT-3-9B, MedChain-R1-9B).
- Dominio e-commerce (WeMM-Ecom-9B, Chinese-EcomQA).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita, aunque el modo thinking y los benchmarks de razonamiento lo sugieren.

## Casos de uso

- Asistente multimodal unico en produccion: un solo endpoint image-text-to-text sirve consultas de texto e imagen, evitando desplegar por separado un LLM y un MLLM. La fusion conserva el 101,15% de retencion general, por lo que el coste de consolidar es minimo.
- Automatizacion de interfaces (GUI agents): los especialistas Sico-GUI-9B, UI-Mate-9B y VISTA-9B aportan grounding en ScreenSpot-Pro; el modelo fusionado puede localizar elementos en capturas de pantalla para RPA o testing automatizado.
- Digitalizacion documental con OCR: el componente UI-Mate-9B y olmOCR-Bench permiten extraer texto de documentos e imagenes dentro del mismo modelo que despues responde preguntas sobre el contenido.
- Razonamiento matematico y cientifico en modo thinking: con 16K tokens de razonamiento, el modelo mejora +13,58 pp sobre el base en GPQA-Diamond, MATH-500 y LiveCodeBench, adecuado para tutoria o resolucion de problemas paso a paso.
- Generacion de codigo asistida: los especialistas Ornith-1.5-9B y OmniCoder-9B aportan capacidades de HumanEval+ y LiveCodeBench; el modelo puede integrarse en asistentes de IDE o revision de codigo.
- Traduccion y atencion multilingue: el especialista Index-Translate-9B y el modelo de 50 idiomas de McGill permiten atender usuarios en ingles, chino y otros idiomas desde un unico checkpoint.
- Soporte en dominio medico: HuatuoGPT-3-9B y MedChain-R1-9B habilitan triaje o respuesta a preguntas clinicas, siempre con supervision humana por el riesgo de alucinacion.
- E-commerce y catalogos: WeMM-Ecom-9B y Chinese-EcomQA permiten describir productos a partir de imagenes y responder consultas de compra.

## Benchmarks y rendimiento

| Metrica | Base | Fusionado | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 74,50 | 75,14 | 101,15% (+0,64 pp) |
| Absorcion LLM general (4 owners) | — | — | 99,73% |
| Absorcion LLM vertical (3 owners) | — | — | 100,19% |
| Absorcion MLLM general (6 owners) | — | — | 98,76% |
| Absorcion MLLM vertical (2 owners) | — | — | 98,92% |
| Absorcion especialista global (15 owners) | — | — | 99,33% |
| Razonamiento thinking 16K (media 3 benchmarks) | 46,05 | 59,63 | +13,58 pp |

Common-8 es la media de `100 × Fusionado / Base` sobre 4 benchmarks MLLM (MMStar, MMMU, MMBench-EN, HallusionBench) y 4 LLM (IFEval, C-Eval, ARC-Challenge, BBH). El bloque de razonamiento 16K promedia GPQA-Diamond (198), MATH-500 (500) y LiveCodeBench (175) con `enable_thinking=True` y `max_tokens=16.384`.

Comparativa dentro de la familia UniMerge Domain-Mix 16-in-1:

| Modelo | Base | Metodo | Common-8 Ret. | Absorcion global | 16K 3-Bench Avg |
|---|---|---|---:|---:|---:|
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | Qwen3.5-9B | CalibFlow (lambda_gen=1.0, 2-Pass) | 101,15% | 99,33% | 59,63% |
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | Qwen3.5-4B | CADS-Flow | 110,62% | 98,35% | 54,30% |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | Qwen3.5-2B | ModuleFit | 105,48% | 91,47% | 30,91% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19,3 GB de pesos (tamano del repo), por lo que se necesitan alrededor de 24 GB de VRAM para cargar el modelo completo con margen para el contexto.
- En cuantizacion de 8 bits el requisito baja a ~10-12 GB y en 4 bits a ~6-8 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para produccion; una RTX 4090 (24 GB) es suficiente para bfloat16 en inferencia de un solo usuario.
- En consumer GPU cabe en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti Super.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun el tag `endpoints_compatible`; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | 9,65B | no disponible (16K en thinking) | Common-8 101,15%, absorcion 99,33%, thinking 59,63 | Apache 2.0 | Hugging Face |
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | ~4B | no disponible | Common-8 110,62%, absorcion 98,35%, thinking 54,30 | Apache 2.0 | Hugging Face |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | ~2B | no disponible | Common-8 105,48%, absorcion 91,47%, thinking 30,91 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Common-8 74,50, thinking 46,05 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Al ser una fusion de pesos, el modelo hereda los sesgos y las tasas de alucinacion de los 16 especialistas originales; no se han publicado evaluaciones de seguridad ni de sesgo en la informacion disponible.
- La absorcion especializada es alta (99,33%) pero no perfecta: en dominios muy especificos puede rendir ligeramente por debajo del especialista individual.
- El contexto maximo no esta documentado; los resultados de razonamiento se miden a 16K tokens en modo thinking, pero no se garantiza un contexto mayor.
- Los idiomas declarados son ingles, chino y multilingue; el rendimiento en castellano no esta evaluado de forma especifica.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base de los especialistas pueden tener condiciones adicionales que conviene revisar antes de produccion.
- El uso en dominios medicos (HuatuoGPT-3-9B, MedChain-R1-9B) requiere supervision humana por el riesgo de respuestas incorrectas.
- El checkpoint ocupa 19,3 GB en bfloat16, lo que limita su despliegue en entornos con poca VRAM sin cuantizacion adicional.
- El modelo se publico el 23 de diciembre de 2026 y no tiene descargas ni validacion comunitaria significativa; conviene probarlo en entornos controlados antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Coleccion UniMerge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1
