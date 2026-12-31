# modrun/Muse-Glimmer-1.5-30B-assistant-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-assistant-MLX-4bit es una cuantización affine de 4 bits del drafter especulativo DFlash-2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`), convertida por modrun en TweakLabs para su uso en Apple Silicon mediante la librería MLX. No es un modelo generativo completo, sino un modelo auxiliar de decodificación especulativa: propone tokens candidatos que un modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar el resultado greedy.

El artefacto pesa 1,87 GB en un único `model.safetensors` con tensores alineados a 16 bytes, y emplea cuantización affine de 4 bits con `group_size=64` y escalas/sesgos en BF16 en las proyecciones lineales de `fc`, `self_attn` y `mlp` de sus 5 capas. Los 45 tensores de `candidate_selector` (`hidden_projection`, `predecessor_codebook`, `successor_codebook`), las convoluciones de atención y MLP y las normalizaciones se mantienen en BF16 para maximizar la tasa de aceptación.

Su relevancia es práctica: el autor reporta hasta 101,0 tok/s en extracción de JSON y 74,5 tok/s en código Python sobre un Apple M5 Max de 128 GB emparejado con `modrun/Muse-Glimmer-1.5-30B-MLX-8bit` en `river v0.2.0` con `block_size=16`, lo que supone entre 2,9 y 6,6 veces la velocidad del modelo 8-bit sin drafting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (drafter especulativo de 5 capas con proyecciones lineales, convoluciones y `candidate_selector`) |
| Parametros totales | No disponible (el nombre comercial indica 30B, pero el recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos a partir de él) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, `group_size=64`, escalas y sesgos en BF16; resto de tensores en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta incluido en el repositorio) |
| Formato de pesos | safetensors (MLX, alineación de 16 bytes, 0 tensores desalineados), 1,87 GB |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo DFlash-2 de 5 capas. Cada capa combina proyecciones lineales `self_attn` y `mlp` cuantizadas a 4 bits affine con convoluciones (`attention_conv`, `mlp_conv`) y normalizaciones en BF16. El módulo `candidate_selector` aporta `hidden_projection`, `predecessor_codebook` y `successor_codebook` (45 tensores en total), todos en BF16 para no degradar la aceptación de candidatos. La cabeza `fc` también se cuantiza a 4 bits.

La cuantización es de tipo affine con `group_size=64` y escalas/sesgos en BF16, empaquetada en safetensors alineados a 16 bytes para permitir carga zero-copy en Metal. No se dispone de información sobre el dataset de entrenamiento del drafter original, el número de tokens, la composición de datos ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de atención más allá del propio esquema de decodificación especulativa por bloques (`block_size=16` en la configuración medida).

## Capacidades

- Decodificación especulativa por bloques de hasta 16 tokens, con paridad greedy exacta (sin pérdida) respecto al modelo objetivo 8-bit.
- Aceleración de generación en tareas de extracción de JSON, programación en Python y razonamiento matemático en modo `low`.
- Integración con el motor `river` (v0.2.0) para Apple Silicon vía MLX y Metal.
- Carga zero-copy de pesos en memoria unificada de Apple Silicon.
- No es un modelo de chat ni de generación autónoma: requiere un modelo objetivo emparejado.
- Soporte de tool calling, agentes, visión, audio o multilingüismo: no disponible en la documentación.

## Casos de uso

