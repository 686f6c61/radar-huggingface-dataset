# Helmcode/ALIA-40b-fc-2607-NVFP4

## Resumen

ALIA-40b-fc-2607-NVFP4 es una cuantizacion NVFP4 (W4A4) del modelo BSC-LT/ALIA-40b-fc-2607, desarrollado por el equipo de Language Modeling del AI Institute del Barcelona Supercomputing Center (BSC). La cuantizacion la realizo Helmcode S.L. el 29 de noviembre de 2026 y se empleo para servir el modelo durante el hackathon del BSC de los dias 11 y 12 de diciembre de 2026. El modelo base es un ajuste fino de BSC-LT/ALIA-40b, orientado especificamente a function calling y conversacion multilingue en lenguas ibericas.

El modelo original es un transformer de tipo Llama con aproximadamente 26.230 millones de parametros (segun los pesos en safetensors del checkpoint cuantizado), y su configuracion permite una longitud de contexto de hasta 163.840 tokens mediante rope scaling de tipo llama3 con factor 40. La cuantizacion reduce el peso de los pesos de aproximadamente 81 GB en bf16 a unos 32 GB en dos shards de safetensors, manteniendo en bf16 el `lm_head` y las capas del decodificador 0, 44, 45, 46 y 47 (35 modulos en total) para preservar calidad en los extremos de la red.

La relevancia de esta ficha radica en que combina un modelo europeo de function calling con un esquema de cuantizacion de 4 bits nativo para Blackwell (NVFP4, W4A4 con escalas de grupo FP8), lo que permite desplegarlo en una unica GPU de 96 GB con contexto de 32.768 tokens y concurrencia alta. El modelo base esta entrenado con instrucciones pero no ha pasado por alineamiento de seguridad ni de valores, advertencia que se hereda en esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only), cuantizacion NVFP4 W4A4 sobre el modelo base ALIA-40b-fc-2607 |
| Parametros totales | 26.230.923.866 (pesos del checkpoint cuantizado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 163.840 tokens segun configuracion (rope scaling llama3, factor 40); servido a 32.768 tokens en la configuracion de referencia |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en pesos y activaciones de entrada, grupo de 16, escalas de grupo FP8 E4M3, escala global por tensor); capas 0, 44, 45, 46, 47 y `lm_head` en bf16 |
| Idiomas soportados | Catalan (ca), espanol (es), ingles (en), euskera (eu), gallego (gl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors 0.20.1, esquema `nvfp4-pack-quantized`), 2 shards, ~32 GB |

## Arquitectura y entrenamiento

El modelo base ALIA-40b-fc-2607 es un transformer decoder-only de la familia Llama, ajustado a partir de BSC-LT/ALIA-40b por el equipo de Language Modeling del BSC. Esta especializado en function calling y conversacion, y su card original documenta resultados en BFCL. La configuracion del modelo permite contextos de hasta 163.840 tokens mediante rope scaling de tipo llama3 con factor 40.

La cuantizacion se realizo con `llm-compressor` 0.15.0 (`oneshot`, pipeline secuencial) y se guardo con `compressed-tensors` 0.20.1. Se aplico el esquema NVFP4 a todos los modulos `Linear` salvo `lm_head` y las capas 0, 44, 45, 46 y 47 (35 modulos en bf16). La calibracion uso 252 muestras de hasta 2.048 tokens extraidas de FLORES-200 dev+devtest (2.009 frases por lengua), con 21 muestras en cada una de 12 lenguas (es, ca, gl, eu, en, pt, fr, it, de, nl, el, pl), mezcladas con semilla 1234. Las escalas de activacion se calculan en tiempo de ejecucion por grupo (`dynamic: local`). El proceso se ejecuto con el modelo bf16 en RAM de CPU y un presupuesto de 60 GiB de GPU (una RTX PRO 6000 Blackwell). No se reentrenaron pesos. El `chat_template.jinja` y `chat_template_org.jinja` son identicos byte a byte a los del modelo original; los ficheros de tokenizer se reguardaron con `transformers` durante la cuantizacion.

## Capacidades

