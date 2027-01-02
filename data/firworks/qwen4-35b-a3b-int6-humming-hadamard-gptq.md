# Firworks/Qwen4-35B-A3B-Int6-Humming-Hadamard-GPTQ

## Resumen

Qwen4-35B-A3B-Int6-Humming-Hadamard-GPTQ es una cuantizacion de 6 bits del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Firworks el 2 de enero de 2027. El modelo base es un transformer de arquitectura mixta Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi "A3B"), con 40 capas de decodificador: 30 capas recurrentes Gated DeltaNet y 10 capas de self-attention QSA con indexers, mas una torre de vision ViT de 27 capas.

La cuantizacion aplica un esquema uint6 con group_size=128 sobre los 10.240 expertos enrutados (32,21B parametros), combinando una rotacion Walsh-Hadamard en bloques de 128 y GPTQ secuencial por experto con Hessian completa. El backbone denso, los routers, los expertos compartidos, el encoder de vision y el modulo MTP se mantienen intactos en BF16, al igual que la tabla PLE/Engram de n-gramas (40,96 GB) que se descarga a RAM de CPU.

Su relevancia practica es inmediata: los pesos de texto en GPU ocupan 30,31 GB (29,24 GiB cargados en vLLM con la torre de vision), lo que permite ejecutar un modelo MoE multimodal de 35B en una unica GPU consumer de 32 GB como la RTX 5090, con una degradacion de perplejidad de solo el 0,10% frente a BF16 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet (linear_attn) + 10 capas QSA (self_attn) con indexers, hyper-connections de 4 flujos, torre de vision ViT de 27 capas, modulo MTP |
| Parametros totales | 30.650.804.883 (segun metadatos del Hub; el modelo base se denomina 35B-A3B) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible (la cuantizacion se evaluo con contextos de hasta 4K tokens) |
| Tipos de cuantizacion | INT6 (uint6, group_size=128) con rotacion Walsh-Hadamard (block=128) y GPTQ secuencial per-expert; activaciones en BF16 (W6A16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (19 shards, 42.346 tensores); compatible con transformers y vLLM >= 0.34.0 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B combina capas recurrentes Gated DeltaNet con capas de self-attention QSA e indexers, un MoE con 256 expertos enrutados por capa en 40 capas (10.240 expertos, 32,21B parametros), 40 expertos compartidos, routers (mlp.gate), hyper-connections de 4 flujos, un encoder de vision ViT de 27 capas con merger (0,89 GB en BF16) y una capa MTP para decodificacion especulativa (1,72 GB en BF16). Incluye ademas una tabla de embeddings n-grama PLE/Engram de 40,96 GB en BF16 que se mantiene en RAM de CPU mediante `EngramConfig(cpu_offload=True)`.

La cuantizacion se realizo en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) sobre 262.144 tokens de calibracion (128 x 2.048): un 34% (90.112 tokens) de trazas de razonamiento y codigo generadas on-policy por el propio Qwen4-35B-A3B en BF16, y un 66% (172.032 tokens) del dataset `inference-optimization/RazorCal` balanceado en 7 dominios (codigo, matematicas, ciencia STEM, STEM en chino, seguimiento de instrucciones, tool calling y conocimiento del mundo). Cada capa usa 256 Hessians por experto con contraccion Empirical-Bayes hacia la covarianza de entrada de la capa para expertos de baja frecuencia, ordenacion por group-Hessian con grupos contiguos (sin sobrecarga de g_idx) y clipping MSE por grupo consciente de la escala BF16. Todos los tensores empaquetados superaron una verificacion de ida y vuelta bit-exacta via `HummingWeightSchema.dequant_tensors` (diferencia relativa maxima 0,001665).

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento, matematicas y generacion de codigo (verificados en la validacion del cuantizador: 16/16 en matemáticas, 11/16 en codigo en carga en vivo con vLLM).
- Vision multimodal de imagen a texto (pipeline `image-text-to-text`, torre ViT de 27 capas con merger; verificacion de vision en vivo con vLLM).
- Contexto largo: evaluado en ventanas de 4K tokens con seguimiento de perplejidad (KL de 3,3946 frente a 3,3878 en BF16).
- Modo de razonamiento con trazas (el calibrado uso trazas de razonamiento y codigo on-policy del modelo base).
- Tool calling y agentes: el dataset de calibracion incluye el dominio de tool calling; el modelo base Qwen4 esta orientado a flujos de agente y multi-step reasoning (detalles no disponibles en la ficha del cuantizador).
- Arquitectura MoE con 256 expertos enrutados y 40 expertos compartidos por capa.
- Decodificacion especulativa mediante modulo MTP (capa 0 en BF16, 1,72 GB, cargada solo si se activa).
- Integracion nativa con vLLM >= 0.34.0 mediante kernels fusionados HummingIndexedExperts y HummingGroupedExperts.

