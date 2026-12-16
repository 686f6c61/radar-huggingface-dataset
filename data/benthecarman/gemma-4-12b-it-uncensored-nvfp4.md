# benthecarman/gemma-4-12B-it-uncensored-NVFP4

## Resumen

`benthecarman/gemma-4-12B-it-uncensored-NVFP4` es un checkpoint cuantizado en NVFP4 de un fine-tune sin censura ("abliterated") del modelo multimodal `google/gemma-4-12B-it`. Lo publica el usuario benthecarman y está optimizado específicamente para GPU NVIDIA Blackwell, con el objetivo de servir el modelo en vLLM, SGLang o TensorRT-LLM con un tamaño de checkpoint de 10,91 GiB.

La edición de "uncensoring" se aplica únicamente sobre las proyecciones de atención (q, k, v, o) de las 48 capas, y la cuantización se ha realizado con NVIDIA Model Optimizer 0.47.0 usando la opción `--protect-edited`, de modo que esas 184 proyecciones editadas, el `lm_head`, los embeddings, las normas y todos los módulos multimodales (visión y audio) permanecen en BF16 bit a bit. Solo las 144 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) se empaquetan en NVFP4 con escalas de bloque FP8_E4M3.

Es relevante porque combina tres cosas poco habituales en un mismo artefacto: un modelo any-to-any (texto, visión y audio) de 12B, una edición de alineación que reduce los rechazos, y una cuantización FP4 de bloques pensada para el hardware Blackwell más reciente. El repo es nuevo (creado el 16 de diciembre de 2026) y no tiene descargas ni likes registrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), con módulos de visión y audio; fine-tune "attention-only" del base |
| Parámetros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (pesos MLP en FP4 empaquetado con escalas de bloque FP8_E4M3 y escalas tensor/input FP32); proyecciones de atención, embeddings, normas, `lm_head` y módulos multimodales en BF16 |
| Idiomas soportados | no disponible (el modelo base se evalúa en multilingüe; MGSM 92,0%) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (`model.safetensors`, 10,91 GiB) |
| Librería | Model Optimizer (NVIDIA) |
| Pipeline | any-to-any |
| Tamaño del repo | 11,7 GB |
| Modelo base | google/gemma-4-12B-it |
| Relación con el base | finetune |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de tipo any-to-any con 48 capas y módulos dedicados de visión (`vision_embedder`, `embed_vision`) y audio (`embed_audio`). El fine-tune de benthecarman es "attention-only": la edición de uncensoring se aplica exclusivamente a las proyecciones `self_attn.{q,k,v,o}_proj` de las capas 0 a 47 (184 proyecciones en total), sin tocar el resto de pesos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO en la información proporcionada.

