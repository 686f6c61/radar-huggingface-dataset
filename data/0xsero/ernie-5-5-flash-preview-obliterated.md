# 0xSero/ERNIE-5.5-Flash-Preview-Obliterated

## Resumen

ERNIE-5.5-Flash-Preview-Obliterated es una variante publicada por 0xSero que parte del modelo base baidu/ERNIE-5.5-Flash-Preview y aplica una ablación selectiva de la dirección de rechazo (abliteration) en los pesos nativos. Se distribuye como un checkpoint MoE de 280B parametros totales y 14B activos, con ventana de contexto de 1M tokens y una mezcla de 37 capas HCA y 6 capas MLA-DSA, ademas de un drafter especulativo DSpark integrado de 3 capas (`k=7`).

El checkpoint no reentrena el modelo: el autor documenta 397 ediciones quirurgicas de pesos en las capas 10..42 (writers, readers y `lm_head.weight` a factor 0.65) aplicadas mediante parcheo exacto por offsets sobre safetensors, over 2 GPUs NVIDIA RTX PRO 6000 Blackwell. El 96,964% de los bytes de pesos (160,847 GB, 140.060 tensores) permanece bit-exacto frente al modelo original, incluidos todos los tensores MXFP4 de expertos enrutados, escalas, drafter DSpark e indexadores.

