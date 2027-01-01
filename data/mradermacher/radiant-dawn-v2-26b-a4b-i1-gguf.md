# mradermacher/Radiant-Dawn-V2-26B-A4B-i1-GGUF

## Resumen

Radiant-Dawn-V2-26B-A4B-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Sorihon/Radiant-Dawn-V2-26B-A4B. El identificador del modelo indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 mil millones de parámetros totales y unos 4 mil millones activos por token. El repositorio de pesos completos declarado en los metadatos del Hub suma 25.971.339.550 parámetros.

El paquete ofrece variantes cuantizadas en formato GGUF con cuantización ponderada mediante imatrix, orientadas a ejecución local en llama.cpp y herramientas compatibles, con un tamaño de repositorio de 39,5 GB que agrupa todas las variantes. Es relevante para desarrolladores que quieren desplegar el modelo en hardware de consumo o servidores con VRAM limitada sin depender del formato original en safetensors.

La información pública disponible es escasa: no se han publicado datos sobre licencia, idiomas, arquitectura exacta, contexto ni resultados de benchmarks del modelo base en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el sufijo A4B del identificador; detalles no disponibles |
| Parametros totales | 25.971.339.550 |
| Parametros activos | Aproximadamente 4.000 millones (segun el sufijo A4B del identificador; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K, small-IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizacion 2, tensores cuantizados, conversion desde Hugging Face; imatrix/weighted) |

## Arquitectura y entrenamiento

El modelo base, Sorihon/Radiant-Dawn-V2-26B-A4B, no dispone de model card detallada en la información proporcionada. El identificador sugiere una arquitectura MoE con 26B parámetros totales y unos 4B activos, pero no se han publicado datos sobre número de capas, número de expertos, mecanismo de enrutamiento, tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

Esta variante GGUF ha sido generada por mradermacher con cuantización tipo 2 (quantize_version 2), tensores de salida cuantizados y cuantización ponderada por imatrix. Se han omitido los tensores de proyección multimodal (skip_mmproj), lo que indica que las cuantizaciones no conservan capacidad de visión u otra proyección multimodal presente en el modelo original. La model card también indica la etiqueta interna "nicoboss" y que el modelo base procede de Sorihon.

## Capacidades

- Generación de texto autoregresiva mediante llama.cpp y runtimes compatibles con GGUF.
- Compatible con endpoints del Hub (tag endpoints_compatible), por lo que puede servirse con la infraestructura de inference endpoints de Hugging Face o con servidores compatibles con la API.
- Ejecución local en CPU, GPU o mixta mediante llama.cpp, Ollama y otros motores compatibles con GGUF.
- Capacidades concretas de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades multimodales: probablemente omitidas en esta cuantización al haberse excluido mmproj (skip_mmproj); no confirmado.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: las variantes Q4_K_M o Q5_K_M permiten ejecutar un modelo de unos 26B parámetros en VRAM moderada gracias a la activación MoE de aproximadamente 4B parámetros, reduciendo el coste computacional por token.
- Servicio de inferencia en servidor con GPU única: la cuantización Q6_K o Q4_K_M con llama.cpp o vLLM-compatible puede servir solicitudes de texto en entornos sin acceso a los pesos originales en safetensors.
- Prototipado de aplicaciones con endpoints compatibles: el tag endpoints_compatible facilita desplegar el modelo como endpoint HTTP en la infraestructura del Hub o en servidores locales con API compatible.
- Comparación de calidad frente a cuantizaciones: la colección contiene escalones desde Q2_K hasta Q6_K, lo que permite medir empíricamente la degradación de calidad y el ahorro de memoria en el mismo modelo base.
- Experimentación académica con modelos MoE en hardware limitado: al tener parámetros activos reducidos, permite estudiar comportamiento de MoE sin un clúster de GPUs de gama alta.
- Integración en pipelines de generación de texto con restricciones de memoria: las variantes IQ2/IQ3 y Q2_K permiten cargar el modelo en máquinas con 16-32 GB de RAM o VRAM para tareas por lotes sin requisitos de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño del repositorio de 39,5 GB para todas las variantes):
  - Variantes Q2_K/IQ2: en torno a 8-10 GB, aptas para GPUs de 12 GB o RAM de sistema de 16 GB.
  - Variantes Q4_K_M/IQ4: en torno a 15-17 GB, aptas para una RTX 4090 (24 GB) o una A10G/A6000.
  - Variantes Q6_K: en torno a 22-24 GB, aptas para RTX 3090/4090 con margen justo.
  - Variantes de menor calidad (IQ1_S, IQ1_M) por debajo de 8 GB, orientadas a equipos muy limitados con degradación esperada.
- En el caso de MoE con enrutamiento parcial en CPU/GPU (offload parcial), parte de los expertos puede residir en RAM del sistema, reduciendo la VRAM necesaria a cambio de mayor latencia.
- GPU recomendadas: RTX 4090 o RTX 3090 para Q4_K_M/Q6_K; A100 40 GB o H100 80 GB para contextos largos sin cuantizar de forma agresiva; GPUs de 12 GB solo con cuantizaciones Q2/IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python, servidores compatibles con la API de llama.cpp, LM Studio; el formato GGUF es directamente consumible por estas herramientas.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del número de parámetros activos (aproximadamente 4B), de la cuantización elegida y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Radiant-Dawn-V2-26B-A4B-i1-GGUF | 25.971.339.550 | Aproximadamente 4B | No disponible | No disponible | GGUF | Repositorio de cuantizaciones en el Hub |
| Sorihon/Radiant-Dawn-V2-26B-A4B (base) | 25.971.339.550 | Aproximadamente 4B | No disponible | No disponible | Safetensors (no confirmado) | Repositorio del autor original |
| Otros modelos MoE de ~26B con ~4B activos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes sobre modelos comparables concretos en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; no es posible confirmar si se permite uso comercial, por lo que debe verificarse la licencia del modelo base Sorihon/Radiant-Dawn-V2-26B-A4B antes de producción.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS, Q2_K) degradan significativamente la calidad; no son recomendables para tareas sensibles a la precisión del texto.
- Las cuantizaciones con imatrix están optimizadas para el conjunto de calibración utilizado; el rendimiento puede variar fuera de dominios similares.
- Al excluirse mmproj (skip_mmproj), las capacidades multimodales del modelo original no están disponibles en estas variantes.
- No hay información publicada sobre sesgos, riesgo de alucinación ni datos de evaluación, lo que impide estimar su comportamiento en tareas de alta fiabilidad.
- La longitud de contexto real y el soporte multilingüe no están confirmados; debe verificarse antes de usarlo en aplicaciones con conversaciones largas o idiomas distintos del entrenamiento.
- La fecha de creación del repositorio es 2027-01-01, posterior a la fecha de la consulta en algunos entornos; debe revisarse la integridad y el origen del repositorio antes de confiar en él.
- El contador de descargas y de likes es cero en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/mradermacher/Radiant-Dawn-V2-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Radiant-Dawn-V2-26B-A4B
- Repositorio de llama.cpp (runtime compatible con GGUF): https://github.com/ggml-org/llama.cpp
