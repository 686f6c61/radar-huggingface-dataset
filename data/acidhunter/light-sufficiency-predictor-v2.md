# AcidHunter/light-sufficiency-predictor-v2

## Resumen

Light Sufficiency Predictor v2.0.0 es un clasificador ligero desarrollado por AcidHunter que estima la probabilidad de que un resumen generado por un modelo pequeño (Qwen3-0.6B) sea suficiente respecto a su texto fuente. No es un modelo generativo: combina una pasada de inferencia sobre Qwen3-0.6B congelado en formato ONNX con una regresión Ridge sobre 458 características extraídas del modelo base (log-probabilidades por token, entropías y ratios Lookback Lens), seguida de escalado de Platt para calibrar la probabilidad de salida.

El objetivo es servir de componente de enrutamiento en una aplicación de resumen: tras generar un resumen con el modelo ligero, el predictor decide si ese resumen es fiel y supera los controles técnicos, o si conviene regenerarlo con un modelo más grande. Está entrenado exclusivamente con textos en inglés de dominios de noticias, diálogo, ciencia y gobierno, y su licencia es Apache-2.0, la misma que Qwen3-0.6B.

Su relevancia radica en el enfoque de "suficiencia" como señal de calidad calibrada y ligera, orientada a reducir costes de inferencia en pipelines de resumen sin necesidad de un juez LLM en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion Ridge sobre 458 caracteristicas de Qwen3-0.6B congelado (ONNX fp32) + escalado de Platt |
| Parametros totales | No disponible (el artefacto ONNX pesa 2,4 GB; los pesos del regresor estan en `weights.json`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ligado al contexto de Qwen3-0.6B; entradas > 16.000 caracteres se descartan) |
| Tipos de cuantizacion | fp32 en la exportacion ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (las fuentes no inglesas se omiten) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), `weights.json`, `tokenizer.json`, `parity.json` |

## Arquitectura y entrenamiento

El pipeline ejecuta una única pasada de Qwen3-0.6B (BF16 en origen, exportado a ONNX fp32) donde el resumen ligero se aporta como entrada fija. El propio grafo calcula log-probabilidades por token, entropías y ratios Lookback Lens, que se escalan y alimentan a una regresión Ridge entrenada sobre 458 características. La salida se calibra mediante escalado de Platt para producir `p_sufficient`, la probabilidad de que el resumen sea suficiente, junto con las razones asociadas.

El conjunto de ajuste contiene 4.442 textos: 616 textos de entrenamiento con etiqueta de panel y 3.826 textos extra etiquetados solo por Sonnet. El objetivo de la Ridge es una puntuación de fidelidad de 1 a 5. La etiqueta primaria (versión 4) exige que pasen los controles técnicos (no vacío, longitud suficiente, no repetitivo, idioma correcto) y que la mediana de fidelidad de tres jueces Claude (Opus, Sonnet, Haiku) sea ≥ 4. El conjunto de test final tiene 400 ejemplos (100 por dominio: noticias, diálogo, ciencia, gobierno), con una tasa de suficiencia de 0,300, y se abrió una sola vez tras preregistrarse. Existe además un conjunto OOD de 400 ejemplos (XSum, BillSum, arXiv, SAMSum) que solo se reporta y nunca se usa para decisiones. El pool en neerlandés (1.000 textos) se descartó porque el modelo ligero responde mayoritariamente en inglés y la etiqueta mediría idioma en lugar de calidad.

## Capacidades

- Estimación calibrada de la probabilidad de que un resumen sea suficiente (`p_sufficient`) respecto a su fuente.
- Salida con razones asociadas a la decisión, orientada a enrutamiento entre modelo ligero y modelo pesado.
- Detección implícita de resúmenes que no superan controles técnicos (vacíos, demasiado cortos, repetitivos o en idioma incorrecto).
- Extracción de características internas del modelo base (log-probabilidades, entropías, ratios Lookback Lens) en una sola pasada ONNX.
- Integración con API Rust mediante la variable de entorno `AIR_SUFFICIENCY_MODEL` y fixture de paridad `sufficiency_parity.json`.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador binario de calidad.
- Capacidad multilingüe limitada al inglés; las fuentes no inglesas se omiten.

## Casos de uso

- Enrutamiento de resumen en producción: tras generar un resumen con Qwen3-0.6B, el predictor decide si se acepta o se reenvía a un modelo mayor, reduciendo el coste medio por documento cuando la tasa de suficiencia es alta.
- Control de calidad en pipelines de noticias: con textos de noticias en inglés, el predictor filtra resúmenes poco fieles antes de publicarlos o de enviarlos a revisión humana.
- Resumen de documentación gubernamental: para fuentes administrativas en inglés, permite validar automáticamente resúmenes de longitud moderada antes de archivarlos.
- Resumen de artículos científicos: en el dominio de ciencia, el predictor señala resúmenes que probablemente no cubren la información esencial y conviene regenerar con un modelo más capaz.
- Resumen de diálogos y transcripciones: en el dominio de diálogo, el predictor ayuda a decidir si el resumen ligero conserva la información clave de la conversación.
- Integración en APIs Rust: el componente se carga en tiempo de ejecución desde `AIR_SUFFICIENCY_MODEL` y expone el campo `light_sufficient_probability` para que los desarrolladores del router lo consuman.
- Evaluación offline de prompts de resumen: al fijar el modelo base y el prompt, el predictor sirve para comparar variantes de prompt midiendo la tasa de suficiencia estimada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ONNX ocupa 2,4 GB en fp32, por lo que la inferencia requiere aproximadamente 2,5-3 GB de VRAM o memoria del sistema, dependiendo del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Ejecución en CPU: viable con ONNX Runtime, aunque la latencia será mayor que en GPU.
- Opciones de despliegue: ONNX Runtime (Python o Rust), integración en la API Rust del proyecto mediante `AIR_SUFFICIENCY_MODEL`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 2,4 GB, dominado por `model.onnx.data` (2.384.199.680 bytes).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (predictores de suficiencia de resúmenes basados en características internas de un modelo pequeño).

## Limitaciones y advertencias

- Solo admite fuentes en inglés; las fuentes no inglesas se omiten explícitamente.
- Descarta fuentes de más de 16.000 caracteres.
- Está acoplado a Qwen3-0.6B (commit `97272ef`) y a un prompt concreto almacenado en `weights.json`; cambiar el modelo ligero, el prompt o los pesos exige reentrenar y actualizar la versión y los hashes.
- La etiqueta objetivo refleja la opinión de un panel de jueces IA (Claude Opus, Sonnet y Haiku), no la verdad factual; no debe usarse para juzgar corrección factual en general.
- No debe emplearse en decisiones sobre personas.
- El conjunto de ajuste incluye 3.826 textos etiquetados solo por Sonnet, lo que introduce sesgo hacia ese juez en parte del entrenamiento.
- El predictor se entrenó sin el pool en neerlandés, por lo que no hay garantía de comportamiento fuera del inglés.
- Los archivos de pesos no están versionados en el repositorio del proyecto (la carpeta `outputs/` está en `.gitignore`); la API Rust los carga en tiempo de ejecución y, si `AIR_SUFFICIENCY_MODEL` está vacío, el predictor queda desactivado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B impone sus propios términos, que deben verificarse.
- El repositorio de Hugging Face registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AcidHunter/light-sufficiency-predictor-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
