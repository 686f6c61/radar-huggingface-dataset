# MT-25/weightless-v0.18.0-gguf

## Resumen

Weightless Tier 2 (v0.18.0) es un modelo de lenguaje pequeno de 0.5B parametros, destilado a partir de un profesor local de mayor tamano (qwen3.8:27b ejecutado en Ollama) y publicado por el proyecto MT-25. Su proposito no es la conversacion generalista, sino resolver una tarea estrecha y verificable: transformar una peticion en lenguaje natural en una objeto JSON estricto de una sola linea con las claves `event`, `user`, `ip` y `timestamp`, o, en la familia de tareas `shell_pipeline_v1`, en una pipeline POSIX de shell encadenada.

El modelo se apoya en el checkpoint base Qwen/Qwen2.5-0.5B-Instruct y se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M como variante principal, con Q8_0, IQ4_XS e IQ2_M publicadas en la raiz del repositorio). El repositorio ocupa 2.4 GB y el archivo Q4_K_M principal pesa unos 398 MB, lo que permite ejecutarlo en CPU o en GPU de consumo sin red.

Su relevancia actual es metodologica: el proyecto documenta de forma exhaustiva el pipeline de destilacion (45 registros de profesor, cero solapamiento entre shards, manifiestos SHA-256, puertas de seguridad deterministas) y aboga por destilar tareas comprobables en estudiantes sub-1B ejecutables en local, como alternativa a depender de modelos frontera por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5, base Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | ~0.5B (tier 2, segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens maximos segun model card (num_ctx configurado a 2048 en Ollama) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q8_0, IQ4_XS, IQ2_M (int8 y ONNX pendientes / no exportados) |
| Idiomas soportados | Ingles (campo `language: en`) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen2.5-0.5B-Instruct. El ajuste se realizo mediante destilacion por imitacion: un profesor `qwen3.8:27b` ejecutado en Ollama (con `enable_thinking=false`, `think_strip=true`, `seed=42`, `max_tokens=64` y timeout de 120 s) generaba respuestas, un verificador estricto las filtraba y solo las que pasaban el filtro se incorporaban al conjunto de entrenamiento.

El dataset de profesor consta de 45 registros repartidos en tres shards sin solapamiento: M4 baseline (5 registros, 3.444 bytes), Smoke (15 registros, 10.776 bytes) y Calibration (25 registros, 18.966 bytes, marcado como CALIBRATION_VALID_UNPROMOTED). No se indica en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF o DPO. Cada artefacto incluye anclaje criptografico: `SHA256SUMS.txt`, `tier_manifest.json`, hash del `quarantine.jsonl` y la SHA del commit `origin/main` (9baf624b8e6eaba99b7f299c03aa3baae3b3af0c).

## Capacidades

- Conversion de peticiones en lenguaje natural a JSON estricto de una linea con las claves `event`, `user`, `ip` y `timestamp`, todas con valores de tipo string.
- Generacion de pipelines POSIX de shell en la familia de tareas `shell_pipeline_v1`: una sola linea, maximo 240 caracteres, al menos dos etapas separadas por tuberias, comandos permitidos por etapa y sin redirecciones ni encadenamiento.
- Salida estructurada determinista de linea unica, adecuada para `structured-output` en sistemas que requieren formato fijo.
- Conversacion basica en ingles (`conversational`, `en`).
- Integracion declarada con Ollama mediante Modelfile y compatibilidad de endpoints.
- No hay evidencia de soporte de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Normalizacion de eventos de seguridad: dados logs o descripciones en lenguaje natural, el modelo los transforma en el JSON de cuatro claves con tipos fijos. El tamaño reducido y el contexto corto encajan con registros de una linea.
- Ingesta en pipelines locales sin red: el modelo puede residir en un entorno aislado y producir salida estandarizada para un consumidor posterior, sin llamadas a servicios externos.
- Generacion asistida de pipelines de shell controladas: con el prompt del proyecto (`shell_pipeline_v1`), produce una linea con etapas permitidas, adecuada para un editor o un linter que valide antes de ejecutar.
- Clasificacion y extraccion en lotes offline: para procesar registros de texto nuevamente, la cuantizacion Q4_K_M (unos 398 MB) permite desplegarlo en CPU en entornos con poca memoria.
- Educacion e investigacion: el proyecto aporta manifiestos, hashes y un pipeline de destilacion reproducible, util como caso de estudio de destilacion de tarea estrecha con verificacion determinista.
- Pruebas de integracion de endpoints compatibles: al exponerse con Ollama y declarar compatibilidad de endpoints, sirve para validar clientes de chat/JSON a nivel de API sin consumir modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones `gsm8k_v1` (matematicas) y `mbpp_v1` (ejecucion de codigo) estan aplazadas a la espera de un sandbox de ejecucion, y que la puerta `tier2_extreme_edge` sigue pendiente (sin modelo de 50M o menos registrado, sin toolchain de exportacion tflite/int8 y sin limite `--enforce-ram-gb` declarado). El autor recomienda validar contra los informes en `artifacts/benchmarks/` antes de servir trafico de produccion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en las cuantizaciones publicadas. IQ2_M ocupa 328,6 MB; IQ4_XS, 349,4 MB; Q4_K_M, 397,8 MB; Q8_0, 531,1 MB. A ello hay que sumar la memoria de la ventana de contexto efectiva.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM; no se requiere A100, H100 ni una RTX 4090. El modelo esta disenado para hardware de consumo e incluso CPU.
- Encaje en GPU de consumo: si, en cualquier GPU actual de gama baja o integrada (por ejemplo, GTX 1650, RTX 3050 o iGPU con aceleracion). El tier 1 publicado (`tier1_constrained_cpu`, Q4_K_S, 385,4 MB) esta orientado a CPU.
- Opciones de despliegue: Ollama (Modelfile incluido en `docs/ollama/Modelfile`), llama.cpp y compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros por defecto del Modelfile: temperature 0.0, top_p 1.0, top_k 40, num_ctx 2048, seed 42, repeat_penalty 1.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado / notas |
|---|---|---|---|---|---|
| Weightless Tier 2 (v0.18.0, Q4_K_M) | ~0.5B | 256 tokens (num_ctx 2048) | GGUF (Q4_K_M, Q8_0, IQ4_XS, IQ2_M) | MIT | Publicado; especializado en JSON estricto y `shell_pipeline_v1` |
| Qwen2.5-0.5B-Instruct | 0.5B | no disponible en la informacion | safetensors | no disponible en la informacion | Base del modelo; instrucciones generales en lugar de salida estricta |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la informacion | safetensors | no disponible en la informacion | Mismo ecosistema, mayor tamano; no destilado por el proyecto MT-25 |
| Llama 3.2 1B Instruct | ~1.2B | no disponible en la informacion | GGUF, safetensors | no disponible en la informacion | Alternativa generalista en rango cercano de tamano |

La comparacion en rendimiento no puede completarse con los datos disponibles: Weightless no publica resultados de benchmarks, y los modelos de referencia citados no cuentan con mediciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M es con perdida: la perplejidad y la precision en la tarea pueden caer respecto al checkpoint sin cuantizar. Validar contra los informes de `artifacts/benchmarks/` antes de trafico productivo.
- Ventana de contexto de 256 tokens segun la model card, muy inferior a la `num_ctx` de 2048 configurada en Ollama; no verificar la longitud real implica riesgo de degradacion silenciosa.
- Especializacion severa: fuera de la tarea JSON de cuatro claves y de `shell_pipeline_v1`, la calidad es desconocida y no hay evidencia de capacidades generalistas.
- Idioma: solo ingles declarado; no hay datos sobre multilingue.
- Riesgo de alucinacion en la salida estructurada: no hay verificador integrado en el modelo que garantice claves o tipos; la validacion debe hacerse en el consumidor.
- Evaluaciones aplazadas: sin resultados de GSM8K ni MBPP, y sin puerta de hardware `tier2_extreme_edge` cerrada.
- Exportaciones pendientes: int8 y ONNX no estan publicados.
- Licencia MIT: sin restricciones de uso comercial conocidas, pero se recomienda conservar los manifiestos SHA-256 para trazabilidad.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/MT-25/weightless-v0.18.0-gguf
- Repositorio fuente: https://github.com/MT25MB/Weightless
- Sitio web del proyecto: https://mt25mb.github.io/Weightless/
- Notas de version: docs/releases/v0.18.0-notes.md (en el repositorio)
- Modelfile de Ollama: docs/ollama/Modelfile (en el repositorio)
- Manifiesto SHA-256: docs/ollama/sha256-manifest.json (en el repositorio)
