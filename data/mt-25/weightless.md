# MT-25/Weightless

## Resumen

Weightless Tier 2 es un modelo de lenguaje pequeno (0,5B parametros) desarrollado por MT-25, destilado a partir de un profesor local de mayor tamano (`qwen3.8:27b` ejecutado en Ollama) y publicado como archivos GGUF cuantizados. Está construido sobre la base de Qwen2.5-0.5B-Instruct y no se presenta como un modelo generalista, sino como un "studen model" especializado en tareas estrechas y verificables: en concreto, transformar una peticion en lenguaje natural en un objeto JSON estricto con las claves `event`, `user`, `ip` y `timestamp`, o en una pipeline POSIX de shell en una sola linea bajo reglas de formato cerradas.

El proyecto sigue una filosofia de "destilacion verificada": el profesor genera respuestas, un verificador estricto las filtra y solo las que pasan se usan como datos de entrenamiento. El sesgo de diseno es claro: modelos sub-1B ejecutables en hardware de consumo, sin red ni suscripcion, con puertas de evaluacion deterministas y auditables. Su relevancia ahora, para el desarrollador practico, es que ofrece un artefacto cuantizado de ~380 MB para tareas de normalizacion estructurada de bajo coste, aunque con un contexto efectivo muy reducido y una cobertura de benchmarks pendiente.

El repo ocupa 2,4 GB e incluye varias cuantizaciones (Q4_K_M, Q8_0, IQ4_XS, IQ2_M) y manifiestos SHA-256 para verificar integridad. La licencia es MIT y solo se declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B (tier 2, segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max context declarado en la tabla del archivo); num_ctx por defecto en Ollama: 2048 |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_XS, IQ2_M (GGUF); int8 y ONNX pendientes/no exportados |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only estandar, y se refina mediante destilacion supervisada desde un profesor de 27B (`qwen3.8:27b`) ejecutado en Ollama con `enable_thinking=false`, `think_strip=true`, `seed=42`, `max_tokens=64` y un timeout de 120 s. El pipeline de datos es cerrado y verificable: el profesor produce respuestas, un verificador estricto descarta las que no cumplen el contrato (JSON single-line con claves fijas, o pipeline POSIX con restricciones de longitud, comandos permitidos, sin redirecciones ni encadenamiento), y solo las validadas entran en el conjunto de entrenamiento.

El conjunto de datos del profesor es pequeno y esta documentado con hashes: 45 registros sin solapamiento entre shards (M4 baseline: 5; Smoke: 15; Calibration: 25, con estado `CALIBRATION_VALID_UNPROMOTED`). No se reporta numero de tokens de entrenamiento ni composicion detallada del dataset. La tarea se identifica como `shell_pipeline_v1` (pipeline POSIX de una linea, maximo 240 caracteres, sin fences ni backticks, al menos dos etapas separadas por pipe, comandos permitidos por etapa, sin redireccion ni encadenamiento) y el prompt de sistema define la conversion a JSON con claves `event`, `user`, `ip`, `timestamp`. No se documenta uso de RLHF o DPO.

## Capacidades