## Casos de uso

- Servicio de inferencia multimodal en un solo nodo de 32 GB: al ocupar 29,24 GiB cargado en vLLM con vision (o aproximadamente 0,9 GiB menos con `--language-model-only`), permite atender cargas image-text-to-text en una unica RTX 5090 sin repartir el modelo entre GPUs.
- Generacion de codigo asistida: el modelo mantiene un 97,39% de top-1 respecto a BF16 en el conjunto held-out de Codigo+Matematicas (perplejidad 1,6303 frente a 1,6295), lo que lo hace apto para autocompletado y revisión de codigo con tool calling.
- Razonamiento matematico y STEM: con 16/16 en la prueba de matematicas en carga en vivo, sirve para resolucion de problemas paso a paso y tutorizacion en ingles y chino.
- Agentes con tool calling: el calibrado cubre explicitamente el dominio de tool calling y el modelo base esta orientado a agentes; sus kernels Humming se ejecutan en Turing, Ampere, Ada, Hopper y Blackwell.
- Analisis de documentos largos con imagenes: la ventana evaluada a 4K tokens con perplejidad casi identica a BF16 soporta flujos de extraccion de informacion de capturas, tablas y PDF maquetados.
- Atencion al cliente y chatbots multilingues en ingles y chino: el modelo ofrece conversacion multiturno con contexto de 4K verificado, aunque la ventana real del base no esta documentada aqui.
- Despliegue en pipelines de CI/CD o entornos de investigacion con presupuesto de memoria: el formato W6A16 de 30,31 GB en GPU permite reproducir evaluaciones de un MoE de 35B en hardware consumer en lugar de requerir A100/H100 de 80 GB.
- Decodificacion especulativa acelerada: activando el modulo MTP se puede reducir la latencia de generacion; el cuantizador reporta 1.005,2 tok/s en vLLM 0.36.0 (1,30x mas rapido que BF16) con 0 bucles o truncamientos.

## Benchmarks y rendimiento

Resultados de la verificacion del cuantizador frente al checkpoint BF16 del mismo modelo base (perplejidad y KL, no benchmarks academicos):

| Metrica | INT6 Humming GPTQ | BF16 | Diferencia |
|---|---|---|---|
| WikiText-2 (16.376 tokens), perplejidad | 6,0196 | 6,0138 | +0,10% |
| WikiText-2, top-1 | 93,18% | — | — |
| Codigo+Matematicas held-out (8.188 tokens), perplejidad | 1,6303 | 1,6295 | +0,05% |
| Codigo+Matematicas, top-1 | 97,39% | — | — |
| Contexto largo 4K (16.380 tokens), perplejidad | 3,3946 | 3,3878 | +0,20% |
| Contexto largo 4K, top-1 | 96,03% | — | — |
| KL WikiText-2 vs W8A8 FP8 RTN (37,87 GB) | -9,2% | — | — |
| KL Codigo+Matematicas vs W8A8 FP8 RTN | -17,0% | — | — |
| KL contexto largo 4K vs W8A8 FP8 RTN | -7,1% | — | — |
| Prueba en vivo vLLM 0.36.0 (32 preguntas) | 27/32 (84,38%) | 27/32 | Igual que BF16 |
| Matematicas en vivo | 16/16 | — | — |
| Codigo en vivo | 11/16 | — | — |