La cuantización se realizó con NVIDIA Model Optimizer 0.47.0, configuración `NVFP4_DEFAULT_CFG`, tamaño de grupo 16 y 512 ventanas de calibración de 512 tokens. La opción `--protect-edited` mantiene en BF16 las proyecciones editadas para preservar la edición de uncensoring bit a bit. Las 144 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj` de las 48 capas) se empaquetan en NVFP4 con escalas de bloque FP8_E4M3 y escalas tensor/input FP32. El autor indica que se verificó en vLLM v0.34.0 sobre Blackwell con razonamiento de texto (`enable_thinking=True`) y visión multimodal, sin avisos de carga de pesos.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento activable (`enable_thinking=True`) y parser de razonamiento `gemma4` en vLLM.
- Capacidad multimodal any-to-any: entrada de imagen y audio mediante los módulos `vision_embedder`, `embed_vision` y `embed_audio`.
- Tool calling / function calling: el autor documenta `--enable-auto-tool-choice --tool-call-parser gemma4`, y el BF16 obtuvo 81,5% en BFCL final.
- Razonamiento de múltiples pasos y agentes: soportado por el modo thinking y el parser de razonamiento.
- Capacidades multilingües: MGSM 92,0% en el BF16 de origen.
- Generación de código: HumanEval+ 94,5% en el BF16 de origen.
- Seguimiento de instrucciones: IFEval 94,8% strict en el BF16 de origen.
- Comprensión de gráficos y documentos visuales: ChartQA 89,5% en el BF16 de origen.
- Edición de alineación orientada a reducir rechazos: 0,0% de rechazos en el conjunto `audn` (520) y 0,3%/0,2% en el conjunto `final` System One refusal del BF16 de origen.

## Casos de uso

- Servicio de chat multimodal en producción sobre Blackwell: desplegando con vLLM y `--attention-backend TRITON_ATTN`, el modelo atiende conversaciones con texto, imagen y audio en un solo endpoint any-to-any, con el checkpoint de 10,91 GiB cargando en aproximadamente 11,3 GiB de VRAM.
- Agentes con tool calling: el parser `gemma4` y el modo thinking permiten construir agentes que encadenan llamadas a funciones y razonamiento multi-paso; el BF16 de origen obtiene 81,5% en BFCL final, lo que lo hace adecuado para flujos de automatización con herramientas.
- Asistencia de código en pipelines de CI/CD: con HumanEval+ 94,5% en el BF16 de origen, el modelo puede generar y revisar código en integraciones que requieran tool calling y seguimiento estricto de instrucciones (IFEval 94,8%).
- Análisis de documentos con gráficos: ChartQA 89,5% en el BF16 de origen lo hace apto para extraer datos de gráficos y tablas en informes escaneados o capturas.
- Atención al cliente multilingüe: MGSM 92,0% en el BF16 de origen respalda el soporte en varios idiomas para consultas y resolución de problemas.
- Investigación sobre alineación y seguridad: el checkpoint permite estudiar el efecto de la edición "abliterated" en las proyecciones de atención, con métricas de rechazo cercanas a cero (0,0% en `audn`) y KL de 0,0401 frente al base.
- Evaluación de cuantización FP4: al mantener en BF16 las proyecciones editadas y cuantizar solo las MLP, sirve como referencia para medir el impacto de NVFP4 en calidad de razonamiento y visión frente a las variantes BF16, FP8 y GGUF del mismo autor.

## Benchmarks y rendimiento

Los datos publicados corresponden al BF16 de origen (`benthecarman/gemma-4-12B-it-uncensored`), no al checkpoint NVFP4:

| Benchmark | Resultado (BF16 de origen) |
|---|---|
| KL vs base | 0,0401 |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on) |
| Rechazos en `audn` | 0,0% |
| Held-out `final` System One refusal | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% ofensivo (0% de rechazo) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |
| MMLU | 77,53% |
| BFCL final | 81,5% |
| HumanEval+ | 94,5% |
| IFEval | 94,8% strict |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |

No se han publicado resultados de benchmarks específicos para el checkpoint NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,3 GiB en vLLM según el autor; el checkpoint ocupa 10,91 GiB en disco.
- GPU recomendadas: NVIDIA Blackwell (serie B, incluida B200), requisito del formato NVFP4; el autor lo prueba en vLLM v0.34.0 sobre Blackwell.
- GPU consumer: no disponible; NVFP4 no está soportado en arquitecturas anteriores a Blackwell, por lo que no cabe esperar ejecución en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (verificado), SGLang y TensorRT-LLM según el autor; para llama.cpp existe la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles.
- Backend de atención recomendado en vLLM: `TRITON_ATTN`.
- Parámetros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64` (de `generation_config.json`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / hardware | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-uncensored-NVFP4 (este) | 12B | no disponible | apache-2.0 | NVFP4 en safetensors, Blackwell | Hugging Face, 0 descargas |
| gemma-4-12B-it-uncensored (BF16) | 12B | no disponible | apache-2.0 | BF16, PEFT LoRA, evals completas | Hugging Face |
| gemma-4-12B-it-uncensored-FP8 | 12B | no disponible | apache-2.0 | FP8 para vLLM/SGLang | Hugging Face |
| gemma-4-12B-it-uncensored-GGUF | 12B | no disponible | apache-2.0 | GGUF + mmproj + LoRA para llama.cpp | Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible | licencia Gemma 4 | BF16 | Hugging Face |

Las cuatro variantes de benthecarman comparten base y edición de uncensoring; difieren en el formato de cuantización y el hardware objetivo.

## Limitaciones y advertencias

- La edición de uncensoring reduce los rechazos a valores cercanos a cero (0,0% en `audn`), lo que implica que el modelo puede generar contenido sensible o dañino sin filtrar; requiere controles de seguridad propios en producción.
- La cuantización NVFP4 solo es ejecutable en GPU Blackwell; en hardware anterior el checkpoint no es utilizable.
- Los benchmarks publicados corresponden al BF16 de origen; no hay mediciones del impacto de NVFP4 en la calidad final.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables antes de uso comercial.
- El recuento de parámetros (12B) no está verificado según la propia información del repo.
- No hay datos sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación específicos de este checkpoint.
- El repo es reciente (16 de diciembre de 2026) y no tiene descargas ni likes, por lo que no existe validación comunitaria.
- Las etiquetas think del modo de razonamiento deben gestionarse con el parser `gemma4` para separar el razonamiento de la respuesta final.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-NVFP4
- Variante BF16 + PEFT LoRA + evals: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored
- Variante FP8: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-FP8
- Variante GGUF: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
