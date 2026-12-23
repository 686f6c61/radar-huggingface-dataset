# inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1 es un checkpoint multimodal de 2.274 millones de parámetros publicado por inclusionAI que fusiona 16 modelos especializados (5 LLM generales, 5 MLLM generales, 3 LLM verticales y 3 MLLM verticales) derivados todos del mismo checkpoint base, Qwen/Qwen3.5-2B. La fusión se realiza con la técnica ModuleFit y produce un único modelo en `bfloat16` que conserva las capacidades generales del base mientras absorbe dominios muy dispares: matemáticas y razonamiento, SQL y código, OCR y parsing de documentos, GUI, medicina clínica, IA encarnada, comercio electrónico y traducción multilingüe.

El interés del modelo es de investigación y de ingeniería de despliegue: demuestra que es posible consolidar 16 especializaciones en un solo artefacto de 2B con pipeline `image-text-to-text`, evitando mantener 16 adaptadores o 16 despliegues separados. Según la model card, retiene un 105,48 % del rendimiento general del base (Common-8) y absorbe un 91,47 % del rendimiento especialista agregado, con una mejora de +24,82 puntos en razonamiento con modo thinking a 16K tokens.

El modelo está orientado a entornos con recursos limitados donde se necesita un único modelo pequeño que cubra visión, documento, código y razonamiento, y se publica con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), checkpoint fusionado mediante ModuleFit |
| Parámetros totales | 2.274.069.824 (2,27B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; la card evalúa razonamiento con modo thinking a 16K tokens |
| Tipos de cuantización | no disponible (checkpoint publicado en `bfloat16`; repo de 4,6 GB) |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusión de pesos (*model merging*) de 16 especialistas que comparten el mismo checkpoint base, Qwen/Qwen3.5-2B. La técnica empleada es ModuleFit, un método de fusión a nivel de módulo que combina los pesos de los expertos seleccionando o ajustando la contribución de cada módulo para preservar el rendimiento general del base mientras se absorben las capacidades de dominio. El resultado se exporta como un único checkpoint `bfloat16` compatible con `transformers` y con el pipeline `image-text-to-text`.

Los 16 expertos fusionados cubren: matemáticas y razonamiento (empero-ai/Qwen3.8-2B-Distill, occ-ai/Qwen3.5-2B-Unloop), código y SQL (allenai/tmax-2b, AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, trl-lab/qwen3.5-2b-grpo-sqale), GUI y OCR (tencent/WePocketModel1.0-2B, typhoon-ai/typhoon-ocr2-2b, moganai/MoganOCR-TR), parsing de documentos (infly/Infinity-Parser2-Flash), medicina clínica (OpenMed/Qwen3.5-2B-WSP-Clinical, OpenMed/Qwen3.5-2B-MedVL), IA encarnada (Alibaba-DAMO-Academy/RynnBrain1.1-2B, AminiTech/Soma-1X-lite), comercio electrónico (tencent/WeMM-Ecom-2B) y traducción (IndexTeam/Index-Translate-2B, qvac/TranslatePsy-AfriSLM-2B). No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO en los expertos, aunque al menos uno de los expertos (trl-lab/qwen3.5-2b-grpo-sqale) indica GRPO en su nombre.

## Capacidades

- Generación de texto y razonamiento, con modo thinking evaluado a 16K tokens de presupuesto.
- Razonamiento matemático (GSM8K, MATH-500, GPQA-Diamond en la evaluación).
- Generación de código (HumanEval+, LiveCodeBench) y consultas SQL.
- Comprensión de imagen y texto (pipeline `image-text-to-text`, MLLM/VLM).
- OCR y parsing de documentos, incluido OCR en tailandés según el experto fusionado.
- Grounding de interfaces gráficas (GUI, ScreenSpot-Pro).
- Dominio médico y clínico.
- Dominio de comercio electrónico (Chinese-EcomQA).
- IA encarnada / embodied AI.
- Traducción multilingüe.
- Capacidades multilingües con foco en inglés y chino.
- Seguimiento de instrucciones (IFEval en la evaluación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking a 16K sugiere capacidad de razonamiento extendido.

## Casos de uso

- Digitalización de documentos y facturas: el modelo integra OCR y parsing de documentos en un único checkpoint de 2B, por lo que puede extraer texto y estructurarlo en una sola pasada sobre imágenes de documentos sin orquestar dos modelos distintos.
- Automatización de tareas de escritorio y GUI: el experto de grounding de GUI permite localizar elementos en pantallas (evaluado en ScreenSpot-Pro), útil para agentes que operan interfaces gráficas en entornos con presupuesto de cómputo reducido.
- Asistente de consultas SQL sobre bases de datos internas: la fusión incluye un especialista en SQL y código, de modo que el modelo puede traducir preguntas en lenguaje natural a consultas SQL y explicar el resultado.
- Triage clínico de apoyo: los expertos de OpenMed aportan capacidades de dominio médico y clínico; el modelo puede resumir notas clínicas y responder preguntas sobre ellas, siempre con supervisión humana dado el riesgo de alucinación.
- Atención al cliente multilingüe en comercio electrónico: cubre chino, inglés y multilingüe, además de un experto de e-commerce (Chinese-EcomQA), lo que permite gestionar consultas de producto y pedidos en varios idiomas.
- Traducción automática en producción: los especialistas Index-Translate-2B y TranslatePsy-AfriSLM-2B permiten ofrecer traducción multilingüe dentro del mismo modelo que atiende el resto de tareas, simplificando el despliegue.
- Razonamiento matemático y resolución de problemas en modo thinking: con 16K tokens de presupuesto de razonamiento, el modelo mejora de 6,09 a 30,91 en la media de GPQA-Diamond, MATH-500 y LiveCodeBench respecto al base, adecuado para tutoría o verificación de cálculos.
- Robótica y IA encarnada en dispositivos: los expertos RynnBrain1.1-2B y Soma-1X-lite aportan capacidades de embodied AI en un modelo de 2B que puede ejecutarse en hardware de borde.

## Benchmarks y rendimiento

| Métrica | Base | Fusionado | Resultado |
|---|---:|---:|---:|
| Retención general (Common-8) | 60,80 | 63,12 | 105,48 % (+2,32 pp) |
| Absorción LLM general (4 propietarios) | — | — | 91,52 % |
| Absorción LLM vertical (3 propietarios) | — | — | 90,37 % |
| Absorción MLLM general (2 propietarios) | — | — | 78,18 % |
| Absorción MLLM vertical (4 propietarios) | — | — | 98,90 % |
| Absorción especialista global (13 propietarios) | — | — | 91,47 % |
| Razonamiento thinking 16K (media 3 benchmarks) | 6,09 | 30,91 | +24,82 pp |

Notas de la card: Common-8 es la media de `100 × Fusionado / Base` sobre 4 benchmarks MLLM (MMStar, MMMU, MMBench-EN, HallusionBench) y 4 LLM (IFEval, C-Eval, ARC-Challenge, BBH). La absorción especialista se reporta como media de `100 × Fusionado / MejorExpertoPositivo` en los benchmarks donde al menos un experto supera al base; los totales combinados son 91,03 % LLM (7 propietarios) y 91,99 % MLLM (6 propietarios). El razonamiento 16K es la media de GPQA-Diamond (198 ítems), MATH-500 (500 ítems) y LiveCodeBench (175 ítems) con `enable_thinking=True` y `max_tokens=16.384`.

Comparativa de la familia DomainMix 16in1 publicada en la card:

| Modelo | Base | Método | Common-8 Ret. | LLM Gen | LLM Vert | MLLM Gen | MLLM Vert | Abs. global | Media 3-Bench 16K |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | Qwen3.5-9B | CalibFlow (λ_gen=1.0, 2-Pass) | 101,15 % | 99,73 % | 100,19 % | 98,76 % | 98,92 % | 99,33 % | 59,63 % |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | Qwen3.5-4B | CADS-Flow | 110,62 % | 94,11 % | 106,71 % | 94,77 % | 105,66 % | 98,35 % | 54,30 % |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (este) | Qwen3.5-2B | ModuleFit | 105,48 % | 91,52 % | 90,37 % | 78,18 % | 98,90 % | 91,47 % | 30,91 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint está en `bfloat16` con 2,27B parámetros, lo que supone aproximadamente 4,5 GB solo de pesos en precisión completa; el repositorio ocupa 4,6 GB. En cuantización de 8 bits se situaría en torno a 2,3-2,5 GB y en 4 bits en torno a 1,3-1,5 GB (estimación, no confirmada por la información disponible).
- GPU recomendadas: por tamaño, el modelo cabe en GPUs de consumo como RTX 4090, RTX 4080 o RTX 3090 en `bfloat16`; también en A100, H100 y L40S para despliegues con mayor concurrencia.
- Cabe en consumer GPU: sí, en `bfloat16` en tarjetas con 8 GB o más de VRAM (estimación), y con holgura en 16 GB o más.
- Opciones de despliegue: la card indica compatibilidad con `transformers` y con `endpoints_compatible`. No se especifican en la información disponible soporte de vLLM, llama.cpp, Ollama o TGI; al ser un pipeline `image-text-to-text`, conviene verificar el soporte multimodal del motor elegido.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---:|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (este) | 2,27B | no disponible (evaluación a 16K) | Apache 2.0 | Fusión de 16 especialistas multimodales | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Apache 2.0 (según la familia Qwen) | Modelo base multimodal | Hugging Face |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | ~4B | no disponible | Apache 2.0 | Misma fusión 16in1 con CADS-Flow | Hugging Face |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9B | no disponible | Apache 2.0 | Misma fusión 16in1 con CalibFlow | Hugging Face |

El 2B es el miembro más pequeño de la familia DomainMix 16in1: pierde rendimiento frente al 4B y al 9B en absorción MLLM general (78,18 % frente a 94,77 % y 98,76 %) y en razonamiento 16K (30,91 frente a 54,30 y 59,63), pero mantiene una retención general superior al base (105,48 %) y reduce los requisitos de memoria a menos de la mitad que el 4B.

## Limitaciones y advertencias

- La absorción de capacidades MLLM generales es la más baja de las cuatro cuadrantes (78,18 %), lo que sugiere pérdida apreciable en tareas visuales generales respecto a los expertos de origen.
- El razonamiento a 16K mejora mucho respecto al base (6,09 → 30,91), pero sigue muy por debajo de los modelos 4B y 9B de la misma familia (54,30 y 59,63), por lo que no es adecuado para tareas de razonamiento complejo de alta exigencia.
- Riesgo de alucinación inherente a modelos de 2B, especialmente en dominios verticales como medicina o comercio electrónico; la fusión no elimina la necesidad de verificación humana.
- Idiomas declarados: inglés, chino y multilingüe; no se detalla la cobertura del resto de idiomas, por lo que el rendimiento fuera de en y zh es incierto.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los 16 modelos base fusionados deben verificarse individualmente antes de un despliegue comercial.
- La model card no documenta la longitud de contexto nativa ni los tipos de cuantización soportados; conviene validar ambos antes de producción.
- El número de descargas y likes es 0 en el momento de la consulta y el modelo se creó en diciembre de 2026, por lo que la validación comunitaria es todavía escasa.
- No se especifican en la información disponible el soporte de tool calling ni de despliegue en vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