- Generacion de texto con formato restringido: produce objetos JSON de una linea con claves exactas.
- Transformacion de peticiones en lenguaje natural a pipelines de shell POSIX bajo reglas cerradas de sintaxis.
- Salida estructurada (structured output) como modo principal, con temperatura 0.0 por defecto en Ollama.
- Razonamiento de una sola pasada, sin modo "pensamiento" activado (`enable_thinking=false`).
- Conversacion en ingles (tag `conversational`).
- Soporte de ejecucion via Ollama con Modelfile incluido en el repositorio.
- Tool calling: no disponible.
- Soporte de agentes y razonamiento multietapa: no disponible.
- Multilingue: no; solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Normalizacion de eventos de ingesta: convertir registros en lenguaje natural (alertas, notas de operador) en JSON con `event`, `user`, `ip` y `timestamp`, consumible directamente por un pipeline de logging o SIEM.
- Clasificacion y extraccion en pipelines de seguridad: parsear descripciones de incidentes a campos estructurados antes de almacenarlos en una base de datos de eventos, aprovechando la salida de una sola linea y el determinismo con temperatura 0.
- Generacion asistida de comandos de shell: traducir peticiones tipo "lista los archivos mas grandes del directorio" a una pipeline POSIX de una linea con comandos permitidos, sin redireccion, apta para un catalogo controlado.
- Validacion en entornos aislados: ejecutar el modelo en un portatil o servidor sin red, sin suscripcion y con artefactos auditables por SHA-256, como capa de transformacion determinista antes de un componente mas grande.
- Prototipado de un pipeline de destilacion verificada: usar el esquema profesor-verificador-alumno documentado como plantilla para construir sub-modelos especializados en otras tareas estrechas.
- Filtrado previo en CI: transformar mensajes de error o commit en una estructura JSON minima para clasificar builds fallidos sin depender de un modelo remoto.
- Configuracion de asistentes en Ollama: servir el modelo como endpoint local para tareas de conversion de formato en flujos batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion `gsm8k_v1` (matematicas) y `mbpp_v1` (ejecucion de codigo) tiene waivers diferidos por falta de sandbox de ejecucion, y que la puerta de hardware `tier2_extreme_edge` sigue pendiente. Se recomienda validar contra los informes en `artifacts/benchmarks/` antes de servir trafico en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,33-0,53 GB solo para los pesos segun cuantizacion (IQ2_M: 328,6 MB; IQ4_XS: 349,4 MB; Q4_K_M: 397,8 MB; Q8_0: 531,1 MB), mas el overhead de contexto y runtime de llama.cpp/Ollama.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer con >=2 GB de VRAM. No requiere A100 ni H100.
- Cabe en consumer GPU: si, en cualquier tarjeta moderna; tambien es viable en CPU (perfil `tier1_constrained_cpu` publicado).
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF. TGI y vLLM no se mencionan como soportados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El unico parametro temporal documentado es el timeout del profesor (120 s) durante la generacion de datos, no la inferencia del alumno.
- Nota: la puerta de hardware `tier2_extreme_edge` (objetivo 50M o menos, tflite/int8, dispositivo de 512 MB, `--enforce-ram-gb`) esta pendiente y no debe darse por satisfecha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MT-25/Weightless Tier 2 | 0,5B | 256 tokens (num_ctx Ollama 2048) | Benchmarks no publicados | MIT | GGUF (Q4_K_M, Q8_0, IQ4_XS, IQ2_M); int8/ONNX pendientes |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens (segun model card del base) | No medido en esta ficha | Apache 2.0 (segun el base) | Safetensors/GGUF en Hugging Face |
| Modelos sub-1B especializados en JSON | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos verificados en la informacion proporcionada; cualquier comparacion numerica deberia hacerse contra los informes de `artifacts/benchmarks/` del propio repositorio.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M es con perdida; la perplejidad y la precision de tarea pueden caer respecto al checkpoint sin cuantizar.
- El contexto efectivo es de 256 tokens, muy reducido: no apto para conversaciones largas ni documentos extensos.
- Solo ingles; no hay soporte multilingue.
- Riesgo de alucinacion en la generacion de comandos de shell o JSON malformado: no hay benchmarks publicados que acoten la tasa de error.
- Conjunto de entrenamiento muy pequeno (45 registros del profesor) y con un shard de calibracion en estado `CALIBRATION_VALID_UNPROMOTED`, lo que limita la generalizacion a entradas fuera de distribucion.
- El campo `num_ctx: 2048` del Modelfile es superior al max context declarado (256 tokens); conviene verificar el comportamiento real con entradas cercanas al limite.
- Evaluaciones de matematicas (gsm8k_v1) y ejecucion de codigo (mbpp_v1) diferidas por falta de sandbox: no hay evidencia de estas capacidades.
- La puerta de despliegue en dispositivo extremo (`tier2_extreme_edge`) no esta cerrada.
- Licencia MIT: permite uso comercial, pero no hay garantia de idoneidad ni soporte; el software se ofrece "tal cual".
- Antes de servir trafico en produccion, validar contra los informes de benchmarks del repositorio y comprobar los hashes SHA-256 (`SHA256SUMS.txt`).

## Enlaces

- Hugging Face: https://huggingface.co/MT-25/Weightless
- Repositorio GitHub: https://github.com/MT25MB/Weightless
- Sitio web: https://mt25mb.github.io/Weightless/
- Notas de version: docs/releases/v0.18.0-notes.md (en el repositorio)
- Modelfile de Ollama: docs/ollama/Modelfile (en el repositorio)
- Manifiesto SHA-256: docs/ollama/sha256-manifest.json (en el repositorio)
