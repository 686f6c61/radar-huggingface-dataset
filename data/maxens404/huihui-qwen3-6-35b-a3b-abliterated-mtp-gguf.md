# Maxens404/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF

## Resumen

Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF es una version sin filtros de seguridad ("abliterated") del modelo Qwen3.6-35B-A3B de Qwen, distribuida en cuantizaciones GGUF por el usuario Maxens404 sobre el trabajo original de huihui-ai. El modelo base es un MoE de 35.505 millones de parametros totales con aproximadamente 3.000 millones activos por token (denominacion A3B), lo que permite inferencia con coste computacional bajo para su tamano. La pipeline declarada es image-text-to-text, por lo que hereda capacidades multimodales del modelo base.

La modificacion aplicada mediante abliteration elimina total o parcialmente los mecanismos de rechazo del modelo original, de modo que responde a peticiones que el Qwen3.6-35B-A3B base filtraria. Esta tecnica se implementa sin TransformerLens, mediante un parche sobre los pesos que puede aplicarse a las cuantizaciones de la familia Qwen3.6-35B-A3B (desde UD-IQ1_M hasta BF16).

La variante anade soporte MTP (multi-token prediction) para decodificacion especulativa en llama.cpp, lo que reduce la latencia en generacion autoregresiva. La relevancia practica actual es limitada: el repositorio tiene 0 descargas y 0 likes, y la model card recomienda uso exclusivamente de investigacion o en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, derivada del modelo base Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | Aproximadamente 3 B (denominacion A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso de llama.cpp emplea `-c 262144` (256 K tokens) |
| Tipos de cuantizacion | GGUF en el rango UD-IQ1_M a BF16, segun el parche aplicable |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia del modelo base Qwen) |
| Formato de pesos | GGUF (tambien se mencionan variantes cuantizadas de unsloth patcheables) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE). El identificador "A3B" indica que, aun con 35,5 mil millones de parametros totales, solo se activan alrededor de 3 mil millones por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de ajuste (RLHF, DPO u otros) en la documentacion proporcionada.

La modificacion de abliteration se aplica a los pesos del modelo base y, segun la model card, es un "proof of concept" que elimina los rechazos sin emplear TransformerLens, usando el proyecto remove-refusals-with-transformers como referencia. Adicionalmente, esta variante incorpora soporte MTP (multi-token prediction), que permite usar decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp, con un maximo de tokens borrador configurable (`--spec-draft-n-max`). El parche patch-unsloth permite aplicar el redimensionado a las cuantizaciones de la familia Qwen3.6-35B-A3B, lo que evita redistribuir un modelo completo por cada nivel de cuantizacion.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal de imagen y texto, dado que la pipeline declarada es image-text-to-text.
- Capacidad de funcionar como modelo "uncensored": no aplica los mecanismos de rechazo del modelo base.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Compatibilidad con endpoints y con la libreria transformers.
- No se dispone de informacion sobre tool calling, soporte de agentes, multi-step reasoning, capacidades multilingues especificas ni modos de razonamiento (thinking mode) en la documentacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad en modelos de lenguaje: analisis de comportamiento de modelos sin mecanismos de rechazo y estudio comparativo frente al Qwen3.6-35B-A3B original. El modelo permite explorar como la abliteration afecta a la conformidad con politicas de contenido.
- Evaluacion de ataques de jailbreak y red-teaming: servir como line de base de un modelo ya desbloqueado para medir la eficacia de sistemas de moderacion o de guardrails externos en produccion.
- Experimentacion en entornos controlados con cuantizaciones extremas: las variantes UD-IQ1_M permiten ejecutar el modelo en hardware con poca memoria, facilitando pruebas de comportamiento bajo compresion agresiva.
- Desarrollo con decodificacion especulativa: el soporte MTP sirve para medir ganancias de throughput en llama.cpp frente a generacion estandar, en los tamanos y contextos de trabajo del equipo.
- Analisis de sesgos y toxicidad: generar muestras sin filtro para construir datasets de evaluacion de clasificadores de contenido y sistemas de seguridad.
- Prototipado conversacional multimodal en entorno aislado: dado que hereda la pipeline image-text-to-text, sirve para pruebas de dialogos con imagen y texto fuera de produccion, revisando manualmente las salidas.
- Divulgacion tecnica y formacion: mostrar de forma practica el efecto de la abliteration sobre los pesos y las diferencias cualitativas respecto al modelo base, siempre con supervision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de puntuaciones en MMLU, HumanEval, GSM8K ni en otros conjuntos de evaluacion para esta variante ni para el modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Para un modelo MoE de 35,5 B con 3 B activos, la VRAM necesaria depende de la cuantizacion (desde pocos GB en UD-IQ1_M hasta decenas de GB en BF16); no se aportan cifras concretas.
- GPU recomendadas: no disponibles. Por tamano de parametros totales, el modelo en cuantizaciones bajas puede cargarse en GPUs de consumo con suficiente memoria, pero no hay datos concretos en la informacion proporcionada.
- Las cuantizaciones pequenas (por ejemplo, UD-IQ1_M) permiten menor uso de memoria; las variantes grandes requieren GPUs de mayor capacidad.
- Opciones de despliegue: llama.cpp (instrucciones de compilacion con CUDA incluidas en la model card, con `llama-cli`, `llama-mtmd-cli`, `llama-server` y `llama-gguf-split`), transformers y endpoints compatibles. No se menciona vLLM, Ollama ni TGI en la documentacion.
- Latencia y throughput: no disponibles. El ejemplo de llama.cpp usa `-ngl 99 -c 262144 -fa on -np 1 --spec-type draft-mtp --spec-draft-n-max 6`, pero no se reportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxens404/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF | 35,5 B (MoE, ~3 B activos) | No disponible (ejemplo con 256 K) | Sin benchmarks publicados | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3.6-35B-A3B | 35,5 B (MoE, ~3 B activos) | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Modelo base oficial en Hugging Face |
| huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF | 35,5 B (MoE, ~3 B activos) | No disponible | No disponible | Apache 2.0 | Repositorio original de huihui-ai |
| unsloth/Qwen3.6-35B-A3B-GGUF | 35,5 B (MoE, ~3 B activos) | No disponible | No disponible | Apache 2.0 | Cuantizaciones UD-IQ1_M a BF16, base para el parche |

## Limitaciones y advertencias

- Filtrado de seguridad significativamente reducido: el modelo puede generar contenido sensible, controvertido o inapropiado. Se recomienda revision rigurosa de las salidas.
- No apto para todas las audiencias: no debe exponerse a usuarios menores ni usarse en aplicaciones que requieran alta seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Responsabilidad legal y etica del usuario: debe garantizarse el cumplimiento de la normativa local; el contenido generado puede tener implicaciones legales o eticas.
- Uso recomendado solo para investigacion, pruebas o entornos controlados; la model card desaconseja el uso directo en produccion o en aplicaciones comerciales publicas.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Sin garantias de seguridad por defecto: el modelo no ha recibido optimizacion de seguridad y el autor original (huihui.ai) no asume responsabilidad por las consecuencias de su uso.
- Licencia Apache 2.0 heredada del modelo base; conviene verificar el cumplimiento de los terminos aplicables.
- Contexto e idiomas soportados no documentados de forma explicita.
- La model card original indica que la tecnica es un "proof of concept" cruda, por lo que la calidad de generacion puede degradarse frente al modelo base.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia comunitaria de validacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maxens404/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF
- Directorio patch-unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF/tree/main/patch-unsloth
- Cuantizaciones de unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Remove refusals with transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Ko-fi de huihui-ai: https://ko-fi.com/huihuiai