- Generacion de texto conversacional multilingue en catalan, espanol, ingles, euskera y gallego.
- Function calling / tool calling con bloques `<tool_call>` (parser `hermes` en vLLM).
- Razonamiento multi-paso con bloque de razonamiento separado (parser `qwen3` en vLLM, con soporte de `chat_template_kwargs` por peticion).
- Soporte de agentes y encadenamiento de llamadas a herramientas mediante el template de chat del modelo original.
- Capacidad de contexto largo (hasta 163.840 tokens en configuracion; 32.768 tokens probados en el despliegue de referencia).
- No se documentan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en lenguas ibericas: el modelo gestiona conversaciones multi-turno en catalan, espanol, euskera y gallego con contexto de hasta 32.768 tokens en el despliegue probado, suficiente para historiales largos y documentacion de soporte adjunta.
- Agentes de function calling en produccion: con parser `hermes` y `--enable-auto-tool-choice` en vLLM, el modelo puede emitir llamadas estructuradas a APIs internas (consultas a bases de datos, ticketing, CRM) dentro de pipelines de agentes.
- Razonamiento multi-paso con herramientas: el parser `qwen3` separa el bloque de razonamiento del resultado final, lo que permite auditar la cadena de pensamiento en flujos de agentes que requieren trazabilidad.
- Asistentes internos para administraciones publicas en Cataluna y Espana: al estar bajo licencia Apache 2.0 y con pesos abiertos, se puede desplegar en infraestructura propia, lo que encaja con requisitos de residencia de datos y evaluaciones tipo GDPR, AI Act o DORA.
- Procesamiento de documentos largos en lenguas cooficiales: la ventana de contexto configurable permite resumir o extraer informacion de contratos, normativa o expedientes en catalan, gallego, euskera y espanol sin trocear en exceso.
- Despliegue en una unica GPU Blackwell de 96 GB: con NVFP4 W4A4, dos replicas en una RTX PRO 6000 Blackwell con vLLM 0.25.1 y KV cache FP8 permiten servir carga concurrente (hasta 96 secuencias por replica) para prototipos y hackathons.
- Evaluacion de cuantizacion en entornos de investigacion: util para comparar el impacto de NVFP4 frente al modelo bf16 original en tareas de function calling, aunque no se ha publicado una evaluacion de calidad de esta cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion. La model card indica explicitamente que no se ha publicado ninguna evaluacion de calidad de esta version NVFP4 frente al original en bf16, y remite a la card original de BSC-LT/ALIA-40b-fc-2607 para los resultados BFCL del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GB de pesos en NVFP4 mas KV cache. En la configuracion de referencia se sirvio con `--gpu-memory-utilization 0.92` en una GPU de 96 GB, con `--max-model-len 32768`, `--max-num-seqs 96` y KV cache en FP8.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, sm_120) es la unica probada segun la model card. NVFP4 W4A4 se ejecuta de forma nativa en Blackwell; otras GPU no fueron probadas.
- Cabe en GPU de consumo: no hay datos que confirmen su funcionamiento en GPU de consumo; la cuantizacion NVFP4 depende de soporte nativo en Blackwell y no se ha validado en otras arquitecturas.
- Opciones de despliegue: vLLM 0.25.1 (CUDA 13.0, cuDNN 9.24) es el unico backend probado. El formato compressed-tensors es compatible con el ecosistema vLLM; no se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que el arranque tarda unos 2-3 minutos con cache de `torch.compile` caliente y hasta unos 15 minutos en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helmcode/ALIA-40b-fc-2607-NVFP4 | 26.230.923.866 (pesos cuantizados) | 163.840 (config), 32.768 probado | NVFP4 W4A4 | Apache 2.0 | Hugging Face |
| BSC-LT/ALIA-40b-fc-2607 (original bf16) | no disponible en la informacion | 163.840 (config) | bf16 | Apache 2.0 | Hugging Face |
| BSC-LT/ALIA-40b (base del ajuste) | no disponible en la informacion | no disponible | bf16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El modelo original esta entrenado con instrucciones pero no ha pasado por alineamiento de seguridad ni de valores; esta cuantizacion hereda esa limitacion.
- No se ha publicado ninguna evaluacion de calidad de esta cuantizacion frente al modelo bf16 original, por lo que se desconoce la degradacion introducida por NVFP4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero aplicable a cualquier modelo de lenguaje sin alineamiento de seguridad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la configuracion permite 163.840 tokens, pero solo se probaron 32.768 tokens con esta cuantizacion; contextos mas largos no estan validados.
- Limitaciones de idioma: el modelo esta orientado a ca, es, en, eu y gl; el resto de idiomas no estan cubiertos de forma declarada.
- La calibracion uso FLORES-200 devtest, por lo que no se debe evaluar este checkpoint en FLORES devtest (fuga de datos de calibracion).
- La KV cache FP8 se sirve sin escalas calibradas y vLLM emite un aviso al respecto; si se necesita bf16 en KV cache hay que eliminar `--kv-cache-dtype fp8` y asumir mas memoria.
- NVFP4 W4A4 solo se ha probado en Blackwell; en otras GPU el comportamiento no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento de seguridad traslada al desplegador la responsabilidad de filtrado y moderacion.
- El tokenizer se reguardo con `transformers` durante la cuantizacion y no incluye `tokenizer.model` ni `special_tokens_map.json`, lo que puede afectar a flujos que dependan de esos ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helmcode/ALIA-40b-fc-2607-NVFP4
- Modelo base: https://huggingface.co/BSC-LT/ALIA-40b-fc-2607
- Modelo base del ajuste: https://huggingface.co/BSC-LT/ALIA-40b
- Evaluacion del modelo original (BFCL): https://huggingface.co/BSC-LT/ALIA-40b-fc-2607#evaluation
- Repositorio de llm-compressor: https://github.com/vllm-project/llm-compressor
- Paper de referencia citado en los tags (arXiv:2502.08489): https://arxiv.org/abs/2502.08489
- Web de Helmcode: https://helmcode.com/
- Web de Helmcode en espanol: https://helmcode.com/es
- GitHub de Helmcode: https://github.com/helmcode
- Helmcode Enterprise: https://cloud.helmcode.com/
- Canal de YouTube de Helmcode: https://www.youtube.com/@helmcode
- Contacto del equipo del BSC: ai_institute_languagemodeling@bsc.es
