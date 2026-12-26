# BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpmean

## Resumen

Este repositorio contiene una version podada (pruned) del modelo Dream-v0-Base-7B, un modelo de difusion para texto desarrollado por Dream-org. La poda se ha realizado con puntuaciones K-FAC ponderadas por SNR, usando WikiText-2 como conjunto de calibracion, con una tasa de esparsidad objetivo del 30 % en los pesos de atencion y MLP. El resultado conserva 5.796.173.824 parametros y ocupa 11,6 GB en el Hub.

El modelo base Dream-v0-Base-7B emplea una arquitectura de difusion discreta para generacion de texto (no autoregresiva), con alrededor de 7B de parametros y una ventana de contexto habitual de 2048 tokens segun la documentacion publica de Dream-org; estos datos deben contrastarse con la ficha oficial del modelo base, ya que esta ficha no los consigna explicitamente.

Es relevante para desarrolladores e investigadores interesados en compresion de modelos de difusion para lenguaje: demuestra una metodologia de poda estructurada y semiestructurada (filas q/k/v y columnas o puntuadas individualmente, canales MLP con anchuras intermedias por capa) aplicada a un transformer de difusion para texto. Su uso en produccion requiere aplicar parches de compatibilidad, ya que el codigo estandar de Dream no carga las anchuras intermedias variables por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para texto (base: Dream-v0-Base-7B) con poda estructurada de atencion y MLP |
| Parametros totales | 5.796.173.824 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (segun la ficha del modelo base, 2048 tokens; dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, aparentemente en precision completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code` y configuracion con `intermediate_sizes` por capa) |

## Arquitectura y entrenamiento

El modelo es una variante podada de Dream-org/Dream-v0-Base-7B, un transformer de difusion para generacion de texto donde las predicciones se realizan por denoising iterativo sobre tokens enmascarados, en lugar de decodificacion autoregresiva token a token. La poda aplicada es de tipo K-FAC ponderada por SNR (signal-to-noise ratio), calibrada con WikiText-2, con una tasa objetivo del 30 % de esparsidad sobre pesos de atencion y de MLP.

Los detalles tecnicos de la poda incluyen: puntuacion individual de filas q/k/v y de columnas o en la atencion; en los MLP, la puntuacion por canal es la media de las puntuaciones de gate, up y down. Como consecuencia, los MLP de cada capa tienen anchuras intermedias variables, reflejadas en `intermediate_sizes` de `config.json`. Esto rompe la compatibilidad con el codigo original de Dream: es necesario aplicar `dream_compat_patches` (archivo `utils/dream_utils.py` del codigo de poda) antes de cargar el modelo. No se documentan datos sobre entrenamiento adicional, RLHF/DPO ni ajuste fino en esta ficha. Existe un adaptador LoRA asociado: `BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpmean-adapters`.

## Capacidades

- Generacion de texto no autoregresiva mediante denoising iterativo (herencia de Dream-v0-Base-7B).
- Razonamiento y generacion de codigo y matematicas no documentados especificamente en esta ficha; se espera que herede las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo base se asocia habitualmente al ingles, pero no se confirma aqui).
- Capacidad especial: pesos podados con esparsidad del 30 % y MLP de anchura variable por capa; requiere parches de compatibilidad.

## Casos de uso

- Investigacion en compresion de modelos de difusion para lenguaje: evaluar el impacto de la poda K-FAC-por-SNR al 30 % en un modelo de 7B comparando calidad de generacion frente al modelo base.
- Experimentos de inference con denoising no autoregresivo: estudiar la calidad por numero de pasos de denoising en tareas controladas (perplejidad en WikiText-2, generacion condicionada).
- Ajuste fino con LoRA sobre el modelo podado: usar el adaptador publicado (`...-adapters`) o entrenar nuevos adaptadores para dominios concretos sobre un backbone mas ligero.
- Entorno de investigacion academica con presupuesto de memoria reducido: el modelo ocupa 11,6 GB en pesos, lo que permite cargarlo en GPUs de 16-24 GB con precision reducida.
- Reproduccion de experimentos de poda: el repositorio y los parches permiten replicar la metodologia sobre otros puntos de calibracion o tasas de esparsidad.
- Comparativa de arquitecturas de generacion: confrontar modelos de difusion de texto con modelos autoregresivos de tamano equivalente en tareas de generacion libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB en FP16 (5,8B parametros) y alrededor de 24 GB en FP32; no se documentan variantes cuantizadas.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, RTX 3090/4090 (24 GB) para inferencia en FP16.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB de VRAM (RTX 4080/4090, RTX 3090) siempre que se use FP16 y la libreria de difusion optimice el batching.
- Despliegue: el modelo declara `custom_code`, lo que implica cargarlo con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpmean | 5,8B | No disponible | No disponible | Poda 30 % con K-FAC/SNR sobre Dream-v0-Base-7B |
| Dream-org/Dream-v0-Base-7B | ~7B | No disponible en esta ficha | No disponible | Modelo base de difusion para texto |
| Modelos autoregresivos de 7B (p. ej. Llama-2-7B, Mistral-7B) | 7B | 2048-8192 | Licencia especifica de cada uno | Decodificacion autoregresiva; comparativa cualitativa de arquitectura, no de calidad medible aqui |

Los datos de rendimiento y licencia de las alternativas no se han podido verificar en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede garantizar el uso comercial sin consultar la licencia del modelo base (Dream-org/Dream-v0-Base-7B).
- Idiomas no declarados: el modelo puede tener cobertura limitada en castellano u otros idiomas distintos del ingles.
- Incompatibilidad con el codigo estandar de Dream: sin aplicar `dream_compat_patches` (utils/dream_utils.py del codigo de poda), la carga falla por las anchuras intermedias variables de cada capa.
- Poda del 30 %: no se han publicado metricas de degradacion, por lo que el riesgo de perdida de calidad respecto al modelo base no esta cuantificado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de difusion de texto enmascaran tokens, lo que puede producir incoherencias en generaciones largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor del repositorio.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion independiente.
- Contexto y soporte de tool calling no documentados: no asumir capacidades de agentes ni de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpmean
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Adaptador LoRA asociado: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-mlpmean-adapters
