# AbstractPhil/unified-flow-dit-golden-hybrid-8x8

## Resumen

`AbstractPhil/unified-flow-dit-golden-hybrid-8x8` es un checkpoint de investigación publicado por AbstractPhil (AbstractEyes / geofractal) que implementa un Diffusion Transformer (DiT) de flujo rectificado (rectified flow) de 8 capas y 15,23 M de parámetros totales, con un tronco de 10,50 M. No es un modelo de lenguaje: su pipeline en Hugging Face es `feature-extraction` y su tarea es la generación/denoising de disposiciones espaciales sintéticas de múltiples objetos sobre una rejilla de parches 8×8 (64 tokens, 4×4 píxeles RGB por parche, 48 dimensiones por parche).

El interés del checkpoint es metodológico: empaqueta en un único modelo seis primitivas geométricas verificadas empíricamente, entre ellas una atención axial 2D con RoPE de proporción áurea, atención alterna `Golden_HybridChordal` (atención cordal sobre esfera unidad fusionada con softmax), un bus de cross-attention rotacional `FIND` con direccionamiento por fase ortogonal, y un especialista `E10` de nacimiento nulo entrenado con abstención KL fuera de dominio. El autor publica "recibos" de verificación en CUDA que cuantifican la contribución causal de cada componente.

Su relevancia ahora es acotada pero clara: sirve como banco de pruebas reproducible y de bajo coste (repo de 0,1 GB, licencia Apache 2.0) para investigar enlazado de objetos por fase, alternativas a softmax en atención y especialización con abstención, antes de escalar a los checkpoints de imágenes reales (`COCO-256`, `FFHQ-256`) de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified Flow DiT uniforme de 8 capas (`hidden_dim=256`, `num_heads=4`, `grid_size=8×8`), con atención alterna `Golden_HybridChordal`/softmax y bus cross-attention rotacional `FIND` |
| Parametros totales | 15.232.688 (metadatos del Hub); tronco: 10.499.680 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (rejilla fija de 64 tokens de parche, 8×8) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (modelo no textual) |
| Licencia | Apache 2.0 (`Copyright 2026 AbstractEyes / AbstractPhil`) |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un DiT de flujo rectificado con 8 capas y dimensión oculta 256 sobre una rejilla de 8×8 parches. Combina: (1) RoPE axial 2D conmutativo con desplazamiento de Weyl de proporción áurea (sin búsqueda de primos, sidelobe del kernel de direccionamiento de 0,479); (2) atención alterna `['chordal', 'softmax', 'chordal', 'softmax', 'chordal', 'softmax', 'chordal', 'softmax']`, donde la capa cordal implementa una diferencia cordal completa sobre esfera unidad fusionada en una sola llamada a `F.scaled_dot_product_attention`, y la capa softmax usa QK-norm con logits en fp32; (3) un bus `FIND` de cross-attention rotacional en las capas [1, 3, 5, 7] que direcciona claves por fase ortogonal sobre flujos disjuntos de consulta y condicionamiento; (4) un especialista `E10` con tronco congelado, inicializado a cero en pesos y sesgos con salto explícito de código en `scale=0.0`; (5) EMA de función de potencia post-hoc (`pHEMA`, `g=8`) horneada en los pesos del tronco; y (6) AdamW con alcance matricial (`wd=0.1` en lineales 2D de transporte/readout, `wd=0.0` en normas, sesgos, embeddings y puertas cordales).

El entrenamiento se realizó sobre datos sintéticos generados proceduralmente: disposiciones geométricas multiobjeto (12 objetos barajados por escena), bajo licencia Apache 2.0. El especialista se entrena con abstención KL de flujo-Girsanov (`λ·||v_spec − v_trunk||²`), y la inferencia de referencia usa Euler front-loaded de 16 pasos. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica a un modelo de difusión).

## Capacidades

