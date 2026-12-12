# arpanpathak/staleynet-checkpoints

## Resumen

StaleyNET es un generador de musica condicionado por texto desarrollado por Arpan Pathak. A diferencia de la mayoria de modelos de generacion musical, que parten de pesos preentrenados o de arquitecturas consolidadas, StaleyNET se entrena desde inicializacion aleatoria y todo el stack (transformer, cuantizador vectorial residual, vocoder Griffin-Lim y kernels de GPU) esta implementado en Rust sobre GPUs NVIDIA de borde. El repositorio de Hugging Face recoge los checkpoints de nueve ejecuciones de entrenamiento distintas.

El modelo es deliberadamente pequeno: las ejecuciones de texto puro tienen 7.099.904 parametros y las condicionadas por letra 7.165.440, con un transformer de anchura 256, 8 cabezas y 6 capas sobre un contexto de 768 posiciones. La ejecucion `pq-large`, aun en entrenamiento, escala a 42.858.496 parametros con anchura 512, 8 capas y contexto 1152, y emplea un tokenizador de grupos de banda con 16 codebooks.

La relevancia del proyecto es mas experimental y educativa que de produccion: demuestra que es viable entrenar un pipeline completo de text-to-music en Rust sobre hardware de borde (Jetson AGX Thor, 128 GB), publicando metricas cada dos horas, el paper, un libro en mdBook y la crate `staleynet-audio`. Los datos de entrenamiento son el Song Describer Dataset y JamendoLyrics MultiLang, lo que limita el alcance a descripciones en ingles y a un catalogo musical acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con tokenizacion RVQ de audio (4 codebooks residuales de 1024 entradas); vocoder Griffin-Lim |
| Parametros totales | 7.099.904 (texto puro); 7.165.440 (con letra); 42.858.496 (`pq-large`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 posiciones (`pq-large`: 1152) |
| Tipos de cuantizacion | no disponible (pesos publicados en `f32` little-endian) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY-SA 4.0, sujeta a los terminos de los datasets de origen |
| Formato de pesos | `tensors.bin` (little-endian `f32`) + `model.json`; no hay safetensors ni GGUF |

Otros datos tecnicos: anchura 256, 8 cabezas, 6 capas (`pq-large`: anchura 512, 8 capas); features de audio de 128 bandas mel a 24 kHz, FFT 1024, hop 256; 9 ejecuciones con checkpoint; tamano del repositorio 28,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de escala reducida que predice tokens de audio discretos. El audio se representa mediante un cuantizador vectorial residual (RVQ) de 4 codebooks de 1024 entradas cada uno; en `pq-large` el tokenizador cambia a grupos de banda, dividiendo las 128 bandas mel en 4 grupos cuantizados con 4 niveles residuales, lo que da 16 codebooks de 1024 entradas. La sintesis final la realiza un vocoder Griffin-Lim implementado en el propio proyecto. Tanto el transformer como el RVQ, el vocoder y los kernels CUDA (via `cuda-oxide`) estan escritos en Rust, lo que constituye la innovacion tecnica principal: un stack de generacion musical completo sin dependencias de frameworks de Python.

El entrenamiento parte de inicializacion aleatoria y usa el Song Describer Dataset y JamendoLyrics MultiLang. Las ejecuciones se organizan por proposito: `thor-base` (modelo base, 667 pistas), `smoke` (prueba de pipeline), `overfit-one-take` (memorizacion de una sola toma), `vocal-scratch` y `vocal-finetune` (281 pistas filtradas por voz), `lyrics-orin`, `lyrics-thor` y `lyrics-thor-long` (condicionadas por letra, 543 pistas de las cuales 73 con letra) y `pq-large` (742 pistas, 75 con letra, en curso). No se documentan fases de RLHF ni DPO; el ajuste es por descenso de gradiente supervisado sobre tokens de audio. Los checkpoints `latest/` incluyen los momentos de AdamW para reanudar el entrenamiento, y `best/` contiene solo pesos seleccionados por validacion.

## Capacidades

- Generacion de musica a partir de prompts de texto en ingles (text-to-music).
- Generacion condicionada por letra en las ejecuciones `lyrics-*` y en `pq-large`.
- Modelado autoregresivo de tokens de audio RVQ con 4 codebooks (16 en `pq-large`).
- Sintesis de audio a 24 kHz mediante vocoder Griffin-Lim integrado.
- Reanudacion de entrenamiento desde checkpoints `latest/` con estado del optimizador.
- Publicacion automatica de metricas de entrenamiento (perdida de entrenamiento y validacion en nats por codigo, throughput en posiciones por segundo).
- Evaluacion pareada de letras (alineadas, eliminadas y desalineadas) en `evaluations/<run>/`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en generacion musical simbolica: el modelo sirve como banco de pruebas reproducible para estudiar el efecto del tamano de codebook, el tokenizador y el condicionamiento por letra, ya que se publican las curvas de perdida por codebook y las configuraciones canonicas.
- Docencia y aprendizaje de pipelines de audio: la crate `staleynet-audio` expone cada etapa (tokenizacion RVQ, transformer, Griffin-Lim) con ejemplos ejecutables, lo que permite construir un text-to-music desde cero paso a paso.
- Prototipado de musica de fondo para clips cortos: con contexto de 768 posiciones y 24 kHz, el modelo puede generar fragmentos breves a partir de descripciones en ingles para maquetas y pruebas de concepto, no para produccion final.
- Experimentos de despliegue en hardware de borde: al entrenarse en una Jetson AGX Thor y usar kernels CUDA en Rust, es adecuado para medir latencia y throughput de inferencia en GPUs de bajo consumo.
- Generacion condicionada por letra: las ejecuciones `lyrics-thor-long` (20.000 pasos) permiten explorar la alineacion entre letra y audio, con evaluaciones pareadas publicadas para comparar alineado, eliminado y desalineado.
- Reproduccion de experimentos de ablacion: los nueve checkpoints (`overfit-one-take`, `vocal-scratch`, `vocal-finetune`, etc.) permiten comparar estrategias de entrenamiento sobre el mismo dataset sin reentrenar desde cero.
- Benchmarking de implementaciones en Rust frente a stacks Python: util para comparar throughput y consumo de memoria de kernels propios con `cuda-oxide` frente a soluciones basadas en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de generacion musical. Los unicos datos cuantitativos publicados son de entrenamiento:

| Ejecucion | Parametros | Paso `best` | Paso `latest` | Pistas de entrenamiento |
|---|---:|---:|---:|---:|
| `thor-base` | 7.099.904 | 0 | ninguno | 667 |
| `smoke` | 7.099.904 | 0 | 1.500 | 667 |
| `overfit-one-take` | 7.099.904 | 200 | 200 | 1 |
| `vocal-scratch` | 7.099.904 | 5.500 | 6.000 | 281 |
| `vocal-finetune` | 7.099.904 | 250 | ninguno | 281 |
| `lyrics-orin` | 7.165.440 | 3.750 | 4.000 | 543 (73 con letra) |
| `lyrics-thor` | 7.165.440 | 4.750 | 8.000 | 543 (73 con letra) |
| `lyrics-thor-long` | 7.165.440 | 19.750 | 20.000 | 543 (73 con letra) |
| `pq-large` | 42.858.496 | 7.000 | 7.000 | 742 (75 con letra) |

`pq-large` registra una perdida de validacion de 5,135 nats por token en el paso 7.000, promediada sobre 16 codebooks de un tokenizador distinto, por lo que no es comparable directamente con las ejecuciones de 4 codebooks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,1 M de parametros en `f32` los pesos ocupan aproximadamente 28 MB, y con 42,9 M aproximadamente 171 MB, por lo que el cuello de botella no es la memoria de pesos sino el vocoder Griffin-Lim y el procesamiento de audio.
- GPU recomendadas: el proyecto se entrena y evalua en NVIDIA Jetson AGX Thor (128 GB); tambien se mencionan GPUs de borde NVIDIA en general.
- Cabe en GPU de consumo: si, por el tamano de los pesos cualquier GPU consumer moderna es suficiente en teoria; no se publican requisitos minimos ni pruebas en RTX 4090 u otras.
- Opciones de despliegue: la via oficial es la crate `staleynet-audio` de Rust (crates.io) con kernels CUDA via `cuda-oxide`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; las metricas de throughput en posiciones por segundo corresponden al entrenamiento y se publican en `plots/<run>.png`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. La tabla recoge solo caracteristicas estructurales verificables frente a alternativas conocidas de la misma categoria (text-to-music), marcando como no disponible lo que no se puede confirmar.

| Modelo | Parametros | Contexto | Licencia | Formato de pesos |
|---|---|---|---|---|
| StaleyNET (`thor-base`) | 7,1 M | 768 | CC BY-SA 4.0 | `tensors.bin` f32 |
| StaleyNET (`pq-large`) | 42,9 M | 1152 | CC BY-SA 4.0 | `tensors.bin` f32 |
| MusicGen (Meta) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| AudioLDM (text-to-audio) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No se han publicado resultados de rendimiento comparativos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de escala muy reducida (7,1 M de parametros): la calidad musical esperable es la de un prototipo de investigacion, no la de un generador de produccion.
- Entrenado sobre un catalogo limitado (667 pistas en el modelo base, 742 en `pq-large`), con riesgo alto de sobreajuste y de reproducir material del dataset.
- Solo admite prompts en ingles; no hay soporte multilingue documentado.
- Contexto corto (768 posiciones, 1152 en `pq-large`), lo que limita la duracion de las piezas generadas.
- `pq-large` esta en entrenamiento y sus pesos se reemplazaran; sus metricas no son comparables con las de las ejecuciones de 4 codebooks.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir las obras derivadas bajo la misma licencia y exige atribucion; ademas esta sujeta a los terminos de los datasets de origen (Song Describer Dataset y JamendoLyrics MultiLang), que deben verificarse antes de cualquier uso comercial.
- Los pesos se distribuyen en `f32` sin cuantizaciones publicadas, lo que puede dificultar el despliegue en entornos con herramientas estandar (no hay safetensors ni GGUF).
- Requiere el stack Rust y kernels CUDA del proyecto; no hay integracion con frameworks de inferencia habituales.
- No se documentan evaluaciones perceptuales ni subjetivas de calidad musical; las unicas evaluaciones publicadas son de perdida y de alineacion de letra.
- Riesgo de alucinacion en el sentido de generar audio incoherente con el prompt, dado el tamano del modelo y del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpanpathak/staleynet-checkpoints
- Dataset: https://huggingface.co/datasets/arpanpathak/staleynet-data
- Repositorio de codigo: https://github.com/arpanpathak/staleynet
- Paper (preprint PDF): https://github.com/arpanpathak/staleynet/blob/main/paper/preprint.pdf
- Libro (mdBook): https://github.com/arpanpathak/staleynet/tree/main/book/src
- Release v0.1.2: https://github.com/arpanpathak/staleynet/releases/tag/v0.1.2
- Crate `staleynet-audio` en crates.io: https://crates.io/crates/staleynet-audio
