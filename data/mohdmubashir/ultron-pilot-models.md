# MOHDMUBASHIR/ULTRON-Pilot-Models

## Resumen

ULTRON-Pilot-Models es una colección de adaptadores LoRA y checkpoints de entrenamiento reanudables publicados por Mohammed Mubashir Uddin Faraz (equipo ULTRON, curso CS541 de WPI, otoño de 2026) como parte del proyecto ULTRON / VERL-X. El objetivo del proyecto es investigar si el entrenamiento puede enseñar a un modelo de razonamiento a terminar su propio razonamiento en el momento adecuado, en lugar de depender de un presupuesto de pensamiento externo fijado a priori. Los adaptadores se aplican sobre el modelo base Qwen/Qwen3.8-27B y se entrenaron sobre la versión del estudiante cuantizada en 4 bits (nf4).

No se trata de un modelo nuevo ni de un modelo listo para producción: son artefactos de investigación liberados para reproducibilidad y archivo. El repositorio incluye los adaptadores finales de las ejecuciones piloto e ingenieriles de octubre y noviembre de 2026, organizados en carpetas por unidad de entrenamiento (pilotos C1, re-piloto, brazos H4 y exportaciones del adaptador C1). La model card declara explícitamente que no reclama ningún resultado de evaluación: la evaluación registrada del proyecto (K = 2) no se completó.

La relevancia actual reside en el enfoque metodológico (destilación con conciencia de terminación sobre un modelo de razonamiento de 27B) y en la publicación íntegra de los checkpoints con estados de optimizador, scheduler y RNG, algo poco habitual y valioso para estudiar dinámicas de entrenamiento. El tamaño del repositorio es de 18,7 GB y la licencia es compuesta: Apache-2.0 para las partes derivadas del estudiante y la licencia comunitaria de Qwen 1.0 para los brazos que usaron profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; r = 16, alpha = 32, dropout 0 |
| Parametros totales | no disponible (adaptadores LoRA sobre un base de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | entrenado sobre el estudiante en 4 bits (nf4); pesos de adaptador en safetensors (bf16 presumiblemente) |
| Idiomas soportados | no disponible |
| Licencia | other: apache-2.0-with-qwen-community-1.0-notice (Apache-2.0 para partes del estudiante; Qwen community license 1.0 para brazos con profesor) |
| Formato de pesos | safetensors (adapter_model.safetensors) y PyTorch pickle (.pt) para checkpoints reanudables |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 con alpha 32 y dropout 0, aplicados sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_a, in_proj_b, in_proj_z y out_proj del modelo base Qwen/Qwen3.8-27B (revisión 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0). El entrenamiento se realizó sobre el estudiante cuantizado en 4 bits con nf4, lo que reduce los requisitos de memoria del proceso de ajuste. La presencia de las proyecciones in_proj_* y out_proj sugiere que el base incorpora capas de atención lineal o híbrida además de la atención estándar, aunque la model card no detalla la arquitectura interna del base.

El proyecto compara tres señales de entrenamiento. El brazo S usa autoentrenamiento verificado: entropía cruzada sobre las soluciones del propio estudiante que han sido verificadas como correctas. El brazo D1 combina 0,75 de entropía cruzada con 0,25 de divergencia KL forward agrupada en buckets hacia la distribución del profesor (Qwen/Qwen3.8-Flash-Next-FP8, revisión 236dfdf285828023ca3bcd3f37366c58a3469b13), calculada sobre top-64 más el token de cierre de razonamiento y la cola. El brazo D2-pilot es idéntico a D1 pero multiplica por 4/3 el término de entropía cruzada del objetivo de cierre de razonamiento. Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos (split de entrenamiento de CodeContests y fuentes públicas relacionadas), sin usar ningún ítem de evaluación reservado.

La innovación técnica central es el tratamiento explícito del token de terminación del razonamiento como objetivo de entrenamiento, con señales de destilación ponderadas por buckets y un refuerzo específico en D2-pilot. Los checkpoints incluyen estado completo de optimizador, scheduler y RNG, lo que permite reanudar el entrenamiento de forma exacta. Cada archivo está verificado byte a byte contra su ruta original en el clúster y acompañado de sha256 en MANIFEST.tsv.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.8-27B, incluyendo modo de pensamiento con etiquetas think.
- Razonamiento orientado a programación: los datos de entrenamiento son soluciones verificadas a problemas de CodeContests, por lo que el ajuste está sesgado hacia resolución de problemas algorítmicos.
- Terminación controlada del razonamiento: los brazos D1 y D2-pilot entrenan al modelo para cerrar su razonamiento en un punto adecuado, sin depender de un presupuesto externo de tokens de pensamiento.
- Capacidades multimodales heredadas del base: la carga de ejemplo usa AutoModelForImageTextToText, lo que indica soporte de entrada imagen-texto en el modelo base.
- Tool calling y function calling: no documentado en la model card; presumiblemente heredado del base, pero no verificado.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma específica.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre terminación del razonamiento: reproducir los experimentos de ULTRON / VERL-X cargando los adaptadores D1 o D2-pilot y comparando la longitud de razonamiento y la precisión frente al base sin adaptar. Es el uso principal declarado por los autores.
- Estudio de destilación con profesor: analizar el efecto de la divergencia KL agrupada en buckets (top-64 más token de cierre más cola) sobre la distribución del estudiante, usando los brazos D1 como referencia reproducible.
- Reanudación exacta de entrenamientos: los checkpoints .pt con estado de optimizador, scheduler y RNG permiten retomar una ejecución desde cualquier paso guardado, útil para depurar curvas de entrenamiento o comparar semillas.
- Reproducción de resultados académicos: el repositorio incluye MANIFEST.tsv con sha256 y rutas originales, KD_IDENTITY.json con digests de ejecución y manifiesto, y un repositorio de código con guía de reproducción, lo que facilita la verificación por terceros.
- Ajuste fino posterior sobre el estudiante cuantizado: los adaptadores sirven como punto de partida para experimentos de LoRA sobre Qwen3.8-27B en 4 bits, con la configuración de targets ya validada.
- Evaluación de robustez de soluciones de código: al estar entrenados sobre soluciones verificadas de CodeContests, los adaptadores pueden emplearse para estudiar cómo varía la tasa de soluciones correctas al modificar la señal de terminación del razonamiento.
- Docencia y formación: el conjunto de checkpoints intermedios y finales con metadatos completos es material didáctico para cursos de ajuste fino y evaluación de modelos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no reclama ningún resultado de evaluación y que la evaluación registrada (K = 2) no se completó; solo se menciona una comparación exploratoria pequeña descrita en el repositorio de código, sin cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.8-27B en 4 bits (nf4) requiere aproximadamente 14-16 GB de VRAM solo para pesos, más overhead de activaciones y contexto; en bf16 completo serían unos 54 GB. Los adaptadores LoRA añaden una cantidad despreciable de parámetros.
- GPU recomendadas: para el base en 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia con contexto moderado; para bf16 completo se necesita A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 24 GB o más, usando cuantización nf4 vía BitsAndBytes.
- Opciones de despliegue: la carga documentada usa transformers con BitsAndBytesConfig y peft (PeftModel.from_pretrained). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI con estos adaptadores; la integración con vLLM requeriría convertir o fusionar el adaptador con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULTRON-Pilot-Models (estos adaptadores) | LoRA sobre 27B | no disponible | Adaptadores de investigación | Apache-2.0 + Qwen community 1.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo completo | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (profesor) | no disponible | no disponible | Modelo completo en FP8 | Qwen community license 1.0 | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores LoRA para terminación de razonamiento) no está disponible en la información proporcionada. Los dos modelos comparables directos son el propio base y el profesor usados en el proyecto, cuyos datos de rendimiento no se detallan en la model card.

