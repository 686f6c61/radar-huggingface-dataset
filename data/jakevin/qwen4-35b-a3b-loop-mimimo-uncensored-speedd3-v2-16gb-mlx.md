# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX

## Resumen

Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX es un ajuste fino en formato MLX derivado del modelo BF16 `Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16`, que a su vez parte de la arquitectura Qwen4-35B-A3B. Se trata de un modelo MoE (mixture of experts) con decodificacion iterativa por etapas ("looped LLM"), pensado para ejecutarse en Apple Silicon con un presupuesto de memoria de 16 GB mediante una mezcla de cuantizacion de 4, 3 y 2 bits, rotaciones Hadamard (RHT) de bloques de 128 y streaming BF16 de PLE sin consumo de RAM.

La variante `uncensored` aplica tecnicas de abliteration: una proyeccion ortogonal residual condicionada en la capa 19 (`abliteration_gate_bf16.safetensors`) y una ortogonalizacion por subespacio de rechazo mediante SVD de rango 3 aplicada a 16 escritores residuales de Pass-2. El autor reporta una tasa de rechazo de 3/32 (9,38 %) en el conjunto `tune_harmful.jsonl`. Ademas se incluye un router LLM-1 de bandit contextual (`adaptive_loop_router.py`) para enrutado dinamico de profundidad y un sidecar BF16 de segunda pasada (`mimimo_optB_mlx_bf16.safetensors`, 713,22 MB).

