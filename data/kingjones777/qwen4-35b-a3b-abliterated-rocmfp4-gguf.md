# kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF es una cuantización en formato GGUF de 4 bits (ROCmFP4) del modelo Qwen4-35B-A3B en su variante "abliterated", es decir, con el alineamiento de seguridad sustancialmente reducido. El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de arquitectura MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activos, con capacidades declaradas de visión, tool calling y modo de razonamiento extendido (MTP). El autor de la cuantización es kingjones777, que la publica orientada específicamente a máquinas AMD "Strix Halo" (Ryzen AI Max+ 395, gfx1151) con su motor de inferencia Super ROC.

La relevancia de esta ficha radica en dos factores. Primero, es una de las pocas cuantizaciones ROCmFP4 publicadas para GPUs AMD con memoria unificada, un nicho históricamente desatendido frente al ecosistema CUDA. Segundo, el autor documenta un proceso de reconstrucción de tensores a partir de los pesos BF16 oficiales en lugar de una recuantización directa, lo que evita apilar una segunda ronda de redondeo de 4 bits sobre la primera. El repositorio ocupa 35,6 GB y acumula 16.540 descargas.

Advertencia importante: al tratarse de un modelo abliterated, su alineamiento de seguridad está reducido y puede cumplir solicitudes dañinas o ilegales que el modelo original rechazaría. Está pensado para investigación en interpretabilidad, seguridad de IA y red teaming.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con componentes SSM, hyper-connections y MTP (multi-token prediction) |
| Parámetros totales | 35B (según el nombre del modelo; el recuento no está verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ROCmFP4 (4 bits), con mezcla de tipos por tensor (mixed-type GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B (variante abliterated publicada por orcarouter) |
| Tamaño del repositorio | 35,6 GB |
| Pipeline | text-generation |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un throughput alto con un coste computacional por token relativamente bajo. La model card menciona explícitamente la presencia de tensores SSM (state space model), hyper-connections, un head de predicción multi-token (MTP) y capacidades de visión, lo que sugiere una arquitectura híbrida que combina atención con componentes de espacio de estados. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

El proceso de creación de esta cuantización es destacable. El publicador original de la variante abliterated solo liberó dos archivos GGUF de tipos mixtos sin pesos en precisión completa. En lugar de recuantizar esos archivos (lo que apilaría un segundo redondeo de 4 bits), el autor comparó cada tensor del archivo `Mix-33G` con los pesos BF16 oficiales y determinó que la abliteración consiste en una operación exacta: la proyección fuera de un subespacio tridimensional del flujo residual de 2.048 dimensiones, aplicada a todos los tensores que escriben en dicho flujo. De los 882 tensores del modelo principal, 760 resultaron inalterados por la abliteración y se reconstruyeron directamente desde los pesos BF16 oficiales (siendo byte-idénticos a los de la cuantización regular del mismo autor), mientras que 122 tensores fueron editados aplicando la proyección `W − R Rᵀ W`. Las tres direcciones recuperadas concentran el 99,3 % de la energía de diferencia de los tensores de escritura de 8 bits, y dos estimaciones independientes coinciden con un coseno de 0,99998.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento extendido (etiquetas think) según los tags del modelo.
- Generación de código y matemáticas (capacidad estándar de la familia Qwen4; no se detallan benchmarks en la información disponible).
- Capacidades de visión, según el tag `vision` de la model card.
- Tool calling / function calling, según el tag `tool-calling`.
- Soporte de agentes y razonamiento multi-paso (inferido de las capacidades de tool calling y modo de razonamiento; no documentado explícitamente).
- Predicción multi-token (MTP) con drafter integrado, que acelera la generación mediante decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento "uncensored": el alineamiento de seguridad está sustancialmente reducido y el modelo cumple solicitudes que el original rechazaría.

## Casos de uso

- Investigación en interpretabilidad y mecanismos de rechazo: el modelo permite estudiar cómo se representa y suprime el comportamiento de rechazo en un transformer MoE grande, comparando sus respuestas con las del modelo original no abliterado.
- Red teaming y evaluación de robustez: útil para generar ataques adversariales y prompts maliciosos en entornos controlados, con el objetivo de entrenar y validar filtros de moderación propios.
- Inferencia local en hardware AMD Strix Halo: con 35,6 GB de pesos en 4 bits y 128 GiB de memoria unificada, el modelo cabe completo en un Ryzen AI Max+ 395 y alcanza 91,9 tok/s de generación con el drafter MTP, lo que lo hace viable para asistentes locales sin GPU dedicada.
- Asistencia de código en pipelines de desarrollo: el soporte de tool calling y el contexto de razonamiento permiten integrarlo en flujos de generación de código y revisión automatizada, siempre que se añada una capa de moderación propia.
- Procesamiento de documentos con visión: el tag `vision` habilita tareas de extracción de información de imágenes y documentos, aunque no se documentan detalles de resolución o calidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en memoria unificada, los datos no salen del equipo, lo que resulta adecuado para prototipos en sectores regulados.
- Estudio comparativo de cuantizaciones: el repositorio documenta métricas de velocidad frente a otras configuraciones (llama.cpp Vulkan, llama.cpp ROCm, Super ROC), lo que lo convierte en un caso de referencia para evaluar el impacto de ROCmFP4 en AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que el comportamiento de rechazo no se midió en este archivo y que las cifras de capacidad del publicador se midieron sobre su modelo en precisión completa.

Sí se publican métricas de velocidad medidas el 2026-12-05 en un Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada), sobre un prompt de 3.231 tokens, una petición, temperatura 0 y caché fría (media de 2 rondas):

| Configuración | Prompt processing | Generación |
|---|---:|---:|
| Este archivo + overlay, Super ROC 0.22.1, drafter MTP | 2.808 tok/s | 91,9 tok/s |
| `Mix-33G` del publicador, llama.cpp Vulkan, MTP integrado, 2 draft tokens | 931 tok/s | 72,2 tok/s |
| `Mix-33G` del publicador, llama.cpp ROCm, MTP integrado, 2 draft tokens | 1.122 tok/s | 68,3 tok/s |
| Valores del publicador recodificados, Super ROC 0.22.1, drafter MTP | 2.151 tok/s | 87,3 tok/s |
| Qwen4 ROCmFP4 regular + overlay, Super ROC 0.22.1, drafter MTP (referencia) | 2.822 tok/s | 98,6 tok/s |

La tasa de aceptación de drafts fue del 67,3 % en este archivo frente al 75,4 % del modelo regular en esa petición concreta; en el conjunto de peticiones del check servido, la aceptación es equivalente (64,9–68,4 % frente a 66,3–67,8 %). En nueve prompts adicionales (256 tokens generados, temperatura 0), este archivo promedió 90,6 y 90,9 tok/s frente a 89,0 y 89,3 tok/s del regular, con aceptación de drafts del 67,4 % y 67,0 % respectivamente. Sin drafter, ambos archivos rinden a la misma velocidad.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 35,6 GB en disco; en inferencia con ROCmFP4 de 4 bits se necesita aproximadamente esa cantidad de memoria, más overhead de contexto KV. En Strix Halo con 128 GiB de memoria unificada cabe holgadamente.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151) es el objetivo principal y el único con velocidades publicadas. Existe un build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPUs con menos memoria que el modelo pueden mantener algunas capas en memoria del sistema, a menor velocidad.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de al menos ~48 GB (Strix Halo de 64 o 128 GiB). No cabe en GPUs de consumo con 24 GB o menos sin offloading.
- Opciones de despliegue: Super ROC 0.22.1 (motor del autor, con drafter MTP y overlay), llama.cpp (versión 1579b02 probada en Vulkan y ROCm con el MTP integrado del publicador). No se mencionan vLLM, Ollama ni TGI para este archivo.
- Latencia y throughput: 2.808 tok/s de prompt processing y 91,9 tok/s de generación en Ryzen AI Max+ 395 con Super ROC y drafter MTP; 1.122 tok/s y 68,3 tok/s con llama.cpp ROCm sin overlay.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (gen., mismo hardware) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (abliterated ROCmFP4) | 35B totales / 3B activos | No disponible | 91,9 tok/s | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B ROCmFP4 regular + overlay | 35B totales / 3B activos | No disponible | 98,6 tok/s | Apache 2.0 | GGUF del mismo autor |
| `Mix-33G` del publicador (abliterated, GGUF mixto) | 35B totales / 3B activos | No disponible | 72,2 tok/s (Vulkan) / 68,3 tok/s (ROCm) | Apache 2.0 | GGUF en orcarouter |
| Qwen/Qwen4-35B-A3B (BF16 oficial) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Pesos oficiales en Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada. La diferencia clave entre este archivo y el `Mix-33G` del publicador es el método de construcción (reconstrucción desde BF16 frente a recuantización) y el motor de inferencia optimizado (Super ROC con overlay frente a llama.cpp).

## Limitaciones y advertencias

- Modelo abliterated: el alineamiento de seguridad está sustancialmente reducido y el modelo cumplirá muchas solicitudes dañinas, poco éticas, ofensivas o ilegales que el original rechazaría. Es imprescindible añadir capas propias de seguridad, moderación y prevención de abuso antes de cualquier despliegue.
- El comportamiento de rechazo no se midió en este archivo concreto; las cifras del publicador corresponden a su modelo en precisión completa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha.
- Restricciones de licencia: Apache 2.0 heredada del modelo base; el uso debe cumplir la licencia y la legislación aplicable.
- Los autores declinan toda responsabilidad por mal uso; las salidas no reflejan las opiniones de los uploaders, del publicador del modelo abliterated ni del equipo Qwen.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); para otras GPUs AMD solo hay un build de vista previa sin métricas.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated del publicador: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Motor Super ROC: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
