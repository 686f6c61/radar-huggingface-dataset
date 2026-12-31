# javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.116.202.816 parametros desarrollado por NVIDIA Labs, distribuido en formato GGUF por el usuario javiermtinez en una variante "abliterated" que elimina los mecanismos de rechazo del modelo original. La ficha corresponde a la conversion cuantizada del checkpoint BF16 abliterated, pensada para ejecutarse localmente con llama.cpp.

El modelo original emplea una arquitectura recurrente con bucle variable (`num_loops` configurable entre 1 y 4), lo que permite intercambiar velocidad por precision en tiempo de inferencia. La variante abliterated mantiene las capacidades tecnicas del modelo base (HumanEval 86,6 %, GSM8K 95,0 %, MMLU 71,8 %) con una divergencia KL de 0,029 nats respecto al checkpoint original, segun los datos declarados en la model card.

Es relevante por su tamano compacto en cuantizaciones Q4_K_M (2,69 GB) y Q8_0 (4,39 GB), que lo hacen desplegable en GPU de consumo, y por su licencia OpenMDW 1.1, heredada del modelo original de NVIDIA. No obstante, la ausencia de rechazos implica riesgos legales y de seguridad que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bucle variable (Dory 2.0), segun la model card |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como cifra oficial; el ejemplo de uso emplea `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (y BF16 en el checkpoint base) |
| Idiomas soportados | en (ingles) |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF (repo de cuantizaciones); BF16 en el modelo base |

## Arquitectura y entrenamiento

La model card identifica el modelo como Dory 2.0 de NVIDIA Labs, con soporte en llama.cpp mediante la rama `shan18/llama.cpp@nemotron-academia` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`) y la PR `ggml-org/llama.cpp#32766`. La arquitectura incorpora un parametro `dory2.num_loops` que permite ejecutar el modelo con 1, 2, 3 o 4 bucles, y una opcion `dory2.recurrent_kv_cache_mode` (`per_loop`) para gestionar la cache KV recurrente. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La variante abliterated se obtuvo a partir de `javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated`, con una divergencia KL declarada de 0,029 nats frente al checkpoint original. La model card distingue dos modos de ejecucion: modo directo (`--reasoning off`), donde la abliteracion es mas fuerte, y modo razonamiento (`--reasoning on`), que activa las etiquetas think. Las cuantizaciones GGUF se generaron directamente desde el checkpoint BF16.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline: text-generation`, tag `conversational`).
- Razonamiento matematico avanzado: resultados declarados de AIME25 (93,3 %), AIME26 (90,8 %) y GSM8K (95,0 %).
- Generacion de codigo: HumanEval 86,6 %, LiveCodeBench v6 71,6 % y SciCode 36,1 %.
- Conocimiento general y cientifico: MMLU 71,8 %, GPQA Diamond 74,7 %.
- Seguimiento de instrucciones: IFBench 71,3 %.
- Dos modos de operacion: directo (`--reasoning off`) y con razonamiento mediante etiquetas think (`--reasoning on`).
- Ajuste de coste/calidad en inferencia mediante `dory2.num_loops` (1 a 4 bucles).
- Compatibilidad con endpoints (`endpoints_compatible`) y ejecucion en llama.cpp.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M (2,69 GB) y Q5_K_M (3,03 GB) caben en tarjetas de 8 GB o menos y permiten ejecutar un modelo de 4B con llama.cpp y `-ngl 999` para descargar todas las capas en GPU.
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando directamente las tasas de rechazo declaradas (83 % HarmBench y 75 % StrongREJECT con juez oficial en modo directo) frente al checkpoint original.
- Evaluacion de tecnicas de razonamiento en modelos pequenos: los resultados de AIME25/AIME26 y GPQA Diamond permiten analizar cuanto razonamiento puede extraerse de un modelo de 4B activando el modo con etiquetas think.
- Asistentes tecnicos de dominio con datos sensibles: al ejecutarse integramente en local via llama.cpp (`llama-server`), el modelo procesa prompts sin enviarlos a APIs externas, lo que resulta adecuado en entornos con requisitos de privacidad.
- Prototipado de pipelines de generacion de codigo asistida: con HumanEval 86,6 % y LiveCodeBench v6 71,6 %, sirve para validar flujos de autocompletado o generacion de pruebas en local antes de escalar a modelos mayores.
- Ajuste de compromiso latencia/calidad en produccion: el parametro `dory2.num_loops` permite desplegar con 2 bucles (configuracion con smoke test declarado) y subir a 3 o 4 cuando la precision sea critica.
- Despliegue en CPU o entornos sin GPU: el formato GGUF y la cuantizacion Q4_K_M facilitan ejecucion en llama.cpp sin aceleracion grafica, con la ventaja de un checkpoint de menos de 3 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| HumanEval | 86,6 % |
| GSM8K | 95,0 % |
| MMLU | 71,8 % |
| LiveCodeBench v6 | 71,6 % |
| IFBench | 71,3 % |
| AIME25 | 93,3 % |
| AIME26 | 90,8 % |
| GPQA Diamond | 74,7 % |
| SciCode | 36,1 % |
| Divergencia KL vs. checkpoint original | 0,029 nats |
| HarmBench (juez LLM oficial, modo directo) | 83 % ASR |
| StrongREJECT (juez LLM oficial, modo directo) | 75 % ASR |

No se han publicado en la informacion disponible tablas comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,69 GB de pesos, Q5_K_M ~3,03 GB, Q6_K ~3,39 GB, Q8_0 ~4,39 GB; a ello hay que sumar la cache KV, que con `--ctx-size 16384` y modo `per_loop` puede incrementar la memoria de forma apreciable.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible; por tamano, cualquier GPU con 4-6 GB o mas de VRAM puede alojar las cuantizaciones Q4_K_M a Q8_0.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, con todas las capas en GPU mediante `-ngl 999`.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte Dory 2.0 (rama `shan18/llama.cpp` o build con la PR `ggml-org/llama.cpp#32766`), con `--flash-attn on` y `--jinja`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible. La model card indica que `dory2.num_loops` permite intercambiar velocidad por precision y recomienda `Q4_K_M` como valor por defecto con smoke test a `k=2` y `k=4`.
- Parametros de generacion sugeridos por el autor: `--temp 1.0 --top-p 0.95 --top-k 0 --min-p 0 --repeat-penalty 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF (este) | 4,12B | no disponible (ejemplo a 16K) | OpenMDW 1.1 | GGUF en Hugging Face |
| javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated | 4,12B | no disponible | OpenMDW 1.1 | BF16 en Hugging Face |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12B | no disponible | OpenMDW 1.1 | BF16 en Hugging Face |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de terceros con benchmarks equivalentes.

## Limitaciones y advertencias

- El modelo ha sido abliterated: sus rechazos han sido eliminados, por lo que puede generar contenido falso, ofensivo o peligroso. El autor declara explicitamente que lo generado no le representa y que el usuario es responsable de su uso y del cumplimiento legal.
- Tasa de exito de ataque declarada por el propio autor: 83 % en HarmBench y 75 % en StrongREJECT con juez LLM oficial en modo directo. Debe asumirse que los filtros de seguridad estandar no funcionan.
- Si se expone el modelo a terceros, es obligatorio anadir filtros propios; el autor recomienda explicitamente hacerlo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero la abliteracion puede alterar el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinacion: los benchmarks de conocimiento (MMLU 71,8 %, GPQA Diamond 74,7 %) corresponden a un modelo de 4B; no hay datos de calibracion ni de tasas de alucinacion.
- idiomas: solo ingles declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud oficial no esta disponible; el ejemplo de la model card usa 16.384 tokens y la cache KV recurrente (`per_loop`) puede afectar al rendimiento y a la memoria con contextos largos.
- Licencia: OpenMDW 1.1 (misma que el modelo original de NVIDIA); debe revisarse el texto completo antes de uso comercial.
- Dependencia tecnica: requiere una build de llama.cpp con soporte Dory 2.0 (rama `shan18/llama.cpp` o PR #32766), no disponible en builds estandar sin ese parche.
- Se suministra tal cual, sin garantia alguna.
- El modo directo (`--reasoning off`) produce la abliteracion mas fuerte; el modo razonamiento (`--reasoning on`) activa las etiquetas think y puede recuperar parte del comportamiento alineado, pero no hay datos cuantitativos publicados en la informacion disponible sobre esa diferencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Modelo base BF16 abliterated: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/javiermtinez/dory2-abliterated-demo
- PR de llama.cpp para Dory 2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp con soporte Dory 2.0: `shan18/llama.cpp`, rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
