# mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step40

## Resumen

`wfr-klear8b-v12s40-tq38-27b-pstep-step40` es un checkpoint intermedio (paso 40) de un experimento de entrenamiento por refuerzo con plan de formato ("teacher-RL plan-format run") denominado `wfr_klear8b_v12s40_tq38_27b_pstep`, realizado por el usuario mseo4 en "centralia" entre el 12 y el 21 de diciembre de 2026. No es un modelo final publicado como producto, sino una copia de archivo de un checkpoint que, según la model card, no existía en ningún otro sitio.

Los pesos se almacenan en precisión completa (fp32), con 399 tensores distribuidos en 7 shards, y el Hub reporta 8.190.735.360 parámetros totales (aproximadamente 8,2 mil millones). Los metadatos de arquitectura apuntan a la familia Qwen3 como base, aunque la model card no describe explícitamente el procedimiento de entrenamiento por refuerzo, los datos utilizados ni las capacidades resultantes tras el paso 40.

Su relevancia es limitada pero concreta: sirve como evidencia de procedencia y reproducibilidad de un pipeline de RL y como punto de partida para quien quiera inspeccionar el estado intermedio de un run propio. No hay resultados de evaluación publicados, el repositorio no registra descargas ni valoraciones, y el tamaño del repo (32,8 GB) se corresponde con los pesos en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (según etiquetas del Hub); detalles de arquitectura no disponibles |
| Parametros totales | 8.190.735.360 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (399 tensores, 7 shards, fp32) |
| Estado del checkpoint | Paso 40 del run `wfr_klear8b_v12s40_tq38_27b_pstep` (12-21/12/2026) |
| Tamaño del repositorio | 32,8 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de la familia Qwen3 y que se trata del paso 40 de un run de RL con "plan de formato" y rol de profesor ("teacher-RL plan-format"), ejecutado en "centralia" entre el 12 y el 21 de diciembre. No se detalla la arquitectura interna (número de capas, cabezas, tipo de atención, ni si hay capas recurrentes o híbridas), por lo que no se pueden dar cifras concretas más allá de los 8.190.735.360 parámetros y los 399 tensores que reporta el Hub.

El entrenamiento utilizó paralelismo FSDP con tamaño de mundo 2: el directorio original contenía los mismos pesos en forma de shards de verl FSDP (`model_world_size_2_rank_{0,1}.pt`), que el autor verificó idénticos a los ficheros subidos antes de eliminarlos. El checkpoint no incluía estado de optimizador. Se conservan los ficheros de estado del entrenador (`data.pt`, `extra_state_world_size_2_rank_*.pt`, `fsdp_config.json`) por trazabilidad. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras técnicas; el nombre del run sugiere un esquema de RL con profesor y pasos ("pstep"), pero no hay descripción técnica en la model card.

## Capacidades

- No hay evaluación ni descripción funcional publicada de las capacidades del checkpoint.
- Al estar basado en Qwen3, cabría esperar las capacidades típicas de la familia (generación de texto, razonamiento, código, matemáticas, soporte multilingüe), pero **no están verificadas** para este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre del run alude a un "plan-format", lo que sugiere entrenamiento orientado a planificación, pero sin documentación que lo confirme.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso

- **Reproducibilidad de experimentos de RL**: archivar el paso 40 permite recomponer el estado exacto de un run de entrenamiento por refuerzo y verificar que los pesos subidos coinciden con los shards FSDP originales mediante comparación de tensores.
- **Auditoría de checkpoints intermedios**: investigadores que quieran estudiar la evolución del comportamiento a lo largo del RL pueden cargar este checkpoint y compararlo con otros pasos del mismo run (`wfr_klear8b_v12s40_tq38_27b_pstep`).
- **Verificación de integridad de artefactos**: los ficheros `data.pt`, `extra_state_world_size_2_rank_*.pt` y `fsdp_config.json` permiten reconstruir la configuración del entrenador y comprobar la procedencia de los pesos.
- **Punto de partida para fine-tuning**: al tener licencia Apache 2.0 y pesos en fp32, se puede reanudar o derivar un ajuste posterior sin restricciones de licencia, aunque el estado no incluye optimizador.
- **Análisis de formato de planes generados**: si el objetivo del run es que el modelo produzca planes estructurados, este checkpoint permite inspeccionar cualitativamente el formato de salida en el paso 40, aunque no hay métricas publicadas.
- **Investigación sobre alineación y RL**: útil como material de estudio para quienes analizan cómo evoluciona la salida de un modelo base Qwen3 de ~8B bajo un esquema de RL con profesor, siempre que se evalúe de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM en fp32**: los 8.190.735.360 parámetros a 4 bytes por parámetro ocupan aproximadamente 32,8 GB, lo que exige GPUs con al menos 40 GB (A100 40/80 GB, H100, L40S) para cargar los pesos completos, más memoria para activaciones y KV cache.
- **VRAM tras conversión**: si se convierte a bf16/fp16 (~16,4 GB) cabría en una RTX 4090 de 24 GB, aunque la model card solo publica fp32 y no documenta conversiones.
- **Cuantización**: no disponible; no hay GGUF ni pesos cuantizados en el repositorio, aunque al ser safetensors estándar sería posible convertirlos con herramientas como llama.cpp o vLLM si la arquitectura es compatible.
- **Opciones de despliegue**: vLLM, TGI o llama.cpp serían candidatos por tratarse de pesos safetensors de un transformer de ~8B, pero no hay confirmación de compatibilidad en la model card.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible: la model card no identifica un modelo base concreto con número de versión, ni publica métricas que permitan comparar este checkpoint con alternativas de la familia Qwen3 u otros modelos de ~8B. La única referencia es que los metadatos lo etiquetan como `qwen3`.

## Limitaciones y advertencias

- **Checkpoint intermedio**: es el paso 40 de un run de RL, no un modelo final ajustado ni validado; su calidad no está garantizada.
- **Sin evaluación**: no hay benchmarks, ni descargas, ni valoraciones que permitan estimar el rendimiento.
- **Sin documentación de entrenamiento**: no se describen datos, hiperparámetros de RL, ni el esquema de "profesor" o "plan-format" mencionado en el nombre.
- **Sin estado de optimizador**: no es posible reanudar el entrenamiento exactamente desde este punto con el estado original.
- **Tamaño del repositorio**: 32,8 GB en fp32, lo que dificulta el despliegue en hardware de consumo sin conversión previa.
- **Idiomas no documentados**: no se especifica qué idiomas cubre el ajuste realizado.
- **Licencia Apache 2.0**: permite uso comercial y modificaciones, pero el modelo base Qwen3 y los datos de entrenamiento pueden tener términos adicionales que el autor no detalla.
- **Riesgo de alucinación y sesgos**: no evaluados; al ser un modelo derivado de Qwen3 con entrenamiento posterior no documentado, no se puede asumir el comportamiento del modelo base.

## Enlaces

- [Hugging Face: mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step40](https://huggingface.co/mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step40)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
