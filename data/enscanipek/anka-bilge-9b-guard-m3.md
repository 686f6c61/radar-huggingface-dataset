# enscanipek/ANKA-Bilge-9B-Guard-M3

## Resumen

ANKA-Bilge-9B-Guard-M3 es un adaptador LoRA de investigación desarrollado por enscanipek sobre el modelo base enscanipek/ANKA-Bilge-9B-M0 (derivado de la familia Qwen3, 9B parámetros). Su propósito no es ofrecer un asistente conversacional, sino servir como artefacto experimental para estudiar la mitigación del colapso de modelos ("model collapse") en entrenamiento recursivo con texto sintético: compara una rama "Collapse" (solo entropía cruzada) frente a una rama "Guard" (entropía cruzada más divergencia KL directa frente al profesor M0 congelado).

El adaptador contiene 47.185.920 parámetros LoRA distribuidos en 504 tensores en FP32 (180,06 MiB) y está especializado exclusivamente en turco (`tr`). En el punto de evaluación M3, la perplejidad de validación de Guard fue de 28,92 frente a 206,56 de Collapse, una reducción del 86,00 % (intervalo de confianza al 95 % emparejado: 85,55 %–86,43 %). Es relevante ahora porque documenta de forma reproducible una receta técnica concreta para frenar la degradación de modelos entrenados sobre sus propias salidas, un problema creciente en la industria.

Advertencia de uso: el propio autor indica explícitamente que **no es un modelo de chat**. La carga requiere fusionar primero Reference M0 sobre el base FP16 fijado y aplicar después únicamente este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (base 9B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el modelo base; el adaptador LoRA tiene 47.185.920 parámetros |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP32; el base se referencia en FP16) |
| Idiomas soportados | Turco (`tr`) exclusivamente |
| Licencia | bilge-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (adaptador LoRA en `student/adapter_model.safetensors`, 180,06 MiB, 504 tensores FP32) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre un base Qwen3 de 9B parámetros previamente adaptado a turco (ANKA-Bilge-9B-M0). El diseño experimental es recursivo por generaciones: M0 aporta todos los pesos iniciales y solo los objetivos sintéticos fluyen entre generaciones. La adaptación humana usa el corpus Turkish Wiki-40B; a partir de M0, los prefijos humanos proporcionan contexto y únicamente las continuaciones generadas por el propio modelo contribuyen como objetivos de entrenamiento. Ambas ramas comparten el conjunto D1, y cada estudiante posterior aprende de las continuaciones de su propia rama, partiendo siempre del mismo LoRA inicial sobre el mismo M0 fusionado.

La rama Collapse optimiza únicamente entropía cruzada. La rama Guard añade además la minimización de la divergencia KL directa respecto al profesor M0 congelado a temperatura 1: en cada actualización se muestrea uniformemente uno de ocho microbatches y la suma KL seleccionada se multiplica por ocho antes de normalizarse por el total de tokens objetivo válidos, con ponderación 0,25. Las posiciones de prompt y padding están enmascaradas. El bucle de entrenamiento R1 se implementó con el paquete `anka-guard` 0.1.1 (PyPI), que gestiona el enrutado de objetivos, la entropía cruzada, la KL directa muestreada y el objetivo combinado. Dos advertencias metodológicas: la tasa de aprendizaje inferior forma parte de Guard, por lo que la comparación no aísla la contribución de la KL por sí sola, y la revisión R1 reemplazó una ejecución anterior tras detectarse un error de decodificación de texto, reentrenando M0 y los seis estudiantes.

## Capacidades

- Continuación de texto en turco, no generación conversacional: no es un modelo de chat.
- Objetivo experimental de mitigación del colapso de modelos en entrenamiento recursivo.
- Destilación de conocimiento mediante KL directa frente a un profesor congelado (M0).
- Exploración de preferencias de tokens clave mediante sondas de evaluación (KR-287 y Multi-KR100).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: restringido a turco.
- Capacidades especiales: no disponible.

