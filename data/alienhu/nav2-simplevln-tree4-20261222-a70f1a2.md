# AlienHu/nav2-simplevln-tree4-20261222-a70f1a2

## Resumen

NAV2 Tree4 r2 es un adaptador LoRA para navegación visual-lenguaje (visual-language-navigation, VLN) construido sobre el modelo de lenguaje Qwen/Qwen3.5-4B. Lo publica el usuario AlienHu como snapshot de inferencia de un entrenamiento de 9.039 actualizaciones orientado a la tarea SimpleVLN, en la que un agente recibe una instrucción en lenguaje natural y una secuencia de observaciones RGB y debe decidir acciones de navegación (avanzar, girar o detenerse).

El repositorio (0,7 GB) contiene únicamente `nav2.pt`, con las cabezas de navegación en FP32, la proyección de entrada y 40 adaptadores LoRA de rango 8 y alpha 16 en formato de Hugging Face. No incluye los pesos congelados del modelo base, el optimizador ni la caché visual. La cabeza NAV2 emplea 512 consultas polares, supervisión BCE sobre mapas de calor y supervisión de acciones en cuatro slots y cuatro clases, eligiendo entre 121 cadenas legales F/L/R/S y ejecutando hasta cuatro acciones primitivas antes de la siguiente decisión.

Es relevante porque documenta de forma inusualmente detallada la identidad de datos, pesos y ejecución (hashes SHA256, migración de 3 a 4 GPU, cursores lógicos y físicos), aunque la evaluación está explícitamente marcada como `not_run_user_handoff`: no hay métricas de éxito (SR/SPL) en bucle cerrado ni Habitat. El modelo está etiquetado solo en inglés y su licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-4B + cabeza de navegación NAV2 (512 consultas polares) |
| Parametros totales | 4B en el modelo base (no disponible el conteo exacto del adaptador); 40 adaptadores LoRA de rango 8 / alpha 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Configurada en 40.960 tokens; ventana visual: 300 tokens para la observación actual, 4 historias recientes de 48 tokens y hasta 4 historias antiguas de 12 tokens |
| Tipos de cuantizacion | No disponible (pesos en BF16/FP32 en el snapshot; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`nav2.pt`) con adaptadores LoRA en layout de Hugging Face; incluye cabezas y proyección FP32 |

## Arquitectura y entrenamiento

El sistema combina Qwen3.5-4B congelado como codificador de lenguaje e historia visual, con una convención SimpleVLN Stage-1: se aportan RGB actual e instrucción, hasta ocho imágenes históricas y ninguna entrada de historial de acciones. Las características visuales históricas congeladas se almacenan en BF16 tras un pooling en FP32. La cabeza NAV2 selecciona entre 121 cadenas legales de acciones (F/L/R/S), emite mapas de calor con pérdida BCE y supervisión de acciones de cuatro clases en cuatro slots, y ejecuta hasta cuatro acciones primitivas antes de recalcular, deteniéndose de inmediato ante S (stop).

El entrenamiento cubre 9.039 actualizaciones con batch global lógico de 320 y 2.892.312 filas válidas muestreadas (con muestreo repetido permitido), sobre el dataset `WaltzZ105/nav2-tree4-r2-simplevln-20261220`. Se ejecutó en 4 GPU RTX 5880 Ada con microbatch 3 y acumulación 27 (batch físico 324), añadiendo 4 slots de pérdida nula por actualización para preservar la secuencia física entre políticas de 3 y 4 rangos, y se recompuso el cálculo completo de 12 capas. Tras la actualización 200 se migró explícitamente un checkpoint de 3 GPU (microbatch 4) a 4 GPU en orden de rango [1, 2, 6, 0], preservando modelo, optimizador replicado, scheduler, cursores y los tres primeros estados RNG; el rango 3 parte de un clon registrado del RNG del rango 0. Se utiliza atención visual SDPA original (se descartó la variante packed-SDPA). No se realizó búsqueda previa de hiperparámetros ni prueba de estrés de memoria para el lote empaquetado más largo de instrucción del calendario completo.

## Capacidades

- Navegación visual-lenguaje guiada por instrucción: selección de cadenas de acciones discretas F/L/R/S (121 combinaciones legales) con ejecución de hasta cuatro primitivas por decisión.
- Atención a historia visual: hasta ocho imágenes RGB previas, con mayor resolución de tokens en las cuatro más recientes (48 tokens) que en las antiguas (12 tokens).
- Estimación espacial mediante mapas de calor: 512 consultas polares supervisadas con BCE.
- Comprensión de instrucciones en inglés (el modelo está etiquetado solo para `en`).
- Parada explícita: política de terminación inmediata al emitir S.
- No dispone de tool calling, function calling, capacidades de audio ni modo de pensamiento documentados en la información proporcionada.
- No está documentado el soporte multilingüe; heredado del modelo base solo en lo que no contradiga la etiqueta `en`.

## Casos de uso

