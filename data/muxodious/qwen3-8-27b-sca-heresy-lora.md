# MuXodious/Qwen3.8-27B-SCA-heresy-LoRA

## Resumen

`MuXodious/Qwen3.8-27B-SCA-heresy-LoRA` es un adaptador LoRA de "decensurado" (abliterated) construido sobre el modelo multimodal `Qwen/Qwen3.8-27B` mediante la herramienta Heretic v2.2.0.dev0. Su propósito es reducir los rechazos del modelo base (refusals) mediante Sparse Column Abliteration (SCA), una técnica que interviene selectivamente sobre un subconjunto de columnas de pesos de la red en lugar de modificar la totalidad de la matriz de proyección.

El modelo base Qwen3.8-27B es un modelo denso de 27.000 millones de parámetros, nativo de visión-lenguaje, con 64 capas y una longitud de contexto nativa de 262.144 tokens extensible hasta 1.000.000. La arquitectura híbrida alterna capas de Gated DeltaNet (atención lineal) con capas de Gated Attention, e incorpora Multi-Token Prediction (MTP).

Es relevante porque demuestra la aplicación de SCA a un modelo de última generación: según la model card, el número de rechazos cae de 101/101 en el modelo original a 2/101 en el adaptador, con una divergencia KL de 0,0461. El repositorio incluye tanto los pesos LoRA en safetensors como una versión en GGUF para su aplicación sobre modelos base cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.8-27B (modelo causal con codificador de visión; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Parametros totales | Modelo base: 27B; parametros del adaptador LoRA: no disponible (el tamaño del repositorio aparece como 0.0 GB y el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 (según el modelo base) |
| Tipos de cuantizacion | GGUF (el repositorio incluye una versión GGUF del LoRA); cuantizaciones del base no especificadas |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA) y GGUF (LoRA) |

## Arquitectura y entrenamiento

El adaptador se genera con Heretic v2.2.0.dev0 aplicando Sparse Column Abliteration con política *benign-aware*. Los parámetros de la ablación son: `window_lo` 0,38, `window_hi` 1,00, `fraction` 0,0103, `alpha` 21,26, `window_start` 24, `window_end` 64, `column_budget` 15.551 y `columns_selected` 10.297. Es decir, se seleccionan 10.297 columnas de entre las 15.551 candidatas, intervenidas en las capas 24 a 64 del modelo base.

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: 64 capas con bloques de Gated DeltaNet (48 cabezas lineales para V, 16 para QK, dimensión de cabeza 128) y Gated Attention (24 cabezas Q, 4 KV, dimensión 256, RoPE de 64 dimensiones), con FFN de dimensión intermedia 17.408, dimensión oculta 5.120 y embeddings de 248.320 tokens (con padding). Incorpora Multi-Token Prediction entrenado en varios pasos. Los datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento flexible: activado por defecto, desactivable por petición, con control de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión de imagen y vídeo nativa (pipeline `image-text-to-text`): diagramas STEM, documentos y vídeos de hasta una hora según la model card del base.
- Codificación y tareas profesionales y de investigación, según los highlights del modelo base.
- Ejecución agéntica autónoma: planificación, manejo de retroalimentación del entorno y tareas de horizonte largo.
- Reducción de rechazos: 2/101 refusals frente a 101/101 del modelo original.
- Tool calling / function calling: no se detalla en la información disponible para el adaptador, aunque el modelo base lo menciona vía Qwen Cloud con herramientas integradas.
- Multilingüismo: no disponible.

## Casos de uso

- Investigación de seguridad y alineamiento: el adaptador permite estudiar el comportamiento de un modelo de 27B con política de rechazo reducida, comparando respuestas con y sin ablación en el mismo prompt y midiendo la divergencia KL (0,0461).
- Evaluación de técnicas de abliteración: replicar el protocolo SCA con los parámetros publicados (ventana 24-64, `alpha` 21,26, `column_budget` 15.551) sobre el mismo base para validar la reproducibilidad de los resultados.
- Red teaming de sistemas multimodales: probar cómo un modelo visión-lenguaje con rechazos atenuados maneja entradas adversariales en imágenes y vídeos, útil para diseñar defensas en productos propios.
- Generación de contenido creativo sin filtros: narración, guiones o ficción con temáticas sensibles donde el modelo base rechazaría sistemáticamente, aplicando el adaptador GGUF sobre un base cuantizado en llama.cpp.
- Análisis de documentos e imágenes en entornos internos: usando el base de 27B con contexto de 262.144 tokens para procesar expedientes, informes técnicos o figuras extensas donde el filtrado por rechazo interrumpe el flujo.
- Desarrollo de agentes de larga duración: aprovechar el MTP y la ventana extensible hasta 1M tokens del base para tareas multi-paso con planificación autónoma, aceptando el riesgo asociado al decensurado en entornos controlados.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.8-27B) |
|---|---|---|
| Refusals | 2/101 | 101/101 |
| KL divergence | 0,0461 | 0 (por definición) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para el base Qwen3.8-27B ni para el adaptador; la tabla de benchmarks de la model card del base aparece truncada.