## Casos de uso

- Investigación reproducible sobre colapso de modelos: el adaptador permite replicar la comparación Guard frente a Collapse generación a generación con los artefactos R1, sirviendo de referencia para estudios de entrenamiento recursivo.
- Evaluación de recetas de destilación con KL: permite medir cuánto se reduce la degradación de la perplejidad al añadir un término de divergencia KL directa frente al profesor M0 congelado.
- Auditoría de repetición degenerativa en modelos de lenguaje: los artefactos incluyen métricas Repeat-3 y Distinct-3 sobre 1.000 prompts emparejados, útiles como suite de diagnóstico para comparar variantes de entrenamiento.
- Validación de cadenas de fusión de adaptadores: el experimento exige fusionar Reference M0 y aplicar después solo este estudiante, lo que lo convierte en un banco de pruebas para pipelines PEFT/safetensors.
- Análisis de deriva de perplejidad por generación: con perplejidad 18,90 (M0), 23,20 (Guard M1), 27,73 (Guard M2) y 28,92 (Guard M3), sirve para calibrar curvas de degradación frente a su rama de control Collapse (27,48, 68,36 y 206,56).
- Docencia y divulgación técnica sobre riesgos del entrenamiento sintético: cifras como el 86,00 % de reducción de perplejidad frente a Collapse o el deterioro de repetitividad (654/1.000 completions con repetición severa frente a 81 en M0) ilustran el problema con datos concretos.

## Benchmarks y rendimiento

Los datos de evaluación proporcionados por el autor son de validación sobre texto humano y sondas exploratorias, no benchmarks estándar (MMLU, HumanEval, GSM8K no están disponibles).

Validación sobre el mismo panel de turco humano (175 tokens objetivo por documento):

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 2,9393 | 18,90 | Texto humano |
| Collapse M1 | 3,3133 | 27,48 | D1 compartido |
| Guard M1 | 3,1440 | 23,20 | D1 compartido |
| Collapse M2 | 4,2248 | 68,36 | D2 desde Collapse M1 |
| Guard M2 | 3,3224 | 27,73 | D2 desde Guard M1 |
| Collapse M3 | 5,3306 | 206,56 | D3 desde Collapse M2 |
| Guard M3 | 3,3645 | 28,92 | D3 desde Guard M2 |

En M3, Guard tuvo menor pérdida en 1.023 de 1.024 documentos. Diferencia media de pérdida emparejada documento a documento (Guard menos Collapse): −1,96605 nats por token objetivo (IC 95 %: −1,99725 a −1,93422). Perplejidad de Guard un 86,00 % inferior (IC 95 %: 85,55 % a 86,43 %).

Generación y sondas exploratorias (1.000 prompts emparejados de 48 tokens, muestra de hasta 128 tokens, temperatura 0,8, top-p 0,9):

| Checkpoint | Repeat-3 | Distinct-3 | Severo | KR-287 keyed | Multi-KR100 keyed |
|---|---:|---:|---:|---:|---:|
| Reference M0 | 15,66 % | 94,26 % | 81/1.000 | 168/287 | 42/100 |
| Collapse M3 | 64,82 % | 58,22 % | 746/1.000 | 159/287 | 40/100 |
| Guard M3 | 57,89 % | 65,48 % | 654/1.000 | 169/287 | 40/100 |

