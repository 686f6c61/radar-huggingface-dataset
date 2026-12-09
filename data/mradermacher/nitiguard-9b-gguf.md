# mradermacher/NitiGuard-9B-GGUF

## Resumen

NitiGuard-9B-GGUF es una redistribución en formato GGUF del modelo NitiGuard-9B, publicado por el usuario mradermacher en Hugging Face. El repositorio contiene únicamente cuantizaciones estáticas del modelo original alojado en akhilvarsh/NitiGuard-9B, generadas con la herramienta de cuantización habitual del ecosistema llama.cpp. No se trata, por tanto, de un modelo entrenado por mradermacher, sino de un artefacto de conversión y empaquetado para facilitar la inferencia en CPU y GPU de consumo.

La información pública disponible es mínima: la model card del repositorio se limita a listar las variantes de cuantización generadas y a enlazar el modelo base. No se especifican la arquitectura interna, el número exacto de parámetros, la longitud de contexto, los idiomas soportados ni la licencia. El nombre sugiere un tamaño de aproximadamente 9.000 millones de parámetros, coherente con la nomenclatura habitual de modelos derivados de familias como Gemma 2 9B o similares, aunque esto no puede confirmarse con los datos proporcionados.

Su relevancia es práctica: permite ejecutar NitiGuard-9B en entornos con recursos limitados mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de infraestructura de GPU de datacenter. Al no haber descargas ni likes registrados en el momento de la consulta, se trata de un artefacto reciente y de baja difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer decoder-only de ~9B, sin confirmar) |
| Parametros totales | aproximadamente 9B (inferido del nombre, no confirmado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en el repo base akhilvarsh/NitiGuard-9B |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en los datos proporcionados. La model card del repositorio GGUF no describe la estructura interna (transformer denso, MoE, híbrido, etc.), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento explícito.

Lo único verificable es el proceso de conversión: los metadatos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los pesos se convirtieron desde el formato Hugging Face original a GGUF y posteriormente se cuantizaron con la herramienta estándar de llama.cpp. La lista de cuantizaciones cubre desde f16 sin pérdida hasta Q2_K e IQ4_XS para escenarios de memoria muy restringida.

## Capacidades

- Generación de texto: capacidad esperada de un modelo de ~9B, aunque no verificada en la documentación.
- Razonamiento y código: no disponible; la model card no detalla capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia local: capacidad confirmada de facto por el formato GGUF, ejecutable en llama.cpp, Ollama y runtimes compatibles.

## Casos de uso

- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de ~9B en CPU con 8-16 GB de RAM, útil para prototipos y pruebas offline.
- Inferencia en GPU de consumo: con Q4_K_M, un modelo de ~9B ocupa aproximadamente 5-6 GB de VRAM, por lo que cabe en tarjetas de 8 GB como la RTX 3060 Ti o la RTX 4060, dejando margen para el contexto.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantización en calidad y velocidad sobre el mismo modelo base.
- Integración en aplicaciones de escritorio: mediante Ollama o llama.cpp embebido, se puede distribuir un asistente local sin dependencia de APIs externas.
- Entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo, adecuado para procesamiento de texto sensible siempre que la licencia del modelo base lo permita (no confirmada).
- Servido ligero con vLLM o TGI: si se dispone de GPU con suficiente VRAM (f16 o Q8_0), se puede servir como backend de una API interna, aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~9B, estimación orientativa):
  - f16: ~18 GB (requiere GPU de 24 GB como RTX 3090/4090, A10G o superior).
  - Q8_0: ~9,5 GB (RTX 4080, RTX 3090, A10).
  - Q5_K_M: ~6,5 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
  - Q4_K_M: ~5,5 GB (RTX 3060 Ti 8 GB, RTX 4060 8 GB).
  - Q3_K_M: ~4,5 GB (GPU de 6-8 GB o CPU con 8 GB de RAM).
  - Q2_K / IQ4_XS: ~3,5-5 GB (CPU con 8 GB de RAM o GPU de 6 GB).
- GPU recomendadas: A100/H100 para f16 con contexto largo; RTX 4090 o 3090 para Q8_0; RTX 4060/3060 para Q4_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M en adelante en tarjetas de 8 GB; Q2_K e IQ4_XS en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y vLLM/TGI solo si se convierte a otros formatos o se usa el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus competidores directos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A nivel de formato, la comparativa relevante es entre variantes del propio repositorio:

| Variante | Tamaño aproximado en disco | Uso recomendado |
|---|---|---|
| f16 | ~18 GB | Máxima calidad, GPU de 24 GB o más |
| Q8_0 | ~9,5 GB | Calidad casi idéntica, GPU de 12-16 GB |
| Q5_K_M | ~6,5 GB | Buen equilibrio calidad/memoria |
| Q4_K_M | ~5,5 GB | Opción por defecto para GPU de 8 GB |
| Q3_K_M | ~4,5 GB | GPU de 6 GB o CPU con 8 GB de RAM |
| Q2_K | ~3,5 GB | Memoria muy limitada, pérdida notable de calidad |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base akhilvarsh/NitiGuard-9B antes de cualquier despliegue en producción.
- Idiomas no documentados: se desconoce si el modelo está entrenado en castellano o si su rendimiento en este idioma es aceptable.
- Contexto no documentado: no se puede planificar el uso en conversaciones largas o documentos extensos sin conocer la ventana real.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineación no se puede estimar su magnitud.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento, no es posible evaluar sesgos de género, idioma o dominio.
- Cuantizaciones agresivas: Q2_K e IQ4_XS pueden degradar notablemente la coherencia y el razonamiento; se recomienda validar la calidad antes de usarlas en producción.
- Artefacto de terceros: el repositorio es una conversión no oficial; el autor original del modelo no necesariamente la respalda.
- Sin actividad comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NitiGuard-9B-GGUF
- Modelo base: https://huggingface.co/akhilvarsh/NitiGuard-9B
- Perfil del autor de la cuantización: https://huggingface.co/mradermacher
