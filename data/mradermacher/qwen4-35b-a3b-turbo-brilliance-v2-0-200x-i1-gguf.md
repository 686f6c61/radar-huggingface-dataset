# mradermacher/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-i1-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-i1-GGUF es una cuantizacion en formato GGUF del modelo DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x, un ajuste fino (fine-tune) comunitario sobre una base Qwen4 de arquitectura Mixture of Experts (MoE). La variante aqui descrita ha sido producida por mradermacher, un conocido cuantizador de la comunidad de Hugging Face, aplicando cuantizacion con pesos imatrix (importance matrix) para preservar la calidad en tamanos reducidos. El modelo base presenta 56.376.690.560 parametros totales segun los datos de safetensors, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, una discrepancia que conviene tener en cuenta.

El modelo esta disenado como un "todo en uno" que integra multiples modos de operacion: modos instruct, de razonamiento bajo, alto y muy alto (Xhigh), ademas de lo que el autor denomina "AI Constructs" (construcciones de IA especializadas para brainstorming, docencia, agentes, programacion, escritura creativa y rol). Esta orientado a casos de uso generalistas con enfasis en razonamiento, generacion de codigo, agentes con tool calling y escritura creativa multilingue en 16 idiomas.

La relevancia de esta ficha reside en su disponibilidad como GGUF cuantizado, lo que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio), algo impensable con los pesos originales en bfloat16. La licencia Apache 2.0 facilita su uso comercial, si bien las capacidades declaradas por el autor deben tomarse con cautela dado que no se aportan benchmarks verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; base Qwen4 (qwen4_moe) |
| Parametros totales | 56.376.690.560 (dato de safetensors); la nomenclatura indica ~35B con ~3B activos, discrepancia no aclarada |
| Parametros activos | ~3B segun la nomenclatura "A3B" (no confirmado oficialmente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, IQ3_XXS, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_M, IQ2_XS, IQ2_S, IQ2_XXS, IQ1_S, IQ1_M, Q4_0, Q4_1, IQ3_XS, IQ3_S, small-IQ4_NL (segun lista de la model card) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); pesos originales en bfloat16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, identificado con la etiqueta qwen4_moe. La nomenclatura "35B-A3B" indica un modelo con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, si bien el recuento real de safetensors reporta 56,37 mil millones, lo que sugiere que el ajuste fino pudo haber expandido o fusionado capas. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino del autor (DavidAU).

La innovacion principal de esta variante es la incorporacion de multiples "modos" y "AI Constructs" declarados en la model card: 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto, 54 de razonamiento Xhigh, 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs. Estos modos se activan presumiblemente mediante prompts de sistema o plantillas especificas, no mediante cabezas separadas. La cuantizacion i1 (imatrix) realizada por mradermacher emplea una matriz de importancia para minimizar la perdida de perplejidad en cuantizaciones agresivas, lo que resulta especialmente relevante en arquitecturas MoE donde ciertos expertos pueden quedar infrarepresentados.

## Capacidades

