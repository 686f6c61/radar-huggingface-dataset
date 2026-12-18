# bmongtangco/qwen4-35b-a3b-iqr-v4-radiance

## Resumen

`bmongtangco/qwen4-35b-a3b-iqr-v4-radiance` es un repositorio de conversión de pesos, no un modelo entrenado desde cero. Contiene builds auto-convertidas del modelo `Qwen/Qwen4-35B-A3B` en el formato propietario `.rad` de la herramienta Radiance 2.5.0 (`rad-convert`), generadas por el usuario `bmongtangco` con asistencia de un agente automatizado. El repositorio ocupa 42,6 GB y aloja dos artefactos principales: una build IQ8R sin calibración (54,52 GiB) y una build IQR-V4 con gramáticas públicas de calibración (39,57 GiB).

El modelo subyacente es un Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura estándar de Qwen. La model card documenta el proceso de conversión, verificación estructural y pruebas en GPU, pero no incluye la ficha técnica del modelo original ni datos de evaluación. Es relevante para desarrolladores que trabajen con el runtime Radiance y necesiten pesos cuantizados reproducibles con hashes SHA-256 verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del modelo base Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B (según sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 1M tokens declarados (la model card indica "full 1M declared context retained"); pruebas realizadas a 262k |
| Tipos de cuantizacion | IQ8R (data-free), IQR-V4 con gramáticas públicas, RTN nativo, i8/fwht128, E4M3 para PLE, BF16 para visión |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.rad` (contenedor Radiance 2.5.0); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) es un transformer MoE de 35B totales con 3B activos, según la convención de nombres de Qwen. La model card del repositorio no describe la arquitectura interna ni los datos de entrenamiento del modelo original; toda la información técnica disponible se refiere al proceso de conversión.

El proceso de conversión ejecutado con `rad-convert` de Radiance 2.5.0 produjo dos rutas: Route A (IQ8R, sin calibración, 19 reglas, ~40 min en CPU con 8 hilos) y Route C (IQR-V4 con gramáticas públicas `grams-long` de 17,6 GiB y 35 reglas más 6 overrides, ~98 min con asistencia GPU). Route B se abandonó por un fallo determinista en el sellado del contenedor cuando se usa el camino de fallback GPTQ sin Hessian. La build Route C desvía del reference en el bloque `blk.40` (bloque MTP de draft): usa i8/fwht128 RTN nativo en lugar de trellis u3/u4, con un incremento de tamaño del 1,0 % respecto al reference. El bloque PLE (19,07 GiB en E4M3) y los 167 pesos de visión en BF16 coinciden con el reference.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B (no detalladas en la model card).
- Soporte de contexto largo: 1M tokens declarados, verificado en pruebas a 262k con KV en i8.
- Decodificación especulativa: el bloque MTP (`blk.40` y pesos `mtp.*`) está presente en ambas builds, lo que habilita draft especulativo (la prueba usó `spec 3`).
- Capacidades multimodales: 167 tensores `v.*` en BF16 correspondientes a la torre de visión, presentes en ambas builds.
- Tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue con el runtime Radiance: las builds `.rad` están diseñadas para cargarse directamente con Radiance 2.5.0; el repositorio incluye hashes SHA-256 verificados para reproducibilidad en producción.
- Inferencia de contexto largo: con 1M tokens declarados y KV en i8, el modelo es adecuado para tareas de resumen de documentos extensos o análisis de repositorios completos en una sola pasada.
- Decodificación especulativa en GPU: el bloque MTP incluido permite acelerar la generación mediante draft especulativo (configuración de prueba: `spec 3`), útil en servicios de chat de baja latencia.
- Evaluación comparativa de cuantizaciones: al incluir dos builds (IQ8R sin calibración e IQR-V4 con gramáticas), el repositorio sirve para medir el impacto de la calibración en calidad y tamaño (54,52 GiB frente a 39,57 GiB).
- Reproducción de pipelines de conversión: la model card documenta comandos, flags, tiempos y causas raíz de fallos, útil para equipos que conviertan modelos Qwen a formato Radiance.
- Investigación sobre fallos de sellado en cuantizadores: el repositorio documenta un bug determinista de `rad-convert` 2.5.0 en el camino GPTQ sin Hessian, con reproducción y workaround.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de conversión y de la fase de prueba:

| Métrica | Valor |
|---|---|
| Tamaño build IQ8R (Route A) | 54,52 GiB (58.538.754.048 bytes) |
| Tamaño build IQR-V4 (Route C) | 39,57 GiB (42.586.480.640 bytes), +1,0 % vs reference |
| Tiempo Route A (CPU, 8 hilos) | ~40 min |
| Tiempo Route C (GPU-assisted) | ~98 min (5.865 s) |
| Pico RSS | ~19,4 GiB |
| Diferencia estructural vs reference | 0 líneas en `rad-info --meta` (Route C) |
| Prueba de inferencia | GPU B, Radiance 2.5.0, 262k ctx, KV i8, 4 secuencias, spec 3 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los contenedores (39,57 GiB y 54,52 GiB) da una cota inferior para cargar los pesos completos en memoria.
- GPU recomendadas: no disponible; la fase de prueba se ejecutó en una GPU identificada como "GPU B" sin modelo especificado.
- GPU de consumo: no confirmado; el tamaño de los pesos supera la VRAM de la mayoría de tarjetas consumer (RTX 4090 con 24 GB no puede cargar el contenedor completo).
- Opciones de despliegue: Radiance 2.5.0 (`rad-convert`, `rad-info`, `flash-rad`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la fase de prueba del reference duró 2 min 22 s y la del self 1 min 58 s, sin más detalle de la carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-iqr-v4-radiance (este repo) | 35B totales / ~3B activos | 1M declarados | no disponible | `.rad` | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | safetensors (106 GiB BF16) | Hugging Face (referencia) |
| qwen4-35b-a3b-iqr-v4.rad (reference local) | 35B totales / ~3B activos | 1M | no disponible | `.rad` (42,17 GB) | Referencia local citada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Licencia no especificada: la model card no indica la licencia de los pesos ni del modelo base, lo que impide confirmar si el uso comercial está permitido.
- Formato propietario: los pesos solo son utilizables con el runtime Radiance 2.5.0; no son compatibles con vLLM, llama.cpp, Ollama ni transformers estándar.
- Desviación conocida en `blk.40`: la build Route C usa i8/fwht128 RTN nativo en el bloque MTP en lugar de trellis u3/u4, lo que puede afectar la calidad de la decodificación especulativa.
- Bug documentado en `rad-convert` 2.5.0: el camino GPTQ sin Hessian rompe el sellado del contenedor; el workaround aplicado (overrides a RTN nativo) está documentado pero no es la configuración del reference.
- Paridad de plantilla de chat: la model card indica que la paridad de chat-template "to be confirmed at API in the test phase"; no hay confirmación final.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado evaluaciones de calidad del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni evidencia de uso en producción.
- El contenido de la model card describe un proceso de conversión ejecutado por un agente automatizado, con decisiones aprobadas por el usuario; no es una ficha técnica oficial del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bmongtangco/qwen4-35b-a3b-iqr-v4-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`)
- Herramienta de conversión: `docker.io/stilldeadcode/radiance:2.5.0` (referenciada en la model card)
- Gramáticas de calibración: `gostar77` `grams-long/` (referenciadas en la model card; sin URL directa)
- Documento de bug: `BUG-report-seal-draft.md` (no enviado, citado en la model card)
