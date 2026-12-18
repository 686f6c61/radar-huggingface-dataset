# Dongkkka/2026_BGF_GR00T_Final

## Resumen

2026_BGF_GR00T_Final es un checkpoint de política robótica (policy) afinado sobre el modelo base NVIDIA GR00T-N1.7-3B, publicado por el usuario Dongkkka en Hugging Face. Se trata de un fine-tuning orientado a una tarea concreta: el control de un robot SH5 mediante una cámara de cabeza (head-camera) para seis tareas identificadas como 905, 943, 1059, 1060, 1071 y 1072. El modelo está pensado para ser ejecutado dentro del stack Isaac-GR00T-robotis con soporte para entrada táctil bilateral y pérdida auxiliar TTG (time-to-go).

El checkpoint corresponde al paso 12.000 de entrenamiento y se publica como versión final y mejor checkpoint, con fecha de finalización el 18 de diciembre de 2026 (KST). El repositorio ocupa 25,5 GB e incluye no solo los pesos en formato safetensors, sino también el estado del optimizador, del scheduler y del RNG para poder reanudar el entrenamiento, además de un manifiesto SHA-256 de todos los ficheros.

Su relevancia es limitada fuera de su contexto: es un artefacto de investigación muy especializado, con métricas únicamente offline (loss compuesto de 0,0104, loss de acción de 0,0086 y loss TTG de 0,0184) y sin validación en rollout real sobre robot. No dispone de descargas ni likes en el momento de la consulta y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en el modelo base NVIDIA GR00T-N1.7-3B (VLM congelado de seis tareas con MaskKL, 1000 actualizaciones); detalles internos de la arquitectura del VLM no disponibles |
| Parametros totales | No disponible (el nombre del modelo base sugiere ~3B, pero el repo no lo confirma explícitamente) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 25,5 GB, incluye optimizador, scheduler y estado RNG) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo base de robótica de NVIDIA, y se afina como política de seis tareas para un robot SH5 con cámara de cabeza. La model card indica que se utiliza un VLM congelado con MaskKL (1000 actualizaciones) y que la política recibe imagen de cabeza y entrada táctil bilateral, produciendo 54 objetivos absolutos de articulaciones en radianes con un horizonte de acción de 40 frames. Se añade una pérdida auxiliar TTG (time-to-go).

El entrenamiento usó batch 128, learning rate 2e-4, 1000 pasos de warmup, decaimiento coseno y semilla 42, sobre 479 episodios de entrenamiento y 54 de validación del dataset Dongkkka/2026_BGF_Final (revisión c2cf23e482185dd90a1e12ff996acad7f5530c04). No se especifica el número de tokens ni la composición detallada del dataset, ni si hubo RLHF/DPO (en robótica no aplica del mismo modo). Las métricas publicadas son exclusivamente offline: loss compuesto held-out 0,0104340242, loss de acción 0,0085918112 y loss TTG 0,0184221304. El autor advierte explícitamente de que el rendimiento en rollout real sobre robot no ha sido establecido.

## Capacidades

- Control robótico de seis tareas concretas (IDs 905, 943, 1059, 1060, 1071 y 1072) sobre un robot SH5.
- Política de imitación con cámara de cabeza como entrada visual.
- Entrada táctil bilateral (bilateral tactile input).
- Salida de 54 objetivos absolutos de articulaciones en radianes.
- Horizonte de acción de 40 frames.
- Pérdida auxiliar TTG (time-to-go) para estimación de tiempo restante de tarea.
- Reanudación de entrenamiento: el checkpoint incluye estado de optimizador, scheduler y RNG.
- Verificación de integridad mediante manifiesto SHA-256 de todos los ficheros.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por imitación robótica: el checkpoint sirve como punto de partida reproducible para experimentos sobre el robot SH5 en las seis tareas entrenadas, con métricas offline comparables y semilla fija.
- Reanudación de entrenamiento: al incluir optimizador, scheduler y RNG, permite continuar el fine-tuning desde el paso 12.000 sin reiniciar el ciclo de entrenamiento.
- Evaluación de políticas con entrada táctil: útil para estudiar cómo la fusión de cámara de cabeza y sensores táctiles bilaterales afecta al control de articulaciones en tareas de manipulación.
- Benchmark interno de referencia: sus losses offline (acción 0,0086, TTG 0,0184) permiten comparar variantes de fine-tuning del mismo modelo base bajo el mismo protocolo.
- Integración en pipelines de simulación Isaac-GR00T-robotis: el modelo está pensado para ejecutarse con la implementación correspondiente con soporte táctil y TTG, lo que facilita pruebas en simulación antes de cualquier despliegue físico.
- Estudio de horizonte de acción y TTG: la configuración de 40 frames y la pérdida auxiliar TTG lo hacen adecuado para investigar predicción de tiempo restante en tareas de manipulación de duración variable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas son losses offline del autor:

| Metrica | Valor |
|---|---|
| Held-out composite loss | 0,0104340242 |
| Action loss | 0,0085918112 |
| TTG loss | 0,0184221304 |

El autor indica que estas métricas son offline y que el rendimiento en rollout real sobre robot no ha sido establecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 25,5 GB, pero incluye estado de entrenamiento (optimizador, scheduler, RNG), por lo que el tamaño de los pesos de inferencia es menor y no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica usar la implementación Isaac-GR00T-robotis correspondiente con soporte táctil y TTG. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia es el modelo base NVIDIA GR00T-N1.7-3B, del que este checkpoint es un fine-tuning; no se han encontrado otros checkpoints de política SH5 comparables en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2026_BGF_GR00T_Final | No disponible (~3B segun nombre del base) | No disponible | Solo losses offline | No disponible | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B (base) | ~3B segun nombre | No disponible | No disponible | No disponible | Modelo base referenciado |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado con 479 episodios de un dataset propio, el comportamiento fuera de la distribución de esas demostraciones es incierto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización pobre a tareas o condiciones no vistas en los 54 episodios de validación.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural según la información disponible.
- Restricciones de licencia: la licencia no está declarada en el repositorio, lo que impide conocer si el uso comercial está permitido. Debe consultarse la licencia del modelo base NVIDIA GR00T-N1.7-3B antes de cualquier uso.
- El rendimiento en rollout real sobre robot no ha sido establecido; las métricas publicadas son exclusivamente offline.
- Requiere la implementación Isaac-GR00T-robotis con soporte táctil y TTG, además de los ficheros processor_config.json, embodiment_id.json y statistics.json para cargar el checkpoint-12000 correctamente.
- El repositorio incluye estado de entrenamiento (optimizador, scheduler, RNG), lo que infla el tamaño a 25,5 GB; no es un artefacto optimizado para despliegue en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de funcionamiento.
- Está restringido a seis tareas concretas (905, 943, 1059, 1060, 1071, 1072) y a un robot SH5 concreto; no es un modelo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/2026_BGF_GR00T_Final
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset: https://huggingface.co/datasets/Dongkkka/2026_BGF_Final
- Resultado de búsqueda web no relevante (código legal francés, Legifrance): https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042777224/
