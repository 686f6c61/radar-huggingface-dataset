# kymizutani/Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF

## Resumen

Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF es una cuantización en formato GGUF (`Q8_0`) del modelo `orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8`, un derivado "uncensored" del Gemma 4 26B-A4B de Google. El autor de la conversión es kymizutani, y el repositorio se publicó en diciembre de 2026. El modelo emplea una arquitectura MoE (`gemma4`) con 25.233.142.046 parámetros totales, de los cuales los expertos enrutados concentran 22,84B, y está pensado para ejecutarse en `llama.cpp`, Ollama y el motor PolyStrata (`strata-poly`).

La relevancia de esta ficha radica en que documenta el linaje completo de cuantización: el original BF16 de Google pasó a FP8 en el modelo intermedio de orcarouter, y de ahí a un GGUF `Q8_0` con capas críticas (`router` y `norms`) mantenidas en F32 para preservar el enrutamiento de expertos. El repositorio incluye además un proyector de visión (`mmproj-F16.gguf`) y un modelo borrador para decodificación especulativa (`mtp-gemma-4-26B-A4B-it-Q8_0.gguf`).

El modelo está etiquetado como multimodal y conversacional, con soporte declarado de inglés y japonés, y se distribuye bajo licencia Gemma. Su interés práctico es permitir inferencia de un MoE de 26B en hardware de consumo mediante cuantización de 8 bits, evitando la degradación acumulada que supondría re-cuantizar a 4 bits un modelo ya cuantizado en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (transformer MoE con expertos enrutados; incluye atención con GDN qkv/gate) |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | no disponible (el modelo se denomina A4B, pero la cifra exacta de parámetros activos no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0` (8,51 bits/peso de media); `router` y `norms` en `F32`; proyector de visión en `F16`; modelo borrador MTP en `Q8_0` |
| Idiomas soportados | inglés (`en`) y japonés (`ja`) |
| Licencia | Gemma |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-it-Uncensored-Orca-Q8_0.gguf`, 26,84 GB), `mmproj-F16.gguf` (1,19 GB), `mtp-gemma-4-26B-A4B-it-Q8_0.gguf` (461 MB) |
| Tamano del repo | 28,5 GB |
| Pipeline | text-generation |
| Modelo base | `orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8` (FP8); original ascendente `google/gemma-4-26B-A4B-it` (BF16) |

Desglose de tensores del modelo principal `Q8_0`:

| Grupo | Pesos | Tamano (GB) | bits/peso | Tipos de dato |
|---|---|---|---|---|
| Expertos enrutados | 22,84B | 24,27 | 8,50 | Q8_0 (100%) |
| Atención (incl. GDN qkv/gate) | 1,11B | 1,18 | 8,50 | Q8_0 (100%) |
| Embedding de tokens | 0,74B | 0,78 | 8,50 | Q8_0 (100%) |
| FFN densa | 0,54B | 0,57 | 8,50 | Q8_0 (100%) |
| Router | 0,01B | 0,04 | 32,00 | F32 (100%) |
| Norms | 0,00B | 0,00 | 32,00 | F32 (100%) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de la familia `gemma4`, con 25,23B de parámetros totales, de los que 22,84B corresponden a expertos enrutados y 0,54B a una FFN densa. La atención incorpora componentes GDN qkv/gate (1,11B de parámetros). El enrutamiento de expertos se gestiona mediante una capa `router` de apenas 0,01B de parámetros que, junto con las capas `norms`, se conserva en precisión completa F32 para evitar degradaciones en la selección de expertos, un punto crítico en arquitecturas MoE.

