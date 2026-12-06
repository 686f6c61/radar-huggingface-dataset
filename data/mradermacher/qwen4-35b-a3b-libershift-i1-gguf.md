# mradermacher/Qwen4-35B-A3B-LiberShift-i1-GGUF

## Resumen

Qwen4-35B-A3B-LiberShift-i1-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B-LiberShift, un ajuste fino (denominado LiberShift) sobre la familia Qwen4 de Alibaba, en su variante MoE (mixture of experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. El artefacto lo publica mradermacher, un conocido creador de cuantizaciones GGUF para llama.cpp, y está pensado para ejecutar el modelo en hardware de consumo mediante cuantizaciones de 1 a 6 bits. El repositorio ocupa 54,1 GB e incluye múltiples variantes de cuantización (Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, IQ1, IQ2, IQ3, IQ4, entre otras).

El dato de parámetros totales registrado en los safetensors del repositorio es de 56.376.690.560, lo que no coincide con el tamaño nominal de 35B que indica el nombre del modelo; esta discrepancia debe tenerse en cuenta al planificar el despliegue, ya que el espacio en disco y la VRAM necesarios dependen del tamaño real de los pesos. La model card es extremadamente escueta y no aporta información sobre licencia, idiomas, contexto ni datos de entrenamiento.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantización concreto para quien quiera ejecutar el modelo en local; por otro, advierte de que la información pública disponible es mínima y de que varios datos técnicos clave no pueden confirmarse. No se han publicado resultados de benchmarks ni detalles del ajuste LiberShift en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según el sufijo A3B del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (según safetensors); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), a juzgar por el sufijo A3B del nombre, que en la convención de Qwen indica parámetros activos. No se dispone de información sobre el número de expertos, la estrategia de enrutamiento ni la dimensión de las capas. El ajuste LiberShift, del que no hay documentación pública en la información proporcionada, se desconoce en cuanto a metodología (SFT, DPO, RLHF u otra).

Las cuantizaciones han sido generadas por mradermacher con el método i1, que emplea una matriz de importancia (imatrix) para ponderar los tensores durante la cuantización y mejorar la fidelidad en bits bajos. La model card indica que se trata de cuantizaciones ponderadas con imatrix sobre el modelo akumaburn/Qwen4-35B-A3B-LiberShift, y que la conversión se realizó desde pesos en formato Hugging Face (convert_type: hf). No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Razonamiento y matemáticas: no confirmado en la información disponible.
- Generación de código: no confirmado en la información disponible.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ejecución local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten cargar el modelo en una GPU de consumo de 24 GB o en RAM del sistema, lo que facilita pruebas de conversación sin depender de la nube.
- Prototipado de asistentes conversacionales: al estar etiquetado como "conversational", puede emplearse para validar flujos de diálogo multi-turno en local antes de migrar a un despliegue mayor.
- Evaluación de cuantizaciones: el repositorio incluye más de veinte variantes, lo que permite comparar la degradación de calidad entre Q2, Q3, Q4, Q5 y Q6 en la misma tarea.
- Despliegue en entornos con recursos limitados: las variantes IQ1 e IQ2 reducen el espacio en disco y la VRAM a costa de calidad, útiles para demos en portátiles o equipos sin GPU dedicada.
- Integración con llama.cpp y Ollama: el formato GGUF es directamente compatible con estos motores, lo que simplifica la puesta en marcha de un endpoint local para pruebas de integración.
- Investigación sobre ajustes comunitarios: sirve para estudiar el efecto del ajuste LiberShift frente al modelo base Qwen4 en tareas conversacionales, siempre que se disponga de ambos artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización elegida. Con 56.376.690.560 parámetros y cuantizaciones de 4 bits, el peso ronda los 28-30 GB; en Q2_K puede bajar a unos 14-16 GB; en Q6_K supera los 40 GB. Estas cifras son estimaciones a partir del número de parámetros y no están confirmadas en la información disponible.
- GPU recomendadas: no disponibles. Por tamaño, las variantes de 4 bits requieren GPUs de 24 GB o más (RTX 3090, RTX 4090, A6000) o reparto entre GPU y RAM; las variantes de 2-3 bits pueden caber en GPUs de 16 GB.
- GPU de consumo: parcialmente viable con cuantizaciones bajas y offloading a RAM del sistema; no confirmado para el modelo completo en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama y cualquier motor compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LiberShift-i1-GGUF | 56,4B (según safetensors); 35B nominales | no disponible | no disponible | GGUF | Hugging Face |
| Qwen4-35B-A3B (base) | 35B nominales | no disponible | no disponible | safetensors | Hugging Face |
| Otras cuantizaciones GGUF de la misma familia | variable | no disponible | no disponible | GGUF | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia no está indicada en la información disponible; no puede asumirse uso comercial sin verificarla en el repositorio original.
- El número de parámetros de los safetensors (56,4B) no coincide con el nombre del modelo (35B); conviene verificar el tamaño real antes de dimensionar el hardware.
- La model card no documenta idiomas, contexto, datos de entrenamiento ni metodología del ajuste LiberShift.
- Las cuantizaciones de 1 y 2 bits (IQ1, IQ2, Q2_K) degradan la calidad de forma notable; no se recomiendan para producción.
- No hay información sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Al ser un ajuste comunitario sin documentación, el comportamiento puede diferir del modelo Qwen4 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-LiberShift-i1-GGUF
- Modelo de origen del ajuste: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
