# mradermacher/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo Qwen4-35B-A3B-Unbound, publicada por el usuario mradermacher. El nombre sugiere un modelo de la familia Qwen con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, aunque la model card no confirma explícitamente estas cifras. El repositorio actúa como distribuidor de pesos cuantizados para su uso con llama.cpp y herramientas compatibles, no como modelo original.

La relevancia de esta ficha es limitada: se trata de una republicación de cuantizaciones de un modelo de terceros (nokeepai), sin model card técnica propia, sin licencia declarada y sin métricas de rendimiento publicadas. El dato de parámetros totales que aparece en la información de Hugging Face (446.571.248, es decir, unos 447 millones) contradice el nombre del repositorio (35B), lo que apunta a que ese campo refleja únicamente un componente del modelo (probablemente el módulo de visión o un subconjunto de pesos) y no el total real.

Por tanto, esta ficha debe interpretarse como una descripción del artefacto de cuantización disponible, con las advertencias correspondientes sobre la falta de información verificable. Cualquier evaluación de producción debería remitirse al modelo original y a su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "35B-A3B"); no confirmada en la model card |
| Parametros totales | 35B (según nombre); el campo safetensors reporta 446.571.248 (dato inconsistente, probablemente parcial) |
| Parametros activos | ~3B (inferido del sufijo "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, los datos de entrenamiento, el número de tokens procesados ni las técnicas de alineación (RLHF, DPO u otras). El nombre del repositorio indica una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, patrón habitual en la familia Qwen, pero se trata de una inferencia a partir de la nomenclatura y no de un dato confirmado por el autor de las cuantizaciones.

El repositorio es únicamente un artefacto de conversión: la model card indica que se trata de "static quants" del modelo nokeepai/Qwen4-35B-A3B-Unbound, generados con una herramienta de cuantización (los metadatos muestran `quantize_version: 2` y `convert_type: hf`). No se documenta ningún proceso de entrenamiento adicional ni modificación de pesos más allá de la cuantización.

## Capacidades

- Generación de texto y razonamiento: presumiblemente heredadas del modelo base Qwen4-35B-A3B-Unbound, aunque no se detallan en la model card.
- Generación de código y matemáticas: no confirmado explícitamente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la posible presencia de un módulo multimodal no se puede confirmar con los datos aportados.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo de 35B en GPUs con 24 GB de VRAM o en configuraciones CPU+GPU mediante llama.cpp, algo inviable con los pesos en precisión completa.
- Prototipado local de asistentes conversacionales: usar Q8_0 o x-f16 para evaluar la calidad del modelo base antes de decidir un despliegue en producción con cuantizaciones más agresivas.
- Pruebas de integración con llama.cpp y Ollama: el formato GGUF es directamente compatible con estos runtimes, lo que facilita experimentar con el modelo sin infraestructura dedicada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece múltiples niveles (Q2_K a Q8_0) para medir la degradación de calidad frente al tamaño en disco, útil en tareas de selección de cuantización.
- Inferencia en entornos con memoria limitada: las variantes Q2_K y Q3_K_S reducen el peso a unos pocos GB, permitiendo ejecutar el modelo en portátiles o servidores modestos a costa de precisión.
- Investigación sobre modelos MoE: el formato GGUF permite inspeccionar el comportamiento de un MoE de 35B con 3B activos en escenarios de razonamiento, siempre que se valide previamente la calidad del modelo subyacente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (según cuantización, para 35B totales): Q2_K en torno a 12-14 GB; Q4_K_M en torno a 20-22 GB; Q8_0 en torno a 37 GB; x-f16 en torno a 70 GB. Estas cifras son estimaciones basadas en el tamaño nominal de 35B y no en datos verificados del repositorio.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y x-f16; configuraciones multi-GPU para precisión completa.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4 o inferiores en GPUs de 24 GB; las variantes Q2_K y Q3 podrían caber en 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (GGUF, este repo) | 35B (3B activos, inferido) | no disponible | no disponible | GGUF |
| Modelo base nokeepai/Qwen4-35B-A3B-Unbound | 35B (3B activos, inferido) | no disponible | no disponible | safetensors (presumible) |
| Otras cuantizaciones GGUF de la familia Qwen MoE | variable | variable | variable | GGUF |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La licencia no está declarada; no se puede garantizar el uso comercial sin consultar el modelo original y su licencia.
- El campo de parámetros totales de Hugging Face (446.571.248) contradice el nombre del repositorio (35B), lo que indica una ficha incompleta o un dato parcial; no debe tomarse como tamaño real del modelo.
- No hay model card técnica: se desconoce el contexto máximo, los idiomas soportados y las capacidades reales.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de forma notable, especialmente en tareas de razonamiento y código.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin benchmarks publicados no es posible acotarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- No se documentan sesgos conocidos, pero tampoco se descartan.
- Para producción, es imprescindible validar el modelo base original y no solo la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-GGUF
- Modelo original: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
