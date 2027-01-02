# mradermacher/SixanAI-Fast-1.2-CODE-GGUF

## Resumen

SixanAI-Fast-1.2-CODE-GGUF es el repositorio de cuantizaciones estáticas en formato GGUF del modelo SixanAI-Fast-1.2-CODE, publicado por el usuario mradermacher. No se trata de un modelo original, sino de una conversión a formatos de precisión reducida orientados a inferencia local con llama.cpp y herramientas compatibles. La model card únicamente indica que las cuantizaciones derivan del modelo base alojado en SixanAI/SixanAI-Fast-1.2-CODE, sin aportar detalles sobre arquitectura, entrenamiento o rendimiento.

El repositorio ocupa 1,5 GB y ofrece un conjunto amplio de cuantizaciones (desde Q2_K hasta F16, incluyendo variantes K-quant e IQ4_XS), lo que sugiere un modelo de tamaño pequeño o mediano, aunque no se dispone de datos verificados sobre el número de parámetros. No consta información sobre licencia, idiomas, pipeline ni benchmarks.

Por su nombre, el modelo parece orientado a tareas de código, pero no hay evidencia técnica en la información disponible que lo confirme. Su relevancia actual es limitada: se trata de un repositorio recién creado sin descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base SixanAI-Fast-1.2-CODE en la información disponible. Los metadatos del repositorio indican que las cuantizaciones se han generado mediante una conversión de tipo `hf` (convert_type: hf) con versión de cuantización 2 y cuantización de tensores de salida activada (`output_tensor_quantised: 1`).

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO. Toda esta información debería consultarse en la model card del modelo original.

## Capacidades

- Generación de texto: no confirmada explícitamente en la información disponible.
- Codificación: el nombre del modelo incluye "CODE", pero no hay especificaciones técnicas que detallen sus capacidades de programación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dado que la información disponible es mínima y no se detallan capacidades técnicas verificadas, los siguientes casos son orientativos y basados únicamente en el formato GGUF y el nombre del modelo:

- Inferencia local en equipos de gama media: las cuantizaciones Q4_K_M y Q4_K_S permiten ejecutar el modelo en GPUs de consumo con poca VRAM o incluso en CPU mediante llama.cpp.
- Experimentación con herramientas de código: si el modelo base está realmente orientado a código, las cuantizaciones Q5_K_M o Q6_K permiten probar tareas de autocompletado o generación de código en entornos locales sin conexión.
- Despliegue en dispositivos con memoria limitada: las variantes Q2_K y Q3_K_S reducen el espacio en disco y la memoria necesaria, útiles para prototipos en portátiles o sistemas embebidos con llama.cpp.
- Integración con Ollama o interfaces similares: al ser archivos GGUF estándar, pueden importarse en Ollama o en servidores compatibles con GGUF para pruebas rápidas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un abanico amplio de niveles de compresión para medir el impacto de la cuantización en calidad y velocidad sobre el mismo modelo base.
- Prototipado interno: sin licencia definida ni benchmarks publicados, su uso en producción debería evitarse hasta verificar tanto la licencia del modelo base como su rendimiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que se desconoce el número de parámetros. El repositorio completo ocupa 1,5 GB, por lo que la cuantización más grande (F16) y las principales K-quants caben holgadamente en cualquier GPU con 8 GB o más.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, cuantizaciones Q4_K_M en adelante son compatibles con GPUs de consumo como RTX 3060, RTX 4060 o superiores; F16 podría requerir más VRAM según los parámetros reales.
- GPUs de consumo: no confirmado explícitamente, pero el tamaño del repositorio sugiere que las cuantizaciones bajas caben en tarjetas de 8 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores basados en llama.cpp).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se dispone de información sobre el modelo base ni de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: el repositorio no indica licencia; no debe asumirse uso comercial permitido hasta verificar la licencia del modelo base SixanAI/SixanAI-Fast-1.2-CODE.
- Idiomas no especificados: no se conoce el soporte lingüístico real del modelo.
- Riesgo de alucinación: no evaluable sin benchmarks ni documentación del modelo base.
- Contexto desconocido: se desconoce la ventana de contexto máxima.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K_S pueden degradar notablemente la calidad respecto a F16 o Q8_0.
- Repositorio sin uso registrado: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad ni de validación externa.
- Procedencia: este repositorio es una cuantización de terceros; conviene consultar la model card original para obtener detalles fiables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SixanAI-Fast-1.2-CODE-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1.2-CODE
