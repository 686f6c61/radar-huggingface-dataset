# DreamStarPaint/AetherMind-V6-PMNN-MiniCPM5-1B

## Resumen

AetherMind-V6-PMNN-MiniCPM5-1B es una variante experimental del modelo MiniCPM5-1B de OpenBMB (arquitectura Llama de 1B de parámetros) publicada por el usuario DreamStarPaint. Su particularidad no es el entrenamiento, sino la reescritura del grafo de cómputo: las proyecciones Q/K de la atención y las tres proyecciones del bloque SwiGLU se eliminan del forward pass y se sustituyen por modos propios complejos derivados matemáticamente de los pesos originales mediante descomposición espectral. No hay reentrenamiento ni parámetros nuevos: los pesos base, el tokenizer, el embedding y el lm_head son idénticos bit a bit a los de `openbmb/MiniCPM5-1B`.

El modelo pertenece a la línea "Physical-Model Neural Network" (PMNN) del autor y se presenta como una prueba de concepto de "absorción física" de circuitos de atención: la matriz K = W_qᵀ W_k se factoriza en canales de acoplamiento modal (σ, u, v), incluyendo componentes quirales (u ≠ v) que la atención estándar no separa. El autor reporta una pérdida de calidad nula frente al Llama original (ΔNLL = −0,0013 en bf16) y una cuantización int8 en tiempo de carga que permite ejecutar 8K de contexto en una GPU de 4 GB (RTX 3050).

