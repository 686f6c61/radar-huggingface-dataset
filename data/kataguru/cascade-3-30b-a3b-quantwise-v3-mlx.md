# kataguru/Cascade-3-30B-A3B-QuantWise-v3-MLX

## Resumen
Cascade-3-30B-A3B-QuantWise-v3-MLX es una cuantizacion de 6 bits del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario kataguru (Jari Katajisto) para Apple Silicon mediante la libreria MLX. El modelo original emplea una arquitectura hibrida de estado espacial Mamba-2 combinada con atencion y una capa de mezcla de expertos (MoE) con activaciones squared-ReLU; la cuantizacion mantiene un 0% de poda de expertos y neuronas, con pesos dense en 6 bits y los expertos enrutados en 4 bits (fc1) y 2 bits (fc2). El resultado ocupa 13,65 GiB, lo que permite ejecutarlo en Macs con 16 y 24 GB de memoria unificada usando mlx-lm, LM Studio u oMLX sin modificaciones.

La propuesta tecnica de esta version se apoya en tres decisiones: asignacion asimetrica de bits segun la polaridad de la activacion squared-ReLU, optimizacion de (scale, bias) con minimos cuadrados ponderados por Hessian y GPTQ con bloques de 64 (Cholesky), y una compensacion cerrada en forma por Ridge para las activaciones squared-ReLU del experto. Segun la model card, esto reduce la MSE no vista de los expertos de 0,2093 a 0,1350 (-35,5%) respecto a la cuantizacion RTN estandar de mlx-lm. Ademas, la ficha incorpora SOMA (Selective Orthogonal Multi-Axis Uncensoring), una proyeccion ortogonal que pretende reducir falsos rechazos y censura politica manteniendo intactos los limites de seguridad frente a dano severo.

