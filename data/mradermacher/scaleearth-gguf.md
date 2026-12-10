# mradermacher/ScaleEarth-GGUF

## Resumen

ScaleEarth-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo ScaleEarth, publicado originalmente por el usuario ForeverBlue en Hugging Face. El repositorio lo mantiene mradermacher, un conocido generador de cuantizaciones GGUF para llama.cpp, y su función es facilitar la ejecución del modelo en hardware con recursos limitados mediante versiones comprimidas de los pesos.

El modelo base cuenta con 8.190.735.360 parámetros según los datos de safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 8B. La model card del repositorio de cuantización no aporta información sobre arquitectura, datos de entrenamiento, licencia ni idiomas soportados; únicamente documenta el proceso de conversión y la lista de cuantizaciones disponibles.

La relevancia de este repositorio es práctica: ofrece 12 variantes de cuantización (desde Q2_K hasta F16, incluyendo IQ4_XS) que permiten desplegar el modelo en GPUs de consumo y en CPU. Al no disponer de model card detallada del modelo original, los datos técnicos más allá del recuento de parámetros deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo original en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ScaleEarth. El recuento de parámetros (8.190.735.360) es coherente con un transformer de aproximadamente 8B, pero la model card del repositorio de cuantización no confirma ni el tipo de arquitectura ni si emplea mezcla de expertos, atención lineal u otras variantes. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La única información técnica disponible se refiere al proceso de cuantización: el repositorio se generó con quantize_version 2, conversión de tipo hf y tensores de salida cuantizados. Se ofrecen cuantizaciones estáticas, lo que implica que los factores de escala se calculan una vez durante la conversión y no se ajustan dinámicamente en inferencia, un enfoque habitual en las herramientas de mradermacher para llama.cpp.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio sugiere un ajuste orientado a diálogo, aunque no se detalla el formato de prompt.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- Ejecución en llama.cpp: al estar en formato GGUF, es compatible con el ecosistema llama.cpp y derivados.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de 8B en GPUs con 6-8 GB de VRAM, útil para prototipos locales de asistentes conversacionales.
- Inferencia en CPU: las variantes Q2_K y Q3_K_S reducen el peso a unos pocos gigabytes, lo que posibilita ejecutar el modelo en portátiles sin GPU dedicada mediante llama.cpp.
- Servicio de chat autoalojado: la etiqueta conversacional y la compatibilidad con endpoints permiten montar un servicio de conversación multi-turno en infraestructura propia, siempre que se valide el comportamiento real del modelo.
- Evaluación comparativa de cuantizaciones: al ofrecer 12 variantes, el repositorio sirve para medir la degradación de calidad entre niveles de compresión en un mismo modelo base.
- Integración en pipelines de generación de texto por lotes: con llama.cpp se pueden procesar grandes volúmenes de prompts en CPU o GPU de gama media, aunque el rendimiento concreto no está documentado.
- Experimentación académica: útil para investigadores que necesiten un modelo de 8B cuantizado como línea base en estudios de eficiencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el recuento de 8,19B parámetros):
  - F16: ~16,4 GB
  - Q8_0: ~8,7 GB
  - Q6_K: ~6,7 GB
  - Q5_K_M: ~5,7 GB
  - Q4_K_M: ~4,9 GB
  - Q3_K_M: ~4,0 GB
  - Q2_K: ~3,0 GB
  - IQ4_XS: ~4,5 GB
- GPU recomendadas: no disponibles en la documentación; por tamaño, una RTX 4090 (24 GB) ejecuta cualquier variante con holgura, una RTX 3060 (12 GB) cubre hasta Q8_0, y GPUs de 6-8 GB cubren Q4_K_M e inferiores.
- Cabe en GPU de consumo: sí, al menos las cuantizaciones de Q4_K_M hacia abajo en GPUs de 6-8 GB; las variantes Q2_K y Q3_K_S también son viables en CPU.
- Opciones de despliegue: llama.cpp, Ollama (tras importar el GGUF), servidores compatibles con llama.cpp y los endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica el modelo base ni ofrece datos de rendimiento que permitan una comparación fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card del repositorio de cuantización no documenta el modelo original: se desconoce la licencia, los idiomas, el contexto y las condiciones de uso comercial.
- Al no conocerse la licencia, no se puede garantizar el uso comercial; es imprescindible consultar el repositorio original ForeverBlue/ScaleEarth antes de cualquier despliegue en producción.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad de forma notable en modelos de 8B; se recomienda validar la salida antes de usarlas.
- Riesgo de alucinación y sesgos: no evaluables sin información sobre el entrenamiento del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se dispone de información sobre el formato de prompt o plantilla de chat, lo que puede provocar respuestas incoherentes si se usa una plantilla incorrecta.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/ScaleEarth-GGUF
- Modelo original: https://huggingface.co/ForeverBlue/ScaleEarth
