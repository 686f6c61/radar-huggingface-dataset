# mradermacher/hofdichter-GGUF

## Resumen

hofdichter-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF del modelo hofdichter, originalmente publicado por el usuario kakanien en Hugging Face. Lo mantiene mradermacher, un autor conocido por generar y distribuir versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo base tiene 14.768.307.200 parámetros (aproximadamente 14,8 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio-grande. El repositorio GGUF ocupa 30,0 GB e incluye múltiples niveles de cuantización (desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS), lo que permite desplegarlo en diferentes configuraciones de hardware.

La información pública disponible es muy escasa: no se especifican arquitectura, licencia, idiomas soportados, contexto ni datos de entrenamiento. Su relevancia actual reside en que ofrece una vía práctica para ejecutar el modelo base en local mediante llama.cpp u otros runtimes compatibles con GGUF, aunque la falta de documentación sobre el modelo original limita seriamente su evaluación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 14.768.307.200 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con convert_type: hf y quantize_version: 2) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base hofdichter en los datos disponibles. El repositorio es una conversión a GGUF de un modelo preexistente (kakanien/hofdichter), generada con el pipeline de cuantización de mradermacher, que produce ficheros GGUF estáticos con distintos niveles de precisión.

Los metadatos de la model card indican únicamente los parámetros de conversión (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) y la lista de cuantizaciones generadas. No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas.

## Capacidades

- Generación de texto conversacional (el tag "conversational" aparece en los metadatos del Hub).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Ejecución local mediante runtimes GGUF (llama.cpp y derivados).
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo.

## Casos de uso

- Inferencia local en estaciones de trabajo: el formato GGUF permite ejecutar el modelo con llama.cpp en equipos con GPU consumer o CPU, usando cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y consumo de memoria.
- Integración en aplicaciones de escritorio: al ser un fichero GGUF autocontenido, puede embeberse en herramientas tipo Ollama o LM Studio para asistentes conversacionales offline.
- Prototipado de chatbots conversacionales: el tag "conversational" sugiere uso en diálogo multi-turno, aunque sin datos de contexto publicado no se puede dimensionar la ventana real.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, útil para estudiar el impacto de la precisión en la calidad de salida.
- Despliegue en servidores con llama.cpp server o vLLM (si soporta GGUF): permite exponer una API compatible con OpenAI para pruebas internas.
- Investigación sobre modelos de ~14,8B parámetros: sirve como base para experimentos de ajuste fino o evaluación de rendimiento en hardware limitado.
- Uso en entornos sin conexión: al no requerir acceso a la nube, encaja en escenarios con requisitos de privacidad o air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (14,8B parámetros):
  - F16: ~30 GB (el repo completo ocupa 30,0 GB).
  - Q8_0: ~15-16 GB.
  - Q6_K: ~12-13 GB.
  - Q5_K_M: ~10-11 GB.
  - Q4_K_M: ~8-9 GB.
  - Q3_K_M: ~6-7 GB.
  - Q2_K: ~5-6 GB.
  - IQ4_XS: ~7-8 GB.
- GPU recomendadas: A100 40GB o H100 para F16; RTX 4090 (24 GB) para Q8_0 y superiores; RTX 3090/4080 para Q5_K_M; RTX 3060 12GB o similar para Q4_K_M y Q3.
- Cabe en GPU consumer: sí, en cuantizaciones Q4_K_M o inferiores con GPUs de 8-12 GB; Q5/Q6 requieren 12-16 GB; Q8_0 requiere 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, llama-cpp-python, y servidores compatibles con GGUF como llama.cpp server. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base hofdichter ni sobre sus benchmarks para establecer una comparativa fiable con alternativas de la misma categoría (modelos de ~14-15B parámetros en GGUF). No disponible.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio; no se puede asumir uso comercial sin consultar el modelo original (kakanien/hofdichter).
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento.
- Riesgo de alucinación desconocido; sin benchmarks ni evaluación publicada no se puede estimar su fiabilidad.
- Longitud de contexto desconocida, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción nula y ausencia de validación comunitaria.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No se documenta si el modelo soporta tool calling, visión u otras capacidades avanzadas.
- El autor del repo (mradermacher) es un cuantizador, no el desarrollador del modelo; cualquier problema de calidad debe atribuirse al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/hofdichter-GGUF
- Modelo original: https://huggingface.co/kakanien/hofdichter
