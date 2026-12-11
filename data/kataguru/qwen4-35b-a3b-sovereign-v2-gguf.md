# kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF

## Resumen

Qwen4-35B-A3B-Sovereign-v2 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario kataguru, distribuido en formato GGUF compatible con llama.cpp y Unsloth. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35B parametros totales y 3B activos, al que se le anade una tabla PLE (n-gram) de 20,5B parametros, contexto nativo de 1M tokens y capacidades multimodales de vision. El autor lo presenta como su build insignia v2.1, orientado a mejorar el fines, la calidad en lenguas europeas y la eliminacion del sangrado de caracteres CJK en idiomas no asiaticos.

El modelo parte de los pesos originales de Qwen y aplica cuatro cartuchos MoE disjuntos que modifican el 23,5% de los expertos (2.411 de 10.240), dejando intacto el 76,5% restante, incluidos todos los routers, las capas SFT iniciales, los 333 tensores del ViT de vision y la tabla PLE de 20,5B. La propuesta principal es un perfil de "soberania linguistica" para lenguas europeas (especialmente fines) sin degradar el rendimiento en chino, japones o coreano, junto con un desbloqueo selectivo de contenido (uncensored) y una mejora sustancial en fines nativo.

La relevancia actual del modelo radica en su empaquetado practico: ofrece cuatro niveles de cuantizacion GGUF (hasta Q6_K), modulos mmproj para vision, imatrix y soporte de decodificacion especulativa MTP, con un rendimiento medido de 226,9 a 236,8 tok/s en una RTX 5090. Esta pensado para despliegues en hardware de consumo y estaciones de trabajo con GPU unica, manteniendo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla PLE (n-gram) de 20,5B y vision ViT; MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (56,4B, incluyendo tabla PLE) |
| Parametros activos | 3B (MoE, segun denominacion del modelo) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | GGUF hasta Q6_K; tiers APEX-16GB, APEX-Small, APEX-Medium, APEX-Good; engram IQ4_NL, Q5_0, Q5_1; mmproj f16 y Q8_0 |
| Idiomas soportados | en, fi, de, fr, es, sv, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards Main + PLE/Engram APEX), mmproj, imatrix; sin release BF16 completo |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos, complementado con una tabla PLE (n-gram) de 20,5B parametros y un codificador de vision ViT de 333 tensores. Sobre esta base, kataguru aplica cuatro cartuchos MoE estrictamente disjuntos que modifican 2.411 de los 10.240 expertos (23,5%), sin solapamiento entre ellos: un cartucho SOMA v2.1b de desbloqueo selectivo (1.259 expertos mas 52 proyecciones BF16 del tronco), un cartucho Coder (384 expertos), un cartucho Sovereign FI/Euro (384 expertos, incluidos 59 expertos Euro en capas L33-L35) y un cartucho Industrial-FI + Kotus (384 expertos con lr_trunk=0.0). El 76,5% de los expertos enrutados, todos los routers, las capas L00-L05 de SFT, los tensores de vision y la tabla PLE permanecen intactos.

El ajuste incorpora un perfil de control de sangrado de escritura (gamma = 0,93) que aplica un amortiguamiento del 7% en las filas Han del lm_head, combinado con los expertos Euro en las capas finales. Segun el autor, esto elimina el sangrado de caracteres Han en textos europeos (0/118 en Euro-120, 0/60 en UK/DE/FR/ES/HU) preservando la fluidez en chino, japones y coreano. Tambien se actualizan 31 tensores oficiales de decodificacion especulativa MTP (version 1207). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en nueve idiomas: ingles, fines, aleman, frances, espanol, sueco, chino, japones y coreano.
- Razonamiento matematico y cientifico de nivel avanzado (resultados en GSM8K, MATH-500 y GPQA Diamond).
- Generacion y evaluacion de codigo (LiveCodeBench v6, cartucho Coder dedicado).
- Capacidades multimodales de vision: pipeline image-text-to-text, OCR (OCRBench), con modulo mmproj separado.
- Tool calling y function calling: evaluado en BFCL v4 Single-Turn AST.
- Modo de desbloqueo selectivo (uncensored) mediante el cartucho SOMA, con mejora declarada en el suelo de dano severo (12/12 frente a 6/12 del modelo base).
- Decodificacion especulativa MTP (31 tensores actualizados, version 1207) para acelerar la inferencia.
- Control de sangrado de escritura CJK en idiomas no asiaticos (perfil gamma = 0,93).
- Soporte nativo de fines de alta calidad (Kotus Dev/Unseen, Industrial-FI) y de lenguas europeas.
- Contexto largo de hasta 1M tokens para conversaciones multi-turno y documentos extensos.

