# alecscash/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q8_0-Basalt

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q8_0-Basalt es un paquete de inferencia en formato nativo Basalt, publicado por el usuario alecscash, que convierte a cuantización Q8_0 el modelo Qwen4-35B-A3B-Fable-5-Coding-Distilled, un modelo de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos, orientado a generación de código y con capacidad multimodal (image-text-to-text). El modelo original y su ajuste fino corresponden a los autores upstream (banyohavlusu23 y el equipo de Qwen); este repositorio no añade entrenamiento, solo empaqueta los pesos para el motor Basalt.

La relevancia de este paquete radica en su orientación específica a GPUs NVIDIA Blackwell: el formato Basalt ejecuta de forma nativa las proyecciones densas en Q8_0, incluye el proyector de visión y la tabla Engram/PLE, y permite servir el modelo con el binario `basalt.exe serve`. El archivo principal ocupa 53.733.056.474 bytes (aproximadamente 50,04 GiB), lo que sitúa el despliegue en el rango de GPUs de centro de datos o estaciones de trabajo con VRAM amplia.

Se trata de un repositorio con muy poca tracción (7 descargas, 3 likes en el momento de la consulta) y sin documentación detallada sobre benchmarks, idiomas o calidad de inferencia de imagen, por lo que debe considerarse una conversión experimental más que un artefacto de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con proyector de visión y tabla Engram/PLE |
| Parametros totales | 35B (según el nombre del modelo; no se detalla en la model card) |
| Parametros activos | A3B, aproximadamente 3B activos (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (proyecciones densas y pesos principales); IQ4_NL para la tabla Engram/PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt nativo (`.basalt`) para NVIDIA Blackwell; el modelo base upstream está en GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de Qwen4 con 35B parámetros totales y ~3B activos, afinado específicamente para tareas de código ("Fable-5 Coding Distilled"). La model card de este repositorio no describe la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO; toda esa información pertenece a los autores upstream y no está reproducida aquí.

La conversión realizada por alecscash consiste en tomar el GGUF Q8_0 de banyohavlusu23, redondear 250 matrices de proyección densa de F16 a Q8_0 para la ruta nativa de verificación de ventana de Qwen4 en Basalt, e incorporar el proyector de visión y la tabla Engram/PLE (cuantizada en IQ4_NL) procedentes de un paquete Basalt compatible de Qwen4-35B-A3B. No se incluye el drafter (capa next-n draft del GGUF original), por lo que no hay decodificación especulativa nativa en este paquete. Según el autor, Basalt v0.10.0 cargó el modelo con visión activada (`images=on`) y respondió "OK." a una petición de texto breve; la calidad de inferencia de imagen no ha sido probada.

## Capacidades

- Generación de texto y código, con especialización declarada en tareas de programación ("Coding Distilled").
- Capacidad multimodal image-text-to-text mediante proyector de visión incluido (arranque recomendado con `--vision dynamic`).
- Razonamiento y matemáticas: no confirmado explícitamente en la documentación disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local sobre GPU Blackwell: el modelo puede servirse con `basalt.exe serve` y atender peticiones de generación y revisión de código, aprovechando su ajuste específico para coding y su formato Q8_0 optimizado para la ruta nativa de Basalt.
- Análisis de capturas de pantalla y diagramas de arquitectura: gracias al proyector de visión incluido, puede recibir imágenes junto a texto para explicar código presente en capturas o documentación gráfica, siempre que se valide antes la calidad de visión (no probada por el autor).
- Prototipado de pipelines multimodales en investigación: útil para experimentar con modelos MoE de ~3B activos y 35B totales en entornos con GPUs Blackwell, midiendo latencia y calidad frente a alternativas GGUF.
- Evaluación comparativa de cuantizaciones: al ser una conversión Q8_0 de un GGUF Q8_0 con proyecciones densas redondeadas, sirve para estudiar el impacto del redondeo F16→Q8_0 en la ruta de verificación de ventana de Basalt.
- Despliegue en estaciones de trabajo con 50+ GiB de VRAM: el tamaño del archivo (~50,04 GiB) permite cargarlo en GPUs de gama alta (por ejemplo, B200 o configuraciones multi-GPU) para tareas de generación de código sin depender de servicios en la nube.
- Base para ajustes finos posteriores: al estar bajo licencia Apache 2.0 y en formato abierto, puede servir como punto de partida para fine-tuning específico de dominio, aunque requeriría reconvertir desde el GGUF o el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `.basalt` ocupa ~50,04 GiB, por lo que se necesita al menos esa cantidad de VRAM más overhead de contexto y activaciones; se estima un mínimo práctico en torno a 56-64 GiB.
- GPU recomendadas: NVIDIA Blackwell (el formato está diseñado para esta arquitectura); el autor menciona "Blackwell GPUs" en la descripción del artwork. No se especifican modelos concretos (B100, B200, RTX 50xx).
- Cabe en consumer GPU: no en GPUs de consumo actuales (24 GiB o menos); requiere GPUs de centro de datos o estaciones de trabajo con 64 GiB o más, o configuraciones multi-GPU.
- Opciones de despliegue: Basalt (`basalt.exe serve` con `--vision dynamic`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato `.basalt` es propietario del motor Basalt.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q8_0-Basalt (este) | 35B totales / ~3B activos | no disponible | Basalt nativo (Blackwell) | Apache 2.0 | Conversión Q8_0 con visión y PLE; sin drafter |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF (upstream) | 35B totales / ~3B activos | no disponible | GGUF Q8_0 | Apache 2.0 (según base) | Modelo base del que deriva este paquete; sin PLE ni proyector de visión |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Basalt / GGUF | Apache 2.0 | Modelo base generalista del que procede la tabla Engram/PLE utilizada |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio no oficial: el autor declara explícitamente que no es una release oficial de Qwen ni de Basalt.
- Calidad de visión no verificada: el propio autor indica que la inferencia de imagen no ha sido probada.
- Sin drafter: no se incluye la capa next-n draft, por lo que no hay decodificación especulativa nativa y el rendimiento puede ser inferior al de paquetes completos.
- Redondeo de precisión: 250 matrices densas pasaron de F16 a Q8_0, lo que puede degradar ligeramente la calidad frente al GGUF original.
- Dependencia de hardware: el formato `.basalt` está orientado a NVIDIA Blackwell; no es portable a otras GPUs sin reconversión.
- Idiomas no documentados: no se especifica qué idiomas soporta el modelo.
- Contexto no documentado: se desconoce la longitud máxima de contexto.
- Licencia: Apache 2.0 permite uso comercial, pero los pesos originales mantienen los términos de sus autores upstream; conviene revisar la licencia del modelo base.
- Tracción mínima: 7 descargas y 3 likes; ausencia de benchmarks y de validación comunitaria.
- Riesgo de alucinación: no evaluado en la documentación disponible; aplicable el riesgo habitual de modelos de lenguaje sin datos de evaluación publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alecscash/Qwen4-35B-A3B-Fable-5-Coding-Distilled-Q8_0-Basalt
- Modelo base (GGUF upstream): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