El modelo es relevante porque combina una arquitectura hibrida de atencion (GDN + QSA + 4-HC), decodificacion por etapas y un esquema de cuantizacion agresivo que permite ejecutar un modelo de clase 35B-A3B en equipos Apple Silicon consumer con 64 GB de memoria unificada a unos 34,81 tok/s, segun los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida: GDN + QSA + 4-HC; decodificacion iterativa ("looped LLM") con span L16..23 (40 -> 48 capas efectivas) |
| Parametros totales | 35B (segun nomenclatura; el recuento de parametros no esta verificado) |
| Parametros activos | 3B (etiqueta A3B; no verificado) |
| Longitud de contexto | 128K documentado en la tooling auxiliar (`Loop-HKV v0.1.1`, NVMe KV paging) |
| Tipos de cuantizacion | Mezcla 4/3/2 bits con Block-128 Hadamard RHT; sidecar BF16 de Pass-2 (713,22 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (sidecars BF16 y de abliteration incluidos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Qwen4 MoE con atencion hibrida que combina GDN (Gated Delta Network), QSA (Query-Selective Attention) y cuatro cabeceras de clase ("4-HC"). Sobre esa base se anade un mecanismo de decodificacion iterativa o "looped" en el que un tramo de 8 capas (L16..23) se ejecuta en pasadas sucesivas (Pass-1, Pass-2, etc.) hasta completar 48 capas efectivas frente a las 40 de stock. La variante `MiMiMo` mantiene los escritores residuales de Pass-2 sin atar (untied), lo que se traduce, segun el autor, en ganancias consistentes de rendimiento frente a variantes full-tied.

El ajuste concreto `uncensored` incorpora dos mecanismos: una puerta ortogonal residual condicionada en la capa 19 (`abliteration_gate_bf16.safetensors`, 337 KB) y una ortogonalizacion SVD de rango 3 sobre el subespacio de rechazo aplicada a 16 escritores residuales de Pass-2 (coseno medio ~0,9988). El autor declara haber reducido la tasa de rechazo en `tune_harmful.jsonl` de 5/32 (15,63 %) a 3/32 (9,38 %). El sidecar BF16 `mimimo_optB_mlx_bf16.safetensors` representa una segunda pasada con puerta fija g=1 y se aplica sobre el backbone cuantizado.

No se detalla en la informacion disponible el volumen total de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO sobre este ajuste concreto. El autor publica un preprint en Zenodo v8 que describe los experimentos de rutado dinamico y el estudio multi-seed.

## Capacidades

- Generacion de texto y razonamiento multi-paso mediante la decodificacion iterativa (Pass-2 y sucesivas sobre el tramo de capas L16..23).
- Razonamiento matemático y de codigo segun los benchmarks publicados (MMLU-STEM-200 = 73,00 %, ARC-C-200 = 92,00 %, MC-400 = 82,50 %).
- Razonamiento dinamico de profundidad mediante el router RL-1 de bandit contextual (`adaptive_loop_router.py`), que decide cuantas pasadas ejecutar por token o secuencia.
- Contexto largo de hasta 128K tokens con paginacion NVMe del KV (`Loop-HKV v0.1.1`) en Apple Silicon.
- Compatibilidad con cargas en MLX y con el script de inferencia `mimimo_full_mlx.py`, que detecta automaticamente sidecars g=1 frente a los del Option B heredado.
- Perfil Chicago "uncensored": reduccion de negativas mediante abliteration de capa 19 + SVD de rango 3.
- Capacidades multilingues: no disponible.
- Vision, audio y tool calling: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: usar `mimimo_full_mlx.py` sobre un M4 Pro de 64 GB, aplicando el backbone cuantizado 4/3/2 bits y el sidecar BF16 de Pass-2 para obtener ~34,8 tok/s en un modelo de clase 35B-A3B.
- Razonamiento con contexto largo en local: activar `Loop-HKV v0.1.1` para procesar 128K tokens con solo 61,41 MiB de KV QSA en GPU y reanudar conversaciones a 32K en ~0,074 s de carga + 0,488 s de respuesta frente a 78,7 s en frio.
- Rutado dinamico de profundidad en produccion: usar `adaptive_loop_router.py --profile mlx --lam 0.05` para decidir por secuencia cuando ejecutar Pass-2, con ~3,1 % de Pass-2 y 1,539x de speedup manteniendo 82,15 % de accuracy.
- Investigacion sobre abliteration y seguridad de modelos: reproducir las metricas de rechazo en `tune_harmful.jsonl` (3/32) y analizar el efecto de la proyeccion ortogonal SVD de rango 3 en los escritores residuales.
- Estudio comparativo de arquitecturas MoE: usar las tablas multi-seed del autor (OLMoE-1B-7B, Qwen1.5-MoE-A2.7B, Qwen4-35B-A3B) para evaluar el efecto de loop span y el ruteo por bandit sobre el rendimiento.
- Prototipado de agentes o asistentes tecnicos en local: el modelo puede generar texto y razonamiento multi-paso en una maquina Apple sin GPU dedicada ni coste de API.
- Evaluacion de la tecnica de cuantizacion 4/3/2 bits + RHT de bloques de 128 frente a cuantizaciones tradicionales (comparar PPL WT-2 20c = 7,7176 frente a 8,7787 de stock 40L).

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple Silicon M4 Pro 64 GB (segun la model card):

| Modelo | WT-2 20c PPL | MMLU-STEM-200 | ARC-C-200 | MC-400 | Decode |
|---|---|---|---|---|---|
| Speed-D3 v2 (40L stock) | 8,7787 | 70,50 % | 87,00 % | 78,75 % | 43,75 tok/s |
| Old Unc MLX (OptB din.) | 7,7377 | 69,00 % | 91,50 % | 80,25 % | 33,40 tok/s |
| New Unc MLX (v2 g=1 SVD-3) | 7,7176 | 73,00 % | 92,00 % | 82,50 % | 34,81 tok/s |

Estudio cross-architecture del autor (resumen):

| Arquitectura | Stock | Untied (MiMiMo) | RL-1 Bandit (OOF) |
|---|---|---|---|
| OLMoE-1B-7B (3 seeds) | 50,75 % | 51,08 ± 0,63 % | 55,29 % @ 43,0 % |
| Qwen1.5-MoE-A2.7B (3 seeds) | 57,75 % | 58,25 ± 1,75 % | 64,00 % @ 18,6 % |
| Qwen4-35B-A3B (GGUF) | 82,15 % | 86,17 % | 85,51 % @ 19,9 % (60,59 tok/s) |
| Qwen4-35B-A3B (MLX) | 81,31 % | 82,62 % | 82,15 % @ 3,1 % (1,539x speedup) |

Metrica de rechazo: 3/32 (9,38 %) en `tune_harmful.jsonl` para la variante uncensored v2.

## Requisitos de hardware

- Backbone MLX disenado para un presupuesto de 16 GB de memoria unificada en Apple Silicon (M4 Pro 64 GB probado por el autor).
- Con el sidecar BF16 de Pass-2 (713,22 MB) y el grafo de abliteration (337 KB), el consumo total ronda los 16 GB de memoria RN en Apple Silicon.
- Con `Loop-HKV v0.1.1`, el KV QSA en GPU para 128K es de 61,41 MiB; el resto del KV se pagina en NVMe.
- GPU dedicadas (CUDA): no disponible en la informacion proporcionada; el repositorio solo contiene pesos MLX.
- Compatibilidad con consumer GPU NVIDIA: no disponible.
- Opciones de despliegue: `mlx` como libreria principal, `mimimo_full_mlx.py` y `adaptive_loop_router.py` (solo `math` stdlib en inferencia, cero-GPU para el router). vLLM, llama.cpp, Ollama y TGI no aplican a un repo MLX sin port.
- Rendimiento publicado: ~34,81 tok/s de decode en el ajuste v2 g=1 SVD-3 (vs. 43,75 tok/s del stock 40L y 33,40 tok/s del Option B heredado). Con el router RL-1, 60,59 tok/s en GGUF y 1,539x de speedup en MLX al 3,1 % de uso de Pass-2.
- Reanudacion de contexto a 32K con KV en NVMe: 0,074 s de carga + 0,488 s de respuesta frente a 78,7 s en frio (~140x de mejora).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-looped uncensored MLX) | 35B totales / 3B activos (no verificado) | 128K (via Loop-HKV) | 73,00 % MMLU-STEM-200, 92,00 % ARC-C-200, 34,81 tok/s (M4 Pro 64 GB) | Apache 2.0 | pesos MLX en HF, autor Jakevin |
| Qwen4-35B-A3B-loop-MiMiMo-BF16 (modelo base) | 35B / 3B (no verificado) | no disponible | no disponible en este README | Apache 2.0 | pesos BF16 en HF, autor Jakevin |
| Qwen4-35B-A3B stock (GGUF, 40L) | 35B / 3B (no verificado) | no disponible | 82,15 % MC-1070 (referencia del autor) | Apache 2.0 | disponible en el ecosistema Qwen4 |
| Qwen4-35B-A3B (MLX stock) | 35B / 3B (no verificado) | no disponible | 81,31 % MC-1070 | Apache 2.0 | disponible |

## Limitaciones y advertencias

- Modelo uncensored: la abliteration reduce los rechazos (3/32 en `tune_harmful.jsonl`) y elimina las salvaguardas habituales; no es apto para despliegue orientado a usuario final sin filtros adicionales ni para casos de uso regulados.
- La licencia Apache 2.0 cubre el ajuste, pero el uso del modelo base (Qwen4-35B-A3B) puede estar sujeto a terminos adicionales de Qwen; conviene revisar la licencia del modelo original antes de uso comercial.
- Arquitectura y cuantizacion exoticas (mezcla 4/3/2 bits, RHT Block-128, sidecar BF16 de Pass-2): los resultados solo estan validados en MLX sobre Apple Silicon; no hay evidencia de que los mismos pesos funcionen en vLLM, llama.cpp o CUDA sin re-cuantizacion.
- El recuento de 35B/3B parametros no esta verificado por el autor; no debe usarse para inferir el consumo de VRAM.
- No se dispone de datos de sesgo, idiomas soportados ni de evaluacion de alucinacion en la informacion publicada.
- Los benchmarks son auto-reportados en un conjunto reducido (MMLU-STEM-200, ARC-C-200, MC-400, MC-1070) y con un unico entorno (M4 Pro 64 GB); no equivalen a evaluaciones estandar completas.
- La ortogonalizacion SVD de rango 3 puede degradar la coherencia en dominios sensibles no cubiertos por el conjunto de calibracion; se recomienda validacion especifica en el dominio de despliegue.
- El repositorio ocupa 16,9 GB; la descarga requiere espacio en disco equivalente y un entorno MLX compatible (Apple Silicon con version reciente de macOS).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX
- Modelo base BF16: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Coleccion con las 5 releases: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-loop-mimimo-6b2e8c01ddc4d4b8846c6757
- Preprint (Zenodo v8): https://zenodo.org/records/25677659
- DOI: https://doi.org/10.5281/zenodo.25677659
- Concept DOI: 10.5281/zenodo.25646608
- Repositorio Loop-HKV (128K NVMe KV paging): https://github.com/Jakevin/loop-hkv
