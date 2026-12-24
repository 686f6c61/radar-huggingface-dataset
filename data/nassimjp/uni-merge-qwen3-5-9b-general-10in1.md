# nassimjp/Uni-Merge-Qwen3.5-9B-General-10in1

## Resumen
Uni-Merge-Qwen3.5-9B-General-10in1 es un checkpoint multimodal (image-text-to-text) de 9B parámetros publicado por el usuario nassimjp, construido fusionando diez especialistas abiertos —cinco LLM y cinco MLLM— derivados todos del mismo punto de partida, Qwen/Qwen3.5-9B. La fusión se realiza con CADS-Flow, un método de model merging sin entrenamiento, y produce un único checkpoint en bfloat16 que conserva las capacidades generales del modelo base mientras absorbe dominios específicos: matemáticas y razonamiento, código, seguimiento de instrucciones, GUI grounding, OCR, salida estructurada y razonamiento espacial.

El modelo es relevante por su enfoque de agregación multi-dominio: en lugar de elegir un único fine-tuning, combina diez expertos especializados en un solo artefacto desplegable, con una retención general (Common-8) del 101,62 % respecto al base y una absorción global de especialistas del 102,71 %. Los diez expertos participantes son Ornith-1.5-9B, Qwen3.8-9B-Distill, Qwen3.5-9B-GRPO-ifeval-v0-think-step200, Qwythos-9B-v2, OmniCoder-9B, Sico-GUI-9B, clairic-flash, UI-Mate-9B, VISTA-9B y ZoomGain-9B.

La ficha corresponde a una publicación reciente (creada y actualizada el 24 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, un tamaño de repositorio de 19,3 GB y licencia Apache-2.0. El autor publica además variantes de la misma familia en 4B y 2B, bajo la cuenta inclusionAI.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B base); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible explícitamente; se han evaluado razonamientos en modo thinking con 16K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de ~9,65 mil millones de parámetros, y se obtiene mediante CADS-Flow, una técnica de fusión de checkpoints sin entrenamiento adicional. Los diez expertos fusionados proceden del mismo checkpoint base y aportan cada uno un dominio distinto: Ornith-1.5-9B (código y razonamiento), Qwen3.8-9B-Distill (matemáticas y razonamiento), Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), Qwythos-9B-v2 (razonamiento general), OmniCoder-9B (código), Sico-GUI-9B (GUI grounding), clairic-flash (salida estructurada), UI-Mate-9B (OCR y GUI grounding), VISTA-9B (GUI grounding) y ZoomGain-9B (razonamiento espacial).

No se proporcionan datos sobre el proceso de fusión (coeficientes, flujos, pasos), ni sobre el entrenamiento original del modelo base, más allá de la evolución que se reporta en las métricas de absorción y retención. El modo `enable_thinking=True` está documentado como activable en inferencia, con `max_tokens=16.384` para tareas de razonamiento, lo que sugiere soporte de estilo thinking, aunque la model card no detalla su implementación interna.

## Capacidades
- Generación de texto en inglés y chino con especialización en razonamiento, matemáticas y código.
- Seguimiento de instrucciones estricto, absorbido del experto GRPO-ifeval.
- Razonamiento en modo thinking (16K tokens de decodificación) con ganancias notables frente al base en GPQA-Diamond, MATH-500 y LiveCodeBench.
- Visión multimodal: comprensión de imagen y texto, útil para OCR, análisis de capturas de pantalla, diagramas y documentos.
- GUI grounding: identificación de elementos de interfaz y resolución de tareas tipo agente sobre pantallas.
- Razonamiento espacial: tareas tipo ZoomBench, vstar y HR-Bench-4K.
- Salida estructurada (JSON y formatos similares) según el experto clairic-flash.
- No se documenta soporte explícito de tool calling ni de audio en la información disponible.

## Casos de uso
- Agentes GUI para automatización de tareas en escritorio y navegador: el modelo puede localizar elementos en capturas (ScreenSpot-Pro) y encadenar acciones sobre interfaces.
- Procesado OCR de documentos y facturas: utilizable en pipelines que requieren extracción de texto y tablas desde imágenes en inglés y chino.
- Asistentes de programación en producción: soporta generación y razonamiento de código evaluado en HumanEval+ y LiveCodeBench, apto para sugerencias y revisión en repositorios.
- Razonamiento matemático extendido: pensado para problemas tipo MATH-500 y GPQA-Diamond con 16K tokens de decodificación en modo thinking.
- Razonamiento sobre imágenes de alta resolución: tareas de percepción espacial y comparación de regiones (ZoomBench, vstar, HR-Bench-4K) en aplicaciones de inspección visual.
- Atención al cliente en entornos con imágenes: permite responder a consultas que combinan texto y capturas o diagramas, útil para soporte técnico en inglés y chino.
- Extracción de datos estructurados: generación de JSON validable a partir de entradas multimodales, útil para integración con APIs y bases de datos.