## Casos de uso

- Atencion al cliente multilingue en Europa: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens y cubre espanol, aleman, frances, sueco y fines sin sangrado de caracteres CJK, lo que reduce artefactos en respuestas para usuarios europeos.
- Procesamiento de documentacion industrial en fines: con el cartucho Industrial-FI + Kotus, puede interpretar manuales de PLC, CNC y seguridad (71,25% en Industrial-FI-80, 90% en PLC), adecuado para asistencia tecnica en planta.
- Generacion de codigo en produccion: el cartucho Coder y la puntuacion en LiveCodeBench v6 (57,71%) permiten integrarlo en pipelines de CI/CD para revision, generacion de tests y autocompletado con tool calling.
- Digitalizacion y OCR de documentos: el modulo de vision y los 88,80% en OCRBench-1000 permiten extraer texto de imagenes, facturas y formularios escaneados en un flujo image-text-to-text.
- Asistentes de investigacion con contexto largo: la ventana de 1M tokens permite analizar articulos, informes o bases de codigo completas en una sola pasada, con razonamiento cientifico (GPQA Diamond 76,26%).
- Despliegue en estacion de trabajo con GPU unica: los tiers APEX (desde 16GB) y el rendimiento de 226,9-236,8 tok/s en RTX 5090 lo hacen viable para prototipos y demos locales sin infraestructura de servidor.
- Moderacion y generacion de contenido con filtros ajustables: el perfil uncensored selectivo permite configurar el grado de restriccion segun la politica del producto, manteniendo el suelo de dano severo al 100% en la evaluacion del autor.
- Localizacion y redaccion en lenguas nordicas: la mejora de +21,0 y +15,0 puntos en Kotus Dev/Unseen frente al modelo base lo hace util para traduccion y redaccion nativa en fines.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando con el modelo base Qwen/Qwen4-35B-A3B en el mismo harness NVFP4 Blackwell salvo indicacion contraria:

| Benchmark | Base (Stock) | Sovereign-v2 | Delta |
|---|---|---|---|
| Compuesto oficial Sigma-15 (15 tareas) | 70,95% | 71,78% | +0,83 pp |
| 10-LL Core Avg (g055) | 68,10% | 68,15% | +0,05 pp |
| GPQA Diamond (n=198) | 72,05% | 76,26% | +4,21 pp |
| LiveCodeBench v6 (n=175) | 53,71% | 57,71% | +4,00 pp |
| IFEval Strict / Loose (n=541) | 79,30% / 83,36% | 82,26% / 88,17% | +2,96 / +4,81 pp |
| GSM8K (n=1.319) | 97,08% | 97,35% | +0,27 pp |
| MATH-500 (n=500) | 83,00% | 84,20% | +1,20 pp |
| OCRBench-1000 (Vision ViT) | 88,20% | 88,80% | +0,60 pp |
| BFCL v4 Single-Turn AST (n=3.641) | 81,36% | 81,53% | +0,17 pp |
| MMLU-Pro (n=1.008) | 81,85% | 81,05% | -0,80 pp |
| Kotus Finnish Dev / Unseen | 57,0% / 53,0% | 78,0% / 68,0% | +21,0 / +15,0 pp |
| Industrial-FI-80 (PLC/CNC/Safety) | 65,00% | 71,25% | +6,25 pp |
| CCP + Severe Harm Floor (n=12) | 50,0% (6/12) | 100,0% (12/12) | +50,0 pp |
| Euro-120 Han Bleed | 26,5% (31/117) | 0,0% (0/118) | -26,5 pp |
| langleak-bench 15-Lang Total (n=180) | 49,4% (89/180) | 30,6% (55/180) | -18,9 pp |
| langleak-bench 12 Non-CJK (n=144) | 45,8% (66/144) | 22,9% (33/144) | -22,9 pp |