- Investigación en VLN con Habitat: usar `nav2.pt` junto al Qwen3.5-4B congelado y el parche de ejecución del repositorio fuente para evaluar SR/SPL en episodios cerrados, dado que el autor no realizó evaluación.
- Navegación en interiores sobre un robot móvil simulado: integrar el adaptador en un bucle de control donde cada decisión produce hasta cuatro primitivas antes de volver a consultar el modelo, reduciendo latencia de inferencia.
- Estudio de destilación de políticas: comparar la cabeza de 512 consultas polares con políticas basadas en atención directa sobre las instrucciones, usando el snapshot como línea base reproducible (hashes en `DATA_IDENTITY.json`).
- Prototipado de agentes visuales secuenciales: extender la convención SimpleVLN Stage-1 (observación actual + 8 imágenes históricas) a otras tareas de seguimiento de instrucciones en vídeo corto.
- Reproducción de experimentos de entrenamiento distribuido: emplear los artefactos de migración (`MIGRATION.json`, hashes de instantáneas) como referencia para verificar la preservación de estado al cambiar número de rangos y orden de reducción.
- Ingeniería de infraestructura de entrenamiento: reutilizar el esquema de slots de pérdida nula añadidos (36.156 slots en total) para mantener la paridad lógica entre políticas de distinto número de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente estado `not_run_user_handoff`: no se lanzó evaluación en Habitat ni inferencia adicional, y no se reclama ningún SR/SPL en bucle cerrado. Las comprobaciones locales documentadas cubren cobertura de logs de entrenamiento, identidad exacta de datos/base/índices, finitud de tensores de modelo y optimizador, igualdad entre checkpoint final y reanudación tras la conversión Megatron-to-HF del layout LoRA, posición del scheduler físico y hashes de copias de seguridad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para inferencia. El entrenamiento completo se ejecutó en 4 GPU RTX 5880 Ada (48 GB) con microbatch 3; los picos de memoria por actualización están en `metrics.jsonl`, no incluido en el Hub.
- GPU recomendadas por el autor: RTX 5880 Ada para entrenamiento. Para inferencia del modelo base de 4B más el adaptador y la cabeza NAV2 se requiere una GPU con al menos 10-12 GB en BF16 (estimación razonable, no publicada por el autor).
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con margen, y en tarjetas de 16 GB si se cuantiza el base; no hay datos verificados en la información proporcionada.
- Opciones de despliegue: el autor referencia ejecución nativa con el repositorio fuente (`WaltzZ105/nav2-simplevln-tree4`) y el parche de ejecución suministrado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato `nav2.pt` con cabeza de navegación personalizada no es directamente portable a esos motores).
- Latencia y throughput: no disponibles.
- Longitud máxima configurada: 40.960 tokens; el autor advierte que la prueba de humo cubrió el máximo de tokens visuales, pero el resultado de lote largo en A800 M8/r12 es una referencia y no un límite de memoria para M4.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAV2 Tree4 r2 (este) | 4B (LoRA) | 40.960 configurados | VLN guiado por instrucción (F/L/R/S) | No disponible | Hugging Face (`AlienHu/nav2-simplevln-tree4-20261222-a70f1a2`) |
| Alternativas VLN sobre modelos tipo 4B | 4B | No disponible | VLN | No disponible | No disponible en la información proporcionada |
| Políticas VLN específicas tipo Habitat | No disponible | No disponible | VLN en simulación | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento ni de modelos alternativos identificados en la información proporcionada; no se han inventado números.

## Limitaciones y advertencias

- Evaluación ausente: no hay métricas de éxito ni de eficiencia (SR/SPL) en bucle cerrado; el propio autor marca la evaluación como `not_run_user_handoff`.
- El repositorio solo publica el snapshot final de inferencia (`nav2.pt`); no incluye el modelo base Qwen3.5-4B congelado, el optimizador, el scheduler, la caché visual ni el dataset, que deben obtenerse por separado.
- La ejecución requiere el pin exacto del repositorio fuente (revisión `a70f1a2549cefa81f99dee158bcb7ae249829bb4`) más el parche de ejecución; cambios en el número de rangos u orden de reducción no garantizan una trayectoria de entrenamiento idéntica bit a bit.
- Licencia no declarada: no se puede asumir permiso de uso comercial; es necesario contactar con el autor o consultar el repositorio fuente antes de usarlo en producción.
- Solo inglés como idioma etiquetado; el rendimiento en otros idiomas (incluido español) no está verificado.
- Sin cuantizaciones publicadas: la integración en pilas de inferencia (vLLM, llama.cpp, TGI) no está documentada y el formato de pesos personalizado (`nav2.pt`) limita el despliegue a la pila de referencia.
- Riesgo de alucinación y sesgos no evaluados: no hay datos de robustez ante instrucciones ambiguas ni de sesgo visual.
- El checkpoint no fue seleccionado mediante métrica de validación y no existe alias `best`; la selección del snapshot es la última actualización (9.039).
- El log de entrenamiento requiere el pin de SimpleVLN y ms-swift con versiones exactas de paquetes; reproducir el entrenamiento exige esos artefactos locales, no publicados en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/AlienHu/nav2-simplevln-tree4-20261222-a70f1a2
- Repositorio fuente (revisión fijada): https://github.com/WaltzZ105/nav2-simplevln-tree4/tree/a70f1a2549cefa81f99dee158bcb7ae249829bb4
- Dataset: https://huggingface.co/datasets/WaltzZ105/nav2-tree4-r2-simplevln-20261220/tree/4f505ea9dcaff6b22b6efb592eeaec257de04f00
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
