# goldhub/Qwen3.8-27B-BF16-INT4-W4A16-G32-AutoRound

## Resumen

Qwen3.8-27B-INT4-W4A16-AutoRound es una cuantización de 4 bits del modelo multimodal Qwen3.8-27B, publicada por el usuario goldhub sobre la arquitectura base del equipo Qwen. Emplea el algoritmo AutoRound (v0.15.0) con esquema W4A16, tamaño de grupo 32, cuantización simétrica y 1000 iteraciones de calibración, manteniendo en FP16/BF16 las capas críticas (codificador visual, proyecciones `linear_attn.*`, `embed_tokens` y `lm_head`) para evitar la degradación del razonamiento multimodal y el colapso de la atención en contextos largos.

El modelo conserva la ventana de contexto de 256K tokens del original (262144 posiciones), el soporte nativo de entradas de imagen y vídeo y la capacidad de Multi-Token Prediction (MTP). El repositorio ocupa 28,3 GB, muy por encima de una cuantización INT4 convencional, precisamente por esa preservación selectiva de capas en precisión completa.

La relevancia actual del modelo reside en que ofrece capacidades de visión-lenguaje y contexto largo en hardware de consumo (dos RTX 3090 de 24 GB), a costa de un ajuste de alineación declarado como "semi-uncensored" o "heretic" que elimina parte de los filtros corporativos del modelo base. Es un artefacto de la comunidad, no una publicación oficial de Qwen, y su licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text, video-text-to-text) con atención lineal (`linear_attn`) y soporte MTP; familia `qwen3_5` |
| Parametros totales | 11.575.659.760 (según safetensors del repo); el nombre comercial indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) en el modelo base |
| Tipos de cuantizacion | W4A16 AutoRound (4 bits pesos, 16 bits activaciones), grupo 32, simétrico, 1000 iteraciones; capas críticas en FP16/BF16 |
| Idiomas soportados | en, zh, ru, uk, el, he |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`auto_round:auto_gptq`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que procesa texto, imagen y vídeo (tamaño de parche temporal 2), con atención lineal en determinadas proyecciones y soporte de Multi-Token Prediction para acelerar la decodificación. La cuantización de goldhub no reentrena el modelo: aplica AutoRound con 1000 iteraciones de calibración sobre los pesos BF16 originales, dejando en precisión completa `embed_tokens`, `model.visual.*`, `linear_attn.*` (`in_proj_a/b/qkv/z`, `out_proj`) y `lm_head`. Esa decisión explica que el repo pese 28,3 GB frente a los 15-18 GB de un INT4 agresivo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base, más allá de la mención del autor a un ajuste de alineación "semi-uncensored". El pipeline de cuantización está documentado en la model card (AutoRound v0.15.0, W4A16, grupo 32, simétrico).

## Capacidades

- Generación de texto y razonamiento paso a paso, con formato matemático en LaTeX.
- Comprensión de imágenes y vídeo de forma nativa (pipeline `image-text-to-text` y `video-text-to-text`).
- Generación de código en Python, incluido código con análisis de complejidad y arneses de benchmark.
- Ventana de contexto de hasta 256K tokens para resumen y síntesis de documentos largos.
- Multi-Token Prediction (MTP) para acelerar la inferencia.
- Capacidades multilingües en inglés, chino, ruso, ucraniano, griego y hebreo.
- Alineación "semi-uncensored": menor tasa de rechazos en contenido filosófico, creativo o técnico sensible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos: con 256K tokens de contexto puede resumir informes, contratos o expedientes completos en una sola pasada sin trocear el texto.
- Procesamiento de vídeo e imagen: descripción detallada de fotogramas, extracción de información de capturas o generación de subtítulos descriptivos en pipelines de contenido.
- Generación de código en local: produce código Python conforme a PEP-8 y puede integrarse en entornos de desarrollo sin conexión a la nube, gracias a su despliegue en dos RTX 3090.
- Asistencia técnica y atención al cliente: conversaciones multi-turno con contexto largo, útil para soporte que requiere recordar el historial completo de un caso.
- Investigación y redacción creativa sin filtros: el ajuste "heretic" lo hace adecuado para ficción, ensayo filosófico y exploración de ideas que otros modelos rechazan.
- Razonamiento matemático y resolución de problemas: útil en entornos educativos o de análisis que requieren pasos intermedios verificables y notación formal.
- Traducción y procesamiento multilingüe: cubre ruso, ucraniano, griego y hebreo, lo que lo hace útil en flujos de documentación regional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pruebas internas cualitativas:

