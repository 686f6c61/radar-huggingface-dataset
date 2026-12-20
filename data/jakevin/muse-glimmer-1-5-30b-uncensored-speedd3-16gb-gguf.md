# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF es una cuantizacion GGUF de precision mixta, con receta propia (Speed-D3), del modelo multimodal Muse-Glimmer-1.5-30B de Meta en su variante "Uncensored". Lo publica el usuario Jakevin en Hugging Face y esta pensado para ejecutarse directamente con llama.cpp y llama-server, incluyendo el proyector multimodal BF16 (mmproj) para entrada image-text-to-text. El modelo base es un transformer denso de 27.854.794.240 parametros (52 capas, atencion deslizante 3:1 con ventana de 2048 y RoPE, mas atencion completa NoPE, GQA 32Q/2KV, hidden 6656, FFN 19968, vocabulario 202048).

El objetivo de esta ficha es ofrecer un empaquetado de unos 16 GB (15.199 GB para el GGUF del modelo y 3.853 GB para el proyector visual, 19.051 GB en total) que quepa en GPUs de consumo con 16-24 GB de VRAM manteniendo una degradacion de perplejidad baja frente al BF16 de referencia. La receta emplea asignacion por unidad (104 bloques mas embed y head) con tipos iq3_s, iq4_xs, q4_k y q5_k, tensores de atencion K/V fijados a q8_0 y normas en f32, calibrada con un imatrix multidominio (ingles, chino y codigo).

Es relevante ahora porque demuestra que una cuantizacion mixta guiada por sensibilidad por bloque puede superar a una cuantizacion uniforme IQ4_XS en calidad (menor delta de perplejidad en ingles y chino) con un tamano practicamente identico, y ademas elimina la direccion de rechazo (abliterated/uncensored) mediante un LoRA ya fusionado en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas; 3:1 sliding_attention con ventana 2048 y RoPE + full_attention NoPE; GQA 32Q/2KV; head_dim=128; hidden=6656; FFN=19968; gated attention output; RMSNorm centrada; vocab=202048; final_logit_softcapping=20.0) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma explicita; la ventana de atencion deslizante es de 2048 tokens y hay capas de atencion completa |
| Tipos de cuantizacion | GGUF de precision mixta Speed-D3: iq3_s (32 unidades), iq4_xs (27), q4_k (18), q5_k (27); embed=q4_k, head=q6_k; attn_k/attn_v en q8_0; normas en f32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo + mmproj BF16 para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,85B con una combinacion inusual de atencion: dos tercios de las capas usan atencion deslizante con ventana de 2048 y RoPE, y el tercio restante usa atencion completa sin codificacion posicional rotatoria (NoPE). Emplea GQA con 32 cabezas de consulta y 2 de clave/valor, head_dim de 128, dimension oculta de 6656 y FFN de 19968, con salida de atencion con compuerta, RMSNorm centrada y softcapping del logit final a 20.0. Es un modelo multimodal image-text-to-text: el proyector visual se distribuye sin cuantizar en BF16 (mmproj de 3.853 GB).

Sobre el entrenamiento original de Meta no se aporta informacion en la model card (numero de tokens, composicion del dataset, RLHF/DPO: no disponible). Lo que si se documenta es el proceso de cuantizacion: se parte del BF16 y se aplica una receta de 731 reglas ancladas (tensor_types/speed_d3_16gb.types) con cero fallbacks, usando un imatrix multidominio que combina el imatrix de AtomicChat de 9.577 fragmentos con 40 fragmentos de calibracion en chino y 40 de codigo, disjuntos del conjunto de evaluacion. Los tensores de atencion K/V se fijan a q8_0 (104 tensores) y todas las normas a f32 (313 tensores). La variante "Uncensored" proviene de un LoRA de ablacion de direccion de rechazo (rank-1) ya fusionado en los pesos, no de un adaptador suelto.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y comprension de imagen (pipeline image-text-to-text) mediante el proyector mmproj BF16.
- Capacidad de codigo: la calibracion incluye fragmentos de codigo y el modelo base es un LLM generalista.
- Modo "uncensored": se ha eliminado la direccion de rechazo mediante ablacion, lo que reduce las negativas a peticiones daninas (verificacion: 4/32 peticiones daninas rechazadas, 0/16 peticiones inofensivas rechazadas).
- Soporte de plantilla de chat con Jinja (llama-mtmd-cli --jinja verificado).
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp / llama-server.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con 16 GB de VRAM (o 24 GB para margen), el modelo puede procesar imagenes y texto en local mediante llama-server, adecuado para prototipos de vision por computador sin depender de la nube.
- Analisis de documentos con imagenes y texto en chino e ingles: al soportar ambos idiomas y entrada visual, sirve para extraer informacion de capturas, formularios o diagramas en entornos bilingues.
- Generacion de codigo asistida en local: la calibracion incluye codigo y el modelo es generalista; puede integrarse en editores o pipelines de CI/CD mediante llama-server con API compatible con OpenAI.
- Evaluacion de cuantizaciones y recetas de compresion: el repositorio documenta metricas detalladas (delta de perplejidad, KLD, Top-1) y una receta reproducible, util para investigadores que comparan esquemas de cuantizacion mixta.
- Despliegue en hardware de consumo (Apple Silicon, RTX 4090): el tier de 16 GB esta disenado para caber en GPUs de 16-24 GB y en Mac con memoria unificada, con velocidades medidas de 101,15 tok/s en prefill y 11,35 tok/s en generacion en Apple M4 Pro.
- Investigacion sobre alineacion y seguridad: la variante uncensored permite estudiar el comportamiento de modelos con la direccion de rechazo ablacionada, comparando con la version original.
- Chat conversacional sin restricciones de contenido en entornos controlados: util para pruebas de robustez o generacion creativa sin filtros, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Evaluacion con llama.cpp commit d01252f en Apple M4 Pro 64 GB (-ngl 30 para la referencia BF16). Conjuntos held-out disjuntos de la calibracion: WikiText-2 lineas 1-120 (20 x 512 chunks) para ingles (BF16 PPL = 7,4212) y chino held-out (10 x 512 chunks, BF16 PPL = 6,3598).