## Requisitos de hardware

- VRAM para el adaptador LoRA: no disponible (el recuento de parámetros del adaptador no está verificado; el tamaño del repositorio figura como 0.0 GB).
- VRAM para el modelo base Qwen3.8-27B: no se proporciona estimación en la información disponible. Como referencia de orden de magnitud, 27B en bf16 requeriría ~54 GB de pesos, y en cuantizaciones de 4 bits ~14-16 GB, pero estos valores no proceden del material facilitado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: presumiblemente solo con cuantizaciones GGUF de baja precisión del base, aunque no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed (compatibilidad declarada del base); llama.cpp u Ollama para la versión GGUF del adaptador, aplicándolo con `--lora LoRA.gguf` o mediante `lora = LoRA.gguf` en el preset del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazos | Disponibilidad |
|---|---|---|---|---|---|
| MuXodious/Qwen3.8-27B-SCA-heresy-LoRA | 27B (base) + LoRA | 262.144 extensible a 1M | apache-2.0 | 2/101 | Hugging Face, 61 descargas |
| Qwen/Qwen3.8-27B | 27B | 262.144 extensible a 1M | apache-2.0 (según este repo) | 101/101 | Hugging Face, API Qwen Cloud |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | no disponible | Qwen Cloud |
| Qwen3.6-27B | 27B (por nombre) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos de la comparativa en la información proporcionada más allá de los nombres citados en la model card truncada.

## Limitaciones y advertencias

- El repositorio es un adaptador LoRA: no es un modelo autónomo y debe aplicarse sobre el base `Qwen/Qwen3.8-27B` o sobre una cuantización del mismo; no funciona de forma independiente.
- Idiomas soportados no declarados; el comportamiento fuera de los idiomas del base no está garantizado.
- La ablación reduce rechazos pero introduce cambios en la distribución de pesos (KL 0,0461): puede degradar la calidad en tareas benignas, especialmente en las capas intervinidas (24-64).
- Riesgo de alucinación inherente al base, potencialmente amplificado por el decensurado al eliminar mecanismos de rechazo ante afirmaciones no solicitadas.
- Uso comercial: licencia apache-2.0 permite uso comercial, pero el despliegue de un modelo decensurado puede exponer al operador a riesgos de contenido inapropiado y a requisitos regulatorios según jurisdicción.
- No se han publicado benchmarks estándar del adaptador ni del base en la información disponible.
- El recuento de parámetros del adaptador no está verificado y el tamaño del repositorio figura como 0.0 GB, lo que impide estimar con fiabilidad los requisitos de despliegue.
- En entornos de producción se recomienda evaluación propia de calidad y de seguridad antes de sustituir el modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/MuXodious/Qwen3.8-27B-SCA-heresy-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org
- Qwen Cloud (servicio gestionado del base): https://www.qwencloud.com
- Ficha de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
