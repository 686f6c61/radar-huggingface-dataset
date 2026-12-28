# atutej/Marin-Mochi-SFT-DSpark-Drafter

## Resumen

Marin-Mochi-SFT-DSpark-Drafter es un modelo borrador (draft model) para decodificación especulativa sobre el checkpoint SFT de Marin Mochi 535B-A23B (rama `sft-fullab-v2-step-400407`), publicado por el usuario atutej en Hugging Face. No es un modelo generativo autonomo: su funcion es proponer bloques de hasta 8 tokens que el modelo verificador (Mochi) valida, de modo que la distribucion de salida final sigue siendo exactamente la de Mochi. Implementa la arquitectura DSpark descrita en el paper arXiv:2607.05147.

El checkpoint contiene unos 2,64B parametros en BF16 (2.644.751.105 segun los metadatos del Hub), con 5 capas transformer de estilo Qwen3, hidden size 6.144, FFN de 18.432 y 48 cabezas de atencion con 12 cabezas key-value. Lee los estados ocultos de Mochi en las capas 2, 24 y 45 y predice sobre un vocabulario de borrador de 32.000 tokens mapeado al vocabulario de 128.256 tokens de Mochi mediante tablas `d2t` y `t2d`. No incluye tabla de embeddings propia.

Su relevancia es practica: en SPEED-Bench (split cualitativo, concurrencia 32, temperatura 1.0) acelera la generacion de Mochi de 1.218 a 2.804 tokens/s (2,30x) con 8 tokens propuestos, frente al 1,10x del borrador anterior de una sola capa. Es un artefacto de investigacion, sin evaluacion exhaustiva publicada y con dependencia estricta de un fork concreto de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con cabecera Markov (rango 1.024) y cabecera de confianza; borrador DSpark para decodificacion especulativa |
| Parametros totales | 2.644.751.105 (~2,64B) en BF16 |
| Parametros activos | No aplica (no es MoE; el modelo verificador asociado, Marin Mochi 535B-A23B, si es MoE con 23B activos) |
| Longitud de contexto | No disponible de forma autonoma; las secuencias de entrenamiento llegan a 32K tokens y la ventana efectiva la marca el modelo verificador Mochi |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors con `custom_code` (`config.py` para Speculators) |

## Arquitectura y entrenamiento

El borrador sigue el diseno DSpark: 5 capas transformer con hidden size 6.144, FFN de 18.432 y 48 cabezas de atencion con 12 cabezas KV. Consume los estados ocultos de Mochi en las capas 2, 24 y 45 y propone bloques de hasta 8 tokens. Una cabecera Markov de rango 1.024 permite que cada posicion del bloque condicione sobre los tokens ya muestreados en el mismo bloque, y una cabecera de confianza estima la probabilidad de aceptacion de cada posicion. La prediccion se hace sobre un vocabulario de borrador de 32.000 tokens que se traduce al vocabulario de 128.256 tokens de Mochi con los mapeos `d2t` y `t2d`. El checkpoint no almacena tabla de embeddings porque reutiliza la de Mochi.

El entrenamiento usa los datos SFT tokenizados del propio ajuste de Mochi (`hero-sft-fullab-step393k-v2`), con secuencias de hasta 32K tokens y 12.288 posiciones ancla por secuencia. En lugar de precalcular los estados ocultos, un servidor vLLM de Mochi los calcula bajo demanda y los envia al entrenador mediante Mooncake; cada servidor de Mochi ocupa cuatro nodos 4x GB200. El entrenador ejecuta Speculators (commit `eeb5560`) bajo el pipeline de Marin, con nodos GB200 gestionados por Iris. La rama `main` se entreno con 1 nodo de entrenador, 1 servidor de Mochi, 20 GPU, learning rate 3e-4, 26.708 pasos y 4,0B tokens en 31 horas (614 GPU-horas). La rama `50b-step18750` uso 4 nodos de entrenador, 2 servidores de Mochi, 48 GPU, learning rate 1,2e-3, 18.750 pasos y 11,9B tokens en 36 horas (1.710 GPU-horas); se detuvo antes de tiempo porque la aceptacion se estabilizo.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Marin Mochi 535B-A23B SFT, con bloques de hasta 8 tokens propuestos por paso.
- Condicionamiento autorregresivo dentro del bloque mediante la cabecera Markov de rango 1.024.
- Estimacion de confianza por posicion para predecir la probabilidad de aceptacion del verificador.
- Preservacion exacta de la distribucion de salida de Mochi: el verificador acepta o rechaza cada token propuesto, por lo que no altera la calidad del modelo objetivo.
- Compatibilidad con el metodo `dspark` del fork de vLLM de Marin, con muestreo probabilistico del borrador y rechazo estandar.
- No es un modelo de chat ni de instrucciones: no genera respuestas finales por si mismo, no hace tool calling ni razonamiento multi-paso de forma autonoma y no tiene capacidades multimodales, de vision ni de audio documentadas.
- Soporte multilingue: no disponible como capacidad propia; hereda el comportamiento del verificador Mochi, que no se documenta en la informacion disponible.