El pipeline de conversión documentado parte del modelo FP8 de orcarouter, se de-cuantiza a un GGUF intermedio en BF16 y se cuantiza a `Q8_0` con `llama-quantize` de `llama.cpp`. El autor explica que no se publican variantes BF16/F16 (supondrían unos 50 GB sin recuperar la precisión original perdida en la cuantización FP8) ni cuantizaciones de 4 bits, para evitar el error acumulado de la doble cuantización. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El modelo incluye un componente de predicción multi-token (MTP) que actúa como borrador para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y respuesta multi-turno (etiqueta `conversational` en el Hub).
- Capacidad multimodal de entrada de imagen mediante el proyector `mmproj-F16.gguf` (etiqueta `multimodal`).
- Decodificación especulativa mediante el modelo borrador MTP (`mtp-gemma-4-26B-A4B-it-Q8_0.gguf`).
- Ejecución en `llama.cpp`, Ollama, LM Studio y el motor PolyStrata (`strata-poly`).
- Variante "uncensored": el modelo base de orcarouter está modificado para reducir rechazos, aunque no se detallan los métodos de ajuste empleados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en inglés y japonés: el modelo puede gestionar diálogos multi-turno en estación de trabajo con GPU de consumo gracias a su cuantización `Q8_0` de 26,84 GB, sin depender de APIs externas.
- Análisis de imágenes con descripción textual: cargando `mmproj-F16.gguf` junto al modelo principal en `llama.cpp` (`--mmproj`), se pueden procesar capturas, diagramas o documentos escaneados y generar descripciones o resúmenes.
- Inferencia acelerada con decodificación especulativa: el archivo MTP `Q8_0` de 461 MB permite reducir la latencia de generación en entornos `llama.cpp` compatibles con predicción multi-token.
- Despliegue en Ollama para prototipado: mediante un `Modelfile` que apunte al GGUF descargado, se puede registrar el modelo con `ollama create` y consumirlo desde aplicaciones locales con la API de Ollama.
- Evaluación de modelos "uncensored" en investigación: útil para estudiar el comportamiento de modelos sin filtros de rechazo en tareas de red teaming o análisis de sesgos, siempre dentro de los términos de la licencia Gemma.
- Procesamiento de texto en japonés en pipelines locales: el soporte declarado de `ja` permite integrar el modelo en flujos de resumen o extracción de información para contenido japonés sin salir del entorno local.
- Integración en el motor PolyStrata: el repositorio está verificado con `strata-poly`, de modo que puede desplegarse pasando el directorio de GGUF con `--gguf-dir` en entornos que usen ese motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal `Q8_0` ocupa 26,84 GB, por lo que se necesita al menos ~28-30 GB de VRAM para cargarlo completo en GPU; con `mmproj-F16.gguf` (1,19 GB) y el borrador MTP (461 MB) la huella sube a ~28,5 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para carga completa en GPU; en GPUs de consumo solo cabe parcialmente con offload a CPU/RAM.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en `Q8_0`; requeriría offload de capas a RAM del sistema o una cuantización menor, que este repositorio no ofrece.
- Opciones de despliegue: `llama.cpp` (build reciente con soporte `gemma4` MoE), Ollama, LM Studio y PolyStrata (`strata-poly`).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Verificación de integridad: el repositorio incluye `SHA256SUMS.txt` para comprobar el archivo principal tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF (este) | 25,23B totales (MoE) | no disponible | GGUF `Q8_0` (26,84 GB) + mmproj F16 + MTP | Gemma | Hugging Face, 217 descargas |
| `orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8` | 25,23B (MoE) | no disponible | FP8 | Gemma | Hugging Face (modelo base) |
| `google/gemma-4-26B-A4B-it` | 25,23B (MoE) | no disponible | BF16 | Gemma | Hugging Face (original ascendente) |

No se dispone en la información proporcionada de datos de rendimiento ni de otros modelos comparables de la misma categoría fuera de la propia cadena de derivación.

## Limitaciones y advertencias

- El modelo es un derivado "uncensored": al haberse reducido los filtros de rechazo, puede producir contenido sensible o inapropiado; requiere salvaguardas adicionales en producción.
- Doble cuantización en el linaje: el original BF16 pasó a FP8 y luego a `Q8_0`, por lo que la precisión final no equivale a un BF16 nativo.
- Solo se distribuye la variante `Q8_0`; no hay cuantizaciones de 4 bits en este repositorio, lo que limita su despliegue en GPUs de consumo de 24 GB o menos.
- El modelo base de orcarouter no documenta en esta información el método exacto de "uncensoring" ni los datos de ajuste, lo que dificulta evaluar sesgos introducidos.
- Idiomas soportados limitados a inglés y japonés según los metadatos; el comportamiento en castellano no está verificado.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Licencia Gemma: existen términos de uso de Google que deben revisarse antes de uso comercial o redistribución; el repositorio remite explícitamente a la model card original y a los términos de Gemma.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- El repositorio tiene 217 descargas y 0 likes, por lo que la validación comunitaria es muy limitada.
- El soporte multimodal en Ollama depende de que la versión instalada permita importar `mmproj-F16.gguf`; en caso contrario, la visión solo estará disponible en `llama.cpp` o LM Studio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kymizutani/Gemma-4-26B-A4B-it-Uncensored-Orca-GGUF
- Modelo base (FP8): https://huggingface.co/orcarouter/Gemma-4-26B-A4B-it-Uncensored-FP8
- Original ascendente: `google/gemma-4-26B-A4B-it` (referenciado en la model card; no se proporciona URL directa)
- Motor PolyStrata (`strata-poly`): referenciado en la model card sin URL
- `llama.cpp`: referenciado en la model card sin URL
