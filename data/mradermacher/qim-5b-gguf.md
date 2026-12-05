# mradermacher/Qim-5B-GGUF

## Resumen

Qim-5B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo base Qim-5B, publicada por el usuario mradermacher. El repositorio no contiene un modelo original, sino una conversión del checkpoint de Antinimus/Qim-5B a los formatos de cuantización que consume llama.cpp y sus derivados (Ollama, LM Studio, etc.). Por tanto, su valor está en facilitar la inferencia local del modelo original en hardware modesto, no en aportar capacidades nuevas.

La información pública disponible es mínima: la model card se limita a una lista de cuantizaciones generadas y a la referencia al modelo de origen. No se documentan arquitectura, número de parámetros, longitud de contexto, idiomas ni licencia en este repositorio, por lo que cualquier dato de ese tipo debe consultarse en la ficha del modelo base Antinimus/Qim-5B.

El interés actual de esta ficha es doble: por un lado, permite a desarrolladores desplegar un modelo de aproximadamente 5B de parámetros en GPU de consumo mediante cuantizaciones de 2 a 8 bits; por otro, sirve como ejemplo de repositorio de cuantización estática generado con la herramienta de mradermacher, ampliamente utilizada en el ecosistema GGUF.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Antinimus/Qim-5B) |
| Parametros totales | aproximadamente 5B (deducido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación de este repositorio. El nombre Qim-5B sugiere un transformer de aproximadamente 5000 millones de parámetros, pero no se confirma en la model card. Tampoco se documentan datos de entrenamiento, número de tokens, composición del corpus ni si hubo etapas de RLHF o DPO.

Lo único verificable es el proceso de cuantización: la model card incluye metadatos internos (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) que indican que los pesos se convirtieron desde un checkpoint en formato Hugging Face y se cuantizaron con la versión 2 del pipeline de mradermacher. Se han generado cuantizaciones estáticas (no k-quants dinámicas mezcladas) para los niveles listados, incluyendo IQ4_XS, una cuantización de tipo i-quant que ofrece mejor relación calidad/tamaño que Q4_K_S en muchos casos.

## Capacidades

- Generación de texto en el modelo base, cuyas capacidades concretas no se detallan en este repositorio.
- Inferencia local en CPU y GPU mediante llama.cpp y compatibles, gracias al formato GGUF.
- Ejecución con offload parcial de capas a GPU en equipos con poca VRAM.
- Soporte de los modos de muestreo y plantillas de chat que implemente el modelo base (no documentados aquí).
- No se documentan tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue en portátiles y equipos de sobremesa sin GPU dedicada: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de ~5B en CPU con 8-16 GB de RAM, útil para prototipos y pruebas offline.
- Inferencia en GPU de consumo con VRAM limitada: Q4_K_S o IQ4_XS caben en tarjetas de 6-8 GB, lo que facilita experimentar con el modelo base sin infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: al ofrecer desde Q2_K hasta x-f16, el repositorio permite medir la degradación de calidad frente al tamaño en un mismo modelo, algo útil para decidir el nivel óptimo en producción.
- Integración en Ollama o LM Studio: al ser GGUF estándar, el modelo se puede importar directamente en estas herramientas para asistentes locales de escritorio.
- Pruebas de pipelines de generación de texto en CI: un GGUF pequeño permite ejecutar tests de integración con modelos reales sin depender de APIs externas.
- Distribución de demos offline: para talleres, charlas o entornos sin conectividad, una cuantización Q4 permite llevar el modelo en una memoria USB y ejecutarlo con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para un modelo de ~5B según cuantización (estimación orientativa, no confirmada por el autor):
  - x-f16: ~10 GB.
  - Q8_0: ~5,5 GB.
  - Q6_K: ~4,2 GB.
  - Q5_K_M: ~3,6 GB.
  - Q4_K_M: ~3,1 GB.
  - Q3_K_M: ~2,5 GB.
  - Q2_K: ~1,9 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para cuantizaciones altas; RTX 3050 8 GB o GTX 1660 6 GB para Q4/Q3.
- Cabe en GPU de consumo: sí, prácticamente todas las cuantizaciones por debajo de Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían el checkpoint original en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qim-5B-GGUF (este) | ~5B (no confirmado) | no disponible | GGUF | no disponible | Cuantizaciones estáticas de un modelo base poco documentado |
| Llama 3.2 3B Instruct GGUF | 3B | 128k | GGUF | Llama 3.2 Community License | Alternativa consolidada de tamaño similar con ecosistema amplio |
| Qwen2.5 3B Instruct GGUF | 3B | 32k | GGUF | Apache 2.0 | Buena cobertura multilingüe y soporte de tool calling |
| Phi-3.5-mini GGUF | 3,8B | 128k | GGUF | MIT | Orientado a razonamiento y código, con licencia permisiva |

La comparación directa con estos modelos es limitada porque no se dispone de datos de rendimiento ni de licencia del modelo base Qim-5B.

## Limitaciones y advertencias

- La model card no especifica licencia; no se puede asumir uso comercial sin consultar el repositorio original Antinimus/Qim-5B.
- No se documentan sesgos, idiomas ni datos de entrenamiento, lo que impide evaluar riesgos de alucinación o cobertura lingüística.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_S) degradan notablemente la calidad en modelos pequeños; se recomienda Q4_K_M o superior para uso real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Al ser una conversión de terceros, pueden existir diferencias respecto al checkpoint original en tokenizador o plantilla de chat; conviene verificar el modelo base antes de producción.
- No hay garantía de soporte a tool calling, agentes o modo de razonamiento; depende enteramente del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qim-5B-GGUF
- Modelo base: https://huggingface.co/Antinimus/Qim-5B
- Herramienta de cuantización de mradermacher: no disponible en la información proporcionada.
