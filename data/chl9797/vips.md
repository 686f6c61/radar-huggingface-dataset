# chl9797/vips

## Resumen

ViPS (Video-informed Pose Spaces) es un modelo de difusión feed-forward desarrollado por Honglin Chen y colaboradores (University College London, Columbia University y Adobe Research, entre otras instituciones) que transforma una malla 3D auto-riggeada estática en una variedad de poses plausible y editable. El modelo destila priors de movimiento de un modelo de difusión de vídeo preentrenado, de modo que aprende a generar poses verosímiles para personajes con esqueletos arbitrarios sin necesidad de animación manual ni de datos de captura de movimiento específicos por especie.

El checkpoint liberado corresponde a un entrenamiento de 500 000 pasos con un espacio latente de dimensión 128, y se distribuye junto con los conjuntos de test y entrenamiento procesados. Es relevante ahora porque aborda un cuello de botella clásico en pipelines de animación 3D: el rigging automático produce esqueletos válidos pero sin poses naturales, y ViPS cubre ese hueco de forma feed-forward y agnóstica al esqueleto.

La ficha se basa exclusivamente en la model card y los metadatos disponibles; no se han publicado resultados de benchmarks ni especificaciones detalladas de arquitectura más allá de los hiperparámetros del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión feed-forward (destilación de priors de un modelo de difusión de vídeo); detalles de la red no disponibles |
| Parametros totales | No disponible (checkpoint de 9,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de poses 3D, no de texto) |
| Tipos de cuantizacion | No disponible (checkpoint en PyTorch `.pt`) |
| Idiomas soportados | No disponible (modelo multimodal 3D/vídeo, no lingüístico) |
| Licencia | Pesos: MIT; datos procesados: CC BY 4.0 (con condiciones adicionales de SAM License y Flux 2) |
| Formato de pesos | PyTorch (`.pt`), acompañado de `args.json` con hiperparámetros |

## Arquitectura y entrenamiento

ViPS es un modelo de difusión que opera sobre un espacio latente de dimensión 128 y genera poses para mallas auto-riggeadas. La innovación central es la destilación de priors de movimiento desde un modelo de difusión de vídeo preentrenado: en lugar de aprender la distribución de poses directamente desde datos de movimiento escasos, el modelo aprovecha el conocimiento de movimiento que el difusor de vídeo ya ha adquirido. El checkpoint liberado se entrenó durante 500 000 pasos con un tamaño de batch de 32 sobre un conjunto de datos procesado de 1,3 GB.

El conjunto de entrenamiento procesado incluye muestras de pose (un `.npy` por muestra) y condiciones (`cond.npy`), y los conjuntos de test cubren tanto especies vistas durante el entrenamiento (238 personajes de 72 especies) como especies no vistas (132 personajes de 42 especies), lo que permite evaluar la generalización a esqueletos nuevos. Las mallas y características de vértices son salidas de SAM 3D Objects, y las imágenes de referencia se generaron con Flux 2 [dev]. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Generación de poses plausibles para mallas 3D auto-riggeadas de forma feed-forward.
- Edición de poses dentro de una variedad (manifold) aprendida, lo que permite manipular la pose generada.
- Generalización a esqueletos y especies no vistas durante el entrenamiento (evaluable con el conjunto `test_unseen_species`).
- Aprendizaje de priors de movimiento a partir de un modelo de difusión de vídeo, sin captura de movimiento específica.
- Producción de poses condicionadas por la malla y el esqueleto de entrada.
- No soporta tool calling, function calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión 2D ni audio; su dominio es geometría 3D y movimiento.

## Casos de uso

- Animación de personajes auto-riggeados: dado un esqueleto generado automáticamente, ViPS produce una pose inicial natural que sirve como punto de partida para el animador, evitando la pose T o A por defecto.
- Poblar escenas 3D con multitud de personajes: al generar poses plausibles de forma feed-forward, se pueden instanciar cientos de mallas riggeadas con poses variadas sin trabajo manual por personaje.
- Prototipado rápido en pipelines de videojuegos: integración en herramientas de importación de assets para previsualizar personajes con poses verosímiles antes de la fase de animación.
- Generación de datasets sintéticos de pose: el modelo puede producir poses diversas para entrenar o aumentar otros modelos de rigging, animación o reconstrucción.
- Evaluación de rigs automáticos: comparar la plausibilidad de las poses generadas para distintos esqueletos permite detectar rigs defectuosos o esqueletos mal construidos.
- Investigación en destilación de priors de vídeo: ViPS sirve como caso de estudio de cómo transferir conocimiento de un difusor de vídeo a un dominio 3D estructurado.
- Previsualización en herramientas de creación de contenido: generación de poses de referencia para artistas que trabajan con mallas de especies animales diversas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa 9,8 MB, por lo que el modelo en sí es muy ligero, pero el coste real depende del codificador de vídeo y del pipeline de inferencia del repositorio de código.
- GPU recomendadas: no disponible; por el tamaño del checkpoint, es probable que quepa en GPUs de consumo, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado; el checkpoint es pequeño, pero el pipeline completo puede requerir más memoria.
- Opciones de despliegue: inferencia vía el repositorio de código oficial (https://github.com/honglin-c/vips); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (generación de poses para mallas auto-riggeadas mediante difusión) ni sus métricas, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La información pública es escasa: no se detallan arquitectura de red, número de parámetros ni composición del dataset de entrenamiento.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no está cuantificado.
- Riesgo de poses no plausibles o artefactos en esqueletos muy alejados de la distribución de entrenamiento; el conjunto `test_unseen_species` está pensado precisamente para medir esta generalización.
- La licencia de los pesos es MIT, pero los datos procesados están sujetos a CC BY 4.0 y a la SAM License: la redistribución debe incluir una copia de dicha licencia y las publicaciones deben reconocer el uso de SAM 3D.
- Las imágenes de referencia se generaron con Flux 2 [dev], cuya licencia prohíbe usar sus salidas para entrenar un modelo que compita con los modelos FLUX; conviene revisar esta restricción antes de reutilizar los datos.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- El checkpoint requiere el archivo `args.json` junto a él para cargarse correctamente.
- Al ser un trabajo de SIGGRAPH Asia 2026, el ecosistema de herramientas y validación independiente es aún incipiente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/chl9797/vips
- Repositorio de código: https://github.com/honglin-c/vips
- Página del proyecto: https://honglin-c.github.io/vips/
- arXiv: https://arxiv.org/abs/2604.17623
- Dataset crudo: https://huggingface.co/datasets/chl9797/vips-4d-motion
- Visor de datos: https://www.cs.columbia.edu/cg/vips-data/
- Licencia SAM: licenses/SAM_License.txt (incluida en el repositorio)
- Licencia de Flux 2 [dev]: https://bfl.ai/legal/non-commercial-license-terms
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