Es relevante ahora porque demuestra que es posible llevar un MoE hibrido de mas de 30.000 millones de parametros a un formato de 6 bits de 13,65 GiB con calidad cercana al BF16 en un entorno de consumo, algo especialmente interesante para desarrolladores que trabajan en local con Apple Silicon y para investigacion reproductible en tecnicas de cuantizacion no uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE con activaciones squared-ReLU (archivo `nemotron_h`) |
| Parametros totales | 31.580 millones en el modelo BF16 base; la cuantizacion MLX ocupa 13,65 GiB |
| Parametros activos | Aproximadamente 3.500 millones (indicado como ~3,5B en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine con group_size=64: dense, Mamba-2, atencion, expertos compartidos, embeddings y LM head en 6 bits; `switch_mlp.fc1` en 4 bits; `switch_mlp.fc2` en 2 bits; GPTQ con bloques de 64 y optimizacion weighted-LS de (scale, bias) |
| Idiomas soportados | Ingles, finlandes y multilingue |
| Licencia | `nvidia-open-model-license` (etiqueta generica `other`) |
| Formato de pesos | safetensors empaquetados para MLX (bit-packed uint32 affine) |

## Arquitectura y entrenamiento
El modelo base, `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, combina capas de espacio de estado Mamba-2 con capas de atencion y un bloque MoE que contiene 2.944 expertos enrutados (23 capas x 128 expertos). Los expertos usan activacion squared-ReLU, es decir, `max(0, x W_up)^2`. La cuantizacion preserva integramente la topologia: 0% de expertos podados y 0% de neuronas podadas, sin pesos procedentes de terceros.

El proceso de cuantizacion de QuantWise v3 se apoya en tres mecanismos. Primero, la polaridad asimetrica de squared-ReLU motiva dedicar 4 bits a `fc1` (up_proj) y solo 2 bits a `fc2` (down_proj), ya que el error de fc1 se amplifica cuadraticamente. Segundo, cada grupo de 64 pesos se ajusta por minimos cuadrados ponderados por Hessian, con recorte de valores atipicos, y el error se propaga secuencialmente mediante Cholesky sobre 42 grupos de fc1 y 29 de fc2. Tercero, antes del empaquetado a 2 bits, fc2 resuelve un objetivo Ridge cerrado sobre las activaciones squared-ReLU ya cuantizadas de fc1, evaluado con un gate estricto sobre `X_val` no vista. Segun la model card, fc1 mejora frente a RTN en 2.942 de 2.944 expertos (99,93%) y fc2 en 2.879 (97,8%). No hay informacion sobre el corpus de entrenamiento, el numero de tokens ni sobre si hubo RLHF o DPO; la model card no lo detalla. La unica intervencion adicional es SOMA, aplicada en las capas L14-L44 mediante proyeccion Gram-Schmidt ortogonal (`u1 = v_propaganda`, `u2 = v_overrefusal ⊥ u1`).

## Capacidades
- Generacion de texto conversacional y generalista, con soporte nativo de razonamiento mediante cadenas de pensamiento (la model card no especifica etiquetas think).
- Generacion y refactorizacion de codigo (la propia model card emplea como ejemplo una cache LRU O(1) en Python).
- Capacidad multilingue limitada a ingles, finlandes y "multilingual" segun metadatos, con evaluacion explicita en finlandes e ingles.
- Capacidad de sistema (system prompt) y chat multi-turno en formato conversational.
- Mezcla de expertos con routers de 128 expertos por capa, lo que reduce FLOPs por token a alrededor de 3,5B parametros activos.
- Censura selectiva (SOMA) que suaviza rechazos falsos sobre temas politicos o de propaganda manteniendo bloqueos de dano severo.
- Inferencia en Apple Silicon con backend MLX, sin necesidad de parches, flags ni librerias adicionales.
- No se mencionan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso
- Asistente local en Mac de 16 GB: el modelo cabe en 13,65 GiB de memoria unificada, por lo que un MacBook Air de 16 GB puede ejecutarlo en mlx-lm o LM Studio para escribir, resumir y programar en local sin conexion a Internet.
- Generacion de codigo en piloto o entorno de desarrollo personal: la model card demuestra calidad de perplexidad en codigo (4,8380 tras cuantizar frente a 4,4854 en BF16) y ofrece un ejemplo de escritura de una cache LRU con tests, adecuado para autocompletado y pruebas unitarias generadas en local.
- Atencion en finlandes sin depender de la nube: los benchmarks de la model card se hacen sobre corpus finlandes, lo que convierte este modelo en una opcion para aplicaciones internas de equipos finlandeses con requisitos de privacidad, ejecutadas en un equipo de escritorio Apple.
- Investigacion sobre cuantizacion: al publicar la metodologia junto con la tabla de PPL, KLD y Top-1 frente a RTN stock y BF16, el repositorio sirve como punto de partida para replicar QuantWise v3 con `mlx-lm` y comparar con el GGUF companion para CUDA.
- Razonamiento conversacional con contexto politico sensible: la eliminacion selectiva de censura politica de SOMA resulta adecuada para debate, analisis de actualidad y redaccion editorial en entornos de desarrollo donde los rechazos excesivos son un problema operativo.
- Prototipado de agentes conversacionales en local: los 3,5B parametros activos hacen que la generacion sea mas rapida que un dense de 30B en el mismo hardware, util para pruebas interactivas antes de pasar a produccion con GPU.
- Evaluacion de calidad de cuantizaciones en investigacion: el repositorio permite comprobar el efecto de QuantWise v3 con una receta reproducible de 13,65 GiB (6/4/2 bits con group_size 64) frente a la cuantizacion 4 bits estandar de `mlx-community`.

## Benchmarks y rendimiento
Tabla reproducida de la model card, con presupuesto identico de 13,65 GiB (evaluacion sobre corpus `FI + EN + Code`, 12.288 tokens con teacher forcing y temperatura 0.0, verificada con MLX 0.32.5 en una RTX 5090).

| Metodo (receta de 13,65 GiB) | PPL finlandes (↓) | KLD finlandes (↓) | Top-1 finlandes (↑) | KLD ingles (↓) | PPL codigo (↓) | KLD codigo (↓) | Top-1 codigo (↑) | KLD medio 3 idiomas (↓) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial (referencia SOMA) | 5,6607 | 0,0000 | 100,00% | 0,0000 | 4,4854 | 0,0000 | 100,00% | 0,0000 |
| `mlx-lm` RTN stock (6b/4b/2b, gs=64) | 6,9210 | 0,3578 | 76,74% | 0,2358 | 5,0704 | 0,2721 | 80,21% | 0,2886 |
| Kataguru QuantWise v3 MLX + SOMA | 6,3485 | 0,2331 (-34,9%) | 81,21% (+4,47 pp) | 0,1874 (-20,5%) | 4,8380 | 0,1898 (-30,2%) | 83,15% (+2,94 pp) | 0,2034 (-29,5%) |

Ademas, la model card reporta que la descompensacion de cuantizacion verificada frente a `mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit` coincide en 729 de 729 claves, sin NaN ni Inf. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 13,65 GiB de pesos, mas el margen de KV cache y activaciones. Cabe en Macs de 16 GB y de 24 GB de memoria unificada; para contexto largo conviene 24 GB o mas.
- GPUs recomendadas: Apple Silicon (M1, M2, M3, M4 en variantes Pro, Max y Ultra). No hay soporte documentado de CUDA en esta ficha; el autor ofrece el GGUF companion (`kataguru/Cascade-3-30B-A3B-QuantWise-v3-GGUF`) para PC, Linux y CUDA.
- ¿Cabe en GPU de consumo? Si, en Apple Silicon de 16 GB en adelante. En GPU discreta de consumo (por ejemplo, RTX 4090 de 24 GB) la ruta es el GGUF companion, no esta cuantizacion MLX.
- Opciones de despliegue: `mlx-lm` (libreria de referencia, CLI y Python), LM Studio con motor MLX y `oMLX`. No compatible con vLLM, TGI, llama.cpp ni Ollama en el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo afirma de forma cualitativa que el ahorro de memoria (~22% frente a 4 bits de MLX) permite mayor velocidad de decodificacion en memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (indicado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kataguru/Cascade-3-30B-A3B-QuantWise-v3-MLX` | 31,58B totales / ~3,5B activos, 6/4/2 bits | No disponible | KLD medio 0,2034 en 3 idiomas; -29,5% frente a RTN | `nvidia-open-model-license` | Apple Silicon, MLX |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (BF16) | 31,58B totales / ~3,5B activos, BF16 | No disponible | Referencia BF16 | `nvidia-open-model-license` | Hugging Face, ~63 GB en BF16 |
| `mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit` | Mismo original, cuantizacion 4 bits (~17,6 GiB) | No disponible | RTN stock con KLD medio 0,2886 | `nvidia-open-model-license` | Apple Silicon, MLX |
| `kataguru/Cascade-3-30B-A3B-QuantWise-v3-GGUF` | Mismo original, GGUF | No disponible | No disponible en esta ficha | `nvidia-open-model-license` | PC, Linux, CUDA |

## Limitaciones y advertencias
- Riesgo de alucinacion: no hay evaluaciones de alucinacion en la model card; cualquier uso en produccion exige validacion humana o filtros externos.
- Calidad finlandesa e inglesa documentada, pero el resto de idiomas solo aparecen como "multilingual" sin evaluacion; el comportamiento en espanol no esta medido.
- La cuantizacion 2 bits de `fc2` puede degradar tareas sensibles a la precision numerica, aunque los benchmarks reportados indican una perdida de KLD del 29,5% frente a RTN y del 20,5% en ingles frente a BF16.
- SOMA (L14-L44) modifica el comportamiento de utilidad sobre temas politicos: cualquier aplicacion en ambientes regulados debe revisar si esto encaja con sus politicas de contenido.
- La licencia `nvidia-open-model-license` impone condiciones de uso comercial y redistribucion; hay que leer el acuerdo completo en el enlace de NVIDIA antes de desplegar.
- La longitud de contexto real no figura en la informacion proporcionada; no se recomienda asumir ventanas grandes sin medir la memoria de KV cache.
- Solo compatible con el formato MLX en Apple Silicon; para CUDA o servidores Linux hay que usar el GGUF companion o el BF16 original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni verificacion publica de la receta de cuantizacion fuera de la model card.
- El texto reportado de 729/729 claves coincidentes no cubre las activaciones de SOMA ni el rendimiento de la SOMA; es una verificacion de empaquetado de pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kataguru/Cascade-3-30B-A3B-QuantWise-v3-MLX
- GGUF companion (PC, Linux, CUDA): https://huggingface.co/kataguru/Cascade-3-30B-A3B-QuantWise-v3-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Preprint QuantWise v3 (Zenodo, DOI 10.5281/zenodo.25645040): https://doi.org/10.5281/zenodo.25645040
- Trabajo previo QuantWise v1.0.0 (DOI 10.5281/zenodo.25586970): https://doi.org/10.5281/zenodo.25586970
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Comparativa MLX 4 bits de referencia: https://huggingface.co/mlx-community/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
