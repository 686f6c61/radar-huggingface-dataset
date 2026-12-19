# ecogpt/humanizer-v195b-nvfp4

## Resumen

EcoGPT Humanizer v195b (nvfp4-ptq) es un modelo de generacion de texto especializado en "humanizar" escritura, es decir, reescribir textos para que suenen naturales y eviten los patrones detectables por clasificadores de texto generado por IA. Lo desarrolla Karsten Palmer junto a EcoGPT y parte del modelo base `mistralai/Mistral-Large-Instruct-2411`, sobre el que se ha aplicado un ajuste fino especifico de dominio y una cuantizacion mixta NVFP4 + FP8.

La arquitectura es un Transformer denso (no MoE) de 122.600 millones de parametros segun la model card (los metadatos del Hub reportan 79.274.520.576 parametros de pesos, cifra coherente con el empaquetado cuantizado). El repositorio ocupa 85,5 GB y distribuye los pesos en formato `safetensors` con `compressed-tensors`, pensado para servirse con vLLM en GPUs Blackwell.

Su relevancia actual es acotada pero clara: es un ejemplo de cuantizacion de precision mixta (FP8 para proyecciones de atencion y MLPs de frontera, NVFP4 para los MLPs centrales) aplicada a un modelo de 122B para reducir huella a 79,64 GiB y casi duplicar el throughput frente a FP8_BLOCK, manteniendo metricas de deteccion de texto IA similares al maestro BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 122,6B segun model card (79.274.520.576 en metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 4096`) |
| Tipos de cuantizacion | NVFP4 + FP8 hibrido (`compressed-tensors`); `lm_head` en BF16, atencion y MLPs de frontera en FP8_DYNAMIC, MLPs centrales en NVFP4 con `group_size=16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | EcoGPT Attribution License (`ecogpt-attribution`), con atribucion obligatoria en uso comercial y no comercial |
| Formato de pesos | `safetensors` con `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo es un Transformer denso derivado de `mistralai/Mistral-Large-Instruct-2411` (122,6B parametros totales y activos). Sobre esa base se ha realizado un ajuste fino de dominio orientado a reescritura de voz y humanizacion de texto, con un checkpoint maestro en BF16 de 245,22 GB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable es la receta de cuantizacion post-entrenamiento de precision mixta estilo Unsloth-Dynamic-2.0 para Blackwell: `lm_head` en BF16, todas las proyecciones de atencion (`q/k/v/o_proj`) y los MLPs de frontera (capas 0, 1, 84, 85, 86 y 87) en FP8_DYNAMIC, y los MLPs densos centrales (capas 2 a 83) en NVFP4 con `group_size=16` y escalas `float8_e4m3fn`, calibrados sobre 192 rollouts de dominio disjuntos. El resultado son 79,64 GiB en disco (3,08 veces menos que BF16) y un throughput de 486,0 tok/s agregados en una NVIDIA B300 con vLLM 0.29.0, 1,74 veces mas rapido que FP8_BLOCK.

## Capacidades

- Generacion de texto en ingles orientada a reescritura de voz y humanizacion de prosa.
- Razonamiento y generacion general heredados del modelo base Mistral-Large-Instruct-2411.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la informacion proporcionada para el checkpoint ajustado).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no verificadas explicitamente en la informacion proporcionada).
- Multilingue: limitado a ingles segun los metadatos del modelo.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision: no disponible en la informacion proporcionada.
- Audio: no disponible en la informacion proporcionada.

## Casos de uso

- Humanizacion de textos generados por IA: reescritura de borradores producidos por otros LLM para reducir la detectabilidad por clasificadores como GPTZero 5.0b, con metricas reportadas de 90/112 (80,4%) en el conjunto All-112.
- Redaccion de memorandos y correos profesionales: el ajuste de dominio cubre memorandos de trabajo y correos, por lo que es adecuado para reescribir comunicaciones internas con tono natural.
- Contenido editorial y periodistico: la evaluacion incluye periodismo y ensayos, de modo que el modelo puede reescribir articulos manteniendo registro formal.
- Procesamiento de borradores en vivo: el conjunto de evaluacion incluye borradores en vivo, lo que indica uso previsto en flujos de edicion iterativa con contexto de hasta 4096 tokens en el ejemplo de servicio.
- Servicio de API de reescritura con vLLM: el checkpoint esta certificado para vLLM 0.29.0 en Blackwell con `--tensor-parallel-size 1`, `--enable-prefix-caching` y parametros de muestreo certificados (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`).
- Despliegue en una fraccion de GPU B300 (`mig:4g.135gb`): los 79,64 GiB de pesos caben en media B300 con 55 GiB de margen para cache KV, lo que permite servir el modelo en una particion MIG.
- Reescritura de textos academicos o de estudiantes: la evaluacion incluye `student_docs_30`, con 93,3% de certificacion Live GPTZero 5.0b en el maestro BF16.
- Integracion en pipelines de contenido: el formato `compressed-tensors` y la compatibilidad con vLLM facilitan su inclusion en servicios de generacion de contenido a escala.

