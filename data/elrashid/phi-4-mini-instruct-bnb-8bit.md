# elrashid/Phi-4-mini-instruct-BNB-8bit

## Resumen

Phi-4-mini-instruct-BNB-8bit es una versión cuantizada a 8 bits mediante bitsandbytes del modelo Phi-4-mini-instruct de Microsoft, publicada por el usuario elrashid en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una copia serializada de los pesos que resultan de aplicar la cuantización en memoria de bitsandbytes sobre el modelo original, con el objetivo de reducir el espacio en disco y facilitar su distribución sin necesidad de repetir el proceso de cuantización en cada carga.

El modelo subyacente, Phi-4-mini-instruct, es un transformer denso de aproximadamente 3.840 millones de parámetros (3,84 B) perteneciente a la familia Phi-4 de Microsoft, orientado a instrucciones, razonamiento y generación de código en un tamaño compacto que puede ejecutarse en hardware de consumo. Esta ficha describe la variante cuantizada, cuyas capacidades funcionales son las del modelo base, con las particularidades propias de la cuantización de 8 bits.

La relevancia de esta publicación es limitada: se trata de un artefacto derivado con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin idiomas especificados en los metadatos. Su interés práctico radica en servir como copia lista para usar de los pesos cuantizados, aunque para producción conviene valorar si compensa frente a otras alternativas de cuantización (GGUF, AWQ, GPTQ) con mayor soporte de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-4, tipo phi3 en transformers) |
| Parametros totales | 3.836.906.496 (3,84 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits mediante bitsandbytes (bitsandbytes_8_bit) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizados con bitsandbytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base microsoft/Phi-4-mini-instruct, un transformer denso de tipo decoder-only con 3,84 B de parámetros, etiquetado como phi3 en la librería transformers y con código personalizado (custom_code) asociado. La model card de esta variante no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni las técnicas de alineación (RLHF, DPO) aplicadas por Microsoft; esa información pertenece a la model card del modelo original y no se incluye aquí.

La innovación técnica de esta publicación concreta es la cuantización: se generó con bitsandbytes 0.50.2, torch 2.13.0 y transformers 5.20.2, con aritmética en bfloat16. Según la model card, el método cuantiza el modelo fuente en memoria en cada carga, y los archivos publicados son una copia guardada de esos pesos cuantizados, reproducibles a partir del modelo original con las mismas herramientas y ajustes. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto e instrucciones: hereda las capacidades del modelo base Phi-4-mini-instruct para tareas de seguimiento de instrucciones.
- Razonamiento y matemáticas: el modelo base está orientado a tareas de razonamiento; no se detallan métricas en esta variante.
- Generación de código: capacidad esperable del modelo base, no verificada en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (los metadatos no declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en entornos con memoria limitada: la cuantización a 8 bits reduce el peso de los pesos respecto al modelo en bfloat16, lo que permite cargar el modelo en GPUs con menos VRAM y en servidores compartidos.
- Prototipado rápido de asistentes conversacionales: al ser una copia lista para cargar con transformers y bitsandbytes, permite arrancar un asistente de instrucciones sin repetir el proceso de cuantización.
- Evaluación comparativa de cuantizaciones: sirve como referencia de 8 bits para comparar calidad y latencia frente a GGUF o AWQ del mismo modelo base en un pipeline de pruebas.
- Generación de texto en lote para tareas de clasificación o resumen: el tamaño compacto del modelo base permite procesar lotes moderados en una sola GPU.
- Educación y experimentación: útil en entornos docentes o de investigación donde se quiere estudiar el efecto de la cuantización de 8 bits sobre un modelo de 3,84 B.
- Servicio interno de baja concurrencia: adecuado para herramientas internas con pocas peticiones simultáneas donde la simplicidad de carga con transformers prima sobre el throughput máximo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 8 bits ocupan aproximadamente 3,84 GB; con overhead de activaciones y caché KV, se estima un rango orientativo de 5 a 7 GB para contextos moderados, aunque no se dispone de mediciones publicadas.
- GPU recomendadas: GPU con al menos 8 GB de VRAM para uso cómodo; A100, H100 o L40S para despliegues con concurrencia.
- GPU de consumo: cabe en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070), siempre que se ajuste el contexto.
- Opciones de despliegue: transformers con bitsandbytes es la vía natural; vLLM y TGI pueden requerir comprobaciones adicionales de compatibilidad con estos pesos; llama.cpp y Ollama no son la vía directa para pesos bitsandbytes (requerirían conversión a GGUF).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Phi-4-mini-instruct-BNB-8bit | 3,84 B | No disponible | 8 bits bitsandbytes | MIT | Hugging Face, 0 descargas |
| microsoft/Phi-4-mini-instruct | 3,84 B | No disponible en esta ficha | bfloat16 (original) | MIT | Hugging Face, modelo oficial |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 3,84 B | Depende del formato | 4-8 bits | MIT | Disponibles en la comunidad, no verificadas en esta consulta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto derivado sin tracción: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de validación por parte de la comunidad.
- Idiomas no declarados: los metadatos no especifican idiomas soportados, lo que dificulta planificar despliegues multilingües.
- Contexto no documentado en esta variante: la longitud de contexto no figura en la información disponible y debe consultarse en la model card del modelo base.
- Sesgos y alucinaciones: al no documentarse en esta variante, se heredan los del modelo base; no hay evaluación específica publicada.
- Dependencia de bitsandbytes: los pesos requieren la pila bitsandbytes/torch/transformers indicada y no son directamente portables a otros runtimes sin conversión.
- Restricciones de licencia: la licencia MIT se mantiene, pero conviene verificar los términos del modelo base de Microsoft para uso comercial.
- Reproducibilidad: la model card afirma que los pesos son reproducibles con las mismas herramientas y ajustes, pero no se aportan hashes ni scripts de verificación.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-BNB-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
