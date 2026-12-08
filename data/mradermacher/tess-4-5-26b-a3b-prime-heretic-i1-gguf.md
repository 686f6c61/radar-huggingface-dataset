# mradermacher/Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF es una cuantización en formato GGUF del modelo Tess-4.5-26B-A3B-Prime-heretic, publicada por el usuario mradermacher. El modelo base, alojado por WaveCut, es una variante "heretic" (presumiblemente una versión sin las capas de rechazo o alineación restrictiva típicas) de un modelo de arquitectura Mixture of Experts con 26.070.385.152 parámetros totales y, según el nombre, aproximadamente 3.000 millones de parámetros activos por token (sufijo A3B).

La relevancia de esta ficha es doble: por un lado, documenta un modelo MoE de gran tamaño con etiqueta "conversational" orientado a diálogo; por otro, ilustra el ecosistema de cuantizaciones comunitarias con imatrix que permiten ejecutar modelos de 26B en hardware de consumo. El repositorio ocupa 39,9 GB e incluye múltiples niveles de cuantización desde IQ1_S hasta Q6_K.

No se dispone de información sobre licencia, idiomas soportados ni pipeline declarado. La model card únicamente indica que se trata de cuantizaciones ponderadas con imatrix del modelo original de WaveCut, generadas con la herramienta de cuantización estándar (quantize_version 2, convert_type hf).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles no disponibles |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | ~3B (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de aproximadamente 26B parámetros totales con unos 3B activos por token, según se deduce de la nomenclatura A3B. La arquitectura exacta (número de expertos, capas, atención) no está documentada en la información disponible. El sufijo "heretic" sugiere una variante sometida a un proceso de ablación de rechazos o desalineación deliberada, práctica común en la comunidad para eliminar respuestas de negativa del modelo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card únicamente documenta el proceso de cuantización: se usaron cuantizaciones ponderadas con imatrix (matriz de importancia) del modelo original de WaveCut, lo que típicamente mejora la calidad de cuantizaciones agresivas (Q2, IQ2, IQ3) frente a la cuantización uniforme.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" indica un ajuste orientado a diálogo multi-turno.
- Razonamiento y generación de código: capacidades esperables en un modelo de esta familia, aunque no confirmadas explícitamente.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Modo "heretic": ausencia (presunta) de capas de rechazo, lo que permite respuestas sin negativas defensivas.
- Capacidad especial (thinking mode, visión, audio): no disponible.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar un MoE de 26B en GPUs con 16-24 GB de VRAM, aprovechando que solo ~3B parámetros se activan por token.
- Experimentación con modelos sin alineación restrictiva: el carácter "heretic" lo hace útil para investigación sobre comportamiento de modelos y estudios de seguridad.
- Chat conversacional autoalojado: la etiqueta conversational y el formato GGUF permiten integrarlo en interfaces como llama.cpp u Ollama para asistentes privados.
- Prototipado rápido en entornos con presupuesto limitado: las cuantizaciones IQ2/IQ3 reducen el peso a menos de 12 GB, permitiendo pruebas en portátiles con GPU modesta.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 24 niveles de cuantización, ideal para estudiar la degradación de calidad según el bitrate.
- Fine-tuning o destilación sobre el modelo base: aunque el GGUF no es directamente entrenable, sirve como referencia de comportamiento para comparar con el modelo original en safetensors.
- Investigación sobre MoE eficientes: analizar el equilibrio entre parámetros totales y activos en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (peso aproximado del repo: 39,9 GB para todas las variantes; el archivo individual varía):
  - IQ1_S / IQ1_M: ~5-7 GB
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~7-9 GB
  - IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M / Q3_K_S / Q3_K_M / Q3_K_L: ~10-13 GB
  - IQ4_XS / Q4_K_S / Q4_K_M / small-IQ4_NL: ~14-16 GB
  - Q5_K_S / Q5_K_M: ~17-19 GB
  - Q6_K: ~21-23 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q5/Q6; RTX 4080/4070 Ti (16 GB) para Q4; RTX 3060 12 GB o inferiores para IQ2/IQ3. Para Q6_K con contexto largo, A100 40 GB o H100.
- Cabe en GPU de consumo: sí, desde IQ1 hasta Q6_K en tarjetas de 24 GB; Q4 en 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no soportan GGUF de forma nativa (requieren conversión).
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, se espera throughput superior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic (este) | ~26B | ~3B | no disponible | no disponible | GGUF |
| Modelos MoE de ~20-30B con ~3B activos (p. ej. familia Qwen MoE) | ~20-30B | ~3B | variable | variable | safetensors/GGUF |
| Modelos densos de ~7-8B | ~7-8B | ~7-8B | variable | variable | safetensors/GGUF |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas concretas. La comparación cualitativa se limita al perfil MoE (26B totales, ~3B activos) frente a densos de 7-8B, con mayor capacidad potencial pero mayor huella de memoria.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; verificar con el modelo base de WaveCut antes de producción.
- Modelo "heretic": la ablación de rechazos puede aumentar el riesgo de generar contenido dañino, sesgado o inapropiado; requiere filtros adicionales en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Cuantizaciones agresivas (IQ1, IQ2): degradación notable de calidad; no recomendadas para tareas de razonamiento.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el modelo base y la cuantización son recientes y poco probados.
- Sin benchmarks ni evaluaciones de seguridad: no apto para despliegues críticos sin validación propia.
- Fecha de creación futura (2026-12-08): metadato anómalo que sugiere posible error de registro o repositorio de prueba.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF
- Modelo base: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Perfil del cuantizador: https://huggingface.co/mradermacher