| Modelo | Tamano (GB / GiB) | EN PPL | EN ΔPPL | EN KLD | EN Top-1 | ZH PPL | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SpeedD3-20GB | 19,499 / 18,160 | 7,4232 | +0,0153 | 0,00501 | 97,06% | 6,3738 | +0,0139 | 0,00589 | 97,22% | 97,35 | 9,58 |
| **SpeedD3-16GB (v3, este repo)** | 15,199 / 14,155 | 7,5010 | +0,0931 | 0,02312 | 93,69% | 6,4829 | +0,1231 | 0,03151 | 92,63% | 101,15 | 11,35 |
| Uniform-IQ4_XS (baseline) | 15,218 / 14,173 | 7,5561 | +0,1481 | 0,02285 | 94,20% | 6,5186 | +0,1587 | 0,02987 | 93,22% | 105,99 | 12,90 |
| SpeedD3-12GB (v2) | 12,500 / 11,641 | 7,7407 | +0,3328 | 0,06221 | 90,55% | 6,7652 | +0,4054 | 0,08328 | 88,51% | 105,07 | 12,56 |
| Uniform-IQ3_S (baseline) | 12,524 / 11,664 | 7,7435 | +0,3356 | 0,07218 | 89,55% | 6,7812 | +0,4214 | 0,09169 | 87,96% | 104,06 | 11,46 |
| SpeedD3-10GB | 9,800 / 9,127 | 8,4620 | +1,0541 | 0,17249 | 83,90% | 7,5405 | +1,1807 | 0,23348 | 80,75% | 105,56 | 13,08 |
| Uniform-IQ2_M (baseline) | 9,845 / 9,169 | 8,7881 | +1,3802 | 0,22294 | 82,82% | 7,7914 | +1,4316 | 0,29285 | 79,18% | 104,86 | 12,43 |

Verificaciones adicionales: paridad con el BF16 uncensored frente a AtomicChat Q8_0 (cos = 0,999983-0,999985 en tensores editados por el LoRA; Mean KLD = 0,000520 +/- 0,000145; Same top p = 99,804 +/- 0,139%). Sensibilidad NoPE vs RoPE: KL media 0,010352 vs 0,008648 (factor 1,197). Calibracion de anclas MLX -> GGUF con 126 sondas: Pearson LOO = 0,9696, Spearman = 0,9655. Refusal gate: 4/32 peticiones daninas rechazadas, 0/16 inofensivas. Vision gate superada con llama-mtmd-cli --jinja.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,2 GB (GGUF del modelo) + 3,85 GB (mmproj BF16) = 19,05 GB en total; para solo texto, ~15,2 GB mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090/4080 (24/16 GB con margen justo), A100/H100 para produccion; en Apple Silicon, M4 Pro 64 GB es el entorno de referencia medido.
- Cabe en GPU de consumo de 24 GB con margen; en 16 GB solo si se prescinde del proyector visual o se reduce el contexto.
- Opciones de despliegue: llama.cpp (llama-server -hf), llama-mtmd-cli para vision, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput medidos en Apple M4 Pro: prefill pp512 a 101,15 tok/s y generacion tg128 a 11,35 tok/s. En RTX 4090 se espera mayor throughput, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (EN PPL / ΔPPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpeedD3-16GB (este repo) | 27,85B | ventana 2048 (sliding) + full attention | 7,5010 / +0,0931 | apache-2.0 | GGUF en HF |
| SpeedD3-20GB | 27,85B | idem | 7,4232 / +0,0153 | apache-2.0 | GGUF en HF |
| Uniform-IQ4_XS (baseline) | 27,85B | idem | 7,5561 / +0,1481 | apache-2.0 | GGUF en HF |
| SpeedD3-12GB (v2) | 27,85B | idem | 7,7407 / +0,3328 | apache-2.0 | GGUF en HF |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada; las alternativas listadas son los otros tiers de la misma coleccion Speed-D3.

## Limitaciones y advertencias

- La variante "Uncensored" ha eliminado la direccion de rechazo mediante ablacion; esto implica que el modelo puede generar contenido danino o inapropiado con mas facilidad, con implicaciones legales y eticas para uso en produccion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un modelo entrenado principalmente en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; como cualquier LLM de ~28B, puede inventar datos.
- Limitaciones de contexto: la ventana de atencion deslizante es de 2048 tokens; aunque hay capas de atencion completa, no se especifica la longitud de contexto efectiva maxima.
- Restricciones de licencia: el repo declara apache-2.0, pero el modelo base es de Meta y la variante uncensored proviene de un LoRA de terceros; conviene verificar la licencia del modelo base antes de uso comercial.
- La cuantizacion de 16 GB tiene una degradacion medible frente al BF16 (ΔPPL +0,0931 en ingles, +0,1231 en chino); para tareas sensibles a precision conviene usar el tier de 20 GB o el BF16.
- El proyector visual (mmproj) no esta cuantizado y anade 3,85 GB; en GPUs de 16 GB puede no caber junto al modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- Coleccion Speed-D3: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador uncensored original: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Tier SpeedD3-20GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- Tier SpeedD3-12GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
- Tier SpeedD3-10GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF
