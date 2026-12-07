# lxe/Qwen4-35B-A3B-OrcaRouter-Abliterated-q4x-overlay

## Resumen

Qwen4-35B-A3B-OrcaRouter-Abliterated-q4x-overlay es un artefacto de pesos muy compacto (2,89 MiB) publicado por el usuario lxe. No es un modelo completo, sino un overlay de proyecciones de escritura de rango 3 extraído del modelo abliterado `orcarouter/Qwen4-35B-A3B-abliterated-GGUF`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B` de Alibaba. Su función es permitir la selección en tiempo de ejecución del comportamiento "abliterado" (sin rechazos) sobre una instancia ya cargada del modelo base, sin necesidad de recargar pesos.

El overlay se aplica sobre el runtime `q4x` (repositorio del mismo autor) y modifica las proyecciones residuales de escritura del transformer mediante una transformación de la forma W' = (I - U3 U3^T) W, donde U3 es una base ortonormal de rango 3 en R^2048 que representa el subespacio de rechazo identificado por OrcaRouter. El artefacto contiene tensores `.B` ([2048, 3], F32) y `.s` (escalar 1.0) para las 122 matrices de escritura residual del modelo, que se materializan en 82 puntos de fusión en el runtime.

La relevancia de este modelo es metodológica más que de rendimiento: demuestra una técnica de extracción y aplicación de direcciones de rechazo a nivel de proyección de escritura, con verificación cruzada sobre 10 capas de atención completa en cuantización Q8_0. No obstante, el repositorio no contiene pesos del modelo base, no publica benchmarks y no documenta el proceso de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de proyecciones de escritura residual sobre transformer Qwen4-35B-A3B (arquitectura del base no detallada en la información disponible) |
| Parametros totales | No disponible para el overlay (2,89 MiB de tensores F32); el modelo base es Qwen4-35B-A3B (35B nominales según nomenclatura, no confirmado en la información) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere MoE con ~3B activos, no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Overlay en F32; el modelo base referenciado se distribuye en GGUF (Q8_0, BF16 mencionados) y formato q4x |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`orcarouter-edit.safetensors`), tensores `.B` [2048, 3] F32 y `.s` [1] F32 |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es el resultado de un diff algebraico entre los pesos BF16 de `blk.1.ple_value.weight` del modelo abliterado y el modelo base Qwen4-35B-A3B. De ese diff se recupera una base ortonormal de rango 3, U3 en R^2048, que define el subespacio de rechazo eliminado por OrcaRouter. La transformación aplicada es W' = (I - U3 U3^T) W con alpha = 1.0000, es decir, una proyección ortogonal que anula la componente de W en el subespacio de rechazo.

La extracción se valida con una relación señal-ruido de 213× sobre el suelo de mantisa BF16 y con un coseno de +0.999996 entre el vector de rechazo y la proyección u^T W. Además, se verifica de forma cruzada contra las 10 capas de atención completa en Q8_0 (`attn_output`), con cosenos parciales de 0.99999 en las tres componentes, y contra `ssm_out`, `ffn_down_shexp`, `ffn_down_exps` enrutadas y `token_embd`. Los tensores se distribuyen sobre las 122 matrices de escritura residual del modelo, que el runtime q4x fusiona en 82 sitios de ejecución.

No se documenta en la información disponible el proceso de entrenamiento del modelo base Qwen4-35B-A3B, ni el dataset, ni si hubo RLHF o DPO. Tampoco se detalla el método exacto con el que OrcaRouter obtuvo la dirección de rechazo original.

## Capacidades

- El overlay no aporta capacidades nuevas: modifica el comportamiento del modelo base al que se aplica, eliminando la componente de rechazo en las proyecciones de escritura residual.
- Selección en tiempo de ejecución: permite alternar entre el modelo base, la variante abliterada y combinaciones con otros overlays (por ejemplo, `styletune`) sin recargar pesos.
- Ajuste de intensidad en vivo: el parámetro de fuerza se puede modificar por petición (por ejemplo, `orcarouter=1.2`), lo que permite graduar el efecto del overlay.
- Compatibilidad con el runtime q4x: se integra mediante el flag `--writer-overlay` y se expone en el selector de modelos del WebUI.
- Capacidades del modelo base (generación de texto, razonamiento, código, tool calling, multilingüismo): no documentadas en la información disponible; dependen del modelo Qwen4-35B-A3B subyacente.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito para el modelo base en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: permite estudiar el efecto de eliminar un subespacio de rechazo de rango 3 sobre el comportamiento del modelo sin reentrenar, comparando respuestas con y sin overlay en la misma instancia.
- Evaluación de robustez de salvaguardas: útil para medir hasta qué punto una dirección de rechazo de baja dimensionalidad condiciona las respuestas del modelo, con verificación cuantitativa de la proyección aplicada.
- Despliegue con conmutación de variantes: en un servidor q4x con el modelo base cargado, permite servir distintas variantes de comportamiento por petición mediante el selector de modelos, sin coste de recarga.
- Experimentación con composición de overlays: combinable con overlays de estilo (`styletune`) para estudiar la interacción entre modificaciones de proyección de escritura y de cabeza de lenguaje.
- Reproducción de la metodología de extracción: el procedimiento de diff BF16, verificación por SNR y validación cruzada sobre capas Q8_0 sirve como plantilla para extraer direcciones similares de otros modelos abliterados.
- Docencia y divulgación técnica: ejemplo compacto (2,89 MiB) de cómo una transformación lineal de rango bajo sobre proyecciones de escritura altera el comportamiento global de un transformer de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la extracción: SNR de 213× sobre el suelo de mantisa BF16, coseno de +0.999996 entre el vector de rechazo y la proyección, y cosenos parciales de 0.99999 en las tres componentes sobre 10 capas de atención completa en Q8_0.

## Requisitos de hardware

- El overlay en sí ocupa 2,89 MiB en F32 y no requiere VRAM adicional significativa.
- Requiere una instancia del modelo base Qwen4-35B-A3B cargada en el runtime q4x; los requisitos de VRAM vienen determinados por ese modelo base, no por el overlay.
- VRAM estimada para el modelo base: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; dependen de la cuantización del modelo base (el repositorio de origen menciona GGUF Q8_0 y BF16).
- Despliegue: exclusivamente mediante el runtime q4x (`q4x serve` con `--writer-overlay`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lxe/Qwen4-35B-A3B-OrcaRouter-Abliterated-q4x-overlay | Overlay de proyecciones de escritura (2,89 MiB) | No aplica al overlay | No disponible | Apache 2.0 | Hugging Face, runtime q4x |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | Modelo abliterado completo en GGUF | 35B (nominal) | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base | 35B (nominal) | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo base: es un overlay que solo funciona con el runtime q4x y una instancia compatible de Qwen4-35B-A3B.
- El efecto del overlay es eliminar la componente de rechazo del modelo; esto puede producir respuestas sin salvaguardas en dominios sensibles y requiere evaluación propia antes de cualquier uso en producción.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe del modelo base ni de la variante abliterada.
- La licencia Apache 2.0 se declara para el overlay, pero el uso comercial depende también de las condiciones del modelo base y del modelo abliterado de origen, que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-07), sin validación externa conocida.
- No se documenta compatibilidad con otros runtimes de inferencia distintos de q4x.
- El tamaño del repo es 0.0 GB según Hugging Face, coherente con los 2,89 MiB del artefacto, pero conviene verificar la integridad de los tensores antes de usarlo.

## Enlaces

- Hugging Face del overlay: https://huggingface.co/lxe/Qwen4-35B-A3B-OrcaRouter-Abliterated-q4x-overlay
- Modelo abliterado de origen: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime q4x: https://github.com/lxe/q4x
