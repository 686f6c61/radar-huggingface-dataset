# hletrd/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

Esta ficha describe `hletrd/gpt-oss-20b-Tensix-BFP4-Experts`, una cuantizacion del modelo `openai/gpt-oss-20b` realizada por Xylolabs (publicada bajo el espacio de nombres `hletrd` en Hugging Face) y orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un reentrenamiento: es una conversion de pesos que aplica formatos de coma flotante por bloques (block floating point, BFP) sobre el modelo original de OpenAI, manteniendo su arquitectura Mixture-of-Experts (MoE) y su funcionalidad de generacion de texto y razonamiento.

El modelo base `gpt-oss-20b` es un transformer MoE de 21.000 millones de parametros totales con aproximadamente 3.600 millones de parametros activos por token, disenado por OpenAI para casos de uso locales o especializados con baja latencia. Esta variante cuantizada reduce el peso empaquetado del checkpoint a 13,218 GB en formato BFP4 (expertos enrutados en `bfloat4_b`, atencion y cabeza LM en `bfloat8_b`, resto en bf16) y a 22,773 GB en BFP8, con una divergencia KL media respecto a BF16 de 0,0636 y 0,0488 respectivamente, medida sobre 8.188 posiciones de texto en ingles y coreano.

Su relevancia es doble: por un lado, demuestra que es posible ejecutar un MoE de 21B en hardware no-GPU (NPU Tensix) con perdida de calidad acotada y cuantificada; por otro, ofrece un camino reproducible para desplegar `gpt-oss-20b` en entornos de borde o aceleradores alternativos, con scripts de empaquetado y verificacion incluidos en el repositorio. La licencia Apache 2.0 del modelo base se conserva, junto con su politica de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (20,91B) |
| Parametros activos | Aproximadamente 3,6B por token (segun model card del base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en expertos enrutados, `bfloat8_b` en atencion y LM head, resto bf16); BFP8 (`bfloat8_b` en atencion, expertos enrutados y LM head, resto bf16) |
| Idiomas soportados | No disponible (evaluacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 (con politica de uso heredada del modelo base) |
| Formato de pesos | safetensors (con metadatos `quant4.json` / index para empaquetado Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `gpt-oss-20b` de OpenAI: un transformer con capas de mezcla de expertos, 21B de parametros totales y unos 3,6B activos por token. El modelo original fue entrenado con el formato de respuesta harmony de OpenAI, y la model card advierte que debe usarse exclusivamente con ese formato para funcionar correctamente. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base.

Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento de tipo block floating point (BFP) mediante la herramienta `tensix-bfp-gptq` de Xylolabs. Los expertos enrutados se almacenan en `bfloat4_b` (4 bits por bloque con exponente compartido) y la atencion y la cabeza LM en `bfloat8_b`; el resto de tensores permanece en bf16. El repositorio incluye dos scripts (`pack_tensix.py` y `verify_grid.py`) para empaquetar las matrices en el formato que consume `ttnn` y verificar el round-trip de los valores empaquetados, con soporte opcional de verificacion en dispositivo (`--device`). La calidad de la cuantizacion se mide con divergencia KL frente a BF16 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base `gpt-oss-20b`.
- Razonamiento con modo de pensamiento (etiquetas think) segun el formato harmony del modelo original.
- Soporte de tool calling y function calling a traves del formato harmony.
- Capacidades agenticas y de razonamiento encadenado (multi-step reasoning).
- Generacion de codigo y matematicas, como parte de las capacidades generales del base.
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano, aunque no se detalla la lista completa de idiomas.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante `ttnn`, ademas de inferencia estandar con `transformers` en bf16.
- No se documentan capacidades de vision ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato BFP4 permite cargar los expertos enrutados en NPU Wormhole o Blackhole con 13,2 GB empaquetados, habilitando inferencia de un MoE de 21B en hardware no-GPU. Es adecuado cuando se dispone de silicio Tensix y se quiere evitar la dependencia de CUDA.
- Inferencia local de baja latencia: con unos 3,6B de parametros activos por token, el modelo es apto para asistentes locales que requieren respuestas rapidas en estaciones de trabajo con recursos limitados, usando la variante BFP4 para minimizar huella de memoria.
- Razonamiento y agentes en produccion: gracias al soporte del formato harmony y tool calling, puede integrarse en pipelines agenticos que necesitan llamadas a funciones y razonamiento encadenado, desplegado sobre `ttnn` o `transformers`.
- Generacion de codigo asistida: el modelo puede emplearse en entornos de desarrollo integrado para autocompletado y explicacion de codigo, con la ventaja de ejecutarse en hardware de bajo consumo si se usa la NPU.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden usar este checkpoint para estudiar el impacto de BFP4/BFP8 en la calidad (KL de 0,0636 y 0,0488) y comparar con otras estrategias de cuantizacion sobre el mismo modelo base.
- Prototipado en borde: la variante BFP4, con 13,2 GB empaquetados, permite experimentar con un modelo de razonamiento de 21B en dispositivos con memoria moderada, reduciendo el coste frente a un despliegue en GPU de 80 GB.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| Tamano empaquetado (GB) | 13,218 | 22,773 | No disponible |
| Divergencia KL media vs BF16 | 0,0636 | 0,0488 | BF16 (base) |
| Posiciones evaluadas (KL) | 8.188 (WikiText-2 test + Wikipedia coreano) | 8.188 (WikiText-2 test + Wikipedia coreano) | No disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Solo se reportan metricas de fidelidad de cuantizacion (divergencia KL) y tamanos de checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada: BFP4 requiere aproximadamente 13,2 GB empaquetados para los pesos; BFP8, unos 22,8 GB. La inferencia en bf16 con `transformers` necesita espacio adicional para activaciones y cache KV, no cuantificado en la informacion disponible.
- GPU recomendadas: no se especifican en la model card; el modelo base `gpt-oss-20b` esta pensado para casos locales, y `gpt-oss-120b` para una unica GPU de 80 GB (H100, MI300X). Para esta variante, el objetivo principal es la NPU Tensix (Wormhole, Blackhole).
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; el tamano BFP4 (13,2 GB) sugiere que podria caber en GPUs con 16 GB o mas, pero no se documenta soporte oficial.
- Opciones de despliegue: `transformers` (con `device_map="auto"` y `dtype="bfloat16"`) y `ttnn` sobre Tensix mediante `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gpt-oss-20b-Tensix-BFP4-Experts` (esta ficha) | 20,91B (3,6B activos) | No disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 233 descargas |
| `openai/gpt-oss-20b` (base) | 21B (3,6B activos) | No disponible | bf16 original | Apache 2.0 | Hugging Face, oficial de OpenAI |
| `openai/gpt-oss-120b` | 117B (5,1B activos) | No disponible | bf16 original | Apache 2.0 | Hugging Face, oficial de OpenAI |

La comparacion con otras variantes cuantizadas de `gpt-oss-20b` (por ejemplo, GGUF o AWQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0636 frente a BF16, superior a la de BFP8 (0,0488); puede degradar tareas sensibles a la precision numerica.
- El modelo solo funciona correctamente con el formato harmony de OpenAI; usarlo con otras plantillas de chat puede producir resultados incorrectos.
- No se documentan sesgos especificos de esta variante; los sesgos del modelo base no se detallan en la informacion proporcionada.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta ficha.
- La licencia Apache 2.0 se mantiene, pero se hereda la politica de uso (`USAGE_POLICY`) del modelo base; es responsabilidad del usuario revisarla para uso comercial.
- El soporte esta orientado a NPU Tensix; el uso en GPU depende de `transformers` y no esta validado oficialmente para esta cuantizacion.
- La evaluacion de calidad se limita a ingles y coreano; el rendimiento en otros idiomas no esta verificado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base mayor: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model card del paper (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Guias de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Sitio de gpt-oss: https://gpt-oss.com
