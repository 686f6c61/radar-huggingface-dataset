# DrMoriarty0/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por NVIDIA, distribuido originalmente en BF16 bajo la licencia OpenMDW-1.1. La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF publicada por el usuario DrMoriarty0 bajo el esquema denominado mAPEX (modified Automated Precision EXpert allocation), que asigna precisión por capa y por tensor en modelos MoE mediante el fichero `--tensor-type-file` de llama.cpp.

El modelo cuenta con 32.913.266.240 parámetros totales (unos 32,9 mil millones) y una designación A3B que indica aproximadamente 3 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de MoE de activación dispersa. Esto permite un coste de inferencia por token muy inferior al de un modelo denso del mismo tamaño total, a cambio de un mayor consumo de memoria para almacenar todos los expertos.

La relevancia de esta publicación concreta reside en la cuantización: el repositorio ocupa 104,6 GB e incluye variantes Tier15 y Tier15-s de 18,00 GB cada una, generadas a partir de los GGUF BF16 de bartowski. La variante "-s" se describe como ligeramente mayor que su equivalente regular pero con una inferencia entre un 10 % y un 20 % más rápida, dependiendo del modelo y la GPU. No se dispone de datos sobre el pipeline, los idiomas soportados ni benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, designación A3B (aproximadamente 3 mil millones de parámetros activos por token) |
| Parámetros totales | 32.913.266.240 (unos 32,9 mil millones) |
| Parámetros activos | aproximadamente 3 mil millones (según la designación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con esquema mAPEX: Tier15 (18,00 GB) y Tier15-s (18,00 GB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en BF16 |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Fuente de los datos de cuantización | bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF |
| Tamaño del repositorio | 104,6 GB |
| Descargas | 150 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), identificado por el sufijo A3B del nombre, que indica que de los aproximadamente 32,9 mil millones de parámetros totales solo unos 3 mil millones se activan por token. Este diseño disperso reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño total, aunque requiere mantener en memoria todos los expertos. No se dispone de información sobre el número de capas, la dimensión oculta, el número de expertos por capa, el mecanismo de enrutamiento ni si emplea atención lineal u otras variantes.

Respecto al entrenamiento, la información proporcionada no incluye el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. El modelo base es la versión BF16 publicada por NVIDIA, y esta ficha describe únicamente el proceso de cuantización posterior. La innovación técnica destacable de esta publicación es el esquema mAPEX, que asigna precisión por capa y por tensor específicamente para modelos MoE mediante el fichero de tipos de tensor de llama.cpp, buscando un equilibrio entre tamaño y calidad. Las variantes Tier15-s se describen como ligeramente mayores que las regulares pero con una inferencia entre un 10 % y un 20 % más rápida.

## Capacidades

- Generación de texto conversacional: las etiquetas del repositorio incluyen "conversational", lo que indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede desplegarse detrás de infraestructuras de inferencia compatibles con el formato GGUF.
- Razonamiento y generación de código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de gama alta con GPU única: la variante Tier15 de 18,00 GB permite cargar el modelo cuantizado en una GPU con 24 GB de VRAM, como una RTX 4090, dejando margen para la caché KV, algo inviable con el BF16 original de 104,6 GB.
- Servicio de chat conversacional autoalojado: al estar en formato GGUF y ser compatible con endpoints, puede servirse mediante llama.cpp o servidores compatibles con OpenAI API para aplicaciones de atención al usuario con contexto multi-turno.
- Inferencia con throughput acelerado: la variante Tier15-s, con una inferencia entre un 10 % y un 20 % más rápida según el autor, es adecuada para escenarios donde la latencia por token es crítica, como asistentes interactivos.
- Evaluación de calidad de cuantización: investigadores que quieran medir el impacto del esquema mAPEX frente a cuantizaciones estándar pueden usar este repositorio como referencia comparativa sobre el modelo base de NVIDIA.
- Prototipado en estaciones de trabajo con una sola GPU: el tamaño de 18,00 GB permite iterar en máquinas con 24 GB de VRAM sin necesidad de clústeres multi-GPU.
- Experimentación con arquitecturas MoE: al ser un MoE con unos 3 mil millones de parámetros activos, sirve para estudiar el comportamiento de enrutamiento y la relación entre precisión por tensor y calidad de salida en entornos de investigación.
- Integración en pipelines locales de generación de texto: mediante llama.cpp u Ollama, el modelo puede incorporarse a flujos de trabajo offline donde no se permite enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,00 GB para los pesos en las variantes Tier15 y Tier15-s, más la memoria adicional para la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: RTX 4090 (24 GB) o superior para las variantes de 18,00 GB; A100 y H100 para despliegues con mayor concurrencia o contextos largos.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con al menos 24 GB de VRAM, como la RTX 4090 o la RTX 3090. En GPUs de 16 GB no cabría la variante de 18,00 GB sin descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints, y potencialmente Ollama si se publica una entrada en su registro. vLLM y TGI no soportan GGUF de forma nativa en todos los casos y no se confirma su compatibilidad.
- Latencia y throughput estimados: no disponibles de forma numérica; el autor indica que las variantes Tier15-s ofrecen entre un 10 % y un 20 % más de velocidad de inferencia que las regulares, con dependencia del modelo y la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B (esta ficha, GGUF mAPEX) | 32,9 mil millones | aproximadamente 3 mil millones | no disponible | openmdw-1.1 | GGUF |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (original) | 32,9 mil millones | aproximadamente 3 mil millones | no disponible | openmdw-1.1 | BF16 |
| bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF (cuantización estándar) | 32,9 mil millones | aproximadamente 3 mil millones | no disponible | openmdw-1.1 | GGUF |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la información proporcionada no documenta sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es susceptible de producir contenido factualmente incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados en el repositorio.
- La cuantización puede degradar la calidad respecto al BF16 original; el autor no publica métricas de perplejidad ni evaluaciones comparativas que cuantifiquen esa pérdida.
- Restricciones de licencia: la licencia openmdw-1.1 debe revisarse antes de uso comercial; la información proporcionada no detalla sus términos.
- El repositorio tiene 150 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; conviene verificar la integridad de los ficheros antes de usarlos en producción.
- La fuente de los datos de cuantización es un GGUF BF16 de un tercero (bartowski), no directamente los pesos oficiales de NVIDIA, lo que añade una capa de intermediación en la cadena de procedencia.
- No se confirma compatibilidad con vLLM ni TGI; el despliegue recomendado es llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DrMoriarty0/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Fuente de los datos de cuantización: https://huggingface.co/bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Repositorio del esquema mAPEX: https://github.com/DrMoriarty/apex-quant/
