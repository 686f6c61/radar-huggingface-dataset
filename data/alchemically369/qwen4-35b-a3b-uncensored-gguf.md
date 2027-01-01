# Alchemically369/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Alchemically369/Qwen4-35B-A3B-Uncensored-GGUF es una reedición en formato GGUF del modelo Qwen/Qwen4-35B-A3B, una variante de 35.000 millones de parámetros totales con 3.000 millones de parámetros activos (MoE) y capacidad de entrada de imagen y texto, según la etiqueta de pipeline `image-text-to-text`. El trabajo de cuantización y publicación corresponde a AtomicChat, mientras que la subida a Hugging Face la realiza la cuenta Alchemically369.

La modificación principal es el proceso de "abliteration", una técnica de edición de pesos que elimina las direcciones de activación asociadas a rechazos aprendidos durante el alineamiento, con el objetivo de reducir el comportamiento de censura del modelo base. Además, el repo incluye variantes cuantizadas con imatrix, es decir, matrices de importancia calculadas sobre datos de calibración para minimizar pérdidas de calidad en las cuantizaciones de baja precisión.

Es relevante ahora porque el repo ofrece múltiples formatos alternativos (MLX, Basalt para RTX 50, GSQ-RCO, Unlooped, Strata) y un tamaño de repositorio de 517,5 GB, lo que lo convierte en una referencia agregadora de artefactos de ejecución local de Qwen4-35B-A3B sin las restricciones de rechazo del original. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base Qwen/Qwen4-35B-A3B; el repo no detalla capas ni mecanismo de atención) |
| Parametros totales | 35B (según la denominación A3B/35B; recuento sin verificar) |
| Parametros activos | 3B (MoE, según la denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con calibración imatrix; otras variantes: GSQ-RCO (24 tamaños adicionales citados en la model card), MLX-AD-4bit, Basalt y Strata GSQ-RCO |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`), con safetensors referenciados en la sección "uncensored-18-safetensors" del README |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue un esquema de mezcla de expertos: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia a un nivel similar al de un modelo denso de 3B. La model card no detalla el número de capas, la dimensión oculta, el número de expertos por capa ni el mecanismo de atención empleado, por lo que estos datos figuran como no disponibles. El pipeline declarado (`image-text-to-text`) indica que el modelo base acepta imágenes junto con texto y produce texto como salida.

El proceso de entrenamiento del modelo base (corpus, número de tokens, fases de RLHF, DPO o verificación) no está documentado en la información disponible. Sobre la edición aplicada, la model card confirma el uso de abliteration sobre los pesos para suprimir direcciones de activación ligadas al rechazo, y la generación de cuantizaciones GGUF con imatrix por parte de AtomicChat. La variante "Unlooped" se describe como enfocada a reducir respuestas cortadas por el límite de generación, pero no se especifica el método concreto aplicado.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con la advertencia de que la model card no detalla resolución, número de tokens visuales soportados ni tareas concretas de visión.
- Respuestas sin el patrón de rechazo del modelo base, como consecuencia de la abliteration.
- Capacidad multilingüe: no disponible, el repo no lista idiomas.
- Tool calling y function calling: no confirmado en la información disponible.
- Uso en modo agente o razonamiento multi-paso: no confirmado en la información disponible.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.
- Ejecución local en llama.cpp y otros motores compatibles con GGUF.
- Variante cuantizada en MLX para Apple Silicon y variante Basalt orientada a tarjetas NVIDIA RTX 50.

## Casos de uso

- Generación de contenido narrativo sin filtros de seguridad: la abliteration elimina el comportamiento de rechazo del modelo base, lo que resulta útil en escritura creativa adulta, guiones y diálogos con temática sensible, donde el modelo original suele rechazar peticiones.
- Investigación sobre seguridad de alineamiento: el repo proporciona el modelo base (Qwen/Qwen4-35B-A3B) y la versión editada, lo que permite comparar las respuestas de ambos ante las mismas prompts para medir el efecto de la abliteration sobre la distribución de respuestas.
- Inferencia local en equipos con GPU de consumo: al ser MoE con 3B parámetros activos, la variante GGUF con cuantización baja puede ejecutarse en llama.cpp sobre hardware modesto sin renunciar a la calidad de un modelo de 35B totales en los expertos activados.
- Procesamiento de entradas multimodales en local: el pipeline image-text-to-text permite describir, anotar o clasificar imágenes en pipelines privados, sin enviar datos a API externas.
- Análisis de documentos con componentes visuales: la combinación de texto e imagen permite extraer información de capturas, gráficos o formularios, integrándolo en flujos de automatización personalizados con llama.cpp.
- Evaluación comparativa de cuantizaciones: el repo publica cuantizaciones con imatrix y variantes GSQ-RCO en 24 tamaños; permite a un equipo medir el impacto de cada nivel de cuantización en la tangente perplejidad/calidad sobre su dominio.
- Despliegue en Apple Silicon: la variante MLX-AD-4bit ofrece un camino de ejecución para portátiles Mac con memoria unificada, sin depender de GPUs discretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta para cada cuantización; el repo agrupa múltiples tamaños GGUF (GSQ-RCO con 24 variantes) y pesa 517,5 GB en total, lo que corresponde a la suma de todos los artefactos, no a un único fichero. Como referencia estructural, un MoE de 35B/3B activos con cuantización Q4 requiere en torno a 18-22 GB de memoria si todos los expertos residen en RAM/VRAM, aunque este cálculo no está confirmado en la información del repo.
- GPU recomendadas: no indicadas en el repo. Basalt está orientado a NVIDIA RTX 50; MLX a Apple Silicon.
- ¿Cabe en GPU de consumo? No confirmado. La ratio 35B/3B activos hace plausible la ejecución en GPUs de 24 GB con cuantizaciones baja (Q4 o menor) si parte de los expertos se descargan a RAM, pero el repo no aporta cifras verificadas.
- Opciones de despliegue: llama.cpp (declarado en tags y librería), Atomic Chat (app open source del mismo publisher), motor Strata (variante específica), MLX en Apple Silicon, Basalt para RTX 50. El README enlaza además un servicio API en aimlapi.com para quien no tiene GPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alchemically369/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos (MoE) | no disponible | apache-2.0 | GGUF, MLX, Basalt, Strata en el repo del publisher |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors en Hugging Face |
| Otros modelos MoE similares | no disponible | no disponible | no disponible | no disponible |

La información disponible solo identifica el modelo base como alternativa directa; no hay datos suficientes para comparar con terceros modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteration altera los pesos del modelo base y puede deteriorar capacidades de razonamiento, precisión y comportamiento instruccional; no hay benchmarks en el repo que cuantifiquen esa pérdida.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Idiomas soportados: no se especifica la combinación lingüística cubierta, por lo que el comportamiento multilingüe es incierto.
- Sesgos conocidos: no documentados; la eliminación del comportamiento de rechazo puede hacer aflorar sesgos del pretraining sin las salvaguardas del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero la eliminación del modo "Uncensored" y los Términos de uso de Qwen deberían revisarse para despliegues en producción; el repo no aclara si el uso de la versión abliterada queda cubierto sin reservas.
- Tamaño del repo de 517,5 GB: exige planificación de almacenamiento y ancho de banda; los archivos GGUF individuales pueden ser muy grandes según la cuantización elegida.
- El pipeline `image-text-to-text` está declarado, pero el repo no documenta límites de resolución, número de tokens visuales ni manejo de varias imágenes en una petición.
- Recuento de parámetros sin verificar según la metadata: el dato 35B/3B proviene de la denominación del modelo base y no de una inspección directa de los pesos.
- Creado el 2027-01-01 con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente de la calidad de las cuantizaciones imatrix publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Alchemically369/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de uso local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- API (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