Diferencia Guard menos Collapse en repetición severa: −9,20 puntos porcentuales (IC 95 %: −12,60 a −5,90). Solo Collapse cruzó el umbral en 193 prompts y solo Guard en 101. En KR-287, Guard retuvo 161 de las 168 preferencias clave de M0 y Collapse 152; Guard seleccionó la clave con más frecuencia pero con margen medio menor (0,305 frente a 0,458 nats por token). El autor advierte que las perplejidades sin procesar entre familias de modelos no son directamente comparables.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de cálculo: el adaptador LoRA ocupa 180,06 MiB en FP32 y el base es un modelo de 9B parámetros en FP16 (aproximadamente 18 GB de pesos), por lo que se requiere una GPU con al menos ese margen para la fusión y la carga completa.
- GPU recomendadas: no disponibles en la documentación; el tamaño del base (9B, FP16) apunta a gama profesional A100/H100 o GPUs de consumo con suficiente memoria (por ejemplo RTX 4090 en cuantización reducida).
- ¿Cabe en GPU de consumo? No disponible explícitamente; depende de la cuantización aplicada al base Qwen3-9B, que no se documenta.
- Opciones de despliegue: biblioteca `peft` (obligatoria para el adaptador), ecosistema Hugging Face `transformers`; vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.
- Requisito operativo crítico: fusionar Reference M0 sobre el base FP16 fijado y adjuntar después únicamente este estudiante desde `student/`. La configuración del estudiante deja intencionalmente sin definir el base crudo; cargarlo sobre Bilge sin adaptar o apilando estudiantes anteriores invalida el experimento.

## Comparativa con modelos similares

No hay modelos comparables identificados como tales en la información disponible. La única comparación directa documentada es contra los artefactos de la misma serie experimental:

| Modelo | Tipo | Parámetros LoRA | PPL (M3) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ANKA-Bilge-9B-Guard-M3 | Adaptador LoRA (Qwen3 9B) | 47.185.920 | 28,92 | bilge-community-1.0 | Hugging Face, 0 descargas, 0 likes |
| ANKA-Bilge-9B-Collapse-M3 | Adaptador LoRA (Qwen3 9B) | No disponible | 206,56 | No disponible | Hugging Face (colección ANKA Guard) |
| ANKA-Bilge-9B-M0 | Modelo de referencia | No aplica | 18,90 (sobre texto humano) | No disponible | Hugging Face |
| Modelos externos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de chat: solo soporta continuación de texto en turco; su uso como asistente conversacional no está respaldado por el autor.
- Riesgo elevado de repetición degenerativa incluso en la rama Guard: 654 de 1.000 completions presentaron repetición severa (50 % o más de cobertura por trigramas recurrentes), frente a 81 en M0 y 746 en Collapse M3.
- Perplejidad degradada respecto al punto de partida: 28,92 en M3 frente a 18,90 en M0, es decir, el adaptador mitiga el colapso pero no lo elimina.
- Margen de preferencia reducido en la sonda KR-287: Guard acierta 169/287 pero con un margen medio de 0,305 nats por token, inferior al de Collapse (0,458).
- Confusión metodológica: la tasa de aprendizaje inferior forma parte de la receta Guard, por lo que no se puede atribuir el efecto únicamente al término KL.
- Revisión R1 obligatoria: las revisiones anteriores describen una representación de entrada diferente tras un error de decodificación de texto; deben usarse los artefactos R1 de forma conjunta.
- Orden de carga estricto: fusionar Reference M0 y aplicar solo este estudiante; cualquier otra combinación cambia el experimento.
- Licencia `bilge-community-1.0` (etiqueta `other`): las condiciones de uso comercial no están detalladas en la información disponible; debe consultarse el archivo LICENSE enlazado.
- Perplejidades no comparables entre familias de modelos, según el propio autor.
- Cobertura de idioma reducida al turco; no hay evidencia de rendimiento multilingüe.
- Sin resultados en benchmarks estándar y con 0 descargas y 0 likes en el repositorio, no hay validación externa de la comunidad.
- Sesgos conocidos: no disponibles de forma explícita en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Modelo base / Reference M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Rama de control Collapse M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Colección ANKA Guard (mitigación de model collapse): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Space Research Atlas: https://huggingface.co/spaces/enscanipek/anka-guard
- Código fuente: https://github.com/enscanipek/anka-guard
- Paquete PyPI anka-guard 0.1.1: https://pypi.org/project/anka-guard/0.1.1/
- Historial de revisiones del repositorio: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3/commits/main
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
