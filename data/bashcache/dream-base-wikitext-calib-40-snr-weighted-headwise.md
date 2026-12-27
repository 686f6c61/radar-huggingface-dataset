# BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise

## Resumen

`BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise` es un checkpoint podado (pruned) del modelo `Dream-org/Dream-v0-Base-7B`, un modelo base de tipo transformer con objetivo de difusion sobre texto (family Dream v0). El autor, BashCache, publica unicamente los pesos resultantes de aplicar una poda estructurada con puntuaciones SNR-weighted K-FAC calibrada sobre WikiText-2, con una esparsidad objetivo del 43 % en los pesos de atencion y MLP. La atencion se puntua por cabeza (headwise) y el MLP por canal (channelwise), de modo que las capas MLP resultantes tienen anchos intermedios por capa distintos.

El checkpoint no es un modelo autonomo listo para usar: conserva los 4.809.742.336 parametros declarados en los metadatos del Hub (coincidiendo con el base de 7B, lo que sugiere una representacion densa con mascaras o anchos reducidos en config), un tamano de repo de 9,6 GB y etiquetas `safetensors`, `custom_code` y `Dream`. Requiere aplicar los parches de compatibilidad `dream_compat_patches` (en `utils/dream_utils.py` del codigo de poda) antes de cargarlo, porque el codigo oficial de Dream no lee `intermediate_sizes` por capa.

Su relevancia es metodologica: sirve como artefacto reproducible para investigar el impacto de la poda estructurada en modelos de difusion de texto y como base para evaluar adaptadores LoRA asociados (`BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters`). No se aportan resultados de evaluacion ni ficha de pipeline, licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (family Dream v0), derivado de Dream-org/Dream-v0-Base-7B |
| Parametros totales | 4.809.742.336 (metadatos del Hub; checkpoint podado con esparsidad objetivo del 43 % en atencion y MLP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `custom_code` y `dream_compat_patches`) |

## Arquitectura y entrenamiento

El modelo base `Dream-org/Dream-v0-Base-7B` pertenece a la familia Dream v0, un transformer generativo de texto con formulacion de difusion (no autoregresiva), donde la generacion se realiza mediante un proceso de denoising iterativo sobre tokens enmascarados. El checkpoint hereda la arquitectura, dimensiones y configuracion del base; la unica modificacion documentada es la poda: esparsidad objetivo del 43 % sobre pesos de atencion y MLP, con criterio SNR-weighted K-FAC, calibracion en WikiText-2, y granularidad headwise para atencion y channelwise para MLP.

Esta estrategia produce anchos intermedios variables por capa MLP, almacenados en `intermediate_sizes` de `config.json`. El codigo stock de Dream no interpreta ese campo, por lo que es obligatorio aplicar los parches de compatibilidad `dream_compat_patches` del modulo `utils/dream_utils.py` del repositorio de poda antes de la carga. El autor indica que existe un adaptador LoRA asociado (`BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters`), pero no se detalla composicion del dataset de entrenamiento, numero de tokens, ni uso de RLHF/DPO; no hay informacion sobre etapas de preentrenamiento adicionales.

## Capacidades