## Benchmarks y rendimiento

| Checkpoint | Tamano | Velocidad (1x B300) | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech / Strict-P2 |
|---|---:|---:|---:|---:|---:|
| `v195b` BF16 master | 245,22 GB | No disponible | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% / No disponible |
| `v195b` FP8_BLOCK | 114,96 GiB | 279,5 tok/s | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% / 57,1% |
| `v195b-nvfp4-ptq` (este repo) | 79,64 GiB | 486,0 tok/s | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% / 58,9% |

En `student_docs_30`, el maestro BF16 certifica 93,3% Live GPTZero 5.0b, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 79,64 GiB de pesos; con `--gpu-memory-utilization 0.90` y `--max-model-len 4096` se recomienda al menos 90-100 GiB de VRAM.
- GPU recomendadas: NVIDIA B300 (probado con vLLM 0.29.0); compatible con una particion MIG `mig:4g.135gb` (media B300) que deja 55 GiB de margen para cache KV.
- Cabe en GPU consumer: no, los 79,64 GiB de pesos exceden la VRAM de cualquier GPU consumer actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB).
- Opciones de despliegue: vLLM >= 0.29.0 en Blackwell con `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 486,0 tok/s agregados en 1x B300 con vLLM 0.29.0, frente a 279,5 tok/s de FP8_BLOCK (1,74 veces mas rapido).
- Parametros de muestreo certificados: `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, tokens de parada `["[INST]", "</s>"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ecogpt/humanizer-v195b-nvfp4` | 122,6B denso | No disponible (ejemplo con 4096) | 90/112 GPTZero 5.0b; 486 tok/s en B300 | EcoGPT Attribution (atribucion obligatoria) | Hugging Face, safetensors compressed-tensors |
| `v195b` FP8_BLOCK (mismo autor) | 122,6B denso | No disponible | 89/112 GPTZero 5.0b; 279,5 tok/s en B300 | EcoGPT Attribution | Checkpoint interno del autor, no publicado como repo separado en la informacion disponible |
| `v195b` BF16 master (mismo autor) | 122,6B denso | No disponible | 89/112 GPTZero 5.0b; 245,22 GB | EcoGPT Attribution | Checkpoint interno del autor, no publicado como repo separado en la informacion disponible |
| `mistralai/Mistral-Large-Instruct-2411` (base) | 122,6B denso | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Licencia Mistral (no detallada) | Hugging Face |

No se dispone de comparativas con otros humanizadores publicos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Mistral-Large-Instruct-2411 hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible; el ajuste a humanizacion no garantiza preservacion de hechos al reescribir.
- Limitaciones de contexto o idioma: solo ingles (`en`); la longitud de contexto no esta documentada, aunque el ejemplo de servicio limita a 4096 tokens.
- Restricciones de licencia: la EcoGPT Attribution License exige atribucion prominente en cualquier uso, comercial o no comercial, incluidos productos, APIs, servicios alojados, fine-tunes, cuantizaciones, derivados, benchmarks y publicaciones (por ejemplo, "Powered by EcoGPT" con enlace a ecogpt.com y al repo). Ademas debe respetarse el aviso del modelo base Mistral.
- Caveat de produccion: los parametros de muestreo certificados son especificos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`) y el checkpoint esta certificado para vLLM 0.29.0 en Blackwell; otros entornos o parametros no estan validados.
- El modelo esta disenado para evadir clasificadores de texto generado por IA, lo que puede plantear problemas eticos, academicos o de cumplimiento normativo en determinados contextos.
- Solo 10 descargas y 0 likes en el Hub en el momento de la consulta: ecosistema de usuarios muy reducido y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- EcoGPT: https://ecogpt.com/
- EcoGPT (version francesa): https://ecogpt.com/fr
- Perfil del autor: https://huggingface.co/karsten-ml
- Aplicacion Android de EcoGPT: https://play.google.com/store/apps/details?id=com.ecogpt.app
- GPT de EcoGPT en ChatGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
