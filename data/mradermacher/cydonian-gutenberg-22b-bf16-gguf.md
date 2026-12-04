# mradermacher/Cydonian-Gutenberg-22B-bf16-GGUF

## Resumen

Cydonian-Gutenberg-22B-bf16-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF del modelo Cydonian-Gutenberg-22B-bf16, publicado por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una conversión a GGUF del checkpoint original alojado en la cuenta Yrkelia, pensada para su uso con motores de inferencia compatibles con este formato (llama.cpp, Ollama y derivados).

El modelo base tiene 22.000 millones de parámetros, un tamaño que lo sitúa en la gama alta de los modelos abiertos y que, en precisión bf16, requiere del orden de 44 GB de VRAM o memoria unificada. La conversión a GGUF con distintos niveles de cuantización permite reducir ese requisito hasta rangos manejables en hardware de consumo, a costa de cierta pérdida de calidad.

La información pública disponible es muy escasa: la model card del repositorio se limita a indicar que se trata de cuantizaciones estáticas del checkpoint original y a listar los tipos generados. No se documentan arquitectura, datos de entrenamiento, licencia ni idiomas, por lo que muchos apartados de esta ficha deben marcarse como no disponibles. Es relevante ahora precisamente por su formato: permite evaluar el modelo base en entornos locales sin necesidad de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 22B parámetros; arquitectura no documentada en la información disponible) |
| Parametros totales | 22B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el original es bf16 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. El nombre indica un modelo de 22.000 millones de parámetros en precisión bf16, y el repositorio es una conversión a GGUF generada con una herramienta de cuantización (los metadatos internos muestran `convert_type: hf` y `quantize_version: 2`, lo que sugiere una conversión desde pesos de Hugging Face con el pipeline habitual de llama.cpp).

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card original del checkpoint base (Yrkelia/Cydonian-Gutenberg-22B-bf16) no se incluye en la información disponible, por lo que cualquier afirmación sobre innovaciones técnicas (atención lineal, decodificación especulativa, mezcla de expertos) sería especulativa y se omite.

## Capacidades

- Generación de texto autoregresiva, propia de un modelo de lenguaje de 22B parámetros; el alcance concreto depende del entrenamiento del modelo base, no documentado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades especiales (modo thinking, visión, audio).
- Ejecutable en motores compatibles con GGUF, lo que habilita inferencia local en CPU y GPU.

## Casos de uso

- Evaluación local de modelos de 22B: las cuantizaciones Q4_K_M e IQ4_XS permiten probar el modelo en una GPU de consumo de 24 GB, útil para comparar calidad frente a alternativas antes de comprometerse con un despliegue mayor.
- Prototipado en estaciones de trabajo sin GPU de centro de datos: con Q3_K_M o Q2_K el modelo puede ejecutarse en equipos con 12-16 GB de VRAM, suficiente para experimentos de generación de texto.
- Despliegue en CPU con llama.cpp: las variantes Q4 y Q5 permiten servir el modelo en servidores sin acelerador, con throughput limitado pero funcional para tareas por lotes.
- Integración en Ollama para pruebas de usuario: el formato GGUF es directamente importable, lo que facilita montar un entorno de demostración rápido.
- Generación de texto creativo y redacción asistida: si el modelo base está orientado a prosa (el nombre "Gutenberg" sugiere un enfoque literario, aunque no está confirmado), las cuantizaciones de mayor precisión (Q6_K, Q8_0) preservan mejor el estilo.
- Investigación sobre degradación por cuantización: al ofrecer 12 niveles distintos del mismo checkpoint, el repositorio sirve para medir empíricamente la pérdida de calidad entre f16 y Q2_K en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: bf16/f16 requiere aproximadamente 44 GB; Q8_0 en torno a 23-24 GB; Q6_K unos 18-19 GB; Q5_K_M unos 15-16 GB; Q4_K_M unos 13-14 GB; Q3_K_M unos 10-11 GB; Q2_K unos 8-9 GB (estimaciones a partir del tamaño de parámetros, sin mediciones publicadas).
- GPU recomendadas: A100 80 GB o H100 para f16; RTX 4090 (24 GB) para Q8_0 y Q6_K; RTX 3090/4080 (16-24 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M en tarjetas de 16 GB y desde Q3_K_M en tarjetas de 12 GB; las variantes Q2_K pueden ejecutarse en 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). vLLM y TGI no cargan GGUF de forma nativa en todas sus versiones, por lo que requerirían el checkpoint bf16 original.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cydonian-Gutenberg-22B (este) | 22B | no disponible | no disponible | GGUF | Cuantizaciones estáticas de un checkpoint de terceros |
| Mistral Small 22B | 22B | 32K (según versión) | Apache 2.0 (versiones abiertas) | safetensors, GGUF | Referencia de la misma escala con documentación completa |
| CodeGemma 27B | 27B | 8K | Gemma license | safetensors, GGUF | Alternativa de escala similar orientada a código |

La comparación es aproximada: al no documentarse contexto, licencia ni rendimiento del modelo base, no es posible establecer una comparación rigurosa con alternativas. Mistral Small y CodeGemma se incluyen únicamente como referencias de escala.

## Limitaciones y advertencias

- Información insuficiente: no se documentan arquitectura, licencia, idiomas ni contexto, lo que impide validar su idoneidad para producción.
- Licencia desconocida: al no indicarse, no puede confirmarse el uso comercial; debe consultarse el repositorio original (Yrkelia/Cydonian-Gutenberg-22B-bf16) antes de cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin datos de alineación no puede estimarse su magnitud.
- Degradación por cuantización: las variantes Q2_K y Q3_K_S pueden perder calidad de forma notable en tareas de razonamiento; se recomienda Q4_K_M o superior para uso serio.
- Sesgos: no documentados; un modelo de 22B sin model card detallada no permite evaluar sesgos conocidos.
- Repositorio de cuantización: el autor (mradermacher) no es el entrenador del modelo; los problemas del checkpoint base se heredan íntegramente.
- Sin métricas de rendimiento publicadas: no hay benchmarks que permitan comparar su calidad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cydonian-Gutenberg-22B-bf16-GGUF
- Checkpoint original: https://huggingface.co/Yrkelia/Cydonian-Gutenberg-22B-bf16
