# inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1 es un checkpoint multimodal de 9.653 millones de parámetros obtenido mediante el método de fusión de modelos Uni-Merge (variante CalibFlow, λ_gen=1.0, 2-Pass) desarrollado por inclusionAI. El modelo integra en un único checkpoint en `bfloat16` dieciséis especialistas de código abierto —cinco LLM generales, cinco MLLM generales, tres LLM verticales y tres MLLM verticales— todos ellos ajustados finamente a partir de la misma base, Qwen/Qwen3.5-9B.

El objetivo es resolver un problema habitual en el despliegue de modelos: mantener un único modelo que conserve las capacidades generales de la base mientras absorbe competencias verticales muy dispares (razonamiento matemático, código, instrucciones, GUI grounding, OCR, razonamiento espacial, medicina, robótica encarnada, comercio electrónico y traducción multilingüe) sin necesidad de servir dieciséis modelos separados. Según la model card, el checkpoint retiene el 101,15 % del rendimiento general de la base en el conjunto Common-8 y absorbe de media el 99,33 % del rendimiento de los especialistas, con una mejora de +13,58 puntos porcentuales en razonamiento con modo thinking a 16K.

Es relevante ahora porque demuestra que la fusión de pesos calibrada puede sustituir a pipelines de enrutamiento o ensembles en despliegues multimodales de 9B, con una única licencia Apache 2.0 y un único endpoint compatible con la API de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, pipeline image-text-to-text); detalles internos de capas no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (se evalua con modo thinking a 16.384 tokens de generacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el checkpoint publicado esta en bfloat16 |
| Idiomas soportados | Ingles, chino y multilingue (etiquetas `en`, `zh`, `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de fusionar por pesos dieciséis especialistas derivados de Qwen/Qwen3.5-9B. La mitad son modelos de lenguaje (Ornith-1.5-9B para codigo y razonamiento, Qwen3.8-9B-Distill para matematicas, Qwen3.5-9B-GRPO-ifeval-v0-think-step200 para seguimiento de instrucciones, Qwythos-9B-v2 para razonamiento general y OmniCoder-9B para codigo) y la otra mitad multimodales (Sico-GUI-9B para GUI grounding, clairic-flash, UI-Mate-9B, VISTA-9B, ZoomGain-9B, RynnBrain1.1-9B, WeMM-Ecom-9B, entre otros). Los especialistas verticales cubren medicina (HuatuoGPT-3-9B, MedChain-R1-9B), traduccion (Index-Translate-9B) y multilingue africano (AfriqueQwen3.5-9B-50Langs-Instruct-v1).

La innovacion tecnica es el metodo de fusion: CalibFlow con λ_gen=1.0 y dos pasadas (2-Pass), que calibra la combinacion de pesos para preservar el rendimiento general de la base mientras maximiza la absorcion de cada especialista. La model card reporta metricas de absorcion por cuadrante (LLM General 99,73 %, LLM Vertical 100,19 %, MLLM General 98,76 %, MLLM Vertical 98,92 %), calculadas como la media de `100 × Merged / MaxPositiveExpert` sobre los benchmarks donde al menos un experto supera a la base. No se detallan en la informacion disponible los datos de entrenamiento originales de cada especialista ni si hubo RLHF o DPO en la base Qwen3.5-9B.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con evaluacion especifica a 16.384 tokens de generacion.
- Razonamiento matematico (benchmarks MATH-500 y GSM8K en los especialistas fusionados).
- Generacion y comprension de codigo (HumanEval+, LiveCodeBench).
- Seguimiento de instrucciones (IFEval).
- Capacidades multimodales de imagen a texto: OCR (olmOCR-Bench), GUI grounding (ScreenSpot-Pro), razonamiento espacial (vstar) y comprension visual general (MMStar, MMMU, MMBench-EN, HallusionBench).
- Dominio medico y clinico, incluyendo cadenas de razonamiento medico (MedChain-R1).
- IA encarnada (embodied AI) y agentes de interfaz grafica (GUI agents).
- Comercio electronico en chino (Chinese-EcomQA).
- Traduccion multilingue y cobertura de decenas de idiomas africanos via AfriqueQwen.
- Soporte de tool calling y function calling: no se menciona explicitamente en la informacion proporcionada; debe verificarse en la documentacion de la base Qwen3.5-9B.

## Casos de uso

- Agentes de interfaz grafica: el modelo integra Sico-GUI-9B y UI-Mate-9B, por lo que puede interpretar capturas de pantalla y localizar elementos para automatizar flujos de escritorio o web, evaluado en ScreenSpot-Pro.
- Digitalizacion de documentos con OCR: la fusion de ZoomGain-9B y especialistas MLLM permite extraer texto de imagenes y documentos, evaluado en olmOCR-Bench, adecuado para pipelines de archivo y facturacion.
- Asistencia clinica y triaje: la inclusion de HuatuoGPT-3-9B y MedChain-R1-9B aporta razonamiento medico en chino e ingles, util para resumen de historiales o preguntas frecuentes sanitarias con supervision humana.
- Copiloto de programacion: OmniCoder-9B y Ornith-1.5-9B aportan generacion de codigo y razonamiento; el modelo puede integrarse en editores o revisiones de PR, con evaluacion en HumanEval+ y LiveCodeBench.
- Traduccion y atencion multilingue: Index-Translate-9B y AfriqueQwen3.5-9B-50Langs-Instruct-v1 permiten atender usuarios en ingles, chino y decenas de idiomas africanos desde un unico endpoint.
- Automatizacion de comercio electronico: WeMM-Ecom-9B aporta comprension de producto y consultas de e-commerce en chino, evaluado en Chinese-EcomQA, para fichas de producto y atencion al cliente.
- Robotica y agentes encarnados: RynnBrain1.1-9B y VISTA-9B permiten razonamiento espacial y planificacion en entornos fisicos simulados, evaluado en vstar.
- Razonamiento matemático y cientifico: Qwen3.8-9B-Distill y Qwythos-9B-v2 cubren GSM8K, MATH-500 y GPQA-Diamond, util para tutoria o resolucion de problemas con modo thinking.

## Benchmarks y rendimiento

| Metrica | Base | Fusionado | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 74,50 | 75,14 | 101,15 % (+0,64 pp) |
| Absorcion LLM General (4 propietarios) | — | — | 99,73 % |
| Absorcion LLM Vertical (3 propietarios) | — | — | 100,19 % |
| Absorcion MLLM General (6 propietarios) | — | — | 98,76 % |
| Absorcion MLLM Vertical (2 propietarios) | — | — | 98,92 % |
| Absorcion global de especialistas (15 propietarios) | — | — | 99,33 % |
| Razonamiento thinking 16K (media de 3 benchmarks) | 46,05 | 59,63 | +13,58 pp |

El conjunto Common-8 es la media de `100 × Merged / Base` sobre cuatro benchmarks MLLM (MMStar, MMMU, MMBench-EN, HallusionBench) y cuatro LLM (IFEval, C-Eval, ARC-Challenge, BBH). El bloque de razonamiento thinking 16K promedia GPQA-Diamond (198 items), MATH-500 (500 items) y LiveCodeBench (175 items) con `enable_thinking=True` y `max_tokens=16.384`.

Comparativa dentro de la familia DomainMix 16in1:

| Modelo | Base | Metodo | Common-8 Ret. | Absorcion global | 16K 3-Bench Avg |
|---|---|---:|---:|---:|---:|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | Qwen3.5-9B | CalibFlow (λ_gen=1.0, 2-Pass) | 101,15 % | 99,33 % | 59,63 % |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | Qwen3.5-4B | CADS-Flow | 110,62 % | 98,35 % | 54,30 % |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | Qwen3.5-2B | ModuleFit | 105,48 % | 91,47 % | 30,91 % |

## Requisitos de hardware

- El checkpoint publicado ocupa 19,3 GB en el repositorio del Hub, en `bfloat16`, con 9.653 millones de parametros.
- VRAM estimada para inferencia en bfloat16: aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y vision encoder; en la practica se recomienda una GPU de 24 GB o superior.
- En cuantizacion de 8 bits el peso baja a unos 10 GB; en 4 bits, a unos 5-6 GB, aunque la model card no publica cuantizaciones oficiales y habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado; GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con la API de inferencia (`endpoints_compatible`), y presumiblemente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9,65 B | No disponible | Common-8 101,15 % ret.; 16K thinking 59,63 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible | Common-8 74,50; 16K thinking 46,05 | Apache 2.0 (base declarada) | Hugging Face |
| Uni-Merge-Qwen3.5-9B-General-10in1 | ~9 B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | ~4 B | No disponible | Common-8 110,62 %; 16K thinking 54,30 % | Apache 2.0 | Hugging Face |

La comparativa directa con otros modelos de 9B multimodales de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de fusion de pesos: el rendimiento en dominios no cubiertos por los dieciséis especialistas puede degradarse respecto a la base; la retencion general medida es del 101,15 % en Common-8, pero no hay garantia fuera de esos benchmarks.
- Riesgo de alucinacion inherente a los modelos de lenguaje y a la fusion de especialistas medicos y de GUI, donde los errores pueden tener consecuencias graves; requiere supervision humana en entornos clinicos y de automatizacion.
- Cobertura de idiomas limitada a ingles, chino y multilingue declarado; el comportamiento en castellano no esta evaluado en la informacion disponible.
- La model card solo detalla evaluacion en benchmarks concretos; no hay datos de sesgos, robustez adversarial ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base y especialistas fusionados pueden tener condiciones adicionales que conviene revisar antes de produccion.
- El checkpoint pesa 19,3 GB y no se publican cuantizaciones oficiales, lo que complica el despliegue en GPUs de consumo.
- No se confirma soporte explicito de tool calling ni function calling en la informacion proporcionada.
- Los resultados de absorcion de especialistas son metricas relativas al mejor experto positivo, no comparaciones absolutas contra modelos externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Pagina del proyecto Uni-Merge: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub Uni-Merge: https://github.com/inclusionAI/Uni-merge
- Coleccion Uni-Merge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Especialistas fusionados (repositorios citados en la model card): ornith-ai/Ornith-1.5-9B, empero-ai/Qwen3.8-9B-Distill, ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, empero-ai/Qwythos-9B-v2, Tesslate/OmniCoder-9B, microsoft/Sico-GUI-9B, Cloudflare/clairic-flash, tencent/UI-Mate-9B, inclusionAI/VISTA-9B, inclusionAI/ZoomGain-9B, IndexTeam/Index-Translate-9B, FreedomIntelligence/HuatuoGPT-3-9B, McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1, adidukrembzuai/MedChain-R1-9B, Alibaba-DAMO-Academy/RynnBrain1.1-9B, tencent/WeMM-Ecom-9B (todos en https://huggingface.co/<repo>).
