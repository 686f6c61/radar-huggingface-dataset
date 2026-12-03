# mradermacher/Qwen3.8-27B-humanizer-sft-GGUF

## Resumen

Qwen3.8-27B-humanizer-sft-GGUF es una cuantización estática en formato GGUF del modelo Qwen3.8-27B-humanizer-sft, publicada por el usuario mradermacher, conocido en el ecosistema por generar versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base, alojado por el usuario Aizk, parte de la familia Qwen3.8 de 27B parámetros y ha sido sometido a un ajuste fino orientado a "humanizar" las respuestas, es decir, a producir texto con un registro más natural y menos reconocible como generación automática.

El repositorio contiene únicamente pesos cuantizados en GGUF en múltiples precisiones (desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS), lo que permite desplegar el modelo en hardware de consumo con distintos compromisos entre calidad y memoria. El tamaño del repositorio es de 1,6 GB, coherente con el conjunto de todas las variantes cuantizadas.

La información publicada es muy limitada: no se especifican licencia, idiomas, pipeline ni detalles del ajuste fino. Además, existe una discrepancia notable entre el nombre del modelo (que sugiere 27B parámetros) y el recuento de parámetros real declarado en los safetensors del repositorio (460.730.096, es decir, unos 0,46B), lo que conviene tener en cuenta antes de cualquier evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8, presumiblemente transformer; sin confirmar) |
| Parametros totales | 460.730.096 segun safetensors del repo; el nombre indica 27B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen3.8. El nombre sugiere un transformer de 27B parámetros, pero el recuento real de parámetros en los safetensors del repositorio es de 460.730.096, lo que apunta a un modelo mucho menor o a un error en la publicación. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste fino "humanizer-sft".

El único dato técnico verificable es el proceso de conversión: se trata de una cuantización estática generada con la herramienta de mradermacher (convert_type hf, quantize_version 2), que produce variantes GGUF listas para llama.cpp a partir del modelo original en formato Hugging Face. El sufijo "sft" indica un ajuste supervisado, pero no se detalla la metodología ni los datos empleados.

## Capacidades

- Generación de texto en formato GGUF, ejecutable con llama.cpp y derivados (Ollama, LM Studio, koboldcpp).
- Ajuste fino orientado a un estilo de escritura más natural ("humanizer"), según el nombre del modelo.
- Capacidades de razonamiento, código o matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de texto creativo local: el modelo puede ejecutarse en equipos de consumo mediante llama.cpp u Ollama, lo que permite redactar borradores, relatos o correos sin depender de servicios en la nube, siempre que se valide la calidad real del ajuste "humanizer".
- Reescritura de textos para un registro más natural: dado el propósito declarado del ajuste fino, podría emplearse para suavizar textos generados automáticamente o de estilo rígido, aunque la falta de benchmarks impide garantizar el resultado.
- Prototipado rápido en entornos con recursos limitados: las variantes Q2_K y Q3 permiten probar el modelo en portátiles o GPUs de gama baja con pocos GB de VRAM, útil para experimentación temprana.
- Integración en pipelines de generación por lotes: al ser GGUF, se puede invocar desde scripts con llama-cpp-python para tareas de procesamiento masivo de texto en local.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantización, lo que facilita medir la degradación de calidad frente al tamaño en un mismo modelo.
- Experimentación académica con modelos ajustados: sirve como caso de estudio de ajustes finos de estilo y de su comportamiento tras cuantización agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se puede calcular con fiabilidad debido a la discrepancia entre el nombre (27B) y el recuento de parámetros (0,46B). Si el modelo real fuese de 27B, las variantes Q4_K_M requerirían aproximadamente 16-17 GB de VRAM; si fuese de 0,46B, cabría en menos de 1 GB en Q4_K_M.
- GPU recomendadas: no disponible; dependerá del tamaño real del modelo. Para un hipotético 27B, se necesitarían RTX 4090 (24 GB) o A100/H100 para precisiones altas; para un 0,46B, cualquier GPU consumer reciente sería suficiente.
- Cabe en GPU de consumo: probablemente sí en todas las variantes si el modelo es realmente de 0,46B; solo las variantes altas de un 27B exigirían GPUs de gama alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar con rigor modelos comparables de la misma categoría, y la discrepancia en el recuento de parámetros impide establecer una comparación fiable con alternativas de 27B o de 0,5B.

## Limitaciones y advertencias

- Discrepancia crítica entre el nombre del modelo (27B) y los parámetros reales declarados (460.730.096); es imprescindible verificar el tamaño antes de planificar el despliegue.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no documentados; el rendimiento en castellano es incierto.
- Sin benchmarks ni evaluación de calidad publicada; el efecto real del ajuste "humanizer" no está cuantificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de documentación sobre el entrenamiento.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la coherencia y la calidad del texto.
- Repositorio con cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- No hay información sobre sesgos, filtros de seguridad ni alineación del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-humanizer-sft-GGUF
- Modelo base: https://huggingface.co/Aizk/Qwen3.8-27B-humanizer-sft
- Galería de modelos de LocalAI: https://localai.io/docs/gallery.html
- Colección de ShirakawaE en Hugging Face: https://huggingface.co/collections/ShirakawaE/successful-takeoff