## Casos de uso

- Servicio de inferencia de alto rendimiento con Marin Mochi 535B-A23B: desplegar el borrador junto al verificador en vLLM con `--speculative-config` para pasar de 1.218 a 2.804 tokens/s con 8 tokens propuestos, reduciendo el coste por token en despliegues de gran escala.
- Reduccion de latencia en generacion de codigo: la aceptacion mas alta se da en las categorias Coding (4,07) y Math (4,10) con 8 tokens propuestos, por lo que es el escenario donde mas se amortiza el coste del borrador en asistentes de programacion.
- Generacion de documentacion tecnica y RAG: con longitudes de aceptacion de 3,48 en RAG y 3,10 en Humanities, el borrador acelera respuestas aumentadas con recuperacion de contexto largo (secuencias de hasta 32K en entrenamiento).
- Evaluacion y benchmarking de decodificacion especulativa: usar el checkpoint como referencia reproducible de DSpark frente al borrador de una capa de marin-community/marin#12000 (aceptacion 1,52 y 1,10x con 4 tokens propuestos).
- Investigacion sobre cabeceras de confianza y Markov: la cabecera de confianza por posicion permite estudiar politicas de aceptacion y ajuste del numero de tokens propuestos (comparar 4 frente a 8 propuestas, 2,11x frente a 2,30x).
- Ajuste fino de borradores con Speculators sobre nuevas checkpoints SFT de Mochi: el repositorio sirve como plantilla de configuracion (`config.py`) y receta de entrenamiento con servidores de verificador bajo demanda.
- No es adecuado para despliegues en GPU de consumo ni para inferencia sin el verificador Mochi exacto: requiere el checkpoint `sft-fullab-v2-step-400407` y el fork de vLLM de Marin.

## Benchmarks y rendimiento

SPEED-Bench, split cualitativo, concurrencia 32, temperatura 1.0, un servidor de Mochi de cuatro nodos 4x GB200. Sin borrador, Mochi genera 1.218 tokens de salida/s.

| Checkpoint | Tokens propuestos | Longitud de aceptacion | Tokens de salida/s | Aceleracion |
|---|---|---|---|---|
| `main` | 4 | 2,94 | 2.571 | 2,11x |
| `main` | 8 | 3,40 | 2.804 | 2,30x |
| `50b-step18750` | 4 | 2,97 | 2.649 | 2,18x |
| `50b-step18750` | 8 | 3,48 | 2.797 | 2,30x |
| Borrador de una capa (marin#12000) | 4 | 1,52 | no disponible | 1,10x |

Longitud de aceptacion por categoria, con 8 tokens propuestos:

| Checkpoint | Coding | Math | STEM | Reasoning | RAG | Humanities | Multilingual | QA | Summarization | Writing | Roleplay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `main` | 4,07 | 4,10 | 3,61 | 3,60 | 3,48 | 3,10 | 3,17 | 3,00 | 2,99 | 2,36 | 2,33 |
| `50b-step18750` | 4,05 | 4,22 | 3,69 | 3,68 | 3,57 | 3,23 | 3,22 | 3,04 | 3,04 | 2,47 | 2,27 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes); el modelo no se evaluo como generador autonomo.

## Requisitos de hardware

