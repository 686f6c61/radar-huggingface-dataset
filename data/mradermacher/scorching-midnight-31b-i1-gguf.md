# mradermacher/Scorching-Midnight-31B-i1-GGUF

## Resumen

Scorching-Midnight-31B-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo base Scorching-Midnight-31B, publicado por Cyclone-Labs y convertido por mradermacher. El repositorio ofrece versiones cuantizadas con el método "i1" (imatrix, cuantización ponderada con matriz de importancia) pensadas para ejecución local en CPU y GPU mediante llama.cpp y derivados.

El modelo base cuenta con aproximadamente 30.700 millones de parámetros (30.697.345.596 según los metadatos del Hub), lo que lo sitúa en la categoría de modelos de ~31B. El repositorio ocupa 11,9 GB e incluye un amplio abanico de niveles de cuantización, desde IQ1_S e IQ2_XXS hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y memoria ocupada.

Su relevancia radica en que facilita el despliegue de un modelo de 31B en hardware de consumo mediante cuantizaciones agresivas, algo especialmente útil para desarrolladores que quieren evaluar el modelo sin acceso a GPUs de datacenter. La información pública disponible del repositorio es escasa: no se detallan licencia, idiomas, arquitectura interna ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Scorching-Midnight-31B (tipo de transformer, mecanismos de atención, posible uso de MoE, etc.). Los metadatos del repositorio indican únicamente el número total de parámetros (~30,7B) y que las cuantizaciones se generaron con el método i1 basado en imatrix (matriz de importancia), etiquetado como `convert_type: hf` y `quantize_version: 2`.

Tampoco hay datos públicos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio de cuantización únicamente referencia el modelo original en `Cyclone-Labs/Scorching-Midnight-31B`, sin aportar detalles técnicos adicionales.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational`, lo que sugiere uso orientado a diálogo.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el formato GGUF es utilizable con servidores compatibles con la API de endpoints.
- Ejecución local mediante llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.).
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- Evaluación local de un modelo de ~31B en equipos de desarrollo: las cuantizaciones Q4_K_M o Q5_K_M permiten probar el modelo en GPUs de consumo (por ejemplo, RTX 3090/4090 con 24 GB) sin necesidad de infraestructura de datacenter.
- Prototipado de asistentes conversacionales: al estar etiquetado como `conversational`, puede integrarse en prototipos de chat multi-turno mediante llama.cpp server o Ollama.
- Despliegue en entornos con memoria limitada: las variantes IQ2_XXS, IQ2_XS o IQ1_S permiten ejecutar el modelo en configuraciones de VRAM muy reducida, a costa de pérdida de calidad.
- Integración en pipelines con API compatible con OpenAI: la etiqueta `endpoints_compatible` facilita su uso detrás de servidores que expongan una API estilo OpenAI.
- Experimentación académica con cuantizaciones imatrix: el repositorio sirve como caso de estudio para comparar la degradación de calidad entre niveles de cuantización (de Q6_K a IQ1_S) sobre un mismo modelo base.
- Uso en estaciones de trabajo sin GPU: las cuantizaciones Q4_0 o Q4_1 permiten inferencia en CPU con llama.cpp para tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño de cada cuantización y los ~30,7B parámetros):
  - Q6_K: ~25-26 GB
  - Q5_K_M: ~21-22 GB
  - Q4_K_M: ~18-19 GB
  - Q4_K_S / Q4_0 / Q4_1: ~17-18 GB
  - Q3_K_M / IQ3_M: ~14-15 GB
  - Q2_K / IQ2_M: ~11-12 GB
  - IQ1_S / IQ2_XXS: ~8-10 GB
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en datacenter; RTX 4090 (24 GB) para cuantizaciones Q4_K_M o inferiores; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o menores; en GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3 agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF y endpoints estilo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Scorching-Midnight-31B-i1-GGUF | ~30,7B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelo base Scorching-Midnight-31B | ~30,7B (según repo de origen) | no disponible | no disponible | safetensors (presumible) | Hugging Face (Cyclone-Labs) |
| Alternativas de ~30B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base en `Cyclone-Labs/Scorching-Midnight-31B` antes de usarlo en producción.
- Idiomas no documentados: se desconoce el soporte multilingüe real.
- Contexto no documentado: no se conoce la longitud máxima de contexto soportada.
- Riesgo de alucinación: no hay evaluaciones publicadas que permitan estimar la fiabilidad del modelo.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS, IQ2_S) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso serio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay información sobre sesgos, datos de entrenamiento ni procedencia del corpus.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Scorching-Midnight-31B-i1-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Scorching-Midnight-31B