- Generacion de texto general y conversacional en 16 idiomas.
- Razonamiento en multiples niveles declarados: instruct, low reasoning, high reasoning y Xhigh reasoning (seleccionables por prompt).
- Generacion de codigo y tareas de programacion (modo "Coder AI Construct").
- Tool calling y function calling, orientado a agentes ("Agent AI Construct", etiquetas tools/agents/harness).
- Razonamiento multi-paso y modo thinking (etiquetas think).
- Escritura creativa, ficcion, narrativa de todos los generos y roleplaying.
- Capacidades de vision: la model card indica "This is a vision model" y remite a archivos mmproj en el repositorio estatico.
- Constructs especializados: brainstorming, brainstorming de negocio, docencia universal, agente y programador.
- Capacidades multilingues nativas en arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en 16 idiomas, lo que permite desplegar un unico modelo para soporte en espanol, ingles, arabe o japones sin cambiar de backend.
- Generacion de codigo en produccion: el modo Coder y el soporte de tool calling permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas (compiladores, linters, APIs).
- Agentes autonomos: las etiquetas de agente y harness, junto con el modo thinking, lo hacen adecuado para orquestacion multi-paso con llamadas a herramientas y planificacion.
- Escritura creativa y narrativa: el modo creativo y roleplaying permite generar ficcion, guiones y dialogos de personajes con control de genero y estilo.
- Docencia y generacion de material educativo: el "Universal Teacher AI Construct" esta pensado para explicar conceptos, generar ejercicios y adaptar el nivel explicativo.
- Analisis de imagenes con vision: al disponer de mmproj, puede emplearse en tareas de descripcion de imagenes, extraccion de informacion de capturas o moderacion visual, siempre que se descargue el proyector correspondiente del repo estatico.
- Brainstorming de negocio: el "Brainstorm Business AI Construct" permite sesiones de ideacion estructurada para productos, campanas o estrategia.
- Despliegue en hardware de consumo: gracias a las cuantizaciones i1-Q2_K (25,7 GB) y otras intermedias, puede ejecutarse en estaciones con GPU de 24-48 GB o en CPU con suficiente RAM, habilitando prototipado local sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; unicamente se aportan graficos genericos sobre perplejidad de tipos de cuantizacion (no especificos de este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: el quant i1-Q2_K ocupa 25,7 GB en disco; en ejecucion con offload parcial a CPU puede requerir entre 26 y 30 GB de VRAM/RAM combinados. Los quants de mayor calidad (Q5_K_M, Q6_K) no figuran con tamano en la informacion disponible, pero por la relacion habitual se situarian por encima de 40 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para los quants altos; RTX 4090 (24 GB) solo admite los quants mas agresivos con offload parcial.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q2/IQ2/IQ3 y offload parcial a RAM; en GPUs de 16 GB solo con cuantizaciones muy agresivas y rendimiento degradado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; para los pesos originales en bfloat16, vLLM o TGI (no aplicable directamente al GGUF).
- Latencia y throughput: no disponible. Al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-i1-GGUF (este) | ~35B totales / ~3B activos (nominal); 56,37B en safetensors | no disponible | Apache 2.0 | GGUF imatrix | Fine-tune comunitario con 54 modos y constructs |
| Qwen4-35B-A3B (base oficial, referencia) | ~35B / ~3B activos | no disponible en esta ficha | Apache 2.0 (presumible) | safetensors, GGUF | Modelo base sin los modos ni constructs del fine-tune |
| Mixtral 8x7B (referencia MoE) | 46,7B totales / 12,9B activos | 32k | Apache 2.0 | safetensors, GGUF | MoE denso con mas parametros activos; sin vision |
| DeepSeek-V2-Lite (referencia MoE) | 15,7B / 2,4B activos | 32k | MIT | safetensors, GGUF | Menor tamano, sin constructs ni vision |

La comparativa es orientativa: no se dispone de datos de rendimiento verificables del modelo analizado, por lo que la comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de rendimiento en MMLU, HumanEval, GSM8K ni tareas agenticas; las capacidades declaradas por el autor no estan validadas de forma independiente.
- Discrepancia de parametros: la nomenclatura indica ~35B totales pero safetensors reporta 56,37B, lo que puede afectar a estimaciones de VRAM y a la comparabilidad con otros modelos.
- Riesgo de alucinacion: como todo LLM, especialmente en modos de razonamiento forzado o constructs especializados, puede generar contenido plausible pero falso.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un fine-tune comunitario sobre Qwen4, hereda los sesgos del modelo base y del dataset de ajuste, no auditados.
- Limitaciones de contexto: la longitud de contexto no se especifica; conviene verificarla en el config del modelo base antes de desplegarlo en produccion.
- Idiomas: aunque declara 16 idiomas, la calidad relativa por idioma no esta documentada; el espanol figura entre los soportados pero sin evaluacion especifica.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir tambien las condiciones de Qwen4; verificar la licencia del modelo base original.
- Constructs y modos: los "54 modos" y "AI Constructs" son afirmaciones del autor sin validacion; pueden no comportarse de forma consistente y requerir prompts de sistema especificos.
- Vision: requiere descargar el archivo mmproj desde el repositorio estatico; sin el, el modelo funciona solo como texto.
- Cuantizacion agresiva: los quants i1-Q2_K e IQ2 pueden degradar notablemente la calidad, especialmente en tareas de razonamiento y codigo; se recomienda IQ3 o superior para produccion.

## Enlaces

- Repositorio Hugging Face (este quant): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Repositorio estatico de quants (incluye mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo base (fine-tune de DavidAU): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Pagina de resumen de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
