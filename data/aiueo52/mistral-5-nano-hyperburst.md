# aiueo52/Mistral-5-Nano-hyperburst

## Resumen

Mistral-5-Nano-hyperburst es un repositorio de overlays de pesos (no un modelo completo) publicado por el usuario aiueo52 sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer Mistral de arquitectura MoE con 95,2B parametros totales y 6,7B activos. El repositorio, de apenas 0,2 GB, contiene dos conjuntos de pesos auxiliares: un drafter especulativo de doble span (mtp_dual_d8) y un puente de Looped Transformer rank-256 (hyperloop) que itera dos veces las ultimas 8 subcapas del modelo base.

Su relevancia radica en que permite acelerar la decodificacion del modelo base en una unica NVIDIA RTX PRO 6000 Blackwell (SM120a, 96 GB GDDR7) mediante un motor nativo C++20/CUDA 13 llamado hyperburst, alcanzando hasta 489,77 tok/s en decodificacion CUDA (modo hyper) frente a 272,57 tok/s del modo lossless, y mejorando ademas la perplejidad en el modo hyperloop (20,2552 frente a 20,7436 del base). Esta pensado para despliegues de inferencia de alta velocidad en hardware Blackwell con requisitos de latencia muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlays para transformer MoE (modelo base: Mistral 5 Nano Preview, 95,2B totales / 6,7B activos) con speculative decoding MTP y Looped Transformer (T=2 sobre las ultimas 8 subcapas) |
| Parametros totales | No disponible para los overlays (~245 MB / 234 MiB); modelo base: 95,2B |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los overlays se distribuyen en safetensors; el modelo base ocupa ~63,3 GB) |
| Idiomas soportados | No disponibles (se mencionan evaluaciones en ingles y japones: prose-en, prose-ja) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino dos overlays de pesos que se aplican sobre mistralai/NemoChonk-Nano-95B-A7B-Preview. El primero, mtp_dual_d8, implementa un drafter especulativo MTP (multi-token prediction) con dos bancos de adaptadores low-rank de rango 256 y 8 pasos: uno para tokens de razonamiento entre etiquetas think y otro para respuestas finales, con conmutacion por puntero de dispositivo sin sobrecoste dentro de un unico CUDA Graph en decodificacion de un solo stream (c=1). Incluye deltas MTP no-expertos refinados, listas cortas de vocabulario de borrador Tekken v15 de 65.536 y 32.768 tokens, y topologias estaticas tree8, tree16 y tree24.

