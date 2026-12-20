# Firworks/Muse-Glimmer-1.5-30B-awq

## Resumen

Muse-Glimmer-1.5-30B-awq es una cuantizacion AWQ W4A16 del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Firworks. Se trata de una variante de 30.000 millones de parametros con arquitectura de decoder de texto de 52 capas mas un encoder de percepcion visual (ViT-G/14 de 50 capas), orientada a tareas image-text-to-text: generacion de texto, razonamiento, codigo, matematicas y comprension de imagenes.

El valor principal de esta version es la reduccion de peso: pasa de 59,55 GB en BF16 a 22,20 GB (-62,7 %), manteniendo en BF16 el encoder visual, los embeddings, el lm_head (vocabulario de 202.048 tokens) y todas las RMSNorms. Las capas lineales del decoder de texto se cuantizan a INT4 simetrico con group_size=128, usando calibracion AWQ con imatrix_mse sobre 262.144 tokens y exportando en formato compressed-tensors pack-quantized listo para kernels Marlin en vLLM y SGLang.

Es relevante porque permite servir un modelo multimodal de 30B en una sola GPU de 24 GB (RTX 4090, L40S) o en A100/H100 con margen para contexto largo, con una perdida de calidad medida y documentada frente al BF16 original (KL de 0,054 en WikiText-2 y 0,261 en Code+Math).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de texto transformer de 52 capas + encoder de vision ViT-G/14 de 50 capas (vision_tower, vision_adapter, vision_projection); clase MuseGlimmerForConditionalGeneration |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor de --max-model-len en el ejemplo de vLLM) |
| Tipos de cuantizacion | AWQ W4A16 (INT4 simetrico, group_size=128, activaciones en BF16/FP16); componentes criticos en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors pack-quantized, compatible con Marlin |

## Arquitectura y entrenamiento

El modelo base combina un decoder de texto de 52 capas con un encoder visual ViT-G/14 de 50 capas y un adaptador/proyeccion que conecta ambos dominios. La cuantizacion se aplica solo a las lineales del decoder: 416 tensores empaquetados en INT4 (q/k/v/o_proj, self_attn.gate_proj y mlp.{gate,up,down}_proj de las 52 capas), que suman 12,58 GB. El resto (1.436 tensores, 9,62 GB) permanece en BF16: encoder visual, embed_tokens, lm_head, RMSNorms y escalas de grupo.

El proceso de cuantizacion se ejecuto con LLM Compressor 0.16.0 y compressed-tensors 0.21.0 sobre una A100-SXM4-80GB, de forma secuencial capa por capa, con AWQTransformModifier (duo_scaling=True) mapeando modulos nativos del modelo base, seguido de cuantizacion de pesos con imatrix_mse. La calibracion uso 262.144 tokens (256 x 1.024) de un mix disjunto: 35 % codigo (Magicoder-OSS-Instruct-75K), 25 % matematicas y razonamiento (NuminaMath-CoT), 25 % chat multiturno (ultrachat_200k) y 15 % prosa (fineweb-edu). No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat y parametro reasoning_effort configurable (low, medium, high, xhigh).
- Razonamiento multi-paso y matematicas: verificado en la ficha con una derivacion exacta de 347 x 28 = 9716.
- Generacion de codigo: verificado con una implementacion correcta de is_balanced basada en pila.
- Comprension de imagenes (image-text-to-text): descripcion precisa de imagenes sinteticas con formas y colores.
- Tool calling / function calling: soportado en vLLM mediante --enable-auto-tool-choice y --tool-call-parser muse_glimmer.
- Razonamiento de agentes multi-paso: el parser de razonamiento muse_glimmer y el modo reasoning_effort permiten separar trazas de pensamiento de la respuesta final.
- Contexto largo de hasta 131.072 tokens con chunked prefill y prefix caching en vLLM.
- Multilingue: limitado a ingles segun la metadata del modelo.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto y chat multiturno, el modelo puede mantener conversaciones largas con historial extenso y documentacion de producto inyectada, en una sola GPU de 24 GB gracias a los 22,20 GB de pesos.
- Generacion de codigo en produccion: soporta tool calling y parser de razonamiento en vLLM, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que ejecutan herramientas y validan codigo generado.
- Analisis de documentos con imagenes: el encoder ViT-G/14 permite extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos combinando vision y texto.
- Asistentes de matematicas y razonamiento: el modo reasoning_effort alto y la verificacion en GSM8K/MBPP lo hacen adecuado para tutoria paso a paso o resolucion de problemas con traza explicita.
- Servicio de inferencia self-hosted economico: al caber en RTX 4090 o L40S con kernels Marlin W4A16, es una opcion para desplegar un modelo multimodal de 30B con vLLM o SGLang sin infraestructura de 80 GB.
- Procesamiento por lotes de evaluacion de calidad: la reduccion de 59,55 GB a 22,20 GB permite ejecutar evaluaciones comparativas de modelos o generacion masiva de datos sinteticos con menor huella de memoria.
- Agentes con acceso a herramientas: el soporte de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs, ejecutan calculos y devuelven respuestas estructuradas.

