# mradermacher/flint-v1.1-GGUF

## Resumen

flint-v1.1-GGUF es la versión cuantizada en formato GGUF del modelo flint-v1.1, publicado por el usuario mradermacher a partir de los pesos originales de RecursiveSI. Se trata de una conversión estática orientada a inferencia local mediante llama.cpp y herramientas compatibles, con un conjunto de cuantizaciones que abarca desde Q2_K hasta F16. El modelo original cuenta con aproximadamente 39.785 millones de parámetros (39,8B), lo que lo sitúa en la gama de modelos densos de gran tamano aptos para despliegues con hardware de gama alta o cuantizaciones agresivas en GPUs de consumo.

La relevancia de esta ficha radica en que el repositorio es exclusivamente una distribución de cuantizaciones: no aporta información sobre arquitectura, datos de entrenamiento, licencia ni idiomas, que deben consultarse en el repositorio del modelo base. El pipeline declarado es "conversational", y los tags incluyen "endpoints_compatible" y "region:us", lo que sugiere compatibilidad con endpoints de inferencia estándar, pero no se dispone de más detalles técnicos verificables.

Dado que la model card del repositorio cuantizado solo contiene metadatos de la herramienta de conversión (versión de cuantización, tipo de conversión hf, lista de quants generados), esta ficha se limita a documentar lo que es verificable y marca explícitamente como "no disponible" todo aquello que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 39.785.287.456 (39,8B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 22,7 GB; pesos originales en safetensors según el dato de parámetros) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base flint-v1.1 (RecursiveSI). El dato de parámetros totales (39.785.287.456) confirma que se trata de un modelo de aproximadamente 39,8B parámetros, pero no se especifica si es un transformer denso, un MoE, un híbrido SSM/attention ni ninguna otra variante. Tampoco consta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Respecto a la conversión, la model card del repositorio cuantizado indica únicamente metadatos de la herramienta: quantize_version 2, output_tensor_quantised 1, convert_type hf y la lista de cuantizaciones generadas. No hay información sobre innovaciones técnicas del modelo original (decodificación especulativa, atención lineal, etc.) ni sobre el proceso de cuantización más allá de los tipos producidos.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es "conversational", lo que indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse a través de APIs de inferencia estándar, aunque no se detalla qué endpoints concretos.
- Capacidades de razonamiento, código, matemáticas o visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue conversacional local: al estar distribuido en GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en equipos con suficiente memoria, sirviendo como asistente de chat privado sin dependencia de la nube.
- Prototipado de asistentes con cuantización Q4_K_M: esta cuantización ofrece un equilibrio habitual entre tamano y calidad, adecuada para pruebas de concepto en estaciones de trabajo con GPUs de consumo de gama alta.
- Evaluación comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta F16, lo que permite medir la degradación de calidad frente al coste de memoria en un mismo modelo base.
- Integración en pipelines de inferencia con endpoints compatibles: el tag "endpoints_compatible" permite probar el modelo detrás de servidores de inferencia estándar para evaluar latencia y throughput antes de adoptar el modelo original.
- Experimentación en investigación: investigadores que necesiten reproducir resultados con un modelo de 39,8B en hardware limitado pueden usar las cuantizaciones Q3_K o Q4_K para reducir requisitos de VRAM.
- Servicio de chat de bajo coste en CPU: las cuantizaciones Q2_K y Q3_K_S permiten ejecución en CPU con memoria RAM moderada, útil para demos o entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según tamano de 39,8B parámetros y cuantización):
  - F16: ~80 GB (no cabe en GPUs de consumo).
  - Q8_0: ~42 GB.
  - Q6_K: ~33 GB.
  - Q5_K_M: ~28 GB.
  - Q4_K_M: ~24 GB.
  - Q3_K_M: ~19 GB.
  - Q2_K: ~14 GB.
- GPU recomendadas: para F16 y Q8_0, A100 80 GB o H100; para Q4_K_M y Q5_K_M, A100 40 GB o dos RTX 4090; para Q3_K y Q2_K, una RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q4_K_M con una RTX 4090 o RTX 3090; las cuantizaciones superiores requieren múltiples GPUs o memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere integración con APIs de inferencia, aunque no se detalla cuáles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base ni sobre alternativas comparables de la misma categoría (39,8B parámetros, formato GGUF, orientación conversacional) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse en el repositorio original RecursiveSI/flint-v1.1 antes de cualquier despliegue en producción.
- Idiomas no disponibles: se desconoce el soporte multilingüe real del modelo.
- Arquitectura y contexto desconocidos: sin esta información no es posible evaluar su idoneidad para tareas de contexto largo ni su comportamiento en razonamiento complejo.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos de evaluación que permitan cuantificarlo.
- Sesgos conocidos: no disponible.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad respecto a F16; se recomienda validar con Q4_K_M o superior antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- El repositorio es una conversión de terceros; la responsabilidad sobre el modelo original recae en RecursiveSI, no en mradermacher.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/flint-v1.1-GGUF
- Modelo original: https://huggingface.co/RecursiveSI/flint-v1.1
