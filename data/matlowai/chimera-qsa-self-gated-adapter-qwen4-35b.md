# MATLOWAI/chimera-qsa-self-gated-adapter-qwen4-35b

## Resumen

`chimera-qsa-self-gated-adapter-qwen4-35b` es un adaptador ligero publicado por MATLOWAI sobre el modelo base `Qwen/Qwen4-35B-A3B`, un transformer de tipo Sparse-MoE. El repositorio no contiene un modelo completo, sino un conjunto de tres "organos" o adaptadores de menos de 500 KB cada uno, orientados al control de la postura de respuesta del LLM y a la percepcion y sintesis de prosodia en audio neuronal directo.

El adaptador principal, `CH3-v2`, inserta una compuerta auto-regulada (self-gate) de tipo Whitened-Mahalanobis en las proyecciones `v_proj` y `o_proj` de tres capas de atencion global (`[L15, L19, L23]`), dejando congelados los 256 expertos MoE, las caches KV y las 30 capas Gated DeltaNet del modelo base. El autor reporta un KL de `0.000000` frente a la linea base en 5.037 tokens no vistos de codigo y conversacion tranquila, y un incremento de +76,0 puntos porcentuales en la tasa de tokens de accion cuando la compuerta se activa.

Los otros dos componentes son `SteerSpeech-CH3v5b`, un modulo de steering emocional de 8 diales con ortogonalizacion de Lowdin y adaptacion de norma por fotograma, y `JELAR v4`, un puente de prosodia de baja dimensionalidad (8 tokens de prosodia). El interes practico del repositorio radica en que propone una via para modular la conducta de un MoE grande sin reentrenarlo y sin degradar su distribucion de salida, algo relevante para despliegues de agentes conversacionales con latencia y coste controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre transformer Sparse-MoE (Qwen4-35B-A3B) con capas Gated DeltaNet y atencion global QSA |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (no verificado) |
| Parametros activos | No disponible (modelo base MoE; el recuento del adaptador no esta verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 y FP32 segun el componente) |

## Arquitectura y entrenamiento

El adaptador `CH3-v2` (`model.safetensors`, 441,06 KB) es un adaptador de forma cerrada con una compuerta interna estrictamente causal de tipo Whitened-Mahalanobis, insertada en `v_proj`/`o_proj` de las capas `[L15, L19, L23]` de atencion global QSA del modelo base congelado. El autor indica que la compuerta produce `gate = 0` en dominios de calma y codigo, con un KL de `0.000000` frente a la linea base en 5.037 tokens no vistos, y que se activa con un incremento de +76,0 pp en tokens de accion. No se detalla el procedimiento de entrenamiento (datos, tokens, RLHF/DPO) ni el numero de pasos.

`SteerSpeech-CH3v5b` (385,52 KB, BF16) es un modulo de steering de emociones con 8 diales (`angry`, `happy`, `sad`, `urgent`, `whisper`, `calm`, `surprised`, `sarcastic`) que combina adaptacion de norma por fotograma con ortogonalizacion simetrica de Lowdin mediante 16 pasos de Newton-Schulz. Se evalua sobre `MOSS-TTS-Realtime` congelado y 6 voces no vistas de VCTK (192 clips). `JELAR v4` (109,84 KB, BF16) es un puente de prosodia de baja dimensionalidad con 8 tokens de prosodia, 48 anclas de variedad y caracteristicas `dsp_12` invariantes a la duracion, con 0,52 ms de latencia en GPU. Se evalua con Causal PMI de un solo turno y validacion Leave-One-Actor-Out sobre Expresso.

## Capacidades

- Control de postura de respuesta en el LLM base mediante compuerta auto-regulada en capas intermedias de atencion global.
- Steering emocional de sintesis de voz con 8 diales independientes y baja interferencia entre diales (0,000263 maximo fuera de diagonal segun el autor).
- Percepcion de prosodia de voz humana real con 8 tokens de baja dimensionalidad y latencia de 0,52 ms en GPU.
- Integracion en un bucle cerrado de "audio neuronal directo" con espejo emocional, sin transcripcion intermedia.
- Preservacion de la linea base del modelo: KL `0.00000000` reportado en los tres componentes.
- No se documentan capacidades de tool calling, agentes, vision, audio general ni multilingues en la informacion disponible.

