# inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-2B-DomainMix-16in1 es un checkpoint multimodal de 2.274 millones de parametros (2B) publicado por inclusionAI que fusiona 16 especialistas de codigo abierto (5 LLM generales, 5 MLLM generales, 3 LLM verticales y 3 MLLM verticales), todos ellos fine-tunes del mismo modelo base Qwen/Qwen3.5-2B. La fusion se realiza mediante la tecnica ModuleFit y el resultado se distribuye en `bfloat16` como un unico checkpoint de transformers, con pipeline `image-text-to-text`.

El objetivo es concentrar en un solo modelo de 2B capacidades que normalmente obligarian a desplegar varios especialistas separados: razonamiento matematico y de codigo, SQL, seguimiento de instrucciones, OCR multilingue (tailandes, turco), parsing de documentos, grounding de GUI, traduccion, dominio clinico/medico y comercio electronico. Segun la model card, el modelo conserva el 105,48% del rendimiento general del base en el agregado Common-8 (+2,32 pp) y absorbe el 91,47% del rendimiento de los especialistas, con una mejora de +24,82 pp en razonamiento en modo thinking a 16K tokens (de 6,09 a 30,91).

Es relevante ahora porque ejemplifica una via practica de consolidacion de modelos: en lugar de servir 16 endpoints de 2B, se sirve uno solo, con licencia Apache 2.0 y compatible con endpoints, lo que reduce coste de infraestructura y complejidad operativa en despliegues pequenos o en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5 (pipeline `image-text-to-text`); detalles internos no disponibles |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion de razonamiento usa `max_tokens=16.384`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `bfloat16`) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusion (model merging) de 16 especialistas derivados del mismo checkpoint base Qwen/Qwen3.5-2B. La tecnica empleada es ModuleFit, una de las variantes de la familia UniMerge de inclusionAI (junto con CalibFlow y CADS-Flow, usadas en las variantes de 9B y 4B respectivamente). El checkpoint final se emite en `bfloat16` y mantiene la arquitectura multimodal del base, con capacidad de procesar imagen y texto.

Los 16 especialistas fusionados cubren: matematicas y razonamiento (empero-ai/Qwen3.8-2B-Distill), codigo (allenai/tmax-2b), SQL y codigo (AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B), razonamiento general (occ-ai/Qwen3.5-2B-Unloop), codigo e instrucciones (trl-lab/qwen3.5-2b-grpo-sqale), grounding de GUI y OCR (tencent/WePocketModel1.0-2B), OCR tailandes y de documentos (typhoon-ai/typhoon-ocr2-2b), OCR de documentos (AminiTech/Soma-1X-lite, infly/Infinity-Parser2-Flash), OCR turco (moganai/MoganOCR-TR), traduccion (IndexTeam/Index-Translate-2B), clinico/medico (OpenMed/Qwen3.5-2B-WSP-Clinical, OpenMed/Qwen3.5-2B-MedVL), traduccion psicologica africana (qvac/TranslatePsy-AfriSLM-2B), comercio electronico (tencent/WeMM-Ecom-2B) y un especialista adicional (Alibaba-DAMO-Academy/RynnBrain1.1-2B).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo fusionado. Los especialistas individuales pueden haber usado tecnicas como GRPO (el nombre de trl-lab/qwen3.5-2b-grpo-sqale lo sugiere), pero no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, con modo thinking (`enable_thinking=True`) evaluado a 16K tokens.
- Matematicas y razonamiento cientifico: evaluado en GSM8K, MATH-500 y GPQA-Diamond.
- Generacion de codigo: evaluado en HumanEval+ y LiveCodeBench.
- SQL y parsing estructurado, heredado del especialista de SQL.
- Seguimiento de instrucciones: evaluado en IFEval.
- Comprension multimodal imagen-texto: evaluado en MMStar, MMMU, MMBench-EN y HallusionBench.
- OCR y parsing de documentos, con especialistas para tailandes, turco y documentos genericos.
- Grounding de interfaz grafica (GUI grounding), evaluado en ScreenSpot-Pro.
- Traduccion multilingue (incluye especialistas de traduccion y traduccion psicologica africana).
- Dominio clinico/medico y comercio electronico (Chinese-EcomQA).
- Capacidades multilingues: en, zh y otros idiomas (multilingual), aunque no se detalla la lista completa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking a 16K sugiere capacidad de razonamiento extendido.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones en ingles, chino y otros idiomas, y su herencia multimodal permite adjuntar capturas o documentos del cliente para resolver incidencias sin cambiar de modelo.
- Procesamiento de documentos y facturas: gracias a los especialistas de OCR y parsing de documentos fusionados, un unico 2B puede extraer texto de PDFs escaneados, imagenes y documentos turcos o tailandeses, y devolver datos estructurados.
- Automatizacion de tareas de escritorio (GUI agents): el especialista de grounding de GUI (evaluado en ScreenSpot-Pro) permite localizar elementos de interfaz a partir de capturas de pantalla, util para RPA y agentes que operan aplicaciones.
- Generacion y revision de codigo en pipelines de CI/CD: los especialistas de codigo (HumanEval+, LiveCodeBench) permiten autocompletar, generar tests o revisar fragmentos SQL y codigo en un unico endpoint ligero.
- Asistente clinico de apoyo: los especialistas medicos (OpenMed) permiten resumir notas clinicas o responder preguntas sobre terminologia medica, siempre como apoyo y no como sustituto de criterio profesional.
- Traduccion y localizacion: los especialistas de traduccion permiten traducir contenido entre ingles, chino y otros idiomas, incluyendo textos de dominio psicologico, en un despliegue de 2B apto para entornos con recursos limitados.
- Razonamiento matematico y cientifico en modo thinking: para problemas de MATH-500 o GPQA-Diamond, activar `enable_thinking=True` con 16K tokens mejora notablemente el rendimiento frente al base (6,09 a 30,91 en el promedio de 3 benchmarks).
- Analisis de comercio electronico: el especialista WeMM-Ecom permite responder consultas sobre productos y fichas de e-commerce en chino.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (Base = Qwen3.5-2B, Merged = este modelo):

| Metrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 60,80 | 63,12 | 105,48% (+2,32 pp) |
| Absorcion LLM General (4 owners) | — | — | 91,52% |
| Absorcion LLM Vertical (3 owners) | — | — | 90,37% |
| Absorcion MLLM General (2 owners) | — | — | 78,18% |
| Absorcion MLLM Vertical (4 owners) | — | — | 98,90% |
| Absorcion global de especialistas (13 owners) | — | — | 91,47% |
| Razonamiento thinking 16K (media 3 benchmarks) | 6,09 | 30,91 | +24,82 pp |

Comparativa dentro de la familia UniMerge Domain-Mix 16-in-1:

| Modelo | Base | Metodo | Common-8 Ret. | LLM Gen | LLM Vert | MLLM Gen | MLLM Vert | Overall Abs. | 16K 3-Bench Avg |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | Qwen3.5-9B | CalibFlow | 101,15% | 99,73% | 100,19% | 98,76% | 98,92% | 99,33% | 59,63% |
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | Qwen3.5-4B | CADS-Flow | 110,62% | 94,11% | 106,71% | 94,77% | 105,66% | 98,35% | 54,30% |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | Qwen3.5-2B | ModuleFit | 105,48% | 91,52% | 90,37% | 78,18% | 98,90% | 91,47% | 30,91% |

Notas de evaluacion: Common-8 es la media de `100 x Merged/Base` en 4 benchmarks MLLM (MMStar, MMMU, MMBench-EN, HallusionBench) y 4 LLM (IFEval, C-Eval, ARC-Challenge, BBH). La absorcion se calcula como media de `100 x Merged/MaxPositiveExpert` en los benchmarks donde al menos un experto supera al base. El razonamiento 16K es la media de GPQA-Diamond (198), MATH-500 (500) y LiveCodeBench (175) con `enable_thinking=True` y `max_tokens=16.384`.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 4,5-5 GB para pesos (2,274B x 2 bytes) mas overhead de activaciones y KV cache; el repo ocupa 4,6 GB. Con cuantizacion a 8 bits bajaría a unos 2,3-3 GB y a 4 bits a unos 1,2-1,8 GB (estimacion, no confirmada en la informacion proporcionada).
- GPU recomendadas: no hay recomendaciones oficiales en la informacion proporcionada. Por tamano, cabe en GPUs consumer con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: si, en `bfloat16` en GPUs de 8 GB o superior; con cuantizacion, en GPUs de 6 GB.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada; al ser un checkpoint `safetensors` multimodal de transformers, el soporte dependera de que esos motores implementen la arquitectura Qwen3.5 multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | 2,274B | no disponible | Common-8 105,48% ret.; absorcion 91,47%; 16K thinking 30,91 | Apache 2.0 | Hugging Face |
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | Common-8 110,62% ret.; absorcion 98,35%; 16K thinking 54,30 | Apache 2.0 | Hugging Face |
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | Common-8 101,15% ret.; absorcion 99,33%; 16K thinking 59,63 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Common-8 60,80; 16K thinking 6,09 | Apache 2.0 (segun el modelo base) | Hugging Face |

Frente al base Qwen3.5-2B, la fusion mejora la retencion general y multiplica por cinco el rendimiento en razonamiento thinking a 16K. Frente a las variantes 4B y 9B de la misma familia, el 2B es mas debil en absorcion MLLM General (78,18% frente a 94,77% y 98,76%) y en razonamiento 16K (30,91 frente a 54,30 y 59,63), pero es el mas ligero y el unico que cabe comodamente en GPUs consumer de 8 GB.

## Limitaciones y advertencias

- La absorcion MLLM General es la mas baja de las cuatro cuadrantes (78,18%), lo que indica perdida de capacidades multimodales generales frente a los especialistas originales.
- El rendimiento en razonamiento thinking a 16K (30,91) es muy inferior al de las variantes 4B y 9B de la misma familia; para tareas de razonamiento complejo conviene considerar modelos mayores.
- Riesgo de alucinacion: no se han publicado tasas especificas; como todo modelo de 2B, es esperable un riesgo no trivial en dominios especializados (clinico, legal, financiero).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; los idiomas confirmados son en, zh y multilingual, sin lista completa; los especialistas de OCR cubren tailandes y turco, pero no se garantiza cobertura de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los 16 modelos base fusionados, ya que la licencia del resultado puede estar condicionada por las de los especialistas.
- Caveat para produccion: el modelo es una fusion de especialistas y no un fine-tune supervisado; el comportamiento en dominios concretos puede degradarse respecto al especialista individual, por lo que se recomienda evaluar en el caso de uso concreto antes de desplegar.
- El modelo se creo y actualizo en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni reportes de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1
- Pagina del proyecto UniMerge: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub UniMerge: https://github.com/inclusionAI/Uni-merge
- Coleccion UniMerge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1