Es relevante como experimento reproducible de sustitución sin pérdida de componentes del transformer, no como modelo de producción: el repositorio tiene 0 descargas y 0 likes, es un modelo base (no instruct) y la propia model card reconoce limitaciones (OV sin "fisicalizar", int8 no pre-cuantizado, sin comparativa con transformers entrenados desde cero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) con proyecciones Q/K y SwiGLU sustituidas por modos propios complejos (PMNN) |
| Parametros totales | 1B (base MiniCPM5-1B; recuento de parámetros del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (reportado como "8K" en int8; OOM en bf16 a 8192 en RTX 3050 4GB) |
| Tipos de cuantizacion | int8 (cuantización en tiempo de carga, dos pasadas en streaming; no es un archivo pre-cuantizado) y bf16 |
| Idiomas soportados | no disponible (la model card cita evaluación sobre COIG-CQIA, corpus en chino) |
| Licencia | Apache License 2.0 (heredada de MiniCPM5) |
| Formato de pesos | safetensors (`model-00000-of-00001.safetensors`) + modos en ficheros `.pt` por capa (`physics_modes/rope_modal/li_00~23.pt`, `physics_modes/swiglu_modal/li_00~23.pt`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint MiniCPM5-1B (24 capas, vocabulario de 130560 tokens, weights en bf16) y no realiza ningún paso de entrenamiento. La reescritura consiste en lo siguiente: en la atención, en lugar de calcular `score_ij = (W_q x_i)·(W_k x_j)`, se descompone el invariante de calibre K = W_qᵀ W_k en modos propios, de modo que `xᵀ K x = Σ_r σ_r ⟨u_r, x_i⟩ ⟨v_r, x_j⟩`. Cada término actúa como un canal de acoplamiento modal con un modo receptor u_r, un modo emisor v_r y una intensidad de acoplamiento σ_r. Los componentes con u_r ≠ v_r constituyen el acoplamiento quiral (direccional), que el autor señala como no separable en la atención estándar. El bloque SwiGLU se descompone de forma análoga en modo receptor, núcleo de acoplamiento y espectro de intensidad de emisión.

Los modos no son parámetros externos: se derivan de los pesos base mediante QR en fp64 en CPU (unos segundos por capa) y son únicos para un checkpoint dado (el autor reporta un error de equivalencia por cabeza de 1,36e-14 en fp64). El repositorio incluye `code/derive.py` (exportador de pesos a parámetros físicos), `code/model.py` (`PMNNLlamaModel`, con rutas `llama` y `pmnn`), `code/modal_probe.py` y scripts de auditoría (`audit_architecture.py`, `check_vocab.py`). No hay destilación, adaptación ni ajuste fino: la model card insiste en que no existe un interruptor que "desactive la física" y vuelva al transformer original, más allá de la bandera de comparación `use_rope_modal`/`use_swiglu_modal` que por defecto está a `False`.

## Capacidades

- Generación de texto autoregresiva en modo continuación (modelo base, no instruct).
- Razonamiento y matemáticas: hereda las capacidades del MiniCPM5-1B base; no se han publicado evaluaciones específicas en la model card.
- Codificación: heredada del base; no hay benchmarks de código reportados.
- Tool calling / function calling: no disponible (modelo base sin plantilla de instrucciones).
- Agentes y razonamiento multi-paso: no disponible como capacidad verificada; el modelo no está ajustado para seguir instrucciones.
- Multilingüe: no disponible; la evaluación reportada usa COIG-CQIA (chino).
- Modo "thinking": no disponible.
- Visión y audio: no disponibles.
- Capacidad diferencial: ejecución con contexto de 8192 tokens en GPUs de 4 GB mediante cuantización int8 en carga y modos en disco (caché modal con pico de GPU de una sola capa).

## Casos de uso

- Investigación en interpretabilidad de atención: el modelo permite medir el efecto de componentes quirales (κ_anti) en la perplejidad y auditar qué proyecciones se ejecutan realmente mediante hooks sobre `m.w`, lo que sirve para validar hipótesis sobre el papel de Q/K en el circuito de atención.
- Experimentos de compresión sin reentrenamiento: sustituir proyecciones por modos espectrales derivados de los pesos abre una vía para reducir memoria y cómputo sin pasar por destilación; útil para estudiar límites de la factorización de bajo rango en transformers.
- Validación de equivalencia numérica: los scripts `derive.py` y `audit_architecture.py` permiten reproducir la derivación de modos y comprobar que el forward pass no toca `q_proj`/`k_proj`/`gate_proj`/`up_proj`, un caso de uso docente o de revisión por pares.
- Despliegue en hardware de gama baja para prototipos: con int8 y modos en disco, el modelo cabe en 3,3 GB de VRAM (medido en RTX 3050) y alcanza 8K de contexto, lo que permite probar pipelines de generación en equipos domésticos.
- Generación de texto en chino con prompts de continuación: dado que la evaluación se hizo sobre COIG-CQIA, el modelo es utilizable para tareas de continuación de texto en chino con prompts largos que eviten el bucle repetitivo típico de los bases de 1B.
- Base para experimentos de cuantización: el flujo de cuantización int8 en dos pasadas en streaming (`quantize="int8", low_ram=True` + `prewarm_big_weights()`) sirve como referencia para estudiar el impacto de int8 en la fidelidad de logits (el autor reporta 94,7 % de coincidencia de argmax y max|Δlogits| = 2,81).

## Benchmarks y rendimiento

Evaluación sobre COIG-CQIA (chino), codificación independiente por ejemplo, n=200, max_len=512:

| Configuración | NLL | PPL |
|---|---|---|
| Llama original (bf16) | 4,3950 | 81,05 |
| PMNN (bf16) | 4,3937 | 80,94 |
| PMNN (int8) | 4,3926 | 80,85 |

Ablación de quiralidad (κ_anti, n=30, PPL):

| 1 + κ_anti | 0,0 | 0,5 | 1,0 (equivalente a Llama) | 1,5 | 2,0 |
|---|---|---|---|---|---|
| PPL | 387 | 180 | 112 | 362 | 2221 |

Memoria medida con `nvidia-smi` en RTX 3050 4 GB:

| Configuración | T=2048 | T=4096 | T=8192 |
|---|---|---|---|
| bf16, pesos completos | 3024 MB | — | OOM |
| int8 + PMNN | 3120 MB | 3284 MB | 3314 MB (ejecuta) |

Fidelidad de int8 frente a bf16 (n=30): 94,7 % de coincidencia de argmax, 94,7 % de solapamiento en top-5, max|Δlogits| = 2,81. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~3,0 GB en bf16 con pesos completos a T=2048; ~3,1–3,3 GB en int8 para T=2048–8192 (medido en RTX 3050 4 GB).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para int8 (RTX 3050, RTX 3060, RTX 4060). En bf16, 8192 tokens provoca OOM en 4 GB; se requeriría ≥8 GB.
- Cabe en GPU de consumo: sí, en RTX 3050 4 GB con int8 y modos en disco (`rope_cache_modal=False`, `swiglu_cache_modal=False`).
- Opciones de despliegue: el repositorio proporciona su propio código (`code/model.py`, `PMNNLlamaModel`) con PyTorch ≥2.4; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI. La caché modal puede residir en disco para limitar el pico de VRAM a una capa.
- Latencia y throughput: no disponibles. La carga con int8 implica dos pasadas en streaming "de varios minutos" según la model card; la derivación de modos en CPU fp64 tarda unos segundos por capa si no se reutiliza la caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AetherMind-V6-PMNN-MiniCPM5-1B | 1B | 8192 (int8) | Apache 2.0 | HF, 0 descargas | Base; forward reescrito con modos espectrales; sin benchmarks estándar |
| openbmb/MiniCPM5-1B | 1B | no disponible | Apache 2.0 | HF (modelo base de referencia) | Transformer Llama sin modificar; pesos idénticos a los del PMNN |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | HF | Instruct disponible; licencia con restricciones de uso |
| Qwen2.5-1.5B | 1,54B | 32K | Apache 2.0 | HF | Alternativa de tamaño similar, con versión instruct y benchmarks públicos |

La comparativa de rendimiento no está disponible: el autor solo publica NLL/PPL sobre COIG-CQIA y no evalúa frente a otros modelos de su categoría.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni tiene plantilla de chat; con prompts cortos un base de 1B presenta bucles repetitivos, comportamiento que el autor atribuye al base y no al PMNN.
- Sesgos: no hay evaluación de sesgos ni de seguridad; los datos de evaluación son un corpus en chino (COIG-CQIA) y el multilingüismo no está verificado.
- Riesgo de alucinación: no cuantificado; al ser un base de 1B, la generación libre tiene riesgo alto de contenido plausible pero incorrecto.
- Cobertura parcial de la reescritura: solo se "fisicalizan" Q/K y SwiGLU; el circuito OV (proyección de salida) no está cubierto.
- int8 no es un archivo pre-cuantizado: se aplica en tiempo de carga con dos pasadas en streaming, lo que añade minutos de arranque y complejidad operativa.
- La cuantización int8 introduce degradación medible (max|Δlogits| = 2,81, ~5,3 % de discrepancias de argmax), aceptable para prototipos pero no verificada en tareas de precisión.
- Licencia: Apache 2.0 heredada de MiniCPM5, pero el repositorio no incluye un archivo de licencia explícito en la información disponible; conviene verificar antes de uso comercial.
- Estado del repositorio: 0 descargas, 0 likes, creado y actualizado en diciembre de 2026; el trabajo se describe como envío a NeurIPS y el código de auditoría se referencia como parte de un "espacio de trabajo de论文" no incluido íntegramente.
- No hay soporte de integración estándar (vLLM, llama.cpp, Ollama, TGI): el despliegue requiere el código propio del repositorio y PyTorch ≥2.4.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherMind-V6-PMNN-MiniCPM5-1B
- Repositorio MiniCPM (OpenBMB): https://github.com/OpenBMB/MiniCPM
- Modelo base citado: `openbmb/MiniCPM5-1B` (referenciado en la model card; no se proporciona URL directa en la información disponible)