## Casos de uso

- Agentes conversacionales con control de tono: el adaptador `CH3-v2` permite activar o desactivar una postura de respuesta concreta (por ejemplo, accion frente a calma) sin reentrenar el MoE base, manteniendo la distribucion original cuando la compuerta esta en cero.
- Sintesis de voz expresiva en produccion: `SteerSpeech-CH3v5b` permite modular 8 emociones sobre un TTS congelado con interferencia entre diales muy baja, adecuado para asistentes de voz que necesitan cambiar registro sin reentrenar el modelo de voz.
- Espejo emocional en tiempo real: el bucle JELAR v4 (percepcion) + LLM congelado + SteerSpeech (sintesis) permite responder con prosodia adaptada a la emocion del hablante, sin pasar por ASR, lo que reduce la latencia del bucle.
- Evaluacion de robustez de adaptadores en MoE: el repositorio sirve como referencia para medir el impacto de adaptadores pequenos sobre el enrutado de expertos top-k en modelos Sparse-MoE.
- Investigacion en steering de audio: `JELAR v4` y `SteerSpeech-CH3v5b` son piezas reutilizables para experimentos de control de afecto en TTS con metricas de Causal PMI y Leave-One-Actor-Out.
- Despliegue de bajo coste: al ser adaptadores de menos de 500 KB, se pueden distribuir e integrar en pipelines existentes sin duplicar pesos del modelo base.

## Benchmarks y rendimiento

| Metrica | Componente | Resultado reportado |
|---|---|---|
| KL frente a linea base (5.037 tokens no vistos) | CH3-v2 | 0,000000 |
| Incremento en tokens de accion | CH3-v2 | +76,0 pp |
| Correlacion de dial (5/8 diales) | SteerSpeech-CH3v5b | +1,000 |
| Correlacion de dial (7/8 diales) | SteerSpeech-CH3v5b | >= +0,900 |
| Correlacion media de dial | SteerSpeech-CH3v5b | +0,9250 |
| Clics de audio | SteerSpeech-CH3v5b | 0 (frente a 2.777) |
| Interferencia fuera de diagonal | SteerSpeech-CH3v5b | 0,000263 |
| Similitud timbrica (coseno) | SteerSpeech-CH3v5b | 0,9779 |
| Precision pointwise Causal PMI | JELAR v4 | 76,04% (73/96, p = 1,56e-7) |
| Precision pairwise Causal PMI | JELAR v4 | 85,42% (41/48, p = 3,12e-7) |
| Latencia en GPU | JELAR v4 | 0,52 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas especificas del autor y no comparables directamente con benchmarks de modelos generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `Qwen4-35B-A3B`, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la model card menciona una verificacion en CPU con NumPy y PyTorch para los tres componentes, y hace referencia a los repositorios `matlowai/KVDeck` y `matlowai/hyperflare-inference`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,52 ms en GPU para `JELAR v4`; no disponible para el resto.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores de steering sobre MoE con control de prosodia).

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: requiere el modelo base `Qwen/Qwen4-35B-A3B` para funcionar.
- El recuento de parametros del adaptador no esta verificado; el tamano del repo es 0,0 GB y no debe inferirse VRAM a partir de el.
- Las metricas reportadas (KL, correlacion de dial, precision Causal PMI) son del autor y no han sido replicadas de forma independiente.
- No se detallan datos de entrenamiento, composicion del dataset ni procedimiento de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento fuera de los dominios evaluados (calma, codigo, voces VCTK, Expresso).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben verificarse.
- El repositorio depende de componentes externos del mismo autor (`PlatoEar v5`, `Duplex-JEPA v5`) para el bucle completo, lo que introduce dependencias adicionales no incluidas en este repositorio.
- No se documentan garantias de estabilidad en produccion ni pruebas de carga.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/chimera-qsa-self-gated-adapter-qwen4-35b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Repositorio hyperflare-inference: https://github.com/matlowai/hyperflare-inference
- Componente complementario PlatoEar v5: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Componente complementario Duplex-JEPA v5: https://huggingface.co/MATLOWAI/chimera-duplex-jepa-80ms-reflex