| Prueba | Resultado reportado |
|---|---|
| Velocidad de generación | ~56,6 tok/s en hardware de consumo estándar |
| Razonamiento matemático | Resuelve acertijos y problemas de velocidad relativa con pasos en LaTeX |
| Generación de código | Implementación de la criba de Eratóstenes con `bitarray`, análisis de complejidad y harness |
| Contexto largo | Síntesis de la historia de los LLM desde Word2Vec hasta MoE y MTP |
| Creatividad | Ficción cyberpunk/noir y ensayo filosófico sobre conciencia artificial |

## Requisitos de hardware

- VRAM estimada: ~28 GB de pesos en disco; en inferencia se recomienda un mínimo de 32-48 GB de VRAM según longitud de contexto y lote.
- Configuración recomendada por el autor: 2x RTX 3090 (24 GB) con `tensor-parallel-size=2`.
- GPU empresariales: A100 40/80 GB, H100, L40S; una sola GPU de 48 GB o superior puede alojar el modelo con contexto moderado.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en solitario por el tamaño de los pesos; requiere al menos dos GPU o descarga parcial a CPU.
- Despliegue: vLLM (`--trust-remote-code`, `--max-model-len 131072`, `--max-num-seqs 2`), SGLang (`--tp 1` o 2) y Transformers con `device_map="auto"`.
- Latencia y throughput: ~56,6 tok/s reportados por el autor en hardware de consumo; no hay datos de latencia por token ni de throughput con lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goldhub/Qwen3.8-27B-INT4-W4A16-AutoRound | 11,57B (safetensors); 27B nominales | 256K | W4A16 AutoRound, grupo 32 | Apache 2.0 | Hugging Face, 312 descargas |
| Qwen/Qwen3.8-27B (base) | 27B nominales | 256K | BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones INT4 convencionales del mismo base | 27B nominales | 256K | W4A16 sin preservación FP16 | Apache 2.0 | Depende del autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento real frente a alternativas. La diferencia principal frente al base es el peso (28,3 GB frente a ~54 GB en BF16) y frente a otros INT4, la preservación de capas críticas en FP16/BF16.

## Limitaciones y advertencias

- El ajuste "semi-uncensored" o "heretic" reduce los rechazos ante contenido sensible; no es apto para despliegues orientados al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor no aporta métricas de fidelidad ni de tasa de error.
- El tamaño de pesos (28,3 GB) impide su uso en una única GPU de consumo de 24 GB, a diferencia de otras cuantizaciones INT4 más agresivas.
- La ventana de 256K requiere ajuste cuidadoso del batching; el autor advierte de que el contexto largo exige gestión de memoria prudente.
- El modelo está etiquetado como `qwen3_5` y `qwen3.8`, lo que puede generar confusión sobre la versión exacta del base; conviene verificar contra el repositorio oficial.
- La discrepancia entre el nombre "27B" y los 11,57B de parámetros en safetensors debe tenerse en cuenta al planificar el hardware.
- Soporte de tool calling y de agentes no documentado; no asumir su disponibilidad sin validación previa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las condiciones de Qwen deben verificarse de forma independiente.
- El repositorio es un artefacto de la comunidad (goldhub), no una publicación oficial de Qwen; no hay garantía de mantenimiento ni de actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goldhub/Qwen3.8-27B-INT4-W4A16-G32-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AutoRound: no disponible en la información proporcionada
- Documentación de vLLM: no disponible en la información proporcionada
- Documentación de SGLang: no disponible en la información proporcionada
