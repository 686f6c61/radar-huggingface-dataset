# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw es una cuantizacion GGUF de tipo FITQ-128, sin calibracion (zero-imatrix), del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 el 8 de diciembre de 2026. El objetivo es comprimir un modelo MoE de gran tamano hasta unos 2,2 bits por peso para que pueda ejecutarse en una unica GPU Tesla V100 de 16 GB, una arquitectura Volta sin aceleracion nativa para muchas operaciones modernas, manteniendo un rendimiento aceptable mediante un motor de inferencia especifico (VoltaXceed, parte del ecosistema CUDAXceed).

El modelo conserva la estructura MoE del original: 40 capas, dimension oculta de 2048, 256 expertos enrutados con 8 activos mas 1 compartido y dimension de feed-forward de 512. La cuantizacion emplea tipos de tensor propietarios FITQ_T2..FITQ_T5 (codigos 58..63 de GGUF), proyecciones densas en Q8_0 con una LoRA coreana (m=0.15) que reduce las fugas de tokens extranjeros, y routers en BF16. Incluye tambien un drafter MTP oficial incrustado (actualizacion del 7 de diciembre de 2026) para decodificacion especulativa, lo que acelera la generacion sin GPU adicional.

Su relevancia actual reside en que demuestra una via practica para servir modelos MoE de 35B en hardware Volta de segunda mano con 16 GB de VRAM y 16 GB o mas de RAM del sistema, un escenario habitual en entornos con presupuesto limitado. La licencia Apache 2.0 y el enfoque en coreano, ingles y chino lo hacen interesante para despliegues multilingues en produccion con GPUs antiguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo base; no se detalla el desglose exacto) |
| Longitud de contexto | no disponible (se menciona un vocabulario de borrador de 64K con preservacion de Hangul, pero no la ventana de contexto) |
| Tipos de cuantizacion | GGUF FITQ-128 (tipos FITQ_T2..FITQ_T5, codigos 58..63), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en expertos del drafter MTP |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (nativo del motor VoltaXceed; no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen4-35B-A3B original, un transformer de mezcla de expertos con 40 capas, dimension oculta de 2048, 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido, y una dimension de feed-forward de 512. La cuantizacion FITQ-128 se aplica a las matrices gate/up/down con un esquema de tipo trellis de 128 estados sin imatrix de calibracion (zero-imatrix), mientras que las proyecciones densas se mantienen en Q8_0 y los routers en BF16 para preservar la precision del enrutado (SQNR de 10,49 / 10,48 dB).

Una modificacion destacable es la adaptacion linguistica al coreano mediante una LoRA (KO-LoRA, m=0.15) integrada en las proyecciones densas Q8_0, que reduce la probabilidad de fuga de tokens extranjeros sin guardia en un factor de 87,7x (de 1,9206 % a 0,0219 %). Ademas, el paquete incrusta un drafter MTP oficial (capa blk.40) procedente de la actualizacion oficial del 7 de diciembre de 2026 del modelo base, con proyecciones densas en Q8_0 y expertos en IQ4_NL, para decodificacion especulativa. El vocabulario de borrador de 64K preserva caracteres Hangul (archivo qwen4_ko_vocab64k_ids.txt). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen y no se detallan en la ficha.

## Capacidades

- Generacion de texto conversacional multilingue en coreano, ingles y chino.
- Razonamiento y generacion de codigo (inherentes al modelo base Qwen4-35B-A3B; no se documentan evaluaciones especificas en esta cuantizacion).
- Decodificacion especulativa integrada mediante el drafter MTP oficial incrustado, que acelera la generacion sin GPU adicional.
- Opcionalmente, un drafter auxiliar "4+1" (Qwen4-35B-A3B-KO-DMTP-v3, 770 MiB, con taps attn_mix en capas L20/24/28/32/36) que puede ejecutarse en una segunda V100.
- Filtro de idioma opcional (--lang-guard auto en VoltaXceed) que reduce fugas de tokens CJK: 0/15 en el conjunto komix15, mientras deja pasar consultas en chino y japones y solicitudes estructuradas JSON/GBNF sin modificar.
- Soporte de salida estructurada mediante JSON y gramaticas GBNF (mencionado en el contexto del filtro de idioma).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el pipeline es text-generation).

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con respuestas en coreano gracias a la adaptacion KO-LoRA y al filtro de idioma opcional, que evita que se cuele texto en otros idiomas durante la respuesta. Adecuado porque la fuga de tokens extranjeros se reduce un 87,7x respecto a la version sin adaptacion.
- Generacion de codigo en pipelines de desarrollo con GPUs V100 existentes: al caber en una sola V100-16GB con 0 fallos de expertos enrutados, permite servir un modelo MoE de 35B en granjas de servidores con hardware Volta amortizado, generando codigo y explicaciones tecnicas sin necesidad de comprar GPUs Ampere o superiores.
- Inferencia en entornos con presupuesto de VRAM limitado (16 GB): el modelo ocupa 12,46 GB de nucleo en VRAM y 11,52 GB de shard PLE en RAM del host, lo que permite desplegar en un nodo con 1x V100-16GB y 16 GB o mas de RAM del sistema, sin requerir GPU de mayor capacidad.
- Procesamiento de documentos y resumenes bilingues coreano-ingles o coreano-chino: el soporte de tres idiomas y el filtro de idioma evitando contaminacion cruzada hacen que el modelo mantenga la lengua de entrada en tareas de traduccion, resumen o extraccion de informacion.
- Generacion estructurada con JSON o gramaticas GBNF: el modelo pasa sin modificacion las solicitudes estructuradas a traves del filtro de idioma, por lo que es util para APIs que devuelven objetos JSON validos, enrutamiento de consultas o extraccion de entidades con esquemas estrictos.
- Prototipado e investigacion de decodificacion especulativa: al incluir el drafter MTP oficial incrustado y soportar un drafter auxiliar en una segunda V100, sirve como plataforma para experimentar con tecnicas de aceleracion de inferencia en MoE cuantizados a 2,2 bpw.
- Evaluacion de calidad de cuantizaciones ultrabajas: con metricas publicadas de KL frente a Q8_0 (KL_mean = 0,51530, KL_med = 0,20507, argmax = 74,20 % sobre 4.946 posiciones), es un caso de referencia para investigar el compromiso entre compresion y fidelidad en cuantizacion trellis de modelos MoE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio (teacher-forced) frente a KO-Q8_0 | 0,51530 (IC 95 %: [0,4609, 0,5677]) |
| KL mediana | 0,20507 |
| KL p95 | 2,13036 |
| Tasa de argmax coincidente con KO-Q8_0 | 74,20 % (3.670 / 4.946) |
| Tamano de muestra | 27 prompts (bench12 + komix15), n_pos = 4.946, bootstrap por cluster de prompts a 10.000 remuestreos |
| SQNR de routers BF16 | 10,49 / 10,48 dB |
| Fugas foraneas sin guardia (KO-LoRA m=0.15) | 1,9206 % -> 0,0219 % (reduccion de 87,7x) |
| Fugas CJK con --lang-guard auto en komix15 | 0/15 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento de V100 se cortan en el texto proporcionado ("1x V100-16GB, 877,5 MHz de stock, 0 fallos de expertos enrutados, ..."), por lo que no hay cifras completas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 12,46 GB de nucleo de GPU en VRAM (con 0 fallos de expertos enrutados) mas 11,52 GB de shard PLE IQ4_NL residente en RAM del host; total 23,98 GB entre GPU y sistema.
- GPU recomendada: 1x Tesla V100-16GB como configuracion de referencia.
- RAM del sistema: 16 GB o mas.
- Granjas de GPU compatibles segun la documentacion del ecosistema Xceed: Volta (V100/Titan V, sm_70), Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/86), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, sm_89) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark, sm_100a/120a/121a) mediante sus forks correspondientes.
- Cabe en GPU de consumo: si, en RTX 30 y RTX 40 con al menos 16 GB de VRAM (por el nucleo de 12,46 GB), segun la tabla de compatibilidad de forks (AmpereXceed, AdaXceed).
- Opciones de despliegue: VoltaXceed (recomendado, requiere PR #7 / PR #8+), CUDAXceed como hub unificado, AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed. No es compatible con llama.cpp estandar; para esa via existe la variante Q8_0 del mismo autor (karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0).
- Latencia y throughput: no disponibles en la informacion proporcionada (la seccion de benchmarks de V100 aparece truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw | 56,38B totales (MoE, ~3B activos) | no disponible | GGUF FITQ-128, 2,2 bpw | Apache 2.0 | 1.128 descargas en el Hub |
| karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 | mismo base Qwen4-35B-A3B | no disponible | GGUF Q8_0, compatible con llama.cpp | no disponible en la ficha | Variante oficial del mismo autor |
| Qwen/Qwen4-35B-A3B (base) | ~35B MoE | no disponible | Pesos completos en safetensors (inferido por el nombre del repo base) | Apache 2.0 (heredado) | Hub oficial |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB | n/a (drafter) | Drafter MTP con taps attn_mix | no disponible en la ficha | Hub del mismo autor |

No se dispone de otros modelos comparables de terceros en la informacion proporcionada (ni datos de rendimiento que permitan comparar calidad con alternativas de cuantizacion ultrabaja de otros autores).

## Limitaciones y advertencias

- La cuantizacion a 2,2 bpw implica una perdida notable de fidelidad frente al modelo en Q8_0: KL medio de 0,515 y solo 74,20 % de coincidencia de argmax; no es adecuada si se requiere maxima precision, como en tareas de codigo critico o matematicas exactas.
- Requiere un motor especifico (VoltaXceed / ecosistema CUDAXceed) con soporte para los tipos de tensor GGUF propietarios FITQ_T2..FITQ_T5 (codigos 58..63). No funciona en llama.cpp estandar ni en vLLM/TGI/Ollama sin modificaciones no documentadas.
- La alineacion linguistica esta orientada al coreano (KO-LoRA): es posible que la calidad en ingles y chino se vea ligeramente afectada respecto al modelo base, aunque no se publican metricas por idioma.
- El filtro de idioma (--lang-guard auto) es una herencia del motor de inferencia, no del modelo; si se usa otro backend no se dispone de esa proteccion frente a fugas de tokens extranjeros.
- La seccion de benchmarks de V100 de la model card aparece truncada, por lo que no hay datos verificables de latencia, throughput ni de calidad de generacion en tareas estandar (MMLU, HumanEval, GSM8K); cualquier afirmacion de rendimiento en produccion debe validarse con pruebas propias.
- El modelo hereda los sesgos y riesgos de alucinacion del Qwen4-35B-A3B base, que no se documentan en esta ficha; no se han publicado evaluaciones de seguridad ni de sesgo para la version cuantizada.
- Aunque la licencia es Apache 2.0, la model card no detalla condiciones adicionales; conviene verificar la licencia del modelo base y del motor VoltaXceed (no se indica su licencia en la informacion disponible) antes de uso comercial en produccion.
- El drafter MTP incrustado y el drafter auxiliar DMTP-v3 dependen de ficheros externos y de la version del motor; las actualizaciones del motor pueden romper la compatibilidad de formatos FITQ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100 / Titan V): https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed (A100 / RTX 30): https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed (RTX 40 / L40S): https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed (B200 / RTX 50 / DGX Spark): https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