- VRAM para el borrador: ~5,3 GB en BF16 para 2,64B parametros, mas el estado de attencion y los estados ocultos de Mochi en las capas 2, 24 y 45; el repo ocupa 10,6 GB. No hay cuantizaciones publicadas.
- El coste dominante es el verificador: Marin Mochi 535B-A23B (MoE) exige nodos GB200. La medicion del autor usa cuatro nodos 4x GB200 en un unico dominio NVLink, con paralelismo de datos y de expertos de 16 vias.
- GPU recomendadas: GB200 (entorno de referencia). No hay datos de despliegue en H100, A100 ni RTX 4090; el borrador por si solo cabria en una RTX 4090 de 24 GB en BF16, pero es inutil sin el verificador.
- Cabe en GPU de consumo solo el borrador aislado; la pareja borrador-verificador no.
- Despliegue: vLLM mediante el fork de Marin, release `marin-vllm-gpu-20261212-ea031fb0a6d6` o posterior compatible, que incorpora DSpark y los cambios de verificador de marin-community/vllm#140 (sin ellos el borrador falla durante la captura de CUDA graph). No hay soporte documentado en llama.cpp, Ollama ni TGI.
- Rendimiento medido: 2.804 tokens de salida/s frente a 1.218 sin borrador (2,30x), con 8 tokens propuestos y concurrencia 32.
- Configuracion de referencia: `--tensor-parallel-size 1 --data-parallel-size 16 --enable-expert-parallel --speculative-config '{"method": "dspark", "model": "atutej/Marin-Mochi-SFT-DSpark-Drafter", "num_speculative_tokens": 8, "draft_sample_method": "probabilistic", "rejection_sample_method": "standard"}'`. Para la rama `50b-step18750`, anadir `"revision": "50b-step18750"` a la configuracion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marin-Mochi-SFT-DSpark-Drafter (`main`) | ~2,64B, 5 capas | Limite marcado por Mochi; entrenado hasta 32K | Aceptacion 3,40 y 2,30x con 8 propuestas; 2,94 y 2,11x con 4 | openmdw-1.1 | Hugging Face, ramas `main` y `50b-step18750` |
| Marin-Mochi-SFT-DSpark-Drafter (`50b-step18750`) | ~2,64B, 5 capas | Igual | Aceptacion 3,48 y 2,30x con 8 propuestas; 2,97 y 2,18x con 4 | openmdw-1.1 | Hugging Face, rama `50b-step18750` |
| Borrador Mochi de una capa (marin-community/marin#12000) | No disponible | No disponible | Aceptacion 1,52 y 1,10x con 4 propuestas | No disponible | Referenciado en el issue de marin |
| Otros borradores DSpark publicos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no se ha probado ni evaluado adecuadamente y que no es necesariamente seguro; uso en produccion bajo riesgo propio.
- Solo funciona con el checkpoint `sft-fullab-v2-step-400407` de `open-athena/Marin-Mochi-535B-A23B`: lee sus estados ocultos y usa sus embeddings. No se ha probado con otros checkpoints de Mochi.
- Dependencia de un fork especifico de vLLM (release `marin-vllm-gpu-20261212-ea031fb0a6d6` o posterior) y del metodo `dspark`; con versiones sin el soporte de DSpark y los cambios de verificador, el modelo cae en la captura de CUDA graph.
- No soporta cuantizacion publicada; un despliegue cuantizado del borrador no esta validado.
- La rama `50b-step18750` se detuvo por estancamiento de la aceptacion; la ganancia frente a `main` solo existen con 4 tokens propuestos.
- Las categorias con menor aceptacion son Writing (2,36) y Roleplay (2,33), donde la aceleracion sera menor.
- Aunque la distribucion de salida es la de Mochi, la latencia y el throughput dependen de la tasa de aceptacion; cambios de distribucion en el trafico pueden degradar la aceleracion.
- Licencia openmdw-1.1: revisar sus terminos concretos antes de uso comercial.
- Idiomas soportados y sesgos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/atutej/Marin-Mochi-SFT-DSpark-Drafter
- Modelo verificado (base): https://huggingface.co/open-athena/Marin-Mochi-535B-A23B/tree/sft-fullab-v2-step-400407
- Paper DSpark: https://arxiv.org/abs/2607.05147
- Blog del autor sobre la receta de entrenamiento: https://atutej.github.io/blog/closer-look-speculative-decoding.html
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- Pull request de verificador en vLLM: https://github.com/marin-community/vllm/pull/140
- Speculators (libreria de soporte): https://github.com/vllm-project/speculators
- Repositorio Speculators usado en entrenamiento (commit eeb5560): https://github.com/atutej/speculators/tree/eeb5560d14f1ab8f03d27c157b4bd06bb50a38cb
- Issue del borrador anterior de una capa: https://github.com/marin-community/marin/issues/12000
