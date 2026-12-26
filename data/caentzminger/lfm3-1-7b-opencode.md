# caentzminger/LFM3-1.7B-opencode

## Resumen

LFM3-1.7B-opencode es un modelo de lenguaje de 1.728.801.536 parámetros resultado de fusionar el adaptador LoRA de harness-hub/LFM3-1.7B-opencode sobre el modelo base LiquidAI/LFM3-1.7B. El autor de la ficha en Hugging Face es caentzminger, que publica la fusión en precisión FP32 siguiendo la fórmula `W + (alpha / r) * B @ A`.

Se trata de una variante orientada a tareas de codigo y de asistente conversacional (la etiqueta "opencode" indica una especialización en ese dominio), pensada para su uso con la librería transformers y con el código personalizado del modelo base, lo que exige `trust_remote_code=True`. Por tamaño, es un modelo compacto apto para ejecución en GPU de consumo, útil para flujos de generación de texto y automatización de edición de código.

Su relevancia es limitada y debe evaluarse con cautela: el repositorio no tiene descargas ni likes, no se han publicado resultados de benchmarks de la tarea, y la model card advierte explícitamente de que no se ha re-evaluado el rendimiento de la tarea tras la fusión. Debe tratarse como un artefacto experimental de reproducibilidad del merge, no como un modelo validado en producción.

## Especificaciones técnicas

| Paramétro | Valor |
|---|---|
| Arquitectura | Transformer basada en LiquidAI/LFM3-1.7B (código personalizado, requiere `trust_remote_code=True`) |
| Parámetros totales | 1.728.801.536 (~1.7B) |
| Parámetros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en FP32; la cuantización depende de herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), uso comercial limitado por umbral |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos: parte de LiquidAI/LFM3-1.7B (revisión `f72dfe953f534820b0cbbbff63b003fd2d43ced5`) y le incorpora el adaptador LoRA de harness-hub/LFM3-1.7B-opencode (revisión `a10630d0bff34b1a77f258174392a16662256993`) mediante la operación `W + (alpha / r) * B @ A`, almacenando el resultado en FP32. No se ha realizado un entrenamiento adicional sobre el modelo fusionado; el adaptador original sí constituye el ajuste específico del dominio opencode.

La model card incluye una verificación de fidelidad de la fusión frente a PEFT `merge_and_unload` en float32 sobre tres prompts cortos: coincidencia del token top del 100,0 %, diferencia máxima de pesos de 1,5e-08 y diferencia máxima de logits de 1,1e-04. Existe un fichero `MERGE_PROVENANCE.json` con los checksums y detalles del merge. La comparación de transformers indica carga correcta con la versión 5.27.1 y fallo de importación con la 5.12.1.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation).
- Especialización en tareas de codigo y asistencia tipo opencode, según la etiqueta del adaptador y del repositorio.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional de código: el modelo genera código y mantiene conversación multi-turno con transformers, lo que permite integrarlo en un asistente de programación local.
- Edición y refactorización de código en flujos tipo opencode: al proceder de un adaptador específico para ese dominio, puede emplearse en tareas de edición asistida dentro de herramientas de desarrollo con requisitos ligeros de hardware.
- Ejecución local en GPU de consumo: sus ~1.7B parámetros permiten desplegarlo en una RTX 4090 o tarjetas similares con cuantización de terceros para prototipos.
- Evaluación comparativa de fusiones LoRA: sirve como caso de referencia reproducible para validar procedimientos de merge (`MERGE_PROVENANCE.json` y `VERIFY.json`).
- Generación de texto general en pipelines de transformers: permite pruebas de la API de generación con código personalizado y `trust_remote_code=True`.
- Base para experimentos de ajuste posterior: al estar en FP32, puede seguirse afinando o cuantizando con herramientas como PEFT, llama.cpp o transformers sobre el checkpoing fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el rendimiento de la tarea no fue re-evaluado tras la fusión y remite a la tarjeta del adaptador original de harness-hub para resultados y limitaciones. No hay cifras de MMLU, HumanEval, GSM8K ni similares en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 6,9 GB para pesos (1.728.801.536 parámetros a 4 bytes) más el overhead de KV cache y activaciones; para un modelo de este tamaño un despliegue en BF16 reduciría los pesos a ~3,5 GB si el checkpoint se convierte.
- GPU recomendadas: A100, H100 o RTX 4090 para FP32/BF16; tarjetas de 8-12 GB serían insuficientes en FP32 y aptas tras cuantización a 8/4 bits.
- Cabe en GPU de consumo: en RTX 4090 con cuantización; en FP32 requiere aproximadamente 7 GB de pesos más overhead, lo que normalmente excede GPUs de 8 GB.
- Opciones de despliegue: transformers con código personalizado (`trust_remote_code=True`, verificado con la versión 5.27.1). vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible; deben verificarse por la dependencia del código personalizado del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-opencode | 1.728.801.536 | no disponible | no disponible (sin benchmarks) | LFM Open License v1.0 | Hugging Face, 0 descargas, 0 likes |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base en Hugging Face |
| harness-hub/LFM3-1.7B-opencode | no disponible | no disponible | no disponible en los datos (remite a la tarjeta del adaptador) | no disponible | Adaptador LoRA en Hugging Face |

No se proporcionan otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no documenta sesgos ni composición de datos.
- Riesgo de alucinación: no evaluado; no hay benchmarks que cuantifiquen su fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: LFM Open License v1.0, con uso comercial limitado por el umbral que define; debe revisarse `LICENSE` antes de cualquier uso comercial.
- Dependencia de código personalizado: requiere `trust_remote_code=True` y transformers 5.27.1 o superior; falla la importación en 5.12.1.
- Repositorio sin validación de la comunidad: 0 descargas y 0 likes; el autor advierte que no re-evaluó el rendimiento de la tarea tras la fusión.
- Fusión en FP32: el tamaño del repositorio (6,9 GB) es mayor que el de un checkpoint en BF16; revise espacio en disco y ancho de banda de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/caentzminger/LFM3-1.7B-opencode
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA original: https://huggingface.co/harness-hub/LFM3-1.7B-opencode
- Licencia: LICENSE en el repositorio del modelo (LFM Open License v1.0)