## Benchmarks y rendimiento
Los datos publicados en la información disponible muestran las métricas agregadas y una tabla parcial por benchmark:

| Metrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| General Retention (Common-8) | 74,50 | 75,60 | 101,62 % (+1,11 pp) |
| LLM Specialist Absorption (4 owners) | — | — | 108,81 % |
| MLLM Specialist Absorption (6 owners) | — | — | 98,64 % |
| Overall Specialist Absorption (10 owners) | — | — | 102,71 % |
| 16K Thinking Reasoning (3-Bench Avg) | 46,05 | 69,73 | +23,68 pp |

Desglose parcial por benchmark (Common-8):

| Benchmark | Modalidad | Base | Expert Mean | Best Expert | Merged | Retention (M/B) |
|---|---:|---:|---:|---:|---:|---:|
| MMStar | MLLM | 67,53 | 65,97 | 70,20 | 70,80 | 104,84 % |
| MMMU | MLLM | — | — | — | — | — |

Los resultados de MMMU y del resto de benchmarks (MMBench-EN, HallusionBench, IFEval, C-Eval, ARC-Challenge, BBH, GPQA-Diamond, MATH-500, LiveCodeBench) no se han detallado en la información disponible más allá de su agregación en las métricas anteriores.

## Requisitos de hardware
- VRAM estimada: los pesos en bfloat16 ocupan aproximadamente 19,3 GB, por lo que se requiere una GPU con al menos ~24 GB de VRAM para el checkpoint completo, o bien cuantización (no se listan formatos disponibles) para entornos menores.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para inferencia en bfloat16 o cuantizado.
- En GPU de consumo cabe con un modelo como la RTX 4090 en bfloat16, o en GPUs de 16-24 GB si se dispone de cuantización (no documentada en la model card).
- Despliegue: compatible con transformers (librería declarada), y por pipeline image-text-to-text es apto para servidores compatibles con la API de OpenAI (endpoints compatibles); no se documentan configuraciones oficiales para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Common-8 Ret. | Abs. Global | 16K 3-Bench Avg | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 (este) | 9,65 B | no disponible | 101,62 % | 102,71 % | 69,73 % | Apache-2.0 |
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4 B (aprox.) | no disponible | 113,73 % | 95,47 % | 57,06 % | Apache-2.0 (verificar en su repo) |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2 B (aprox.) | no disponible | 104,91 % | 93,39 % | 40,04 % | Apache-2.0 (verificar en su repo) |
| Qwen3.5-9B (base) | 9,65 B | no disponible | 74,50 (base) | — | 46,05 % | Apache-2.0 (según el modelo base) |

Las variantes 4B y 2B pertenecen a la misma familia y método; las métricas de absorción y retención son las reportadas por la model card. No se dispone de datos comparativos adicionales frente a otros modelos multimodales de tamaño similar.

## Limitaciones y advertencias
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información proporcionada; hereda los sesgos del modelo base Qwen3.5-9B y de los diez expertos fusionados.
- Alucinación: el modelo combina diez especialistas, lo que puede introducir inconsistencias o conflictos en dominios no cubiertos; no hay evaluación específica de factualidad reportada.
- Idiomas: solo están declarados inglés (en) y chino (zh); el uso en español u otros idiomas no cuenta con soporte explícito ni evaluación.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar que los modelos base y los expertos fusionados también lo permitan (los repositorios de los expertos son externos a esta ficha).
- Producción: la publicación tiene cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni comunidad que la respalde. El tamaño del repositorio (19,3 GB) y la ausencia de formatos cuantizados documentados dificultan el despliegue en entornos limitados.
- La fusión sin entrenamiento no garantiza el mantenimiento de todas las capacidades de cada experto; las métricas de absorción MLLM (98,64 %) indican ligeras pérdidas frente a los mejores expertos en algunas tareas.
- No se documentan pesos cuantizados oficiales ni guías de despliegue para vLLM, llama.cpp o TGI.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nassimjp/Uni-Merge-Qwen3.5-9B-General-10in1
- Página del proyecto Uni-merge: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub del toolkit: https://github.com/inclusionAI/Uni-merge
- Colección en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Expertos fusionados: https://huggingface.co/ornith-ai/Ornith-1.5-9B, https://huggingface.co/empero-ai/Qwen3.8-9B-Distill, https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, https://huggingface.co/empero-ai/Qwythos-9B-v2, https://huggingface.co/Tesslate/OmniCoder-9B, https://huggingface.co/microsoft/Sico-GUI-9B, https://huggingface.co/Cloudflare/clairic-flash, https://huggingface.co/tencent/UI-Mate-9B, https://huggingface.co/inclusionAI/VISTA-9B, https://huggingface.co/inclusionAI/ZoomGain-9B