- Generacion de texto con decodificacion por difusion (denoising iterativo) heredada de Dream-v0-Base-7B.
- Capacidad de infill y generacion condicional de texto, propia de objetivos de difusion, siempre que el codigo de inferencia de Dream se aplique correctamente.
- Base para adaptacion mediante LoRA (existe el adaptador `BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidad especial: checkpoint experimental de poda, no un modelo final afinado; no hay modos de pensamiento, vision ni audio documentados.

## Casos de uso

- Estudio de compresion de modelos de difusion de texto: comparar el checkpoint podado frente a Dream-v0-Base-7B en perplejidad o calidad de generacion, usando WikiText-2 como conjunto de calibracion y validacion, para cuantificar la degradacion a 43 % de esparsidad estructural.
- Investigacion academica sobre metodos K-FAC: reproducir el criterio SNR-weighted K-FAC headwise/channelwise y comparar sus curvas de calidad frente a poda por magnitud, por L2 o por gradiente.
- Punto de partida para adaptacion LoRA: cargar el modelo con `dream_compat_patches`, aplicar el adaptador del autor y evaluar si un ajuste ligero recupera la perdida causada por la poda.
- Benchmarking de frameworks de inferencia: probar soporte de capas MLP de ancho variable (`intermediate_sizes`) en kernels y motores de inferencia, integrar el parche de `dream_utils.py` y medir overhead de memoria y latencia.
- Experimentos de denoising iterativo: usar el modelo para investigar el numero optimo de pasos de denoising en un modelo podado, donde la compresion puede reducir el coste computacional por paso.
- Educacion y prototipado en laboratorio: servir como ejemplo didactico de un pipeline completo de poda (calibracion, scoring K-FAC, ajuste de anchos, parches de compatibilidad y evaluacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones contra el modelo base o alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta por el autor. Como referencia estructural, un modelo de ~4.81 mil millones de parametros en safetensors (~9,6 GB de repo, incluidos metadatos y posibles duplicados) requiere aproximadamente 9-10 GB en bf16/fp16 para solo los pesos; con overhead de activaciones y KV cache, el uso razonable en inferencia es de ~12-16 GB en bf16.
- Si la poda se materializa en anchos reducidos por capa (esparsidad estructural efectiva del 43 %), el coste en memoria inferior podria reducirse a ~6-8 GB en bf16; el autor no confirma cuanta reduccion neta se consigue.
- GPU recomendadas: no disponibles; por tamano, A100 40/80 GB, H100 80 GB o L40S son adecuadas para bf16 con margen; RTX 4090 24 GB es suficiente en bf16 para inferencia con contexto moderado.
- Compatibilidad con GPU consumer: probable en RTX 4090 24 GB, RTX 3090 24 GB y, con cuantizacion adicional (no publicada), en tarjetas de 12-16 GB.
- Opciones de despliegue: no se documentan motores compatibles. Dado que el modelo usa `custom_code` y requiere `dream_compat_patches`, vLLM/Ollama/llama.cpp estandar no lo cargaran sin adaptacion; conviene usar el codigo oficial de Dream con el parche aplicado.
- Latencia y throughput: no disponibles; dependera del numero de pasos de denoising, no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise | 4.809.742.336 (esparsidad objetivo 43 %) | no disponible | sin benchmarks publicados | no disponible | Hugging Face (repo, 0 descargas) |
| Dream-org/Dream-v0-Base-7B (base) | ~7 B (no disponible exacto en esta ficha) | no disponible | no disponible | no disponible | Hugging Face |
| BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters | no disponible (LoRA) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de otros modelos comparables de la misma familia o tarea en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Requiere aplicar `dream_compat_patches` (`utils/dream_utils.py` del codigo de poda) antes de la carga; los anchos MLP por capa (`intermediate_sizes`) no son leidos por el codigo estandar de Dream.
- La poda con esparsidad del 43 % puede degradar la calidad generativa frente al base; no se publican evaluaciones que cuantifiquen esa degradacion.
- Calibracion solo en WikiText-2: los sesgos de calibracion pueden no transferir a dominios distintos (codigo, conversacion, multilingue).
- Licencia no declarada: implicaciones para uso comercial y redistribucion indeterminadas; hay que consultar al autor antes de usarlo en produccion.
- Idiomas no declarados: no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del calibrado.
- Riesgo de alucinacion y sesgos: no evaluados; un modelo base sin instrucciones es propenso a generaciones incoherentes si no se usa un prompt o adaptador adecuado.
- Es un artefacto experimental con 0 descargas y 0 likes, publicado el mismo dia, con repo de 9,6 GB; verificar integridad y compatibilidad de `custom_code` antes de integrarlo.
- Sin pipeline declarado: no es un modelo plug-and-play en `pipeline()` de Transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Adaptador LoRA asociado: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-headwise-adapters