- Extracción estructurada de JSON en local: emparejado con el modelo 8-bit mediante `river`, alcanza 101,0 tok/s con 13,3 tokens por ciclo, lo que lo hace adecuado para pipelines de parsing de documentos o respuestas de API en un Mac con memoria unificada.
- Asistente de código en el IDE sobre Apple Silicon: con 74,5 tok/s y 10,1 tokens por ciclo en Python, permite completar y refactorizar código de forma interactiva sin salir del equipo.
- Razonamiento matemático de baja latencia: el modo `low` reporta 44,5 tok/s (2,9 veces la velocidad del 8-bit sin drafting), útil en resolución de problemas paso a paso donde la latencia percibida importa.
- Servicio de inferencia local en un M5 Max de 128 GB: el drafter de 1,87 GB libera presupuesto de memoria frente a un drafter en BF16 y permite mantener en residencia el modelo objetivo 8-bit junto con otras cargas.
- Evaluación de estrategias de decodificación especulativa: sirve como referencia reproducible para investigar tasas de aceptación, `block_size` y trade-offs de cuantización en drafter.
- Prototipado de aplicaciones de agentes con verificación estricta: la paridad greedy exacta evita deriva en salidas deterministas cuando se exige reproducibilidad en CI.
- Despliegue en entornos sin GPU dedicada: el formato MLX 4-bit está pensado para GPUs integradas de Apple, sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos medidos por el autor son de rendimiento (velocidad de decodificación) en un Apple M5 Max de 128 GB con `modrun/Muse-Glimmer-1.5-30B-MLX-8bit` y `river v0.2.0`, `block_size=16`:

| Tarea | Tokens/s | Tokens/ciclo | Aceleración vs. 8-bit sin drafting |
|---|---|---|---|
| Extracción de JSON | 101,0 | 13,3 | 6,6x |
| Programación en Python | 74,5 | 10,1 | 4,7x |
| Razonamiento matemático (low) | 44,5 | No disponible | 2,9x |

## Requisitos de hardware

- Dispositivos Apple Silicon (MLX + Metal). El autor midió sobre un Apple M5 Max con 128 GB de memoria unificada.
- Tamaño del artefacto del drafter: 1,87 GB en disco. Requiere además el modelo objetivo emparejado `modrun/Muse-Glimmer-1.5-30B-MLX-8bit` (tamaño no disponible en la información proporcionada).
- No cabe en GPUs NVIDIA ni CUDA de forma nativa con MLX; para desplegar sobre CUDA sería necesario convertir a otro formato, no disponible.
- Opciones de despliegue: `river` (v0.2.0) sobre MLX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput reportados exclusivamente en la configuración anterior; no hay datos para otros chips ni otras longitudes de bloque.

## Comparativa con modelos similares

No se dispone de información sobre otros drafters especulativos o cuantizaciones MLX comparables en la documentación proporcionada. Como único punto de comparación interno está el propio modelo objetivo 8-bit contra el que se midió la aceleración:

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit (drafter) | No disponible | No disponible | Hasta 6,6x sobre 8-bit sin drafting | Apache 2.0 | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-MLX-8bit (objetivo) | No disponible (nombre comercial 30B) | No disponible | Línea base | No disponible en esta ficha | Hugging Face (MLX) |
| Otros drafters especulativos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es autónomo: sin el modelo objetivo emparejado no genera texto útil; su salida depende de la verificación del objetivo.
- Los datos de rendimiento provienen de un solo dispositivo (Apple M5 Max, 128 GB) y una sola versión de motor (`river v0.2.0`), por lo que no son extrapolables a otros chips Apple ni a GPUs NVIDIA.
- No hay información sobre sesgos, riesgos de alucinación ni calidad lingüística del drafter, ya que se validó con paridad greedy respecto al objetivo.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- La licencia Apache 2.0 va acompañada de `USAGE_POLICY.md` de Meta en el repositorio; conviene revisar condiciones adicionales de uso antes de producción.
- El recuento de parámetros no está verificado y el nombre del modelo no debe usarse para inferir requisitos de VRAM del drafter.
- Repositorio con 0 descargas y 1 like y creado el mismo día de la consulta: uso en producción desaconsejado hasta validación propia.
- Solo compatible con Apple Silicon/MLX de forma nativa; no hay formatos GGUF u otras alternativas documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo emparejado: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-8bit
- Autor: https://huggingface.co/modrun
- TweakLabs: https://tweaklabs.org
- Repositorio del motor river: https://github.com/tweak-labs/river
- Página de river: https://tweaklabs.org/river/
