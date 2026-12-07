# mradermacher/ArchyCore-Msirda-9B-GGUF

## Resumen

ArchyCore-Msirda-9B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo ArchyCore-Msirda-9B, publicada por el usuario mradermacher, conocido en Hugging Face por convertir modelos a GGUF para su uso con llama.cpp y herramientas compatibles. El repositorio no contiene pesos originales en safetensors ni una model card propia: se limita a referenciar el modelo base alojado en `medismera/ArchyCore-Msirda-9B`.

A pesar de la denominación "9B" en el nombre, los datos reales de safetensors del repositorio indican 456.010.480 parámetros totales, una cifra muy inferior a los 9.000 millones que sugiere el nombre. Esta discrepancia es relevante para cualquier evaluación de requisitos de hardware y debe tratarse con cautela hasta confirmar las características del modelo base.

El modelo base no proporciona información pública sobre arquitectura, datos de entrenamiento, licencia ni idiomas soportados en la información disponible. El interés actual de esta publicación es práctico: ofrece variantes cuantizadas (desde Q2_K hasta F16) que permiten desplegar el modelo en entornos con recursos limitados mediante llama.cpp, Ollama o motores compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 456.010.480 (según safetensors del repo); el nombre indica 9B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base referenciado |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ArchyCore-Msirda-9B en la documentación proporcionada. La model card del repositorio GGUF únicamente contiene metadatos de la herramienta de conversión (quantize_version 2, convert_type hf, output_tensor_quantised 1) y la lista de cuantizaciones generadas, sin detalles sobre tipo de transformer, atención, capas ni configuración de entrenamiento.

Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información técnica verificable es el proceso de cuantización estática aplicado por mradermacher sobre el modelo base, que genera las variantes GGUF listadas en la tabla anterior.

## Capacidades

- No se han documentado capacidades específicas del modelo base en la información disponible.
- No hay confirmación de soporte de tool calling ni function calling.
- No hay confirmación de capacidades de agente o razonamiento multi-paso.
- No hay información sobre capacidades multilingües ni idiomas cubiertos.
- No se ha documentado ningún modo especial (thinking, visión, audio u otros).
- El formato GGUF permite su uso en motores de inferencia locales compatibles, pero las capacidades funcionales dependen enteramente del modelo base, del que no hay datos públicos.

## Casos de uso

- Despliegue local en hardware modesto: al tratarse de un modelo con 456 millones de parámetros según safetensors, las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutarlo en CPU o GPUs de gama baja mediante llama.cpp, aunque la calidad real depende del modelo base.
- Pruebas de integración con llama.cpp: útil para validar pipelines de inferencia GGUF antes de adoptar el modelo en producción, dado que el repositorio ofrece múltiples niveles de cuantización.
- Evaluación comparativa de cuantizaciones: la disponibilidad de variantes desde Q2_K hasta F16 permite medir la degradación de calidad frente al tamaño en un mismo modelo.
- Prototipado en entornos sin GPU: las variantes Q2_K y Q3_K_S reducen el peso a unos cientos de MB, lo que facilita pruebas en portátiles o contenedores ligeros.
- Uso con Ollama: el formato GGUF es directamente compatible con Ollama, lo que permite desplegar el modelo con un `Modelfile` para experimentación rápida.
- Investigación sobre modelos de autoría poco documentada: sirve como caso de estudio de repositorios publicados sin model card ni licencia, relevante para evaluar riesgos de procedencia en la cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 456 millones de parámetros, una cuantización Q4_K_M ocuparía aproximadamente 250-300 MB de pesos; F16 rondaría los 900 MB. Estas cifras son estimaciones basadas en el recuento de parámetros de safetensors y deben verificarse con el tamaño real de cada archivo GGUF.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente para las cuantizaciones bajas; una RTX 3060, RTX 4060 o superior permite ejecutar F16 con holgura.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer actuales e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF (koboldcpp, LM Studio). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia ni se dispone de datos de rendimiento del modelo base que permitan una comparación fundamentada con alternativas de tamaño similar.

## Limitaciones y advertencias

- Discrepancia crítica entre el nombre ("9B") y el recuento real de parámetros en safetensors (456 millones): verificar el modelo base antes de cualquier uso en producción.
- Ausencia total de model card en el repositorio GGUF: no hay información sobre arquitectura, entrenamiento, datos ni sesgos.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución. Tratar como no apto para producción hasta aclarar la licencia del modelo base.
- Riesgo de alucinación y sesgos: no evaluables sin documentación del modelo base.
- Idiomas soportados desconocidos: no se puede garantizar un comportamiento correcto en castellano ni en ningún otro idioma.
- Procedencia del modelo base poco documentada (`medismera/ArchyCore-Msirda-9B`): conviene auditar el repositorio original antes de confiar en los pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-9B-GGUF
- Modelo base referenciado: https://huggingface.co/medismera/ArchyCore-Msirda-9B