## Benchmarks y rendimiento

La ficha del autor publica evaluaciones de fidelidad frente al BF16 original en conjuntos disjuntos (WikiText-2 test con 15.345 tokens; Code+Math con 8.184 tokens de gsm8k test + mbpp sanitized test):

| Modelo / variante | Tamano de pesos | WikiText-2 PPL | WikiText-2 KL | WikiText-2 Top-1 | Code+Math PPL | Code+Math KL | Code+Math Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-1.5-30B (BF16) | 59,55 GB | 8,5855 | 0,00000 | 100,00 % | 6,8474 | 0,00000 | 100,00 % |
| Muse-Glimmer-1.5-30B-fp8 (FP8_BLOCK W8A8) | 34,39 GB | 8,6161 | 0,00625 | 96,61 % | 6,6979 | 0,09607 | 95,34 % |
| Muse-Glimmer-1.5-30B-awq (AWQ W4A16) | 22,20 GB | 8,9124 | 0,05399 | 90,29 % | 6,4685 | 0,26064 | 90,53 % |
| Muse-Glimmer-1.5-30B-mxfp4 (MXFP4A16) | 22,59 GB | 8,8962 | 0,06060 | 90,04 % | 7,1020 | 0,32226 | 88,03 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 22,20 GB (20,68 GiB); con KV cache y overhead de vLLM se recomienda al menos 24 GB para contextos cortos y 40-80 GB para contextos muy largos.
- GPU recomendadas: A100-SXM4-80GB (usada para la cuantizacion), H100/H200, L40S, RTX 4090 (24 GB, justa para contexto moderado), GB10, B100/B200 y RTX 50xx.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contextos moderados; en RTX 3090 (24 GB) tambien cabe, con menos margen.
- Opciones de despliegue: vLLM (recomendado, con kernels Marlin W4A16), SGLang y transformers (AutoModelForImageTextToText); no se menciona soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; solo se indica que usa kernels Marlin W4A16 de alta velocidad en Ampere, Ada, Hopper y Blackwell.
- Requisito de software: vLLM con el PR #75696 (o SGLang con el PR #59492) para soporte nativo de Muse Glimmer 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-awq (este) | 30B | 131.072 | 22,20 GB | Apache 2.0 | INT4 W4A16, Marlin, multimodal |
| Muse-Glimmer-1.5-30B-fp8 | 30B | 131.072 | 34,39 GB | Apache 2.0 | FP8_BLOCK W8A8, menor KL (0,006 en WikiText-2) |
| Muse-Glimmer-1.5-30B-mxfp4 | 30B | 131.072 | 22,59 GB | Apache 2.0 | MXFP4A16, peor KL en Code+Math (0,322) |
| Muse-Glimmer-1.5-30B (BF16) | 30B | 131.072 | 59,55 GB | Apache 2.0 | Referencia sin cuantizar |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion INT4 introduce degradacion medible: PPL de 8,9124 frente a 8,5855 en BF16 y KL de 0,054 en WikiText-2; en Code+Math el KL sube a 0,261.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del modelo base para condiciones de seguridad y uso aceptable.
- Requiere una version de vLLM con el PR #75696 (o SGLang con el PR #59492) para soporte nativo; sin ese build el modelo puede no cargar correctamente.
- El recuento de parametros de 30B proviene del nombre y no esta verificado en la ficha.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El contexto maximo de 131.072 tokens exige memoria adicional considerable para KV cache; en GPU de 24 GB habra que reducir --max-model-len.

## Enlaces

- Hugging Face: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-awq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante FP8: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-fp8
- Variante MXFP4: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-mxfp4
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM PR #75696: https://github.com/vllm-project/vllm/pull/75696
- SGLang PR #59492: https://github.com/sgl-project/sglang/pull/59492
