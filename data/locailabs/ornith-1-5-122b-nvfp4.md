# locailabs/Ornith-1.5-122B-NVFP4

## Resumen

Ornith-1.5-122B-NVFP4 es una cuantizacion en NVFP4 (formato de punto flotante de 4 bits) del modelo multimodal Ornith-1.5-122B de Ornith AI, realizada por Locai Labs, un laboratorio britanico centrado en IA local. El resultado es un modelo de 78,7 GB, un 3,2x mas pequeno que la version original en BF16, pensado para ejecutarse en GPU NVIDIA Blackwell (la model card cita la B300) con vLLM. Es un modelo image-text-to-text de tipo MoE que acepta texto e imagenes y genera texto.

Su relevancia radica en que conserva casi intacto el rendimiento del original con una huella de memoria mucho menor: segun Locai Labs, la recuperacion de puntuacion media frente al BF16 se situa entre el 96% y el 107% en los benchmarks evaluados, con una divergencia KL un 36% menor en texto y un 24% menor en codigo que la cuantizacion NVFP4 oficial de Ornith AI. Ademas, la cuantizacion combina NVFP4 para los expertos, FP8 para las proyecciones de atencion y la cache KV, y BF16 para el encoder de vision, los routers y las normales, lo que explica la perdida limitada de calidad.