Throughput en vivo en vLLM 0.36.0: 1.005,2 tok/s, ratio mediano de tokens de 1,007x, 0 bucles/truncamientos. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 29,24 GiB cargado en vLLM 0.36.0 con torre de vision; 30,31 GB de pesos de texto en GPU. Aproximadamente 0,9 GiB menos con `--language-model-only`.
- GPU recomendadas: RTX 5090 de 32 GB como objetivo verificado (encaja con margen para KV cache). Compatible a nivel de kernels con Turing (sm_75), Ampere (sm_80/sm_86), Ada (sm_89), Hopper (sm_90) y Blackwell (sm_100/sm_120). Cuantizado en una RTX PRO 6000 Blackwell (96 GB).
- Cabe en GPU consumer: si, en la RTX 5090 de 32 GB. En GPUs de 24 GB no entra solo con estos pesos, salvo descarga parcial adicional no documentada.
- RAM de CPU necesaria: aproximadamente 40,96 GB para la tabla PLE/Engram en BF16 fijada en memoria (`cpu_offload=True`), mas el margen del sistema.
- Opciones de despliegue: vLLM >= 0.34.0 (via kernels HummingIndexedExperts/HummingGroupedExperts), transformers (libreria declarada). No se mencionan soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 1.005,2 tok/s en vLLM 0.36.0, 1,30x mas rapido que BF16.
- Espacio en disco: repositorio de 73,89 GB (73.884.521.976 bytes) en 19 shards safetensors.
- Modulo MTP: 1,72 GB adicionales, cargado solo si se activa la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Memoria en GPU | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Int6-Humming-Hadamard-GPTQ (este) | 30,65B segun Hub (35B-A3B) | uint6 g128 (W6A16) | 30,31 GB texto; 29,24 GiB en vLLM con vision | Apache 2.0 | `-9,2%` KL WikiText-2 y `-17,0%` KL Codigo+Matematicas frente a W8A8 FP8 RTN |
| Qwen/Qwen4-35B-A3B BF16 | 35B-A3B | BF16 | 70,08 GB texto | Apache 2.0 | Referencia de calidad; requiere GPU >= 80 GB o reparto multi-GPU |
| W8A8 FP8 RTN del mismo base | 35B-A3B | FP8 W8A8 | 37,87 GB | Apache 2.0 | Peor KL en las tres metricas y 7,56 GB mas de VRAM que este modelo |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | No disponible | No aparece informacion en la fuente; no se puede establecer comparacion |

## Limitaciones y advertencias

- Solo se ha verificado el cuantizador en vLLM >= 0.34.0 con kernels Humming; otras runtimes (llama.cpp, Ollama, TGI) no se mencionan y pueden no soportar este esquema.
- Requiere aproximadamente 40,96 GB de RAM de CPU para la tabla PLE/Engram en BF16; un equipo con menos memoria no podra cargar el modelo.
- La torre de vision y el modulo MTP estan en BF16: los 29,24 GiB cargados dependen de incluirlos; con `--language-model-only` se reducen.
- La cuantizacion introduce una degradacion ligera pero medible: +0,10% de perplejidad en WikiText-2, +0,05% en Codigo+Matematicas y +0,20% en contexto largo 4K, con una tasa de acierto global igual a BF16 en la prueba en vivo (27/32).
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Ventana de contexto real del modelo base no documentada en esta ficha; las pruebas de la cuantizacion se limitan a 4K tokens.
- Riesgo de alucinacion: no documentado en la fuente; es una caracteristica esperable en modelos LLM de este tamano y no debe asumirse mitigacion especifica mas alla de las salvaguardas del modelo base.
- Sesgos: no documentados en la informacion disponible; los sesgos del modelo base deben revisarse en la model card original de Qwen/Qwen4-35B-A3B.
- El dataset de calibracion incluye trazas on-policy del propio modelo y datos de 7 dominios; pueden trasladarse sesgos de dominio a los expertos cuantizados.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen/Qwen4-35B-A3B, que comparte licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2 de enero de 2027 (pocos minutos de intervalo): la trazabilidad comunitaria es practicamente nula.
- El repositorio ocupa 73,89 GB, muy superior a los 30,31 GB utilizados en GPU, por la tabla PLE/Engram en CPU y la capa MTP en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/Qwen4-35B-A3B-Int6-Humming-Hadamard-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion citado: `inference-optimization/RazorCal` (la fuente no incluye URL directa; buscar en huggingface.co)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
