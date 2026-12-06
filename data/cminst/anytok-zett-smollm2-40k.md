# cminst/anytok-zett-smollm2-40k

## Resumen

`anytok-zett-smollm2-40k` es un checkpoint de continuacion del entrenamiento del modelo ZeTT-sampler basado en SmolLM2, publicado por el usuario `cminst` en Hugging Face. El modelo parte del checkpoint `qingy2024/anytok-zett-smollm2-20k` (revision `5e013c9`) y extiende el entrenamiento desde 20.000 hasta 40.000 actualizaciones del optimizador, ejecutado sobre una unica GPU H200 por ejecucion. Se trata, por tanto, de un artefacto de investigacion mas que de un modelo listo para produccion.

La propuesta tecnica es poco convencional: en lugar de un tokenizador fijo durante todo el entrenamiento, el protocolo ZeTT regenera un tokenizador Unigram de 32.768 tokens en cada actualizacion mediante un muestreador en Rust, manteniendo una cabeza de salida canonica fija y un conjunto de tokens de salida tambien canonico. Esto convierte al modelo en un banco de pruebas para estudiar la robustez del lenguaje frente a tokenizaciones cambiantes, un area de investigacion activa en eficiencia de tokenizacion y adaptacion de vocabulario.

La relevancia actual es limitada fuera de ese nicho: no hay model card con especificaciones de inferencia, no se declaran idiomas ni licencia, y el repositorio se centra en la reproducibilidad del entrenamiento (manifiestos SHA-256, estados del optimizador, reanudacion verificada) mas que en el uso downstream. Cualquier evaluacion practica debe hacerse con cautela y verificando los artefactos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2) con hiperred de entrada y muestreador de tokenizador ZeTT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el protocolo limita a 128 posiciones totales por actualizacion durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos del LM y de la hiperred en checkpoints por paso (`checkpoints/step-NNNNNN/`); formato concreto de fichero no disponible; `optimizer.pt` y `state.pt` para reanudacion |

## Arquitectura y entrenamiento

El modelo se apoya en SmolLM2 como arquitectura base (transformer decoder-only) y anade una hiperred de entrada y un muestreador de tokenizador implementado en Rust. La innovacion central es el protocolo ZeTT: en cada actualizacion del optimizador se genera un tokenizador Unigram nuevo de 32.768 tokens, de modo que el modelo aprende a operar bajo distribuciones de tokens variables. Para estabilizar el aprendizaje se fija una cabeza de salida canonica y un conjunto de tokens de salida canonicos, y se mantiene una cola de muestreo rotatoria.

Los detalles de entrenamiento estan bien documentados en la model card: batch de 128, microbatch de 32, como maximo 128 posiciones totales por actualizacion, y continuacion del schedule de learning rate original de 190.000 pasos sin reinicio ni reescalado. El entrenamiento se reanuda desde el checkpoint de 20.000 pasos conservando pesos, estado de AdamW, estados aleatorios, cola del muestreador y posicion en el corpus. Cada 500 pasos se guardan pesos del LM y de la hiperred; en multiplos de 2.000 y en el checkpoint final de 40.000 se anaden `optimizer.pt` y `state.pt`. Cada carpeta incluye un manifiesto SHA-256 y el repositorio mantiene `latest_restart.json` y `metadata/` con la configuracion y las especificaciones de evaluacion de sanidad. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva heredada de la arquitectura SmolLM2, sujeta al protocolo de tokenizacion ZeTT.
- Adaptacion a tokenizadores regenerados: el modelo esta entrenado para operar con vocabularios Unigram de 32.768 tokens distintos en cada actualizacion.
- Evaluacion de sanidad con dos tokenizadores de referencia cada 500 actualizaciones y en los extremos de segmento.
- Reanudacion determinista del entrenamiento con estados completos (optimizador, estados aleatorios, cola del muestreador, posicion del corpus).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre tokenizacion dinamica: usar el checkpoint para reproducir y extender experimentos sobre robustez frente a tokenizadores cambiantes, comparando el comportamiento a 20.000 y 40.000 pasos con el mismo protocolo.
- Reproduccion de entrenamiento a gran escala: el repositorio incluye manifiestos SHA-256, `latest_restart.json` y estados completos, lo que permite reanudar el entrenamiento en un H200 y verificar la integridad de cada artefacto.
- Estudio de schedules de learning rate largos: el schedule original de 190.000 pasos se continua sin reinicio, lo que sirve para analizar la evolucion de la perdida mas alla del punto medio del entrenamiento.
- Benchmarking de muestreadores de tokenizadores: comparar el muestreador ZeTT en Rust con alternativas (por ejemplo, tokenizadores SentencePiece estaticos) midiendo el impacto en la calidad del modelo.
- Base para experimentos de adaptacion de vocabulario: partir de este checkpoint para probar tecnicas de destilacion o alineacion de vocabularios en modelos pequenos tipo SmolLM2.
- Docencia y divulgacion: ilustrar en un curso o articulo como se estructura un pipeline de entrenamiento reproducible con checkpoints verificados y evaluaciones de sanidad periodicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona evaluaciones de sanidad con dos tokenizadores de referencia cada 500 actualizaciones, sin cifras publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se declaran parametros totales ni cuantizaciones).
- GPU de entrenamiento: una H200 por ejecucion, segun la model card.
- GPU recomendadas para inferencia: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el repositorio esta orientado a entrenamiento (scripts `modal_zett_40k.py`, `run_modal_zett_40k.py`, `zett_40k_protocol.py` y `runtime/zett_20k/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| anytok-zett-smollm2-40k | no disponible | no disponible | no disponible | Hugging Face (`cminst/anytok-zett-smollm2-40k`) |
| anytok-zett-smollm2-20k | no disponible | no disponible | no disponible | Hugging Face (`qingy2024/anytok-zett-smollm2-20k`) |
| SmolLM2 (base) | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face (familia SmolLM2 de Hugging Face) |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados a partir de la informacion disponible; se indica como no disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: no hay model card de inferencia, pipeline declarado ni ejemplos de uso downstream.
- Licencia no declarada: no puede asumirse uso comercial sin verificacion explicita por parte del autor.
- Idiomas no declarados: no hay garantia de cobertura multilingue.
- Contexto de entrenamiento limitado a 128 posiciones totales por actualizacion, lo que no implica una ventana de contexto de inferencia equivalente ni documentada.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Dependencia del protocolo ZeTT: el comportamiento del modelo esta ligado a la regeneracion de tokenizadores; usar un tokenizador distinto al previsto puede degradar la calidad.
- Trazabilidad: el autor declara verificacion por checksum de corpus y entradas de evaluacion, pero la validacion externa requiere reproducir los manifiestos SHA-256.
- Fecha de creacion en el repositorio (2026-12-06) y ausencia de descargas o likes: sin evidencia de adopcion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cminst/anytok-zett-smollm2-40k
- Checkpoint de partida (20k): https://huggingface.co/qingy2024/anytok-zett-smollm2-20k/tree/5e013c986edbc5bafafc14dbbdccd89d3ca2c053/checkpoints/step-020000
- Repositorio AnyTok (scripts de entrenamiento): `scripts/modal_zett_40k.py`, `scripts/run_modal_zett_40k.py`, `scripts/zett_40k_protocol.py`, `runtime/zett_20k/` (sin URL publica en la informacion disponible)
- Papers, blogs, demos y repos adicionales: no disponibles en la informacion proporcionada.
