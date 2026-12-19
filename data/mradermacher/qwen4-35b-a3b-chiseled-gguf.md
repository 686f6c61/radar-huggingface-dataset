# mradermacher/Qwen4-35B-A3B-Chiseled-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Chiseled-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo `WarCollarIndustries/Qwen4-35B-A3B-Chiseled`, un modelo de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce de la nomenclatura del identificador. El autor de las cuantizaciones es el usuario de Hugging Face `mradermacher`, conocido por publicar versiones GGUF de terceros para su uso con llama.cpp y derivados.

El propósito de este repositorio es ofrecer los pesos del modelo en múltiples niveles de cuantización (desde F16 hasta Q2_K), lo que permite ejecutar el modelo en hardware con distintas restricciones de memoria. No es un modelo original, sino una redistribución en formato GGUF del trabajo de `WarCollarIndustries`.

La información disponible es muy limitada: la model card solo enumera los tipos de cuantización generados y la fuente original. No se proporcionan detalles sobre arquitectura interna, datos de entrenamiento, licencia, idiomas ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), inferida de la nomenclatura "35B-A3B"; detalles internos no disponibles |
| Parámetros totales | 35.000 millones (según nomenclatura; no verificado) |
| Parámetros activos | 3.000 millones (según nomenclatura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura se infiere como un transformer de tipo Mixture of Experts a partir del sufijo "A3B" del nombre, que en la convención habitual indica 3.000 millones de parámetros activos sobre un total de 35.000 millones. No se dispone de información sobre el número de expertos, el mecanismo de enrutamiento, la dimensión de las capas, la atención utilizada (estándar, GQA, MLA) ni la ventana de contexto nativa.

Respecto al entrenamiento, la model card no aporta datos sobre volumen de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. El repositorio únicamente documenta el proceso de cuantización: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, lo que indica una conversión desde pesos en formato Hugging Face a GGUF mediante una herramienta compatible con llama.cpp.

## Capacidades

No se dispone de información específica sobre las capacidades del modelo en la documentación proporcionada. Por la nomenclatura "Qwen4" se podría inferir que deriva de la familia Qwen, pero este dato no está confirmado en la información disponible.

- Generación de texto: presumible, no confirmado
- Razonamiento y matemáticas: no disponible
- Generación de código: no disponible
- Tool calling / function calling: no disponible
- Soporte de agentes: no disponible
- Capacidades multilingües: no disponible
- Modo thinking, visión o audio: no disponible

## Casos de uso

Dado que no se dispone de información sobre capacidades específicas, los casos de uso se plantean de forma genérica para un modelo MoE de 35B totales y 3B activos en formato GGUF:

- Inferencia local en equipos con GPU de consumo: al tener solo 3.000 millones de parámetros activos, el modelo puede ofrecer un throughput relativamente alto en GPUs como la RTX 4090 o incluso en configuraciones con memoria limitada usando cuantizaciones Q4_K_M o Q3_K_M, siempre que los pesos totales quepan en VRAM o se descarguen a RAM/SSD.
- Despliegue en servidores con CPU: las cuantizaciones Q4 y Q5 permiten ejecutar el modelo con llama.cpp en servidores sin GPU, sacrificando latencia a cambio de reducir costes de infraestructura.
- Prototipado de aplicaciones de chat: el formato GGUF es compatible con Ollama, LM Studio y llama.cpp, lo que facilita la integración en entornos de desarrollo para pruebas de conversación multi-turno.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, útil para medir el impacto de la precisión en la calidad de salida frente al uso de memoria.
- Investigación sobre modelos MoE: el modelo puede servir para estudiar el comportamiento de arquitecturas con activación dispersa en tareas de generación de texto.
- Integración en pipelines offline: al ser un formato autocontenido, puede distribuirse en entornos aislados sin acceso a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa basada en el tamaño nominal de 35.000 millones de parámetros, una cuantización Q4_K_M ocuparía aproximadamente 18-20 GB, Q8_0 alrededor de 35 GB y F16 en torno a 70 GB. Estos cálculos son estimaciones y no están confirmados por el autor.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 35B en Q4 requeriría GPUs con 24 GB o más (RTX 4090, A6000, L40S) o configuraciones multi-GPU; en Q2_K podría caber en GPUs de 12-16 GB.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa en todas las versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable. El modelo se presenta como una variante de la familia Qwen con arquitectura MoE, pero no se han proporcionado datos de rendimiento ni especificaciones verificadas que permitan compararlo con alternativas como Qwen2.5-MoE, Mixtral 8x7B o DeepSeek-MoE.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Chiseled (GGUF) | 35B (según nomenclatura) | 3B (según nomenclatura) | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información disponible es mínima: no se documentan sesgos, riesgos de alucinación ni limitaciones de idioma.
- La licencia no está especificada en el repositorio, lo que impide determinar si se permite uso comercial. Es imprescindible consultar la licencia del modelo original en `WarCollarIndustries/Qwen4-35B-A3B-Chiseled` antes de cualquier uso en producción.
- El recuento de parámetros no está verificado por el autor; el tamaño real de los pesos puede diferir del sugerido por la nomenclatura.
- Al tratarse de una cuantización de terceros, pueden existir diferencias de calidad respecto al modelo original en precisión completa.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar significativamente la calidad de generación, especialmente en tareas de razonamiento y código.
- No se ha publicado información sobre la ventana de contexto efectiva, lo que limita el diseño de aplicaciones que dependan de contexto largo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-GGUF
- Modelo original: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
