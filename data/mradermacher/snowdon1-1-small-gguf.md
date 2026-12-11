# mradermacher/Snowdon1.1-Small-GGUF

## Resumen

Snowdon1.1-Small-GGUF es la versión cuantizada en formato GGUF del modelo Snowdon1.1-Small, publicado por el usuario mradermacher a partir de los pesos originales de tri-fair-lab. Se trata de una conversión estática pensada para su uso con motores de inferencia basados en GGUF (llama.cpp, Ollama, LM Studio y similares), lo que permite ejecutar el modelo en hardware de consumo sin necesidad de infraestructura de GPU de datacenter.

El modelo original cuenta con aproximadamente 35.500 millones de parámetros según los datos de safetensors, lo que lo sitúa en la categoría de modelos de tamaño medio-grande. El repositorio GGUF ocupa 21,9 GB e incluye un conjunto amplio de cuantizaciones que van desde Q2_K hasta F16, pasando por Q3, Q4, Q5, Q6, Q8 e IQ4_XS, lo que ofrece un abanico de compromisos entre calidad y requisitos de memoria.

La relevancia de esta ficha radica en que el repositorio es una conversión de terceros: la model card original no está incluida en la información disponible, por lo que muchos datos técnicos (arquitectura exacta, licencia, idiomas, benchmarks) no se pueden confirmar. La información aquí recogida se limita a lo que el repositorio GGUF expone explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 35.505.251.456 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo original en la documentación proporcionada. El dato de parámetros totales (35.505.251.456) procede de los safetensors del modelo base, pero no se especifica si se trata de un transformer denso, un modelo MoE o una arquitectura híbrida. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica verificable es la relativa al proceso de cuantización: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que la conversión se realizó desde pesos en formato Hugging Face a GGUF mediante la herramienta de cuantización estándar de llama.cpp. Se generaron doce variantes de cuantización, incluyendo tanto las familias K-quant clásicas como la cuantización IQ4_XS de la familia I-quant.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del repositorio sugiere un ajuste orientado a diálogo, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el modelo puede servirse a través de APIs compatibles con el formato de Hugging Face.
- Capacidades adicionales (razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en GPUs de consumo con 24 GB de VRAM, permitiendo prototipado sin conexión a servicios en la nube.
- Servicio conversacional autoalojado: el tag `conversational` y la compatibilidad con endpoints permiten montar un chatbot interno servido con llama.cpp u Ollama sobre infraestructura propia.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes, lo que facilita medir la degradación de calidad entre Q2_K y F16 en tareas concretas antes de fijar una configuración de producción.
- Investigación sobre eficiencia de inferencia: al ser una conversión de terceros con metadatos de cuantización explícitos, sirve para estudiar el impacto de las distintas familias (K-quant frente a I-quant) en el rendimiento.
- Integración en pipelines de CI para pruebas de modelos: el formato GGUF es portable y permite ejecutar tests de regresión de calidad del modelo en entornos con CPU o GPU modestas.
- Distribución de modelos en entornos con ancho de banda limitado: las variantes Q2_K y Q3_K_S reducen el peso del repositorio de forma significativa frente a F16, facilitando la descarga y el almacenamiento en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según el tamaño de cada cuantización):
  - Q2_K: en torno a 13-14 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: en torno a 16-18 GB.
  - Q4_K_S / Q4_K_M / IQ4_XS: en torno a 20-22 GB.
  - Q5_K_S / Q5_K_M: en torno a 24-26 GB.
  - Q6_K: en torno a 29-30 GB.
  - Q8_0: en torno a 38 GB.
  - F16: en torno a 71 GB.
- GPU recomendadas: para cuantizaciones Q4 y Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q6_K y Q8_0 se recomienda A100 40 GB, L40S o H100; F16 requiere A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en configuraciones de 24 GB con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con Q3 o Q2, con la consiguiente pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; también es posible servir el modelo mediante endpoints compatibles con Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada en el repositorio, por lo que no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo original en tri-fair-lab/Snowdon1.1-Small antes de cualquier despliegue en producción.
- Al ser una conversión de terceros, la calidad de la cuantización depende del proceso automatizado de mradermacher y no ha sido validada por el autor original del modelo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar de forma notable la coherencia y la calidad de las respuestas; se recomienda Q4_K_M o superior para uso conversacional.
- No hay datos sobre la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Snowdon1.1-Small-GGUF
- Modelo original: https://huggingface.co/tri-fair-lab/Snowdon1.1-Small