- Generación/denoising de disposiciones espaciales sintéticas de múltiples objetos sobre rejilla 8×8 (salida de forma `(batch, 64, 48)`).
- Enlazado de objetos por fase mediante el bus rotacional `FIND` (activación/desactivación y control de fase como interruptores de ablación).
- Atención cordal diferencial sobre esfera unidad alternada con softmax con QK-norm.
- Especialización con abstención fuera de dominio: el especialista `E10` puede activarse con paridad bit-exacta (`scale=0.0` devuelve error máximo 0.0).
- Soporte nativo de `AutoModel` de Hugging Face con `trust_remote_code=True` y script `example_inference.py`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión real, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en mecanismos de enlazado posicional: usar `FIND_ON` frente a `FIND_OFF` y `WRONG_PHASE` como ablación controlada para medir el efecto causal del direccionamiento por fase (el autor reporta un lift causal de 2122,65×).
- Sustitución de softmax en atención: comparar `Golden_HybridChordal` frente a softmax con QK-norm en un banco de denoising pequeño (MSE de 0,00021 frente a 0,13942 en el control `FIND_OFF`), sin necesidad de GPU de gran memoria.
- Especialización con abstención fuera de dominio: validar la receta Flow-KL (`λ·||v_spec − v_trunk||²`) sobre un tronco congelado y medir la deriva fuera de dominio (5,1e-05 frente a 1,201566 sin abstención).
- Reproducción de experimentos geométricos: el checkpoint está empaquetado con `AutoModel` y un ejemplo ejecutable, lo que permite reproducir las condiciones `FIND_ON`, `FIND_OFF` y `WRONG_PHASE` en una GPU de consumo.
- Docencia y prototipado de DiT de flujo rectificado: con 15,23 M de parámetros y 0,1 GB de repo, es viable entrenar y hacer inferencia en una única GPU de gama media para estudiar RoPE axial, EMA de función de potencia y AdamW con alcance matricial.
- Base para modelos de imagen real: el autor indica que los checkpoints `COCO-256` y `FFHQ-256` de la familia `AbstractPhil/unified-flow-dit-*` reutilizan esta arquitectura con latentes de VAE `FLUX.2`, por lo que este checkpoint sirve como referencia de ablación previa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (verificación en CUDA, etapa 1: tronco uniforme con `pHEMA g=8` y Euler front-loaded de 16 pasos):

| Condicion | All-Patch MSE (↓) | Occupied-Object Cell MSE (↓) | Causal Lift OFF/ON (↑) |
|---|---:|---:|---:|
| `FIND_ON` (`pHEMA g=8`) | 0.00021 | 0.00035 | 2122.65× |
| `FIND_ON` (`last_weights`) | 0.00021 | 0.00035 | 2145.79× |
| Control `FIND_OFF` | 0.13942 | 0.74176 | 1.0× |
| Control `WRONG_PHASE` | 0.26509 | 0.77354 | — |

Etapa 2 (especialista `E10` de nacimiento nulo con tronco congelado):

| Rama | Zero-Birth Max Err | Toggle-Off (`scale=0`) Max Err | In-Domain v_MSE (Trunk → Spec) (↓) | Off-Domain Drift MSE (↓) |
|---|---:|---:|---:|---:|
| Con abstención Flow-KL | 0.0 | 0.0 | 2.0798 → 0.0013 | 5.1e-05 (23560.12× menor) |
| Control sin abstención (`λ=0`) | 0.0 | 0.0 | 2.0798 → 0.00116 | 1.201566 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es textual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 15,23 M de parámetros en fp32 el peso ocupa unos 61 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA moderna; el autor verifica en `cuda` sin especificar modelo de GPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente; el repo completo ocupa 0,1 GB.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un DiT de difusión con código personalizado).
- Latencia y throughput estimados: no disponibles; el autor solo indica 16 pasos de Euler front-loaded como configuración de referencia.

## Comparativa con modelos similares

No se han identificado alternativas directamente comparables en la información proporcionada. Los modelos de la misma familia (`AbstractPhil/unified-flow-dit-*` con `COCO-256` y `FFHQ-256`) se mencionan como escalados a imágenes reales con latentes de VAE `FLUX.2`, pero no se aportan parámetros, contexto ni licencia de esos checkpoints.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-flow-dit-golden-hybrid-8x8` | 15,23 M (tronco 10,50 M) | No disponible (rejilla 8×8) | MSE 0,00021 (`FIND_ON`) | Apache 2.0 | Hugging Face, 52 descargas |
| `unified-flow-dit-*` (COCO-256, FFHQ-256) | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciados) |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de investigación acotado: el propio autor lo describe como un banco de pruebas controlado de disposiciones espaciales sintéticas, no como un modelo de generación de imágenes reales.
- Datos sintéticos: entrenado solo con disposiciones geométricas generadas proceduralmente; no se espera generalización a imágenes naturales.
- Riesgo de alucinación: no aplica en el sentido textual, pero la salida es una disposición de parches y no una imagen RGB completa (4×4 píxeles por parche).
- Licencia: Apache 2.0 permite uso comercial, pero el código personalizado requiere `trust_remote_code=True`, lo que implica ejecutar código del autor.
- Sin idiomas ni contexto textual: no es apto para tareas de NLP, tool calling ni agentes.
- Los números de rendimiento son recibos de verificación del autor en una configuración concreta (16 pasos, `pHEMA g=8`, CUDA) y no han sido replicados de forma independiente.
- La model card no documenta número de tokens de entrenamiento, composición exacta del dataset ni hiperparámetros completos, lo que dificulta la reproducción exacta.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-golden-hybrid-8x8
- Repositorio fuente: https://github.com/AbstractEyes/geofractal (`src/geofractal/model/unified_flow_dit/`)
- Script de ejemplo: `example_inference.py` (referenciado en la model card del repositorio de Hugging Face)
- Imagen de verificación visual: `stage1_phema_seed1.png` (referenciada en la model card del repositorio de Hugging Face)
- Licencia: `LICENSE` (Apache 2.0) en el repositorio de Hugging Face
