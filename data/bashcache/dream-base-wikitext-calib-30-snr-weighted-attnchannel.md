# BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel

## Resumen

Dream-base-wikitext-calib-30-snr-weighted-attnchannel es un checkpoint de pesos podados (pruned) derivado de Dream-org/Dream-v0-Base-7B, publicado por el usuario BashCache en Hugging Face el 26 de diciembre de 2026. El modelo aplica una poda estructurada y semiestructurada con puntuaciones SNR-weighted K-FAC sobre los pesos de atención y MLP, usando WikiText-2 como conjunto de calibración, con un objetivo de sparsity del 32%. La relevancia radica en que reduce el coste de almacenamiento e inferencia de un transformer de 5.869.685.248 parámetros (7B nominales) manteniendo el checkpoint base intacto como referencia.

La poda no es homogénea: las filas q/k/v y las columnas o se puntúan de forma individual, mientras que las MLP pasan a tener anchuras intermedias por capa (`intermediate_sizes` en `config.json`), lo que implica un cambio estructural que el código estándar de Dream no sabe cargar sin parches de compatibilidad. El repositorio ocupa 11,7 GB en formato safetensors y requiere la librería `dream_compat_patches` del código de poda. Se trata de un experimento de investigación con 0 descargas y 0 likes, sin licencia ni idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Dream (según base_model Dream-org/Dream-v0-Base-7B); detalles internos no disponibles |
| Parametros totales | 5.869.685.248 (metadatos del Hub, pesos completos) |
| Parametros activos | no es MoE; no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code) |
| Modelo base | Dream-org/Dream-v0-Base-7B |
| Sparsity de poda | 32% en pesos de atencion y MLP |
| Metodo de poda | SNR-weighted K-FAC, calibracion WikiText-2 |
| Tamano del repo | 11,7 GB |
| Adaptador LoRA asociado | BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-adapters (no considerado como parte del modelo) |

## Arquitectura y entrenamiento

El modelo parte de Dream-org/Dream-v0-Base-7B, un checkpoint de la familia Dream etiquetado como `custom_code` en el Hub y con 5.869.685.248 parámetros. Sobre ese checkpoint se aplica una poda con puntuaciones SNR-weighted K-FAC calculadas con calibración en WikiText-2 y un objetivo de sparsity del 32% de los pesos de atención y MLP. Las filas de las proyecciones q, k y v y las columnas de la proyección o se puntúan de forma individual, mientras que la puntuación de canal de cada MLP es la suma de las puntuaciones de gate, up y down.

El resultado es un modelo con anchuras de MLP por capa variables, definidas en `intermediate_sizes` dentro de `config.json`. El código estándar de Dream no carga esa estructura: es necesario aplicar `dream_compat_patches`, ubicado en `utils/dream_utils.py` del código de poda. La model card no documenta datos de entrenamiento adicionales, ni si hubo recuperación tras la poda, ni detalles del dataset de calibración más allá de WikiText-2.

## Capacidades

- Generación de texto y modelado de lenguaje en el dominio del modelo base Dream-v0-Base-7B; su comportamiento concreto tras la poda no está evaluado en la información disponible.
- No se documentan capacidades de tool calling, function calling ni uso de agentes multietapa.
- Capacidades multilingües: no disponible; el Hub no declara idiomas.
- Capacidad multilingüe no confirmada; el único dato de calibración es WikiText-2 (inglés).
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en compresión de modelos: permite medir qué degradación produce una poda estructurada del 32% con criterio SNR-weighted K-FAC frente al checkpoint Dream-v0-Base-7B completo, usando WikiText-2 como referencia de perplexidad.
- Evaluación de criterios de poda: al puntuar filas q/k/v, columnas o y canales MLP por separado, sirve para comparar qué dimensión (atención frente a MLP, filas frente a columnas) tolera mejor el recorte en un transformer de aproximadamente 7B.
- Estudio de sparsity por capa: las anchuras `intermediate_sizes` por capa permiten analizar si la poda concentra el recorte en determinadas capas y cómo afecta eso al coste computacional.
- Base para experimentos de recuperación o adaptación: el repositorio publica un adaptador LoRA asociado, lo que permite comparar peso podado con adaptador frente a la poda sin adaptación.
- Prototipos en entornos con VRAM o almacenamiento limitados: el checkpoint reducido permite probar inferencia de un modelo de 7B nominales con un coste de pesos menor, siempre que se apliquen los parches de compatibilidad.
- Verificación de pipelines de carga personalizados: dado que el código estándar de Dream no lee `intermediate_sizes`, el modelo sirve para validar integraciones que necesitan cargar checkpoints con arquitecturas modificadas por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como medida oficial. Para el tamaño declarado de 5.869.685.248 parámetros, la carga en precisión completa (fp32) sería de aproximadamente 23,5 GB y en bf16 de aproximadamente 11,7 GB de pesos, más memoria de activaciones y caché KV; estos cálculos son estimaciones a partir del conteo de parámetros, no datos del repositorio.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño, las GPUs de 80 GB (A100, H100) o de 48 GB son los entornos razonables para bf16; en tarjetas de 24 GB (RTX 4090) encajaría únicamente con cuantización.
- Compatibilidad con GPU de consumo: no confirmada. Requiere cuantización adicional y soporte del parche `dream_compat_patches` en el runtime.
- Opciones de despliegue: no documentadas; vLLM, llama.cpp, TGI u Ollama no soportan de serie un checkpoint con `intermediate_sizes` por capa ni el `custom_code` del modelo base sin adaptación.
- Latencia y throughput: no disponibles. No hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-base-wikitext-calib-30-snr-weighted-attnchannel | 5.869.685.248 | no disponible | sin benchmarks publicados | no disponible | repositorio Hub, 0 descargas, requiere parches |
| Dream-org/Dream-v0-Base-7B | aproximadamente 7B (referencia base) | no disponible | no disponible en esta ficha | no disponible | modelo base original en Hugging Face |
| BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-adapters | adaptador LoRA | no disponible | no disponible | no disponible | adaptador publicado por el mismo autor |

No hay más modelos comparables documentados en la información disponible; no se ofrecen números de rendimiento porque no se han publicado.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: no se puede asumir uso comercial sin verificar la licencia del modelo base Dream-org/Dream-v0-Base-7B.
- Poda del 32% en atención y MLP: es esperable una degradación de calidad frente al modelo base, pero no hay mediciones publicadas de su magnitud.
- Requiere el parche `dream_compat_patches` (en `utils/dream_utils.py` del código de poda) para cargar las anchuras `intermediate_sizes`; el código de Dream estándar no lo carga correctamente.
- Calibración únicamente con WikiText-2, un corpus en inglés: el comportamiento fuera de ese dominio y en otros idiomas no está evaluado.
- Idiomas no declarados: no se puede garantizar el soporte multilingüe.
- Riesgo de alucinación no medido; no hay evaluación posterior a la poda.
- Estado de exposición muy bajo: 0 descargas y 0 likes, publicación del 26 de diciembre de 2026; no hay validación independiente.
- El adaptador LoRA asociado es un artefacto separado; los pesos de este repositorio no lo incluyen.
- Repositorio de 11,7 GB: requiere espacio y ancho de banda considerables antes de cualquier prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Adaptador LoRA: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-attnchannel-adapters
- Paper, blog o repositorio del metodo de poda: no disponible en la información proporcionada