## Limitaciones y advertencias

- Artefactos de investigación: los autores los describen como evidencia de ingeniería, no como resultados de estudio; no están pensados para producción.
- Sin ajuste de seguridad: no han recibido tuning de seguridad, por lo que pueden generar contenido inapropiado o inseguro.
- Sin resultados de evaluación: la evaluación registrada (K = 2) no se completó y no existe resultado K = 2; no hay evidencia publicada de mejora frente al base.
- Una sola ejecución por configuración: los resultados pueden variar con la semilla.
- Licencia compuesta y restrictiva para uso comercial a gran escala: los brazos que usaron profesor (D1, D2-pilot, replay y H4) son obras derivadas del profesor y les aplican las condiciones de la licencia comunitaria de Qwen 1.0; solo los brazos S sin profesor quedan bajo Apache-2.0.
- Riesgo de alucinación: inherente al base y no mitigado por el ajuste; los datos de entrenamiento se centran en problemas de programación, lo que puede sesgar el comportamiento hacia ese dominio.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Checkpoints en formato pickle: los archivos .pt son PyTorch pickle y deben cargarse solo con torch.load(path, weights_only=False) y únicamente desde este repositorio, por riesgo de ejecución de código arbitrario.
- adapter_config.json apunta a la ruta original del clúster: es necesario pasar el modelo base explícitamente al cargar el adaptador.
- Duplicación de archivos: los archivos grandes con contenido idéntico se suben una sola vez por repositorio; si una carpeta no tiene adapter_model.safetensors, su fila en MANIFEST.tsv indica la carpeta que contiene el archivo idéntico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
- Adaptadores intermedios: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor Qwen/Qwen3.8-Flash-Next-FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia del profesor (Qwen community license 1.0): https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Código del proyecto (entrenamiento, scoring del profesor, grading en sandbox, guía de reproducción): https://github.com/machackgo/ULTRON-VERLX
