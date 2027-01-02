# marc-1212/minigolfo-loop-moe16-2p4x2p2-apv-v2

## Resumen
minigolfo-loop-moe16-2p4x2p2-apv-v2 es un transformer "looped" de tipo Mixture of Experts (MoE) desarrollado por marc-1212 dentro del proyecto Parámetro Golfo. Propone una arquitectura compacta de 210,8 millones de parámetros únicos (97,6 millones ejecutados por token) pensada como experimento de bajo cómputo (2,929e17 FLOPs, por debajo de un presupuesto de 3e17) en las lenguas románicas y el euskera. La arquitectura organiza 12 capas ejecutadas en tres tramos: 2 capas densas de preludio, un núcleo de 4 capas MoE que se recorre 2 veces (loop) y 2 capas densas de coda.

Su relevancia radica en combinar dos tendencias de eficiencia: el reutilizado de bloques (looped transformer) y el enrutado disperso (16 expertos SwiGLU top-2 por capa del núcleo). Router, expertos y normas se comparten entre las dos visitas, mientras que la atención se instancia en cada visita. El modelo se exporta desenrollado a 12 capas (361,9 millones de parámetros en `model.safetensors`), es directamente compatible con `Qwen3MoeForCausalLM` de Hugging Face Transformers y no requiere `trust_remote_code`. Su licencia Apache 2.0 y su tamaño permiten entrenar y ejecutar con una sola GPU de consumo (RTX 4060 Ti).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer con núcleo MoE (`Qwen3MoeForCausalLM`), 2 capas densas preludio + 4 capas MoE repetidas 2 veces + 2 capas densas coda (12 capas ejecutadas) |
| Parametros totales | 210.827.520 únicos entrenables; 361.877.760 en `model.safetensors` (exportación desenrollada) |
| Parametros activos | 97.636.608 por token (atención, normas, router y 2 de 16 expertos por capa del núcleo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en FP32; transformadores permite conversión a BF16/FP16 y cuantización estándar de la librería (no se especifican formatos cuantizados publicados) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32), una carpeta por checkpoint (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) |
| Tokenizador | `spanislm-16k-baseline` (vocabulario de 16.000 tokens) |
| Repo total | 7,2 GB |

## Arquitectura y entrenamiento
El modelo aplica una receta "looped" donde un núcleo de 4 capas MoE se recorre dos veces, con un total de 12 capas ejecutadas por token. Cada capa del núcleo incorpora 16 expertos SwiGLU de dimensión 1.024 con top-2 por token, router compartido entre visitas, normas compartidas y dos copias independientes de atención (una por visita), según la receta Foil citada en la model card (arXiv 2609.35751, Tab. B9 de LoopTitan arXiv 2611.34821). El resto lo forman 2 capas densas de preludio y 2 capas densas de coda; el embedding está atado.

