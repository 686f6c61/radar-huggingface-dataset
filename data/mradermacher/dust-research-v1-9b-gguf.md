# mradermacher/dust-research-v1-9b-GGUF

## Resumen

`mradermacher/dust-research-v1-9b-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por el usuario mradermacher a partir del modelo base `Sandflow/dust-research-v1-9b`, un modelo de lenguaje de aproximadamente 8.950 millones de parámetros (8,95 B). No se trata de un modelo nuevo, sino de una redistribución en formatos cuantizados listos para su uso con motores de inferencia compatibles con GGUF, como llama.cpp, Ollama o servidores compatibles con la API de endpoints.

El modelo base está orientado a tareas conversacionales, según los tags del repositorio (`conversational`, `endpoints_compatible`). El repositorio ofrece un conjunto amplio de cuantizaciones que van desde `F16` (sin pérdida) hasta `Q2_K` (muy agresiva), pasando por `Q3_K_S/M/L`, `Q4_K_S/M`, `Q5_K_S/M`, `Q6_K`, `Q8_0` e `IQ4_XS`, lo que permite ajustar el equilibrio entre calidad y huella de memoria en distintos entornos de despliegue.

Su relevancia práctica radica en que facilita ejecutar un modelo de ~9 B en hardware de consumo mediante cuantización, sin necesidad de reproducir el proceso de conversión. La información pública disponible sobre el modelo base (arquitectura, datos de entrenamiento, licencia, benchmarks) es muy limitada, por lo que esta ficha marca explícitamente como "no disponible" todo dato no confirmado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Sandflow/dust-research-v1-9b`; no se detalla en la información proporcionada) |
| Parámetros totales | 8.953.803.264 (~8,95 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del modelo base `Sandflow/dust-research-v1-9b`: no se confirma si es un transformer denso, un modelo MoE, híbrido o de otro tipo. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único verificable en el repositorio es el proceso de cuantización: se generaron cuantizaciones estáticas a partir de los pesos en formato Hugging Face (`convert_type: hf`) mediante la herramienta de cuantización de llama.cpp (`quantize_version: 2`), con tensores de salida cuantizados (`output_tensor_quantised: 1`). El repositorio ocupa 28,8 GB en total, coherente con la suma de múltiples variantes de cuantización de un modelo de ~9 B.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Compatible con endpoints de API (`endpoints_compatible`), lo que permite servirlo mediante servidores compatibles con la API de OpenAI.
- Ejecución en motores GGUF (llama.cpp, Ollama y derivados).
- No se dispone de información sobre capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling, uso de agentes o modo de pensamiento (etiquetas think). Todos estos puntos deben considerarse "no disponible" hasta confirmación.

## Casos de uso

- Chat conversacional local en estaciones de trabajo: el modelo puede servirse con llama.cpp u Ollama en una máquina con GPU de consumo usando cuantizaciones Q4_K_M o Q5_K_M, manteniendo una huella de memoria manejable para un modelo de ~9 B.
- Prototipado de asistentes con API compatible con OpenAI: al estar etiquetado como `endpoints_compatible`, puede integrarse en aplicaciones existentes que ya consumen dicha API sin reescribir el cliente.
- Evaluación comparativa de cuantizaciones: el repositorio incluye desde F16 hasta Q2_K, lo que permite medir la degradación de calidad frente al tamaño en un mismo modelo base.
- Despliegue en entornos con VRAM limitada: variantes como Q3_K_S o Q2_K permiten ejecutar el modelo en GPUs con 8 GB o menos, a costa de pérdida de precisión.
- Investigación sobre modelos de ~9 B: útil como punto de partida para estudios de eficiencia de cuantización o de comportamiento conversacional en modelos de ese tamaño.
- Inferencia en CPU: las cuantizaciones GGUF permiten ejecutar el modelo en CPU con llama.cpp cuando no hay GPU disponible, aunque con latencias mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según tamaño de ~9 B y cuantización):
  - F16: ~18 GB.
  - Q8_0: ~9,5 GB.
  - Q6_K: ~7,5 GB.
  - Q5_K_M: ~6,5 GB.
  - Q4_K_M: ~5,5 GB.
  - Q3_K_M: ~4,5 GB.
  - Q2_K: ~3,5 GB.
  - IQ4_XS: ~5 GB.
  (Estimaciones basadas en el número de parámetros; no confirmadas por el autor.)
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en RTX 3090/4090 (24 GB) con cualquier cuantización, y en GPUs de 8-12 GB con cuantizaciones Q4 o inferiores.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de 8 GB o más usando Q4_K_M o cuantizaciones menores.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF/endpoints; no se confirman otras (vLLM, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base (arquitectura, contexto, licencia, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- La licencia no está indicada en la información proporcionada; antes de usar el modelo en producción o con fines comerciales debe verificarse la licencia del modelo base `Sandflow/dust-research-v1-9b`.
- No se conocen los idiomas soportados ni la longitud de contexto, lo que impide garantizar un comportamiento adecuado en castellano o en conversaciones largas.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni documentación del modelo base, no puede descartarse.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No hay información sobre sesgos, datos de entrenamiento ni proceso de alineación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/dust-research-v1-9b-GGUF
- Modelo base: https://huggingface.co/Sandflow/dust-research-v1-9b