La ficha describe la version cuantizada, no el modelo base; los datos de arquitectura y entrenamiento del original no se detallan en la informacion disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen3_5_moe`), derivada de Qwen3.5 MoE; atencion con componente de atencion linear (segun la descripcion de cuantizacion) |
| Parametros totales | No disponible; el nombre indica 122B, pero el recuento no esta verificado en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | 128K (la evaluacion de KL usa el rango 99K-128K; el maximo exacto no se declara) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartidos, solo pesos), FP8 (proyecciones de atencion, proyecciones lineales de atencion, cache KV), BF16 (lm_head, routers, embeddings, normales, encoder de vision, drafter MTP) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen3.5, con atencion clasica y proyecciones de atencion linear, un encoder de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion de Locai Labs aplica NVFP4 exclusivamente a los pesos de los expertos enrutados y compartidos; las proyecciones de atencion, las proyecciones lineales de atencion y la cache KV pasan a FP8, mientras que el lm_head, los routers, los embeddings, las normales, el encoder de vision y el drafter MTP se mantienen en BF16. Esta jerarquia evita cuantizar las capas mas sensibles del modelo y explica la baja divergencia KL.

No se dispone de informacion sobre los datos de entrenamiento del original (numero de tokens, composicion del dataset, uso de RLHF o DPO). Si se indica que la cuantizacion se hizo a partir de ornith-ai/Ornith-1.5-122B en la revision `7681ef6` y que la decodificacion especulativa recomendada es `qwen3_next_mtp` con 2 tokens especulativos.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con parser de razonamiento `qwen3` en vLLM.
- Comprension de imagenes (pipeline image-text-to-text) mediante un encoder de vision mantenido en BF16.
- Generacion de codigo: los benchmarks evaluados incluyen LiveCodeBench v6 y SciCode.
- Matematicas de competicion: evaluado en AIME 2025.
- Razonamiento cientifico y de conocimiento general: GPQA Diamond, MMLU-Pro.
- Tool calling y function calling: soporta parser `qwen3_coder` y `--enable-auto-tool-choice` en vLLM.
- Decodificacion especulativa mediante MTP drafter incluido en el modelo.
- Capacidades multilingues: no disponible.
- Capacidades de agente multi-paso: no se documentan explicitamente, aunque el soporte de tool calling y de contextos de hasta 128K lo permite.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno de hasta 128K tokens de contexto, suficiente para hilos largos o historiales extensos sin truncados agresivos.
- Asistente de codigo en IDE o CI/CD: con tool calling y parser qwen3_coder puede invocar herramientas, revisar parches y ejecutar flujos de varios pasos dentro de un pipeline.
- Analisis de documentos tecnicos con imagenes: gracias al encoder de vision puede interpretar diagramas, capturas y tablas junto con texto extenso, por ejemplo informes de ingenieria o documentacion de producto.
- Razonamiento matematico y cientifico asistido: su rendimiento en AIME 2025 y GPQA Diamond lo hace adecuado para tutores o herramientas de resolucion de problemas con verificacion humana.
- Agentes de investigacion sobre corpus largos: la ventana de 128K y el bajo coste en memoria de NVFP4 permiten procesar libros o bases de codigo completas en una sola B300.
- Despliegue local en estaciones Blackwell: como alternativa al BF16, que necesita dos B300, la version NVFP4 cabe en una sola GPU y mantiene la mayor parte del rendimiento.

## Benchmarks y rendimiento

Puntuaciones en porcentaje, temperatura 1.0, segun Locai Labs:

| Benchmark | Original BF16 | Locai NVFP4 | Ornith AI NVFP4 | Recuperacion |
|---|---|---|---|---|
| LiveCodeBench v6 (avg@3) | 85,3 | 85,5 | 84,4 | 100,2% |
| SciCode (avg@8) | 50,8 | 48,8 | 49,0 | 96,1% |
| IFBench (avg@5) | 47,4 | 46,4 | 47,9 | 97,9% |
| GPQA Diamond (avg@8) | 88,9 | 88,9 | 88,5 | 100,0% |
| AIME 2025 (avg@16) | 95,4 | 94,8 | 96,0 | 99,4% |
| MMLU-Pro (avg@1) | 85,5 | 85,4 | 85,3 | 99,9% |
| MMMU (avg@3) | 81,9 | 81,5 | 82,1 | 99,5% |
| SimpleQA-Verified (avg@1) | 20,4 | 21,9 | 19,7 | 107,4% |

Divergencia KL frente a BF16 (menor es mejor):

| Dominio | Locai NVFP4 | Ornith AI NVFP4 |
|---|---|---|
| Texto | 0,032 | 0,050 |
| Codigo | 0,024 | 0,032 |
| Contexto largo (99K-128K) | 0,021 | 0,033 |

Delta de verbosidad (cambio en tokens medianos por tarea frente a BF16): entre -1% y +7% para Locai NVFP4.

Velocidad, en tokens de salida por segundo, con vLLM 0.35.0 en una B300 (dos para BF16), sin decodificacion especulativa:

| Escenario | Original BF16 | Locai NVFP4 | Ornith AI NVFP4 |
|---|---|---|---|
| 1K entrada / 1K salida, 1 peticion | 244 | 192 | 199 |
| 1K entrada / 1K salida, 32 peticiones | 2.308 | 1.877 | 1.939 |
| 1K entrada / 1K salida, 128 peticiones | 5.284 | 3.789 | 3.795 |
| 8K entrada / 1K salida, 32 peticiones | 1.944 | 1.546 | 1.570 |

En saturacion (128 peticiones) el NVFP4 de Locai Labs rinde un 28% por debajo del BF16, pero con un tercio del peso de memoria y con una sola B300.

## Requisitos de hardware

- Repo de 78,8 GB, lo que exige al menos una GPU con ~80 GB de VRAM (o varios dispositivos) para cargar los pesos en memoria.
- GPU objetivo: NVIDIA Blackwell, concretamente la B300 citada en la model card; la cuantizacion NVFP4 requiere soporte nativo de este formato.
- No cabe en GPU de consumo convencionales (RTX 4090, 5090): el peso de los pesos supera los 24-32 GB disponibles, y ademas el kernel NVFP4 no esta pensado para esas arquitecturas.
- Despliegue soportado: vLLM (version recomendada 0.35.0), con `--kv-cache-dtype fp8`, `--moe-backend humming`, `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder` y configuracion especulativa `qwen3_next_mtp`.
- Throughput: 192 t/s en decodificacion con 1 peticion y 3.789 t/s en saturacion (128 peticiones), medidos en una B300.
- Tambien se puede desplegar en Locai OS mediante el catalogo de modelos local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media approx. benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B (BF16) | 122B (no verificado) | ~128K | Referencia | MIT | Hugging Face (`ornith-ai`) |
| Ornith-1.5-122B-NVFP4 (Ornith AI) | 122B (no verificado) | ~128K | Muy similar; KL 0,050 en texto / 0,032 en codigo | MIT | Hugging Face (`ornith-ai`) |
| Ornith-1.5-122B-NVFP4 (Locai Labs) | 122B (no verificado) | ~128K | Muy similar; KL 0,032 en texto / 0,024 en codigo | MIT | Hugging Face (`locailabs`) |

No se identifican en la informacion disponible otros modelos de la misma categoria y tamano para comparar directamente; las alternativas mostradas son el original y la cuantizacion oficial de Ornith AI.

## Limitaciones y advertencias

- Es una cuantizacion no oficial de Ornith AI; la model card lo subraya explicitamente.
- La cuantizacion a NVFP4 introduce una perdida medida de divergencia KL y una caida modesta en IFBench (97,9% de recuperacion) y SciCode (96,1%).
- La verbosidad aumenta hasta un 7% en LiveCodeBench v6 respecto al BF16.
- Exige hardware NVIDIA Blackwell; no funciona en GPU anteriores con NVFP4 nativo.
- No se declara el soporte de idiomas, por lo que la cobertura multilingue no esta verificada.
- Sesgos y riesgo de alucinacion: no se documenta el dataset ni las mitigaciones del modelo base, lo que dificulta evaluar estos riesgos; en SimpleQA-Verified la puntuacion es baja (20-22%), como en la mayoria de modelos de esa escala.
- El recuento de parametros del repo no esta verificado por Hugging Face; no se debe inferir el tamano real ni el requisito de VRAM a partir de ese dato.
- Bajo numero de descargas (8) y de menciones (3) en el momento de la consulta: la validacion por parte de la comunidad es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/locailabs/Ornith-1.5-122B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Cuantizacion NVFP4 oficial de Ornith AI: https://huggingface.co/ornith-ai/Ornith-1.5-122B-NVFP4
- Web de Locai Labs: https://locailabs.com
- Documentacion de vLLM bench serve: https://docs.vllm.ai/en/latest/cli/bench/serve/
- Dataset C4 (evaluacion KL texto): https://huggingface.co/datasets/allenai/c4
- Dataset github-code-clean (evaluacion KL codigo): https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset PG19 (evaluacion KL contexto largo): https://huggingface.co/datasets/emozilla/pg19-test