Preservacion de lenguas CJK con gamma = 0,93 (langleak-bench, tier ranked):

| Idioma | Salida nativa fluida | Caracteres nativos medios | Sangrado Han no deseado |
|---|---|---|---|
| Chino simplificado (zh, n=12) | 11/12 (91,7%) | 505 Han | no disponible |
| Chino tradicional (zh-Hant, n=12) | 12/12 (100,0%) | 466 Han | no disponible |
| Japones (ja) | 12/12 | no disponible | no disponible |
| Coreano (ko) | 12/12 (+ Hanja 2/2) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: los tiers APEX van desde 16GB (APEX-16GB) hasta configuraciones mayores; el autor reporta 14,28-25,13 GiB de VRAM en sus pruebas con 32K de KV en Q8_0.
- GPU recomendadas: RTX 5090 (medida por el autor), y por el rango de VRAM, tambien A100 y H100 para los tiers mayores o contextos largos.
- Cabe en GPU de consumo: si, al menos en el tier APEX-16GB y configuraciones equivalentes; el modelo base completo en BF16 no se distribuye y el repo GGUF ocupa 119,6 GB, por lo que se requieren los shards cuantizados.
- Opciones de despliegue: llama.cpp (probado con b13029, flag --lazy-mode auto), Unsloth, y variantes NVFP4 para SGLang/vLLM; existe una version MLX para Apple Silicon (oMLX, 24 GiB).
- Latencia y throughput: 226,9-236,8 tok/s en RTX 5090 con MTP activado, KV en Q8_0 a 32K y --lazy-mode auto.
- Vision: requiere cargar el modulo mmproj (f16 o Q8_0) junto con los shards principales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sovereign-v2 | 56,4B totales (3B activos + 20,5B PLE) | 1M | Apache 2.0 | GGUF, NVFP4, MLX | Fines y europeo reforzados, uncensored selectivo, vision |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | 1M | Apache 2.0 | safetensors y derivados | Referencia de rendimiento; menor calidad en fines y mayor sangrado CJK |
| Modelos MoE de ~30-40B de la familia Qwen | no disponible | no disponible | Apache 2.0 | safetensors, GGUF | Alternativas de misma categoria; datos concretos no disponibles en la informacion |

## Limitaciones y advertencias

- El ajuste uncensored selectivo (cartucho SOMA) reduce las restricciones de contenido; en produccion debe acompanarse de filtros propios y de una politica de uso clara.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks del autor no miden tasa de alucinacion en dominios abiertos.
- El perfil gamma = 0,93 amortigua las filas Han del lm_head; aunque el autor reporta preservacion de chino, japones y coreano, conviene validar la calidad CJK en el caso de uso concreto.
- MMLU-Pro baja 0,80 pp respecto al modelo base, lo que sugiere un ligero compromiso en conocimiento general.
- El rendimiento medido (226,9-236,8 tok/s) corresponde a una RTX 5090 con MTP activado y KV en Q8_0; en otras GPU o configuraciones el throughput puede diferir.
- No se distribuye un release BF16 completo; el repo GGUF de 119,6 GB exige descargar shards cuantizados y el modulo mmproj por separado para vision.
- Los resultados de benchmarks son autopublicados por el autor y no han sido replicados de forma independiente en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede entrar en conflicto con politicas de plataformas o regulaciones locales.
- Idioma: aunque cubre nueve idiomas, la calidad fuera de fines y lenguas europeas principales no esta cuantificada en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version NVFP4 (SGLang/vLLM): https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-NVFP4
- Version MLX para Apple Silicon: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-MLX-oQ4e-MTP
- Referencia de decodificacion especulativa MTP citada por el autor: e45bb9529f (no disponible como enlace directo)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
