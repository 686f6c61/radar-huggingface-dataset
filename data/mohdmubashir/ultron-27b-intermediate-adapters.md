# MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters

## Resumen

ULTRON-27B-Intermediate-Adapters es un repositorio de artefactos de investigación publicado por Mohammed Mubashir Uddin Faraz (equipo ULTRON, curso CS541 de WPI, otoño de 2026). No es un modelo autónomo, sino una colección de 41 adaptadores LoRA intermedios guardados durante el entrenamiento del proyecto ULTRON / VERL-X, cuyo objetivo es estudiar si un modelo de razonamiento puede aprender a terminar su propio razonamiento (la etiqueta think de cierre) en el momento adecuado, en lugar de depender de un presupuesto de pensamiento externo fijado a priori.

El modelo base sobre el que se aplican los adaptadores es Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`, licencia Apache-2.0), un transformer denso de 27 000 millones de parámetros. Los adaptadores se entrenaron sobre la versión del estudiante cuantizada a 4 bits (nf4) y emplean LoRA con r = 16, alpha = 32 y dropout 0, cubriendo las proyecciones de atención, MLP y las proyecciones lineales de atención del modelo base (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`).

La relevancia de este repositorio es fundamentalmente metodológica y de reproducibilidad: permite comparar pasos de entrenamiento de una misma ejecución y observar cómo evoluciona el comportamiento de terminación. No incluye los adaptadores finales (alojados en repositorios separados), ni los checkpoints de optimizador, y el autor declara explícitamente que no reclama ningún resultado de evaluación, ya que la evaluación registrada con K = 2 no se completó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.8-27B |
| Parametros totales | 27 000 millones (modelo base); adaptadores LoRA con r = 16, alpha = 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenados sobre estudiante en 4 bits nf4 (bitsandbytes); cuantizacion de inferencia del base no especificada |
| Idiomas soportados | no disponible |
| Licencia | other (apache-2.0-with-qwen-community-1.0-notice); partes derivadas del estudiante bajo Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; sidecars .pt.sha256 |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 32, sin dropout, aplicados sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj` del modelo Qwen/Qwen3.8-27B. El entrenamiento se realizó sobre el estudiante cuantizado a 4 bits nf4 con dtype de cómputo bfloat16. El `adapter_config.json` es byte-idéntico al original y su `base_model_name_or_path` apunta a una ruta de clúster, por lo que es necesario pasar el modelo base explícitamente al cargar.

El proyecto define tres brazos de entrenamiento con señales distintas. El brazo S usa autoconocimiento verificado (entropía cruzada sobre las propias soluciones del estudiante verificadas como correctas). El brazo D1 combina 0,75 de entropía cruzada con 0,25 de divergencia KL forward agrupada por buckets hacia la distribución del profesor (top-64, la etiqueta think de cierre y la cola). El brazo D2-pilot replica D1 multiplicando por 4/3 el término de entropía cruzada del objetivo de cierre think. Los datos de entrenamiento son soluciones verificadas a problemas de programación públicos (split de entrenamiento de CodeContests y fuentes públicas relacionadas), sin usar elementos de evaluación reservados. El profesor de destilación es Qwen/Qwen3.8-Flash-Next-FP8 en la revisión `236dfdf285828023ca3bcd3f37366c58a3469b13`.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.8-27B, modulado por los adaptadores LoRA.
- Razonamiento con terminación aprendida: los adaptadores están entrenados para modular cuándo emitir la etiqueta think de cierre.
- Destilación de distribuciones de un profesor (brazos D1 y D2-pilot) para transferir patrones de razonamiento.
- Autoconocimiento verificado sobre soluciones de programación correctas (brazo S).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Estudio de la dinámica de terminación del razonamiento: comparar los 41 adaptadores intermedios paso a paso permite analizar cómo evoluciona la probabilidad de emitir la etiqueta think de cierre durante el entrenamiento, algo útil para investigadores que diseñan mecanismos de parada adaptativa.
- Reproducibilidad de experimentos de destilación: el repositorio incluye `MANIFEST.tsv` con rutas originales, tamaños y sha256 de cada archivo, lo que permite verificar que los artefactos son byte-idénticos a los del clúster original.
- Comparación entre brazos de entrenamiento (S, D1, D2-pilot): cargando adaptadores de distintos brazos sobre el mismo base se puede aislar el efecto de la señal de destilación frente al autoconocimiento verificado.
- Investigación en destilación con profesor FP8: los adaptadores de los brazos D1 y D2-pilot permiten estudiar la transferencia de distribuciones top-64 desde Qwen3.8-Flash-Next-FP8 a un estudiante de 27B en 4 bits.
- Auditoría de licencias en pipelines de investigación: el repositorio separa explícitamente las partes derivadas del estudiante (Apache-2.0) de las derivadas del profesor (Qwen community licence 1.0), lo que facilita el análisis de cumplimiento en proyectos académicos.
- Formación y docencia: como artefacto de un curso (WPI CS541), sirve para ilustrar un flujo completo de entrenamiento LoRA con cuantización nf4, destilación y verificación por checksums.
- Archivado a largo plazo de checkpoints intermedios: al excluir los checkpoints de optimizador y conservar solo los adaptadores y sus hashes, el repositorio actúa como registro ligero de una ejecución de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que la tarjeta no reclama ningún resultado de evaluación y que la evaluación registrada con K = 2 no se completó; solo existe una comparación exploratoria menor descrita en el repositorio de código.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 27 000 millones de parámetros. En 4 bits nf4 se requieren aproximadamente 14-16 GB solo para los pesos, más overhead de activaciones y contexto; en bfloat16 completo, en torno a 54 GB.
- GPU recomendadas: para el base en bfloat16, A100 80 GB o H100 80 GB; para el base en 4 bits, A100 40 GB, L40S 48 GB o RTX 6000 Ada 48 GB.
- GPU de consumo: el base en 4 bits puede caber en una RTX 4090 (24 GB) con contexto limitado; en bfloat16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: el código de ejemplo usa transformers con `AutoModelForImageTextToText`, `BitsAndBytesConfig` (nf4) y `peft.PeftModel`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con estos adaptadores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ULTRON-27B-Intermediate-Adapters | 27B (base) + LoRA r=16 | no disponible | other (Apache-2.0 + Qwen community 1.0) | safetensors (adaptadores) | Artefactos de investigación, sin evaluación publicada |
| Qwen/Qwen3.8-27B | 27B | no disponible | Apache-2.0 | safetensors | Modelo base del proyecto |
| Qwen/Qwen3.8-Flash-Next-FP8 | no disponible | no disponible | Qwen community licence 1.0 | safetensors (FP8) | Profesor de destilación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Artefactos de investigación: el autor los describe como exploratorios, publicados para reproducibilidad y archivado, sin ajuste de seguridad.
- Sin evaluación: la evaluación registrada con K = 2 no se completó y la tarjeta no reclama ningún resultado; cualquier comparación de calidad es especulativa.
- Una sola ejecución por configuración: los resultados pueden variar con la semilla.
- No son adaptadores finales: los adaptadores finales y los checkpoints reanudables están en repositorios separados (ULTRON-27B-D2 y ULTRON-Pilot-Models).
- No incluye checkpoints de optimizador: solo se conservan los sidecars `.pt.sha256` con sus hashes.
- Carga no trivial: el `adapter_config.json` apunta a una ruta de clúster, por lo que hay que pasar el modelo base y la revisión explícitamente.
- Restricciones de licencia: los brazos que usaron profesor (D1, D2-pilot, replay y H4) son obras derivadas de Qwen3.8-Flash-Next-FP8 y les aplican las condiciones de la Qwen community licence 1.0 para uso comercial a gran escala; solo los brazos S están libres de esa restricción.
- Idiomas y sesgos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; el modelo base y los adaptadores no han pasado por un proceso de alineación orientado a reducir alucinaciones.
- Tamaño del repositorio: 19,1 GB, con archivos grandes deduplicados por contenido idéntico; algunas carpetas no contienen `adapter_model.safetensors` propio y remiten a otra carpeta según `MANIFEST.tsv`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-Intermediate-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`)
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8 (revisión `236dfdf285828023ca3bcd3f37366c58a3469b13`)
- Licencia del profesor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Adaptadores finales: https://huggingface.co/MOHDMUBASHIR/ULTRON-27B-D2
- Modelos piloto: https://huggingface.co/MOHDMUBASHIR/ULTRON-Pilot-Models
- Código del proyecto: https://github.com/machackgo/ULTRON-VERLX