Entrenamiento: sobre las primeras 499.968 filas del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`), sin repeticiones y en orden. 3.906 pasos de 128 × 1.000 tokens, totalizando 499.968.000 tokens. Optimizador Muon (lr 2e-3, Nesterov 0,95, weight decay 0,1, `match_rms_adamw`) para matrices 2D (incluidas las de cada experto) y AdamW (lr 1e-3, betas 0,9/0,95) para embedding, normas y routers. Calentamiento del 2 %, decaimiento coseno hasta el 10 %, recorte de gradiente 1,0, entrenamiento en BF16 y balanceo de carga tipo Switch con coeficiente 0,01. Cómputo registrado: 6 × 97.636.608 × 499.968.000 = 2,929e17 FLOPs (bajo un presupuesto de 3e17). Semilla 101. Entrenado en una sola RTX 4060 Ti durante 4,53 h a 30.646 tok/s con 12,62 GB de VRAM máxima. El dataset termina cada documento con `<eos>` (id 1) y no usa `<bos>`, por lo que el modelo espera `<eos>` precediendo cada documento (`prefix_token_id=1` en lm-eval).

## Capacidades
- Generación de texto autoregresiva en español, catalán, gallego y euskera.
- Modelado de lenguaje y scoring de perplejidad/BPB (con el tokenizador oficial `spanislm-16k-baseline`).
- Aplicable como base para fine-tuning en tareas lingüísticas de las cuatro lenguas (clasificación, resumen, extracción con instrucciones).
- No dispone de documentación sobre tool calling, function calling, capacidades agénticas, visión o audio.
- No se documentan modos de razonamiento extendido ni "thinking mode".
- Compatible con la pila estándar de Hugging Face Transformers (`AutoModelForCausalLM`, `AutoTokenizer`) sin `trust_remote_code`.

## Casos de uso
- Investigación sobre transformers "looped" y MoE: utilizar los cinco checkpoints intermedios (`ck_010` a `ck_100`) para estudiar la dinámica de aprendizaje de routers y expertos en presupuestos de cómputo bajos.
- Modelado de lenguaje en lenguas peninsulares: evaluación de BPB/perplejidad con el examen `spanislm_bpb_heldout` v1.2 para comparar arquitecturas sobre el mismo tokenizador de 16k.
- Fine-tuning ligero en GPU de consumo: con 97,6 millones de parámetros activos y pesos FP32, cabe en una RTX 4060 Ti o equivalente para adaptaciones de dominio (legal, periodístico, local) en español, catalán, gallego o euskera.
- Generación de texto en dispositivos con presupuesto de memoria ajustado: el tamaño efectivo de cómputo (≈98M activos) permite conversiones a BF16/FP16 o cuantizaciones de la librería para entornos con <2 GB de VRAM.
- Benchmarking reproducible de recetas de entrenamiento: replicar el entrenamiento con Muon y balanceo Switch sobre el dataset público `parametro-golfo-train` como línea base para comparar variantes.
- Prototipado de asistentes de texto multi-idioma para ámbitos regionales (administración autonómica, medios locales): útil como base para fine-tuning con instrucciones específicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (tipo MMLU, HumanEval, GSM8K). La model card sólo reporta BPB ponderado sobre el examen `spanislm_bpb_heldout` v1.2 (pesos 0,4/0,2/0,2/0,2):

| Checkpoint | es | ca | gl | eu | Ponderado |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1,3152 | 1,4885 | 1,5526 | 1,7141 | 1,4771 |
| ck_025 | 1,1277 | 1,2772 | 1,3340 | 1,4795 | 1,2692 |
| ck_050 | 1,0386 | 1,1624 | 1,2199 | 1,3450 | 1,1609 |
| ck_075 | 0,9841 | 1,0982 | 1,1554 | 1,2701 | 1,0984 |
| ck_100 | 0,9596 | 1,0693 | 1,1243 | 1,2323 | **1,0690** |

Evaluado con `evals/bpb_heldout/tools/evaluar_ejecucion.py` de `parametro-golfo` (commit `912a005`).

## Requisitos de hardware
- VRAM estimada para inferencia: para los 361,9 millones de parámetros desenrollados en FP32 se requieren aproximadamente 1,45 GB sólo de pesos; en BF16/FP16 ≈ 0,72 GB; con cuantización a 8 bits ≈ 0,36 GB, y a 4 bits ≈ 0,18 GB (estimaciones sin incluir caché KV ni overhead, ya que no se publica longitud de contexto).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM libera margen en FP32/BF16; entrenar la configuración original consumió 12,62 GB con una RTX 4060 Ti (16 GB).
- Cabe en GPU de consumo: sí, en RTX 3060, 4060, 4070, 4090 y equivalentes; también en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: `transformers` (probado), `vLLM` y `TGI` si aceptan `Qwen3MoeForCausalLM` (no documentado), llama.cpp/Ollama requiriendo conversión a GGUF (no publicada).
- Rendimiento de entrenamiento observado: 30.646 tok/s y 12,62 GB de VRAM pico en una RTX 4060 Ti; no se publican latencias ni throughput de inferencia.

## Comparativa con modelos similares
No se han publicado en la información disponible comparativas cuantitativas con modelos equivalentes. Candidatos habituales de la categoría (pequeños MoE multilingües de <500M parámetros) como Qwen1.5-MoE-A2.7B o variantes Parámetro Golfo más grandes no ofrecen datos directamente comparables aquí.

| Modelo | Arquitectura | Parametros activos | Longitud de contexto | Licencia | Estado |
|---|---|---|---|---|---|
| minigolfo-loop-moe16-2p4x2p2-apv-v2 | Looped MoE (Qwen3MoE-compatible) | 97,6M | no disponible | Apache 2.0 | publicado |
| Modelos Parámetro Golfo previos (loop-69m-k2-muon, etc.) | Looped Transformer | no disponible | no disponible | no disponible | referenciados en el repo |
| Otros MoE multilingües pequeños | MoE estándar | no disponible | no disponible | - | no comparables en la información disponible |

## Limitaciones y advertencias
- Modelo de muy pequeño tamaño (≈98M activos): su calidad lingüística absoluta será inferior a la de modelos de miles de millones de parámetros; no se han publicado benchmarks de conocimiento ni de razonamiento.
- No se documenta longitud de contexto; el uso real estará limitado a secuencias cortas propias del entrenamiento.
- Sesgos y alucinaciones: sin evaluación específica publicada; el dataset de entrenamiento (`parametro-golfo-train`) puede introducir sesgos propios.
- El tokenizador es de 16k tokens y específico del proyecto `spanislm-16k-baseline`; usar otro tokenizador invalidaría las métricas BPB.
- Requiere `<eos>` (id 1) como prefijo de cada documento y no usa `<bos>`; omitirlo degrada el rendimiento.
- El checkpoint publicado está desenrollado a 12 capas: el tamaño en disco (361,9M parámetros) es mayor que el número de parámetros únicos entrenables (210,8M). No se publica el formato nativo "looped".
- Licencia Apache 2.0: permite uso comercial y derivados sin restricciones especiales documentadas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el código de referencia se encuentra en un commit concreto (`cdbbd372...`) fuera de la rama principal.

## Enlaces
- Hugging Face: https://huggingface.co/marc-1212/minigolfo-loop-moe16-2p4x2p2-apv-v2
- Repositorio Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Código de entrenamiento: https://github.com/marc-1212/loop/commit/cdbbd3727af8c9a220994c8c052f96339fd0e95d
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
- Paper receta Foil: https://arxiv.org/abs/2609.35751
- Paper LoopTitan: https://arxiv.org/abs/2611.34821
