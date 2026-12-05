# mradermacher/MiniCPM5-15B-A2.5B-Base-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Base-GGUF es la versión cuantizada en formato GGUF del modelo base MiniCPM5-15B-A2.5B-Base, publicado por el usuario mradermacher a partir de los pesos originales de OpenBMB. Se trata de una conversión estática orientada a inferencia local eficiente, que empaqueta el modelo original en múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de variantes IQ4_XS y F16) para adaptarse a distintos presupuestos de memoria.

El modelo original emplea una arquitectura tipo mezcla de expertos (MoE), con aproximadamente 15.000 millones de parámetros totales según los safetensors del repositorio, y un nombre que sugiere unos 2.500 millones de parámetros activos por token (dato no confirmado en la información disponible). Esta relación entre parámetros totales y activos lo sitúa en la categoría de modelos MoE de gran capacidad pero coste de inferencia moderado, un patrón habitual en la familia MiniCPM.

La relevancia de esta ficha radica en que permite desplegar un modelo de 15B con activación dispersa en hardware de consumo mediante llama.cpp u Ollama, algo inviable con un modelo denso del mismo tamaño. No obstante, al tratarse de una conversión de terceros, la información sobre entrenamiento, licencia e idiomas del modelo original no está disponible en esta página y debe consultarse en el repositorio de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (inferido del nombre y del tamaño; no confirmado en la informacion disponible) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | aproximadamente 2.500 millones (inferido del nombre; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original. Por el nombre y el recuento de parámetros se infiere una arquitectura de mezcla de expertos con unos 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, aunque este dato no está confirmado en la documentación accesible. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras etapas de alineamiento.

En cuanto a la conversión GGUF, la model card indica las etiquetas de metadatos del proceso de cuantización: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversión estándar desde pesos Hugging Face mediante las herramientas de llama.cpp. Se ofrecen cuantizaciones estáticas en varios niveles, lo que permite elegir el equilibrio entre calidad y tamaño del archivo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica uso previsto para diálogo.
- Razonamiento y generación de código: capacidad esperable en un modelo base de esta familia, aunque no verificada en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue mediante la infraestructura de Hugging Face.

## Casos de uso

- Despliegue local en estación de trabajo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse con llama.cpp en una GPU de consumo con 12-16 GB de VRAM, permitiendo prototipado sin conexión a servicios en la nube.
- Asistente conversacional autoalojado: la etiqueta `conversational` y el formato GGUF lo hacen adecuado para integrarse en aplicaciones de chat mediante Ollama o llama.cpp, manteniendo los datos en la infraestructura propia.
- Evaluación comparativa de cuantizaciones: al incluir 12 variantes de cuantización, el repositorio sirve para medir la degradación de calidad entre Q2_K y Q8_0 en tareas concretas antes de fijar una configuración de producción.
- Inferencia en CPU: las variantes Q2_K y Q3_K_S, con tamaños reducidos, permiten ejecutar el modelo en servidores sin GPU, útil para tareas de baja concurrencia o generación por lotes.
- Integración en pipelines de CI/CD para pruebas de regresión: al ser un modelo MoE con pocos parámetros activos, el coste por token es menor que el de un denso de 15B, lo que abarata la ejecución de suites de evaluación automática.
- Investigación sobre modelos MoE: el repositorio facilita el estudio del comportamiento de un MoE de 15B con activación dispersa en distintos regímenes de cuantización, sin necesidad de descargar los pesos originales en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6 y 8 GB para Q2_K, en torno a 9-10 GB para Q4_K_M, unos 11-12 GB para Q6_K y 16-17 GB para Q8_0 (estimaciones basadas en el tamaño típico de archivos GGUF para 15B parámetros; el tamaño exacto de cada archivo no figura en la información disponible).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0; RTX 4080, RTX 4070 Ti o RTX 3090 para Q4_K_M y Q5_K_M; A100 o H100 para despliegues con alta concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM usando cuantizaciones Q4 o inferiores; en GPUs de 8 GB solo con Q2_K o Q3_K_S y posible descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; también es compatible con endpoints de Hugging Face según la etiqueta del repositorio. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Base-GGUF | 15.002.556.640 | aproximadamente 2.500 millones (inferido) | no disponible | no disponible | GGUF |
| Modelo original MiniCPM5-15B-A2.5B-Base | 15.002.556.640 | aproximadamente 2.500 millones (inferido) | no disponible | no disponible | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo original.

## Limitaciones y advertencias

- La licencia no está indicada en el repositorio; antes de usar el modelo en producción es imprescindible verificar la licencia del modelo original de OpenBMB.
- Al ser una conversión de terceros, no hay garantía de que las cuantizaciones preserven fielmente el comportamiento del modelo original; las variantes Q2_K y Q3_K_S pueden degradar notablemente la calidad.
- No se documentan sesgos conocidos, pero todo modelo de lenguaje presenta riesgo de alucinación y de generar contenido incorrecto, especialmente en cuantizaciones agresivas.
- Se desconoce la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas sin verificar el modelo original.
- No hay información sobre idiomas soportados; el rendimiento en castellano no está verificado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria de la calidad de la conversión.
- El tamaño del repositorio (56,3 GB) implica que la descarga completa incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Base-GGUF
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base
