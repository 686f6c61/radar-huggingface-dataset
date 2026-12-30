# BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic

## Resumen

`dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic` es un checkpoint derivado del modelo Dream-v0-Instruct-7B de Dream-org, obtenido mediante poda estructurada de los pesos de atencion y de las capas MLP. El autor, BashCache, aplica un esquema de puntuacion SNB (segun la model card, SNR-weighted K-FAC) con calibracion sobre WikiText-2 y un objetivo de esparsidad del 40 % sobre los pesos de atencion y MLP. No es un modelo nuevo ni un entrenamiento desde cero: es una version comprimida del modelo base de 7B, con anchuras intermedias por capa ajustadas tras la poda.

La relevancia del checkpoint es experimental: explora cuanta capacidad del modelo Dream-v0-Instruct-7B se puede eliminar mediante criterios de importancia derivados de los gradientes (K-FAC ponderado por SNR) sin reentrenar los pesos restantes, y publica un adaptador LoRA complementario para mitigar la perdida de calidad. El repositorio ocupa 10,3 GB, aproximadamente el tamaño esperado para pesos safetensors de un modelo de ~7B con esparsidad del 40 % en atencion y MLP, y tiene 0 descargas y 0 likes en el momento de la consulta.

Dado que el repositorio no aporta licencia, idiomas, ni resultados de evaluacion, esta ficha recoge los datos disponibles (metadatos del Hub, model card y modelo base) y marca explicitamente como no disponibles los campos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion especializada (Dream) y MLP con anchuras intermedias por capa reducidas tras poda; pesos de atencion y MLP con esparsidad ~40 % |
| Parametros totales | 5.134.194.688 (~5,13 B segun metadatos del Hub); el modelo base es de clase 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Dream-v0-Instruct-7B, no especificada en el repo) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors, sin versiones GGUF ni cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `custom_code` y config.json con `intermediate_sizes` por capa) |

## Arquitectura y entrenamiento

El checkpoint es una version podada del modelo Dream-v0-Instruct-7B de Dream-org. La poda aplica puntuacion SNR-weighted K-FAC sobre los pesos de atencion y MLP con un objetivo de esparsidad del 40 %; las filas de q/k/v y las columnas de o se puntuan de forma individual, y la puntuacion de canal del MLP se calcula como la media armonica de las puntuaciones de gate, up y down. El resultado es un modelo con anchuras intermedias (`intermediate_sizes`) distintas en cada capa, lo que rompe la suposicion del codigo estandar de Dream de un unico tamaño intermedio global.

Esta modificacion estructural implica que el modelo no carga out-of-the-box con el codigo original de Dream: la model card indica que es necesario aplicar `dream_compat_patches` (en `utils/dream_utils.py` del codigo de poda) antes de la carga. El autor publica tambien un adaptador LoRA en `BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters`, presumiblemente para recuperar calidad tras la poda. No se especifican datos de entrenamiento adicionales, ni proceso de RLHF/DPO, ni detalles sobre el modelo base (tamano de contexto, idiomas o datos de preentrenamiento) en la informacion proporcionada.

## Capacidades

- Hereda las capacidades declaradas del modelo base Dream-v0-Instruct-7B (modelo de la familia Dream de Dream-org), sin que la model card las detalle.
- No se documentan capacidades especificas de tool calling, agentes ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades multilingues ni idiomas soportados.
- No se documentan capacidades de vision, audio ni modo de "thinking" en la informacion disponible.
- Al ser un checkpoint podado del modelo base, se espera una fidelidad inferior y mayor tasa de artefactos, pero no hay datos publicados que cuantifiquen la perdida.
- Requiere aplicar parches de compatibilidad en el codigo de Dream para cargar las MLP con anchuras por capa.

## Casos de uso

- Investigacion sobre metodos de poda: este checkpoint sirve como referencia experimental para replicar el pipeline de puntuacion SNR-weighted K-FAC con calibracion WikiText-2 y esparsidad del 40 %.
- Comparacion de estrategias de compresion: permite medir el impacto de la poda de atencion y MLP en el modelo Dream-v0-Instruct-7B frente al checkpoint original y frente al adaptador LoRA asociado.
- Prototipado de inferencia en repositorios que ya integran los parches `dream_compat_patches`, como banco de pruebas para validar el codigo de carga de MLP con `intermediate_sizes` por capa.
- Analisis de robustez en tareas de generacion de texto (si el usuario tiene acceso al modelo base y a las herramientas de evaluacion) para cuantificar la perdida de calidad tras la poda.
- Reproduccion de resultados para articulos o notas tecnicas sobre compresion de modelos de la familia Dream, siempre que se documente la comparativa con el base.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni sistemas con requisitos de seguridad o calidad, dado que no hay evaluaciones publicadas ni licencia definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay datos publicados especificos para este checkpoint; por el tamaño (~5,13 B de parametros en safetensors, repo de 10,3 GB) se situa en la misma franja que un modelo de 7B comprimido. No se ofrecen cifras oficiales de latencia o throughput.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabria en GPUs con 16-24 GB de VRAM en fp16/bf16 (por ejemplo, A100 40/80 GB, H100, RTX 3090/4090) si el modelo se cargara correctamente, pero esto no esta confirmado por el repositorio.
- Consumidor: por tamaño encajaria en GPUs de 24 GB, aunque la ausencia de cuantizaciones publicadas (sin GGUF ni AWQ/GPTQ) limita las opciones de despliegue en consumer.
- Opciones de despliegue: no se proporcionan integraciones con vLLM, llama.cpp, Ollama ni TGI. El codigo estandar de Dream no carga las anchuras `intermediate_sizes` por capa; hay que aplicar `dream_compat_patches` del repositorio de poda antes de cargar el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic | ~5,13 B (esparsidad ~40 %) | No disponible | No disponible | Hub (0 descargas) |
| Dream-org/Dream-v0-Instruct-7B (base) | Clase 7B | No disponible en la informacion | No disponible en la informacion | Hub (modelo base) |
| Adaptador LoRA asociado de BashCache | No disponible | No disponible | No disponible | Hub |

No se dispone de otros modelos comparables de la misma categoria con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sin licencia explicita en el repositorio: no hay permiso documentado para uso comercial ni para redistribucion; en produccion esto bloquea su adopcion.
- Sin resultados de evaluacion: no hay evidencia publicada de que las capacidades del modelo base se mantengan tras la poda del 40 % de atencion y MLP.
- La poda con calibracion WikiText-2 puede sesgar el modelo hacia distribuciones textuales de dominio general y perjudicar tareas especializadas; no hay analisis por dominio.
- Riesgo de alucinacion incrementado respecto al base por la eliminacion de pesos, sin cuantificacion disponible.
- Limitaciones de idioma: no se documentan idiomas ni cobertura linguistica.
- Requiere aplicar parches de compatibilidad (`dream_compat_patches`) en el codigo de Dream para cargar `intermediate_sizes` por capa; el codigo estandar falla o ignora estas anchuras.
- Estado muy reciente (creado el 2026-12-30) con 0 descargas y 0 likes: no hay validacion comunitaria ni issues resueltos.
- Sin cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni integraciones con servidores de inferencia; el despliegue en consumer requiere trabajo de portado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Adaptador LoRA asociado (referenciado en la model card): https://huggingface.co/BashCache/dream-instruct-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters
- Codigo de poda con `dream_compat_patches` (`utils/dream_utils.py`): no disponible
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada
