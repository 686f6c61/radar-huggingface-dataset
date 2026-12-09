# mradermacher/BUSTA-BB-Qwen3-1.7B-GGUF

## Resumen

BUSTA-BB-Qwen3-1.7B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo BUSTA-BB-Qwen3-1.7B, publicado por el usuario mradermacher en Hugging Face. El modelo base, alojado por the-mitre-corporation, parte de Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros de la familia Qwen3 de Alibaba. La ficha del repositorio no aporta información sobre el pipeline, la licencia ni los idiomas soportados.

El repositorio se limita a redistribuir pesos cuantizados generados con herramientas de conversión de tipo HF (convert_type: hf) y quantize_version 2, con el tensor de salida cuantizado. No incluye model card descriptiva, datos de entrenamiento ni resultados de evaluación. Las cuantizaciones publicadas son x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS.

Su relevancia es práctica: permite ejecutar un modelo de 1.7B parámetros en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio), con un rango de cuantizaciones que va desde los ~0,7 GB de Q2_K hasta los ~3,4 GB de f16. Al no haber descargas ni likes en el momento de la consulta, se trata de un artefacto de distribución más que de un modelo con tracción comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B; no confirmado en la model card) |
| Parametros totales | 1.700 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación (RLHF/DPO) en la información proporcionada. El nombre del modelo indica que se trata de un derivado de Qwen3-1.7B, lo que implica un transformer decoder-only denso con atención causal, pero la model card de este repositorio no lo confirma ni detalla variantes como atención lineal o decodificación especulativa.

El único dato técnico verificable es el proceso de cuantización: se aplicó quantize_version 2 con output_tensor_quantised activado y conversión de tipo HF, generando las doce variantes GGUF listadas. No se documenta el dataset de calibración ni la metodología de cuantización más allá de las etiquetas internas del repositorio.

## Capacidades

- Generación de texto autoregresiva (heredada del modelo base Qwen3-1.7B; no verificada en esta ficha).
- Razonamiento y matemáticas básicas: capacidad esperable en un modelo de 1.7B, sin datos de evaluación disponibles.
- Generación de código: no confirmada para esta variante.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado local en portátiles: con Q4_K_M (~1,1 GB) el modelo cabe en CPU y en GPUs integradas, permitiendo probar pipelines de generación de texto sin infraestructura cloud.
- Inferencia en dispositivos de borde: las cuantizaciones Q2_K y Q3_K_S reducen el peso por debajo de 1 GB, útiles para Raspberry Pi o mini-PC con poca RAM.
- Pruebas de integración con llama.cpp: sirve como modelo de referencia para validar pipelines de conversión GGUF y comparar calidad entre cuantizaciones en un mismo hardware.
- Experimentación académica con modelos pequeños: facilita estudiar el efecto de la cuantización en la perplejidad y la coherencia sin necesidad de GPUs de datacenter.
- Generación de texto offline en aplicaciones de escritorio: integrable en LM Studio u Ollama para asistentes locales sin conexión.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo, lo que permite medir el compromiso entre tamaño, velocidad y calidad en un mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto):
  - Q2_K: ~0,7 GB
  - Q3_K_S / Q3_K_M: ~0,85-0,95 GB
  - Q4_K_S / Q4_K_M: ~1,0-1,1 GB
  - Q5_K_M: ~1,3 GB
  - Q6_K: ~1,5 GB
  - Q8_0: ~1,9 GB
  - f16: ~3,4 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090 o superiores sin problema. En A100/H100 el modelo está sobredimensionado para la GPU, pero funciona.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas GTX 1650 (4 GB) y GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Qwen3-1.7B-GGUF | 1,7B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen3-1.7B (base) | 1,7B | no disponible | no disponible | safetensors | Hugging Face (Qwen) |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Hugging Face (Meta) |
| Gemma 3 1B | 1B | 32K | Gemma Terms | safetensors, GGUF | Hugging Face (Google) |

La comparativa se basa en datos públicos de los modelos alternativos; los datos del modelo de esta ficha provienen únicamente del nombre y de las etiquetas del repositorio. No se dispone de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- La model card no documenta licencia: no se puede confirmar el uso comercial sin consultar el repositorio del modelo base (the-mitre-corporation/BUSTA-BB-Qwen3-1.7B) y la licencia de Qwen3.
- No hay información sobre sesgos, alineación ni filtros de seguridad del modelo base.
- Riesgo de alucinación inherente a modelos de 1.7B parámetros; no apto para tareas que requieran alta fiabilidad factual sin verificación.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del artefacto.
- No se especifican idiomas soportados; el comportamiento multilingüe del modelo base no está verificado en esta variante.
- Al ser una redistribución de terceros, la trazabilidad del proceso de cuantización depende únicamente de las etiquetas internas del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/BUSTA-BB-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Qwen3-1.7B
