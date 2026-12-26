# juyil/PAT-pi05

## Resumen

PAT-pi05 es un conjunto de checkpoints de robótica publicados por el investigador juyil en Hugging Face, que implementan los "executors" de π0.5 dentro del proyecto PAT (Local Physical Agent That Teaches Its Own VLA). El modelo se distribuye en el formato y la librería de openpi, el framework de Physical Intelligence para modelos de visión-lenguaje-acción (VLA) orientados al control de robots.

Se trata de un modelo de robótica (pipeline tag `robotics`) que cubre cuatro entornos de benchmark distintos mediante subcarpetas independientes: `robolab`, `molmospaces`, `libero` y `domino`. La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto, aunque el tamaño del repositorio (43,6 GB) sugiere pesos de gran volumen compatibles con un VLA de varios miles de millones de parámetros.

Su relevancia actual radica en que forma parte de un enfoque de autoaprendizaje: según el título del paper, PAT es un agente físico local que "enseña su propio VLA", un planteamiento que busca reducir la dependencia de datos de demostración externos en el entrenamiento de políticas robóticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en π0.5, según el proyecto PAT; detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | checkpoints de openpi (tamaño del repo: 43,6 GB) |

## Arquitectura y entrenamiento

La model card indica únicamente que los checkpoints son "executors de π0.5" pertenecientes al proyecto PAT, distribuidos como checkpoints de openpi. No se especifican detalles sobre la arquitectura interna (transformer, MoE, módulos de visión, tokenizador de acciones), el número de parámetros, el volumen de tokens o datos de entrenamiento, ni si se emplearon técnicas como RLHF, DPO o aprendizaje por refuerzo específicas.

Según el título del paper asociado, el eje técnico del proyecto es que el agente físico aprende y mejora su propio VLA de forma local. Sin embargo, la información disponible no permite detallar el mecanismo concreto, la composición del dataset ni las innovaciones técnicas empleadas.

## Capacidades

- Control robótico mediante políticas VLA en cuatro entornos de benchmark: RoboLab (RoboVoLo, RoboLab-Vague, RoboLab-120, RoboLab-Long), MolmoSpaces, LIBERO (LIBERO-Plus, LIBERO-MAX) y DOMINO.
- Inferencia en el ecosistema openpi de Physical Intelligence.
- Capacidades de visión-lenguaje-acción heredadas del modelo base π0.5 (no detalladas en la información disponible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en detalle.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Manipulación robótica en RoboLab: los checkpoints de la carpeta `robolab` están entrenados para las tareas RoboVoLo, RoboLab-Vague, RoboLab-120 y RoboLab-Long, por lo que pueden desplegarse directamente como política de control en simulaciones de ese benchmark.
- Evaluación en MolmoSpaces: la carpeta `molmospaces` permite ejecutar tareas del benchmark MolmoSpaces para comparar el rendimiento del executor frente a otras políticas.
- Investigación en manipulación de largo horizonte: los checkpoints de `libero` cubren LIBERO-Plus y LIBERO-MAX, útiles para estudiar generalización en tareas con variaciones de objetos y escenas.
- Benchmark de generalización DOMINO: la carpeta `domino` permite reproducir resultados del benchmark DOMINO.
- Investigación en autoaprendizaje de políticas VLA: el modelo sirve como punto de partida para experimentos del proyecto PAT sobre cómo un agente físico mejora su propia política.
- Integración en pipelines openpi: los checkpoints pueden cargarse con `openpi` para fine-tuning o inferencia dentro de flujos existentes de robótica.
- Comparativas reproducibles: al publicar checkpoints separados por benchmark, facilita la réplica y la comparación entre entornos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card solo enumera los benchmarks asociados a cada carpeta, sin cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle; el tamaño del repositorio (43,6 GB) sugiere requisitos elevados en inferencia con FP16, aunque no se confirma el número de parámetros.
- GPU recomendadas: no disponible; por el volumen de pesos, es probable que requiera GPUs de datacenter (A100, H100) o GPUs de consumo de gama alta, pero no está confirmado.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: openpi (librería declarada); soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAT-pi05 | no disponible | no disponible | Gemma | Hugging Face (juyil/PAT-pi05) |
| π0.5 (openpi) | no disponible | no disponible | no disponible | Repositorio openpi de Physical Intelligence |
| Otras políticas VLA de LIBERO/MolmoSpaces | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa; la comparativa anterior es meramente estructural y se basa en los proyectos citados en la model card.

## Limitaciones y advertencias

- No se publican especificaciones de arquitectura, parámetros ni contexto; el uso en producción exige validar el modelo en el entorno objetivo.
- Licencia Gemma: implica restricciones de uso comercial y un acuerdo de licencia específico; es necesario revisar los términos antes de desplegar en productos.
- Los checkpoints están orientados a entornos de benchmark concretos (RoboLab, MolmoSpaces, LIBERO, DOMINO); su transferencia a otros entornos no está garantizada.
- Riesgo de alucinación: no disponible; en modelos VLA el riesgo se manifiesta como acciones erróneas en la política, no como texto.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma y contexto: no disponible.
- El proyecto y el paper tienen fecha de 2026 y el modelo lleva escasas descargas y likes en Hugging Face; la madurez del ecosistema es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/juyil/PAT-pi05
- Web del proyecto PAT: https://lukelin-web.github.io/pat-website/
- Paper arXiv: https://arxiv.org/abs/2612.04896
- Código del proyecto PAT: https://github.com/LukeLIN-web/PAT
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
