# mradermacher/Taweret-Guard-4B-GGUF

## Resumen

Taweret-Guard-4B-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF creado por mradermacher a partir del modelo original Syntera-Research/Taweret-Guard-4B. No es un modelo entrenado desde cero, sino una conversión del checkpoint original a ficheros GGUF de distintos niveles de precisión para facilitar su ejecución en herramientas locales como llama.cpp, Ollama o LM Studio.

Según los metadatos del repositorio, la cuantización se generó con la versión 2 del pipeline de mradermacher y ofrece los niveles x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS. El modelo base tiene 4B parámetros según el nombre del repositorio, pero no se dispone de información sobre su arquitectura, los datos de entrenamiento ni sus capacidades dentro de la información proporcionada.

El interés de este repositorio es exclusivamente práctico: aparece publicado el 30 de diciembre de 2026 con 0 descargas y 0 likes, sin licencia declarada ni idiomas declarados, y sin model card técnica más allá de los comentarios del pipeline de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | 4B (según el nombre del repositorio, no confirmado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Taweret-Guard-4B ni sobre su proceso de entrenamiento. La información de la model card del repositorio GGUF se limita a los parámetros del pipeline de conversion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a la lista de cuantizaciones producidas.

El proceso de cuantizacion seguido por mradermacher parte del checkpoint de Hugging Face Syntera-Research/Taweret-Guard-4B y genera ficheros GGUF mediante la herramienta llama.cpp. El nivel x-f16 corresponde a pesos en coma flotante de 16 bits sin pérdida apreciable respecto al checkpoint original; los niveles Q e IQ aplican cuantizacion en bloques con distintos bits por peso, priorizando fidelidad (Q8_0, Q6_K) o tamaño reducido (Q2_K, Q3_K_S).

## Capacidades

- Cuantizacion estática del modelo Taweret-Guard-4B en formato GGUF para inferencia local.
- Disponibilidad de múltiples niveles de precisión: desde x-f16 hasta Q2_K.
- Compatibilidad con las herramientas que consumen GGUF (llama.cpp, Ollama, LM Studio, entre otras).
- No se documentan capacidades específicas del modelo base (razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo) en la información disponible.
- No se documenta si dispone de modo thinking o capacidades multimodales.

## Casos de uso

- **Inferencia local en portátil o equipo de sobremesa sin GPU dedicada**: usando el nivel Q4_K_M se obtiene un fichero de tamaño aproximado a los 2,5 GB para un modelo de 4B, ejecutable con llama.cpp o Ollama en CPU con 8-16 GB de RAM.
- **Prototipado rápido de aplicaciones con filtro de seguridad**: el sufijo "Guard" sugiere un caso de uso de moderación o filtrado de contenido, aunque esta función no está confirmada en la información disponible; en cualquier caso, la versión Q4_K_M permite integrar el modelo en pipelines de prueba sin requerir hardware dedicado.
- **Despliegue en dispositivos con memoria limitada**: los niveles Q2_K y Q3_K_S permiten ejecutar variantes de aproximadamente 1,5 a 2 GB, adecuadas para entornos embebidos o contenedores con presupuestos de memoria reducidos.
- **Evaluación comparativa de cuantizaciones**: la presencia de doce niveles permite medir el impacto de la cuantización sobre las respuestas del modelo original en tareas concretas.
- **Servidor de inferencia propio con llama.cpp-server u Ollama**: los ficheros GGUF se sirven directamente mediante estas herramientas con una API compatible con OpenAI.
- **Integración en aplicaciones de escritorio o complementos de editor**: el formato GGUF es el que consumen los plugins y aplicaciones locales habituales para modelos de 4B, como asistentes de escritura o completado de código.
- **Uso como componente en pipelines offline**: en escenarios sin conectividad, la cuantización GGUF permite mantener el filtro o clasificador de proximidad sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia (4B parámetros)**: aproximadamente 8 GB en x-f16, 4,5-5 GB en Q8_0, 3-3,5 GB en Q6_K, 2,5-3 GB en Q4_K_M, 2-2,5 GB en Q3_K_M y 1,5-2 GB en Q2_K. Cifras orientativas calculadas a partir del tamaño de los ficheros, no confirmadas en la model card.
- **GPU recomendadas**: una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB pueden ejecutar cómodamente cualquier cuantización; una A100 o H100 solo tendría sentido para servir el modelo a muchos usuarios simultáneos o para evaluación masiva.
- **Cabe en GPU de consumo**: sí, con cualquier cuantización desde Q5 en adelante en tarjetas de 8 GB; las cuantizaciones Q3 y Q4 caben en tarjetas de 4 GB.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, llama.cpp-server y cualquier runtime compatible con GGUF. vLLM y TGI no son compatibles con GGUF en su configuración estándar.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Taweret-Guard-4B-GGUF (mradermacher) | 4B (nombre del repo) | No disponible | No disponible | GGUF | Hugging Face |
| Taweret-Guard-4B (Syntera-Research) | 4B (nombre del repo) | No disponible | No disponible | No disponible | Hugging Face |
| Llama-3.2-3B-Instruct (Meta) | 3B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Qwen2.5-3B-Instruct (Alibaba) | 3B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa con modelos de terceros se ofrece solo como referencia de categoría; no se dispone de datos de benchmarks del Taweret-Guard-4B que permitan comparar su rendimiento real con estas alternativas.

## Limitaciones y advertencias

- La model card del repositorio GGUF no documenta la finalidad ni las capacidades del modelo base; el sufijo "Guard" no está respaldado por documentación explícita en la información disponible.
- No se declara licencia, por lo que el uso comercial no puede asumirse y debe verificarse en el repositorio original Syntera-Research/Taweret-Guard-4B.
- No se conocen sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad de generación respecto al checkpoint original; se recomienda validar el nivel elegido con tareas de evaluación propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.
- No se dispone de información sobre la longitud de contexto soportada, por lo que cualquier aplicación que dependa de ventanas largas debe verificarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Taweret-Guard-4B-GGUF
- Modelo base: https://huggingface.co/Syntera-Research/Taweret-Guard-4B
