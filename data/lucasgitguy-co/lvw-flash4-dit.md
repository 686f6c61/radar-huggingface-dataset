# Lucasgitguy-co/LvW-Flash4-DiT

## Resumen

LvW-Flash4-DiT es un derivado destilado del modelo ACE Music v1 Flash, un sistema de generación de música a partir de texto desarrollado por ACE Music. Lo publica el usuario independiente Lucasgitguy-co y consiste en un fine-tuning mediante LoRA del backbone DiT (Diffusion Transformer) del modelo base, con el objetivo de reducir el coste de inferencia. En lugar de las 16 pasadas del solver AB3 original (17 evaluaciones del DiT por ventana), este modelo genera cada ventana de 30,72 segundos en 4 pasos de Euler, lo que reduce el tiempo de renderizado aproximadamente a la cuarta parte.

El modelo se entrenó íntegramente en un MacBook Air M4 con 16 GB de memoria unificada, lo que lo convierte en un ejemplo de destilación de pocos pasos asequible para hardware de consumo. El repositorio incluye el DiT fusionado en bfloat16 (sustituto directo de la carpeta `dit` del modelo original) y el adaptador LoRA por separado (rango 32, float32). El decodificador de audio y el modelo de lenguaje del sistema original no se modifican y deben obtenerse del repositorio de ACE Music.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de destilación de solvers de difusión aplicada a generación musical; por otro, ilustra las limitaciones de este tipo de derivados, que dependen de una licencia comunitaria específica y de un ecosistema de software poco extendido. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación figura como 2026-12-14.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 24 capas con proyección GDN; destilado de pocos pasos sobre ACE Music v1 Flash |
| Parametros totales | No disponible (el adaptador LoRA tiene 31 M de parámetros; el backbone completo no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (renderiza ventanas de 30,72 s; una canción completa de 52 s se procesa por streaming) |
| Tipos de cuantizacion | Pesos publicados en bfloat16 (DiT fusionado) y float32 (adaptador LoRA); el modelo base usa un LM de 4 bits en MLX |
| Idiomas soportados | No disponible (la generación es musical; las letras y prompts dependen del modelo base) |
| Licencia | ace-music-v1-flash-community-license (Model Derivative bajo el acuerdo comunitario de ACE Music v1 Flash) |
| Formato de pesos | safetensors (carpeta `dit/` fusionada en bfloat16 y `adapter.safetensors` en float32) |

## Arquitectura y entrenamiento

El modelo es un DiT de 24 capas que actúa como backbone de difusión dentro del pipeline de ACE Music v1 Flash. La innovación principal es la destilación del solver: el profesor es el solver AB3 con 16 intervalos (17 evaluaciones), y el estudiante aprende a reproducir la velocidad media del profesor en los nodos de una rejilla de 4 pasos de Euler, que coinciden exactamente con cada cuarto nodo de la rejilla del profesor. En cada nodo el estudiante ve el estado del profesor y aprende la velocidad media hacia el siguiente nodo, de modo que con 4 evaluaciones aproxima el resultado de 17.

El entrenamiento se realizó con LoRA de rango 32 sobre todas las capas lineales del backbone (31 M de parámetros), excepto la proyección de entrada GDN de las capas 18 a 23, que el refinador lee directamente. Los codificadores de texto, embeddings y cabezas no se modifican. Los datos del profesor consisten en 70 canciones de 52 s de los ejemplos integrados (ninguno de los 8 prompts de validación), escritas por el modelo de lenguaje MLX de 4 bits y renderizadas por el pipeline de streaming original; cada ventana se renderizó dos veces con ruido distinto, totalizando 418 ventanas. El entrenamiento fue de 1000 pasos con batch 1, AdamW, learning rate 1e-4 con warm-up y decaimiento coseno, autocast en bfloat16 con gradient checkpointing, en PyTorch sobre MPS: 6,8 GB de memoria, unos 8,5 s por paso y 2,5 horas en total. La generación de los datos del profesor requirió 5,5 horas.

## Capacidades

- Generación de música a partir de texto (text-to-audio) y de letras, dentro del pipeline de ACE Music v1 Flash.
- Renderizado de ventanas de 30,72 s en 4 pasos de Euler en lugar de 16, con una calidad espectral cercana al profesor (3,13 dB de distancia espectral media).
- Generación de canciones completas mediante streaming: una canción de 52 s se renderiza en 1 min 42 s frente a unos 3 min del profesor.
- Sustitución directa del DiT original: la carpeta `dit/` fusionada reemplaza la del modelo base sin cambios en el decodificador de audio ni en el modelo de lenguaje.
- Soporte de adaptador LoRA separado para cargarlo en tiempo de carga mediante el hook del repositorio de código.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; el modelo es exclusivamente generativo de audio musical.

## Casos de uso

- Generación musical interactiva: el modelo permite iterar sobre prompts y letras con un tiempo de renderizado de unos 7,2 s por ventana de 30,72 s en un MacBook Air M4, lo que hace viable probar variaciones en un flujo de trabajo de escritorio sin GPU dedicada.
- Creación de maquetas en hardware de consumo: al caber el entrenamiento y la inferencia en 16 GB de memoria unificada, sirve para producir borradores de canciones de 52 s en portátiles Apple Silicon, sin necesidad de clústeres.
- Prototipado de pipelines de generación musical: al ser un sustituto directo de la carpeta `dit` del modelo base, se puede integrar en el pipeline de streaming de ACE Music para reducir el coste por canción en pruebas de concepto.
- Investigación sobre destilación de solvers: el repositorio incluye `gate.json`, `bench.json` y `train.jsonl`, además del código Apache-2.0 en GitHub, lo que lo convierte en un caso reproducible para estudiar la destilación de difusión de pocos pasos en audio.
- Evaluación comparativa de calidad frente al profesor: los archivos de `samples/` permiten escuchar la misma canción generada con el profesor (17 pasadas) y con este modelo (4 pasos) para decidir si la pérdida de calidad es aceptable en un contexto creativo.
- Generación de fragmentos cortos y colas: el modelo está evaluado también en ventanas de continuación y colas cortas, por lo que puede emplearse para extender o rematar canciones generadas previamente, aunque con mayor distancia espectral (3,32 dB frente a 2,75 dB en primeras ventanas).

## Benchmarks y rendimiento

Resultados sobre 24 ventanas de validación de 8 canciones con prompts no vistos en entrenamiento. Todas las configuraciones renderizan los mismos tokens, letras y ruido. Las distancias se miden respecto al profesor AB3 de 17 pasadas; la distancia espectral es una log-spectral distance multirresolución del audio decodificado, en dB. Tiempos medidos con el DiT en MLX sobre un MacBook Air M4 (16 GB) para una ventana de 768 frames.

| DiT | Pasadas | Error latente | Distancia espectral | Segundos por ventana |
|---|---:|---:|---:|---:|
| AB3 original, 16 intervalos (profesor) | 17 | 0 | 0 | 28,6 |
| AB3 original, 7 intervalos | 8 | 0,079 | 2,48 dB | 14,5 |
| Euler original, 4 pasos | 4 | 0,220 | 4,49 dB | 7,1 |
| LvW-Flash4, 4 pasos | 4 | 0,134 | 3,13 dB | 7,2 |

El criterio de aceptación se fijó antes del entrenamiento: el estudiante debía estar al menos un 20 % más cerca del profesor que el Euler de 4 pasos en distancia espectral, y más cerca en error latente. El resultado es un 30 % más cercano, por lo que superó el criterio. No obstante, queda por detrás de las 8 pasadas del modelo original. Las ventanas de continuación son peores que las primeras ventanas (3,32 dB frente a 2,75 dB).

Canción completa de 52 s por el pipeline de streaming (prompt de validación 006, misma semilla, mismos tokens musicales): 3,47 dB de distancia respecto a la canción del profesor, cuando dos canciones no relacionadas están a 12,6 dB. El tiempo fue de 1 min 42 s frente a unos 3 min.

Resultados adicionales en PyTorch sobre Metal (PyTorch 2.15 en MPS, una ventana de validación de 768 frames, mediana de 2 ejecuciones tras un calentamiento):

| DiT | Variante | Pasadas | Segundos | Cambio latente frente a bfloat16 |
|---|---|---:|---:|---:|
| AB3 original | eager bfloat16 | 16 | 31,7 | |
| AB3 original | eager float16 | 16 | 32,2 | 1,2 % |
| LvW-Flash4 | eager bfloat16 | 4 | 8,0 | |
| LvW-Flash4 | eager float16 | 4 | 7,9 | 0,7 % |

`torch.compile` no funciona en MPS en este caso: TorchInductor genera un kernel Metal que falla al compilar (`InductorError: SyntaxError`) en ambos modelos. float16 no es más rápido que bfloat16 en esta GPU. En Apple Silicon la ganancia proviene exclusivamente del menor número de pasadas. En NVIDIA, el modelo original ya compila el DiT con TorchInductor cuando se activa `ACEMUSIC_COMPILE=1`, y el menor número de pasadas también aplica allí; el autor no dispone de GPU NVIDIA, por lo que no se han probado TensorRT ni FP8.

## Requisitos de hardware

- Entrenamiento: MacBook Air M4 con 16 GB de memoria unificada, 6,8 GB de uso, unos 8,5 s por paso y 2,5 horas para 1000 pasos.
- Inferencia en Apple Silicon: el DiT en MLX renderiza una ventana de 768 frames en 7,2 s con 4 pasos; en PyTorch sobre MPS, 8,0 s en bfloat16 y 7,9 s en float16.
- El modelo base completo (modelo de lenguaje de 4 bits, decodificador de audio y DiT) debe ejecutarse junto con este DiT; no se especifican los requisitos totales de memoria del pipeline completo, por lo que no están disponibles.
- GPU recomendadas: no disponible. El autor solo ha probado Apple Silicon (M4); no ha probado NVIDIA, TensorRT ni FP8.
- Cabe en GPU de consumo: sí, al menos en un MacBook Air M4 de 16 GB; no hay datos para GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: pipeline de ACE Music v1 Flash (backend MLX y backend PyTorch), API HTTP con `"sampler": "euler", "steps": 4`, y línea de comandos de Python con el hook del repositorio (`AFT_STEPS=4 AFT_SAMPLER=euler`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión de audio.
- Latencia y throughput: 7,1-7,2 s por ventana de 30,72 s en MLX sobre M4 (frente a 28,6 s del profesor); 1 min 42 s por canción de 52 s en streaming (frente a unos 3 min).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Pasadas | Distancia espectral | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LvW-Flash4-DiT | LoRA de 31 M sobre backbone DiT de 24 capas | Ventana de 30,72 s; canción por streaming | 4 (Euler) | 3,13 dB | ace-music-v1-flash-community-license | Hugging Face, 0 descargas |
| ACE Music v1 Flash (AB3, 16 intervalos) | Backbone DiT de 24 capas | Ventana de 30,72 s; canción por streaming | 17 (AB3) | 0 dB (referencia) | ace-music-v1-flash-community-license | Hugging Face (modelo base) |
| ACE Music v1 Flash (AB3, 7 intervalos) | Backbone DiT de 24 capas | Ventana de 30,72 s; canción por streaming | 8 (AB3) | 2,48 dB | ace-music-v1-flash-community-license | Hugging Face (modelo base) |
| ACE Music v1 Flash (Euler, 4 pasos) | Backbone DiT de 24 capas | Ventana de 30,72 s; canción por streaming | 4 (Euler) | 4,49 dB | ace-music-v1-flash-community-license | Hugging Face (modelo base) |

No se dispone de datos de otros sistemas de generación musical comparables en la información proporcionada.

## Limitaciones y advertencias

- Calidad inferior al profesor: 3,13 dB de distancia espectral frente a 0 dB del AB3 de 16 intervalos, y peor que las 8 pasadas del original (2,48 dB). No es un sustituto equivalente en calidad.
- Peor rendimiento en ventanas de continuación (3,32 dB) que en primeras ventanas (2,75 dB), lo que afecta a la generación de canciones largas por streaming.
- Dependencia del ecosistema ACE Music: el DiT es solo una parte del pipeline; el decodificador de audio y el modelo de lenguaje deben obtenerse del repositorio original y no se modifican.
- Licencia restrictiva: es un Model Derivative bajo la ACE Music v1 Flash Community License Agreement, con obligaciones de atribución y términos comerciales propios; el uso comercial está sujeto a dicha licencia y el modelo no está afiliado ni respaldado por ACE Music ni por TimeDomain, Inc.
- El hook del repositorio de código solo lo lee el backend MLX; el backend PyTorch requiere la carpeta `dit/` fusionada.
- `torch.compile` no funciona en MPS con este pipeline (fallo de compilación del kernel Metal de TorchInductor), lo que limita optimizaciones en Apple Silicon.
- No se han probado NVIDIA, TensorRT ni FP8; el rendimiento en esas plataformas es desconocido.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible; al ser un modelo generativo de audio, la calidad y adecuación de letras y estilos depende del modelo base y de los prompts.
- Idiomas soportados: no disponible.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-14), sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Flash4-DiT
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de código, entrenamiento y evaluación (Apache-2.0): https://github.com/Gitguy268/lvw-flash4
- Guía de instalación de ACE Music v1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio de ACE Music: https://acemusic.ai
- Muestras de audio (profesor y estudiante): https://huggingface.co/Lucasgitguy-co/LvW-Flash4-DiT/tree/main/samples
- Licencia: https://huggingface.co/Lucasgitguy-co/LvW-Flash4-DiT/blob/main/LICENSE
