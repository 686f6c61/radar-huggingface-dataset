# anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-GGUF

## Resumen

Este repositorio distribuye una cuantización GGUF `Q4_K_M` del modelo `anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP`, un ajuste fino de rol (roleplay) en japonés construido sobre `wangzhang/gemma-4-31B-it-abliterated`, que a su vez deriva del Gemma 4 31B IT de Google. El modelo está pensado para conversaciones de rol multijugador y de formato largo en japonés, con un formato de salida propio que alterna narración marcada con `@*...*` y diálogo marcado con `@NombrePersonaje,texto`.

El autor advierte explícitamente en la model card que el resultado es deficiente ("This is garbage") y que hay un plan de reentrenamiento en marcha. Además, señala que el checkpoint publicado por defecto (`CP75`) probablemente rinde peor que un checkpoint intermedio (`CP50`) según evaluaciones aún en curso, y que el conjunto de entrenamiento está fuertemente sesgado hacia conversaciones con personaje femenino y usuario masculino (6 de 171 casos multijugador con personaje masculino, 0 de 171 en uno a uno).

El interés de esta ficha es doble: por un lado, documenta un caso de cuantización comunitaria de un modelo de rol en japonés con soporte de visión mediante proyector externo; por otro, sirve como ejemplo de las advertencias que conviene revisar antes de desplegar un ajuste fino de este tipo, dado que el propio autor desaconseja su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según model card; detalles internos no disponibles) |
| Parametros totales | 30.697.345.596 (≈30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como valor oficial; los ejemplos de despliegue usan `-c 16384`, `-c 12288` y `-c 3072` |
| Tipos de cuantizacion | `Q4_K_M` incluida en este repo; `Q2_K`, `Q3_K_S/M/L`, `IQ4_XS`, `Q4_K_S`, `Q5_K_S/M`, `Q6_K`, `Q8_0` en el repo comunitario de mradermacher |
| Idiomas soportados | japonés (`ja`) e inglés (`en`) según la model card; el campo de idiomas del repo figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo padre se distribuye en BF16 |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del Gemma 4 31B subyacente más allá de su naturaleza transformer. La model card sí aporta datos relevantes sobre el proceso de ajuste: se aplicó LoRA sobre el modelo base abliterado, manteniendo congelado el codificador de visión de 27 capas con los pesos originales (el modelo de 31B no incluye codificador de audio). El conjunto de entrenamiento consta de 171 conversaciones de rol en japonés, con un sesgo marcado hacia la perspectiva de usuario masculino y personaje femenino; solo 6 de esas 171 son conversaciones multijugador con personaje masculino y ninguna es uno a uno con personaje masculino.

El formato de salida entrenado alterna narración con prefijo `@*...*` y diálogo con prefijo `@NombrePersonaje,`, y la model card menciona que el modelo base emplea `final_logit_softcapping=30.0`, un detalle relevante para calibrar samplers. No se especifica el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación arquitectónica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional orientada a rol en japonés, con formato de narración y diálogo por personaje.
- Roleplay multijugador con separación de personajes mediante prefijos `@NombrePersonaje,`.
- Conversaciones de formato largo (long-form roleplay) según la model card.
- Soporte de visión mediante proyector externo `mmproj` (el codificador de visión se mantiene congelado en los pesos base), lo que permite roleplay fundamentado en imágenes.
- Soporte de tool calling a través de `llama-server` con `--jinja` (el ejemplo B de la model card combina tool calling y visión).
- Capacidad multilingüe limitada a japonés e inglés según los metadatos declarados.
- No se documentan capacidades específicas de razonamiento, matemáticas o generación de código, ni un modo de pensamiento explícito.

## Casos de uso

- Roleplay conversacional en japonés con múltiples personajes: el modelo está entrenado para alternar narración y diálogo con prefijos de personaje, lo que permite construir escenas con varios interlocutores en una sola respuesta.
- Narrativa interactiva de formato largo: la ventana de contexto configurable (hasta 16K tokens en los ejemplos del autor) permite mantener el hilo de una historia con trasfondo acumulado.
- Roleplay fundamentado en imágenes: adjuntando el `mmproj` compatible (`mmproj-F16.gguf` de unsloth, verificado por el autor), el modelo puede describir o reaccionar a imágenes dentro de una escena.
- Prototipado de asistentes de personaje para aplicaciones de ocio: el formato de salida estructurado facilita el parseo de narración y diálogo en un frontend.
- Evaluación de ajustes finos comunitarios: sirve como caso de estudio de cuantización GGUF, despliegue en `llama-server` y comparación entre checkpoints (`CP50` frente a `CP75`).
- Experimentación con tool calling en `llama-server`: el ejemplo B de la model card muestra una configuración conjunta de visión y herramientas, útil para probar pipelines de agentes sencillos.
- Despliegue en hardware modesto: la cuantización `Q4_K_M` (17,40 GiB) permite ejecución en una GPU de 24 GB con contexto reducido (`-c 3072` en una L4 según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones comparativas entre checkpoints (`CP50` frente a `CP75`) aún en curso, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni métricas de rol.

## Requisitos de hardware

- VRAM estimada: `Q4_K_M` ocupa 17,40 GiB en disco; con contexto de 16K y `-ngl 99` el autor verificó funcionamiento en `NVIDIA Tesla T4 × 2`. Con visión (`mmproj-F16.gguf`, 1.143,4 MiB) y `-c 12288`, el consumo total medido es de 22.162 MiB.
- GPU recomendadas: el autor cita `NVIDIA Tesla T4 × 2` como plataforma verificada y `NVIDIA L4` (24 GB) para texto con contexto reducido (`-c 3072`). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de la cuantización `Q4_K_M` (17,40 GiB) requeriría al menos 24 GB de VRAM para texto con contexto corto, por lo que una RTX 4090 (24 GB) sería el mínimo plausible, aunque no está verificado.
- Opciones de despliegue: `llama.cpp` / `llama-server` (con `--jinja` para la plantilla de chat y `--mmproj` para visión). La model card menciona `vLLM` y `transformers` como alternativas para aplicar un subconjunto de parámetros de muestreo, pero los ejemplos verificados son de `llama-server`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`gemma-4-31B-it-abliterated-Japanese-RP-GGUF`) | ≈30,7B | no disponible (ejemplos hasta 16K) | Rol en japonés, abliterado, visión vía `mmproj` | Apache 2.0 | GGUF en HF |
| `anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP` (padre BF16) | ≈30,7B | no disponible | Mismo ajuste, pesos completos | Apache 2.0 | BF16 en HF |
| `wangzhang/gemma-4-31B-it-abliterated` | ≈30,7B | no disponible | Base abliterada sin ajuste de rol japonés | no disponible en la información | HF |
| `google/gemma-4-31B-it` | ≈30,7B | no disponible | Modelo instructivo general de Google | no disponible en la información | HF (incluye QAT `q4_0` GGUF) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El propio autor califica el resultado como deficiente ("This is garbage") y anuncia un plan de reentrenamiento; no se recomienda su uso en producción.
- El checkpoint publicado por defecto (`CP75`) podría rendir peor que `CP50` según evaluaciones en curso; la model card advierte que el README podría quedar obsoleto.
- Sesgo de dataset: entrenado casi exclusivamente con perspectiva de usuario masculino y personaje femenino (6 de 171 multijugador con personaje masculino, 0 de 171 uno a uno). El rol orientado a usuario femenino no está evaluado en fluidez ni consistencia a largo plazo.
- Riesgo de alucinación: no cuantificado en la información disponible; es un ajuste fino sobre un modelo instructivo con datos limitados (171 conversaciones), lo que aumenta el riesgo de deriva fuera del formato entrenado.
- La etiqueta `not-for-all-anecdotes` no aplica; la etiqueta real es `not-for-all-audiences`, que indica contenido no apto para todas las audiencias. Conviene filtrar su uso en entornos públicos.
- El proyector de visión no está incluido en este repo (`--mmproj` se omitió durante la conversión con código de salida 1); debe descargarse por separado desde `unsloth/gemma-4-31B-it-GGUF` o desde el repo oficial de Google.
- Licencia Apache 2.0 declarada, pero el modelo base y el proceso de abliteración pueden introducir obligaciones adicionales no detalladas; conviene revisar las licencias de los modelos padre antes de uso comercial.
- Idiomas limitados a japonés e inglés según la model card; el rendimiento en otros idiomas no está documentado.
- El formato de salida depende de la plantilla de chat de Gemma 4 IT y de `--jinja`; sin esa configuración el parseo de `@NombrePersonaje,` puede fallar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-GGUF
- Modelo padre (BF16): https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP
- README en japonés: https://huggingface.co/anaaaaaa13421312/gemma-4-31B-it-abliterated-Japanese-RP-GGUF/blob/main/README_ja.md
- Modelo base abliterado: https://huggingface.co/wangzhang/gemma-4-31B-it-abliterated
- Cuantizaciones comunitarias (mradermacher): https://huggingface.co/mradermacher/gemma-4-31B-it-abliterated-Japanese-RP-GGUF
- GGUF oficial de Gemma 4 31B IT (unsloth): https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- GGUF QAT oficial de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