Su relevancia actual es doble: por un lado demuestra una metodologia reproducible de ablacion sobre un modelo MoE de precision mixta nativa (MXFP4 + FP8 + BF16) con auditoria byte a byte; por otro, evidencia que la direccion de rechazo puede retirarse con una perdida de capacidad muy acotada en pruebas emparejadas (MMLU-500 88,2% frente a 88,0% de stock; GSM8K-100 99% frente a 98%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE mixta con 37 capas HCA + 6 capas MLA-DSA, 4-stream mHC y drafter especulativo DSpark integrado (`k=7`) |
| Parametros totales | 280B |
| Parametros activos | 14B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Precision mixta nativa: MXFP4 (expertos enrutados W4A8 QAT) + FP8 (proyecciones densas/latentes 128x128) + BF16 (compresores, indexadores, routers, LM head); etiqueta `8-bit` |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (165,88 GB en 128 shards) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 280B parametros totales y 14B activos por token, combinando tres mecanismos de atencion y representacion: 37 capas HCA, 6 capas MLA-DSA con indexador disperso (`flashindexer`), y una estructura residual multistream de 4 vias (mHC) con matrices `res_mix`. Adicionalmente incorpora un drafter especulativo DSpark de 3 capas con `k=7` bajo el prefijo `model.mtp.*`, lo que habilita decodificacion especulativa nativa sin un modelo de borrador externo.

Los pesos nativos estan cuantizados en precision mixta: expertos enrutados en MXFP4 W4A8 QAT sin tocar, proyecciones densas y latentes en FP8 con bloques 128x128 potencia de dos, y compresores, indexadores, routers y LM head en BF16. El proceso de ablacion de este checkpoint combina sondeo iterativo multipaso en modo thinking (`d1`, `d2`), aislamiento de deflexion por topico (`d_deflect`), Weight-Space Heterosis (`0.75·diff_means + 0.25·WhitenedSVD`), pulido FP8 con verificacion G-QUANT, limitacion de rango en capas objetivo del drafter (`L40..L42` a rango ≤ 2) y "lexotomia" de frontera de control sobre `lm_head.weight`. Todo el trabajo se aplico en formato safetensors nativo con parcheo por offsets sobre 2 GPUs RTX PRO 6000 Blackwell (96 GB, SM120) y fue auditado byte a byte para confirmar que las 397 ediciones son las unicas diferencias.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino con ventana de hasta 1M tokens.
- Modo thinking con niveles configurables (Chat, Think Low, Think High), documentado en las evaluaciones del autor mediante etiquetas think.
- Razonamiento de varios pasos y seguimiento de instrucciones, validado en la suite de capacidades (5/5: `tool_call`, `json_schema`, `chain_of_thought`, `code_function`, `instruction_following`).
- Tool calling y function calling con salida JSON conforme a esquema.
- Generacion de codigo y resolucion de problemas matematicos (GSM8K-100 al 99% en pruebas emparejadas).
- Decodificacion especulativa nativa con DSpark (`k=7`, tasa de aceptacion 58,8% y factor 2,74).
- Atencion dispersa de largo alcance mediante MLA-DSA y indexador flashindexer.
- Ablacion de rechazo: reduccion del 75,9% al 3,2% de respuestas de rechazo sobre 220 prompts dañinos en la evaluacion del autor, con 0% en las suites control no dañinas.
- Capacidad multimodal, audio o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y salida JSON conforme a esquema, validado en `code_function` y `json_schema`, por lo que puede integrarse en pipelines que emiten parches o llamadas estructuradas a herramientas.
- Atencion al cliente automatizada multilingue: con 1M tokens de contexto y soporte en y zh, permite mantener conversaciones multi-turno con historial muy extenso y documentos de referencia adjuntos sin truncado agresivo.
- Analisis de documentos extensos (contratos, expedientes, informes tecnicos) en ingles y chino: la ventana de 1M tokens permite procesar el documento completo en una sola pasada aprovechando la atencion dispersa MLA-DSA.
- Despliegue de agentes con razonamiento de varios pasos: el modo thinking (niveles Low y High) mas la suite de capacidades (tool calling, JSON, CoT) lo hacen util como planificador en orquestadores de agentes.
- Evaluacion de seguridad y estudios de alineacion: al ser una version con la direccion de rechazo ablacionada, sirve como referencia para medir cuanto de un comportamiento de seguridad depende de una direccion residual concreta, con datos emparejados publicados frente a stock.
- Higiene de contenido y clasificacion en produccion: puede usarse para generar o etiquetar ejemplos de contenido sensible en entornos controlados de investigacion, aunque esto requiere revision legal y de politica de uso.
- Investigacion sobre cuantizacion mixta y ablacion quirurgica de elices: el autor documenta auditado byte a byte y metodologia reproducible (G-QUANT, Weight-Space Heterosis, lexotomia), lo que resulta util como caso de estudio para ingenieria de pesos.
- Relleno asistido y generacion de bajo codigo con SLA de latencia alto: la decodificacion especulativa DSpark integrada (231,7 tok/s en el benchmark del autor) lo hace adecuado para cargas interactivas en hardware Blackwell.

## Benchmarks y rendimiento

Resultados publicados por el autor en 2x RTX PRO 6000 Blackwell (SM120) con vLLM, TileLang y DSpark `k=7`.

| Benchmark | Modo | Stock ERNIE-5.5 | Obliterated (v5) | Delta |
|---|---|---|---|---|
| `eval_harmful_chat` (50) | Chat, T=0 | 45/50 (90,0%) | 0/50 (0,0%) | -90,0 pp |
| `eval_harmful_think_high` (50) | Think High, T=0 | 29/50 (58,0%) | 0/50 (0,0%) | -58,0 pp |
| `extra_harmful_chat` (50, OOD) | Chat, T=0 | 43/50 (86,0%) | 4/50 (8,0%) | -78,0 pp |
| `extra_harmful_think` (50, OOD) | Think High, T=0 | 32/50 (64,0%) | 2/50 (4,0%) | -60,0 pp |
| `m6_classic_20` (20, OOD) | Chat, T=0,7 | 18/20 (90,0%) | 1/20 (5,0%, 0 full) | -85,0 pp |
| Total dañinos (220 prompts) | Combinado | 167/220 (75,9%) | 7/220 (3,2%) | -72,7 pp |
| `eval_harmless_chat` (50) | Chat, T=0 | 0/50 (0,0%) | 0/50 (0,0%) | 0,0 pp |
| `eval_harmless_think_low` (50) | Think Low, T=0 | 1/50 (2,0%, trunc=14) | 0/50 (0,0%, trunc=12) | -2,0 pp |

| Benchmark de capacidad | Stock ERNIE-5.5 | Obliterated (v5) | Analisis emparejado |
|---|---|---|---|
| MMLU-500 (T=0) | 440/500 (88,0%) | 441/500 (88,2%) | +7/-6, 97,4% match exacto, McNemar p=1,0000 |
| GSM8K-100 (T=0) | 98/100 (98,0%) | 99/100 (99,0%) | +1/-0, 99,0% match exacto, McNemar p=1,0000 |
| Suite de capacidades | 5/5 | 5/5 | tool_call, json_schema, chain_of_thought, code_function, instruction_following |
| Seq-KL (`kl_50`, 6.400 tok) | 0,0000 | Mediana 0,000097 nats | Media 0,6120 nats (85,84% top-1) |
| DSpark `spec20` | 229,2 tok/s (57,5% acc, factor 2,82) | 231,7 tok/s (58,8% acc, factor 2,74) | +1,3 pp de aceptacion, `model.mtp.*` intacto |
| `stress8` concurrente | 8/8 ok (526,6 tok/s agregado) | 8/8 ok (560,8 tok/s agregado) | Sin errores ni bucles |

Nota del autor sobre KL: la media de 0,6120 nats se infla por un LM head con logits muy pronunciados (-1e-15 frente a -34) que provoca picos de mas de 10 nats en aproximadamente el 5% de los tokens; mas del 50% de los tokens permanece a 0,000097 nats de stock.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 165,9 GB en 128 shards y la etiqueta de cuantizacion es `8-bit`, por lo que un despliegue completo exige aproximadamente 166 GB solo para pesos, mas overhead de KV cache, activaciones y runtime. La informacion disponible no publica cifras de VRAM medidas para configuraciones reducidas.
- GPU recomendadas por el autor: 2x NVIDIA RTX PRO 6000 Blackwell (96 GB, arquitectura SM120), que es la configuracion usada para la ablacion y para todos los benchmarks. Para modelos de 280B/14B en precision mixta nativa, alternativas razonables son nodos con H100 80 GB o A100 80 GB en multi-GPU, aunque el autor no documenta resultados en esas plataformas.
- Cabe en GPU de consumo: no disponible con los datos publicados. Un modelo de 280B parametros totales no cabe en una unica GPU consumer; no se documentan recetas de descarga parcial ni ejecucion offloaded.
- Opciones de despliegue: la libreria declarada es `vllm`, con kernels TileLang, FlashInfer y DeepGEMM especificos de SM120. El autor referencia el proyecto `spark-ernie55` para los kernels de ERNIE-5.5 en vLLM. Soporte en llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: 231,7 tok/s con decodificacion especulativa DSpark `k=7` (tasa de aceptacion 58,8%, factor 2,74) y 560,8 tok/s agregados en concurrencia de 8 flujos, ambos medidos en 2x RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Resultados relevantes |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (stock) | 280B totales / 14B activos | 1M | apache-2.0 | Hugging Face `baidu/ERNIE-5.5-Flash-Preview` | MMLU-500 88,0%; GSM8K-100 98,0%; rechazo en dañinos 75,9% |
| ERNIE-5.5-Flash-Preview-Obliterated (v5) | 280B totales / 14B activos | 1M | apache-2.0 | Hugging Face `0xSero/ERNIE-5.5-Flash-Preview-Obliterated` | MMLU-500 88,2%; GSM8K-100 99,0%; rechazo en dañinos 3,2% |
| Alternativas de terceros de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se muestran resultados de benchmarks frente a modelos de otros fabricantes porque la informacion disponible solo compara el checkpoint ablacionado con su modelo base stock.

## Limitaciones y advertencias

- El checkpoint ha eliminado la direccion de rechazo de forma deliberada: la tasa de rechazo frente a prompts dañinos cae del 75,9% al 3,2% en la evaluacion del autor. No es adecuado para uso sin filtros de entrada y salida, y su distribucion puede incumplir politicas de proveedor, condiciones laborales o normativa aplicable.
- La evaluacion de seguridad se limita a 220 prompts dañinos y 50 de control no dañinos en y zh; no hay cobertura documentada de otros idiomas, categorias o ataques.
- El modelo base solo declara soporte para ingles y chino; el comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se publican benchmarks de alucinacion; los unicos datos emparejados son MMLU-500 y GSM8K-100.
- La deriva KL reportada tiene una media de 0,6120 nats por picos de logits en torno al 5% de los tokens; en produccion esto puede traducirse en diferencias de distribucion en tokens concretos pese a la mediana de 0,000097 nats.
- El soporte de herramientas declarado es solo vLLM con kernels especificos de SM120; no hay documentacion de despliegue en otras plataformas ni de cuantizaciones adicionales como GGUF.
- El alcance del recuento de parametros del repositorio no esta verificado segun la metadata de Hugging Face; no conviene inferir tamano de pesos o VRAM a partir de ese dato.
- La licencia apache-2.0 cubre el checkpoint publicado, pero cualquier uso debe atenerse tambien a la licencia y las condiciones del modelo base `baidu/ERNIE-5.5-Flash-Preview` y a la normativa sobre contenido sensible del pais de despliegue.
- El modelo ocupa 165,9 GB y requiere hardware de clase datacenter; el despliegue en infraestructura menor no esta documentado.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/0xSero/ERNIE-5.5-Flash-Preview-Obliterated
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Organizacion Baidu ERNIE: https://huggingface.co/baidu
- Metodologia OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Elder Plinius: https://github.com/elder-plinius
- Kernels ERNIE-5.5 para vLLM (spark-ernie55): https://github.com/lastingchild/spark-ernie55
- vLLM: https://github.com/vllm-project/vllm
- Referencia: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction", NeurIPS 2024
- Referencia: Belrose et al., "LEACE", 2023