El segundo overlay, hyperloop, es un puente de Looped Transformer de rango 256 con compuertas residuales: ganancias RMS aprendidas por stream (w_norm), proyecciones de compuerta residual (A, B, gate) y escalas por paso (step_scale) que iteran dos veces (T=2) las ultimas 8 subcapas (64 a 71: DSA 64, MoE 65 y 67, GDP 66, 68 y 70, Dense 69 y 71) reutilizando las rutas de expertos. Segun la model card, este modo obtiene menor NLL en held-out (1,2642 frente a 1,3653 del base) y menor perplejidad en prosa ciega (20,2552 frente a 20,7436). No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto con modo de razonamiento (thinking ON) y sin razonamiento (no-think), con separacion explicita entre tokens de razonamiento y respuesta final mediante etiquetas think.
- Decodificacion especulativa con arboles estaticos (tree8, tree16, tree24) y lotes shared-tree para c=2..4.
- Soporte de tool calling, evaluado en el benchmark tool-call con 609,17 tok/s en modo hyperloop.
- Edicion de codigo (code-edit) y tareas de copia/edicion (copy/edit).
- Capacidades multilingues parciales: evaluaciones en ingles (prose-en) y japones (prose-ja).
- Razonamiento matematico avanzado segun la model card: AIME 2025 I+II con 100,0% (120/120).
- Cumplimiento de instrucciones: Google IFEval 92,42% y AllenAI IFBench 73,00%.
- Razonamiento cientifico: GPQA-Diamond 83,84%.
- Programacion competitiva: LiveCodeBench v6 78,29%.
- Servidor compatible con OpenAI en loopback (http://127.0.0.1:8000/v1).

## Casos de uso

- Inferencia de alta velocidad en produccion: el modo hyper alcanza 489,77 tok/s en decodificacion CUDA y 469,64 tok/s por HTTP en prose-en, adecuado para servicios interactivos con requisitos de latencia estrictos sobre una unica RTX PRO 6000 Blackwell.
- Razonamiento matematico automatizado: el modelo base con estos overlays obtiene 100,0% en AIME 2025 I+II, util para tutoria matematica o generacion de soluciones paso a paso con etiquetas think.
- Asistentes de programacion y edicion de codigo: el benchmark code-edit alcanza 743,54 tok/s CUDA en modo hyper, lo que permite integrar el modelo en pipelines de CI/CD o editores con respuesta casi instantanea.
- Agentes con tool calling: el soporte de function calling y el rendimiento de 653,45 tok/s CUDA en tool-call lo hacen apto para agentes multi-paso que invocan APIs externas.
- Procesamiento por lotes de alto throughput: con c=32 se alcanzan 2.014,1 tok/s CUDA en modo hyper, adecuado para tareas offline de generacion masiva (resumenes, clasificacion, extraccion).
- Cumplimiento estricto de instrucciones: con 92,42% en IFEval, puede usarse en generacion de respuestas estructuradas o plantillas donde el formato es critico.
- Razonamiento cientifico asistido: con 83,84% en GPQA-Diamond, sirve como apoyo en preguntas tecnicas de dominio cientifico.
- Despliegue en un solo nodo con memoria limitada: el modelo base (~63,3 GB) mas los overlays (~245 MB) caben en los 96 GB de una RTX PRO 6000 Blackwell, evitando infraestructura multi-GPU.

## Benchmarks y rendimiento

Datos de la model card en 1x RTX PRO 6000 Blackwell Max-Q (96 GB, 300 W):

| Benchmark / metrica | hyperloop (T=2) | hyper (1-pass) | normal (lossless) |
|---|---:|---:|---:|
| prose-en (think ON, CUDA / HTTP tok/s) | 423,34 / 405,51 | 489,77 / 469,64 | 272,57 / 258,62 |
| prose-ja (think ON, CUDA / HTTP tok/s) | 385,14 / 371,26 | 486,55 / 470,70 | 233,31 / 224,88 |
| All-15 pooled (think ON, CUDA / HTTP tok/s) | 426,84 / 403,60 | 510,99 / 484,80 | 294,52 / 279,78 |
| code-edit (think ON, CUDA / HTTP tok/s) | 640,27 / 556,15 | 743,54 / 646,72 | 363,90 / 334,38 |
| tool-call (think ON, CUDA / HTTP tok/s) | 609,17 / 346,85 | 653,45 / 393,25 | 400,29 / 222,81 |
| copy/edit (no-think, CUDA / HTTP tok/s) | 895,81 / 750,12 | 912,25 / 773,90 | 594,56 / 493,75 |
| Batch c=4 / c=8 / c=32 (CUDA decode tok/s) | 466,0 / 922,5 / 1.835,3 | 552,1 / 1.014,0 / 2.014,1 | 487,9 / 817,5 / 2.044,8 |
| TTFT prose-en | 27,27 ms | 24,34 ms | 46,88 ms |
| Held-out Gold NLL (2.412 tok, menor mejor) | 1,2642 | 1,5523 | 1,3653 |
| Blind 10-Passage Prose PPL (menor mejor) | 20,2552 | 28,7300 | 20,7436 |
| Blind 60-Item Thinking Eval (EOS) | 59/60 (60/60) | 59/60 (59/60) | 59/60 (60/60) |

Benchmarks de calidad (solo reportados para hyperloop):

| Benchmark | Resultado |
|---|---:|
| AIME 2025 I+II (30x4 = 120, \boxed{}) | 100,0% (120/120) |
| Google IFEval (541, strict prompt) | 92,42% (500/541) |
| GPQA-Diamond (198, \boxed{A..D}) | 83,84% (166/198) |
| LiveCodeBench v6 (175, test6_only) | 78,29% (137/175) |
| AllenAI IFBench (300, strict prompt) | 73,00% (219/300) |

## Requisitos de hardware

- GPU: 1x NVIDIA RTX PRO 6000 Blackwell (SM120a, 96 GB GDDR7); el modelo base ocupa ~63,3 GB y los overlays ~245 MB.
- VRAM estimada: ~64 GB para el modelo base mas overlays en el formato distribuido; no se especifican cuantizaciones alternativas.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) segun el tamano del modelo base.
- Software: CUDA 13.0+, C++20 g++ con OpenSSL 3, nlohmann-json3-dev, pybind11-dev, libssl-dev, Python 3.11-3.13 (validado en 3.12 con mistral-common 2.0.0rc1).
- Motor de despliegue: hyperburst (motor nativo C++20/CUDA 13, 0 cuBLAS, 608/608 kernels sin spill), con servidor compatible con OpenAI en loopback.
- Latencia: TTFT de 27,27 ms (hyperloop) y 24,34 ms (hyper) en prose-en.
- Throughput: hasta 2.014,1 tok/s CUDA con c=32 en modo hyper; 423,34 tok/s en decodificacion single-stream en hyperloop.
- Build: python3 build_sm120.py --jobs 4 --verify-sass.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card unicamente compara los tres modos del propio repositorio (hyperloop, hyper y normal) sobre el mismo modelo base.

## Limitaciones y advertencias

- El repositorio contiene overlays de pesos, no un modelo autonomo: requiere descargar el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (~63,3 GB) y compilar el motor hyperburst.
- Dependencia de hardware muy especifica: solo validado en NVIDIA RTX PRO 6000 Blackwell (SM120a) con CUDA 13.0+; no hay soporte documentado para otras GPUs.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): las condiciones de uso comercial deben consultarse en LICENSE.md; no se detallan en la informacion disponible.
- Idiomas soportados no declarados formalmente; solo hay evaluaciones en ingles y japones.
- Longitud de contexto no disponible.
- Los benchmarks de calidad (AIME, IFEval, GPQA, LiveCodeBench, IFBench) solo se reportan para el modo hyperloop, no para hyper ni normal.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- El modo hyper empeora la calidad respecto al base (NLL 1,5523 frente a 1,3653; PPL 28,7300 frente a 20,7436), por lo que no es apto cuando prima la fidelidad sobre la velocidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/aiueo52/Mistral-5-Nano-hyperburst
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor hyperburst (GitHub): https://github.com/aiueo52/hyperburst-rtxpro6000/tree/main/mistral5
