# Danielkgr/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance es un empaquetado en formato RAD2 del modelo Nemotron Labs Cascade 3 30B-A3B de NVIDIA, en su variante "abliterated" (con el comportamiento de rechazo modificado) y cuantizada a Q8_0. Lo publica el usuario Danielkgr como pack listo para el runtime Radiance 2.11.0 sobre GPUs AMD ROCm, partiendo del GGUF Q8_0 de BoldingBuilds, que a su vez deriva del modelo original de NVIDIA.

Se trata de un modelo de arquitectura híbrida Nemotron H con mezcla de expertos (MoE), con 30B parámetros totales y aproximadamente 3B activos por token (según la nomenclatura A3B). El pack incluye un plugin específico de arquitectura (`nemotronh.so`) necesario porque la versión estándar de Radiance 2.11.0 apunta a otra variante de Nemotron H. La configuración suministrada declara 262.144 tokens de contexto, dos GPUs, KV en BF16 y hasta 4 secuencias concurrentes.

Su relevancia es de nicho: es una conversión técnica verificada (auditoría de pesos Q8_0 incluida) para ejecutar un MoE grande de NVIDIA en hardware AMD con Radiance, no un modelo nuevo entrenado desde cero. El propio autor advierte de que es un modelo sin censura y de que no se ha medido equivalencia de logits extremo a extremo frente a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H híbrida con mezcla de expertos (MoE); el importador menciona capas Mamba (reconstruye A_log), convoluciones y matrices de expertos enrutados |
| Parametros totales | 30B (según nomenclatura del modelo; no se detalla desglose en la información) |
| Parametros activos | ~3B (según nomenclatura A3B; no se detalla en la información) |
| Longitud de contexto | 262.144 tokens (configuración incluida en el pack) |
| Tipos de cuantizacion | Q8_0 (6.016 matrices Q8_0, 5.888 de ellas de expertos enrutados); resto en BF16 (70 tensores) y FP32 (191 tensores) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | RAD2 (`.rad`, 34.999.319.552 bytes); origen GGUF Q8_0 (33.585.496.064 bytes) |

## Arquitectura y entrenamiento

La arquitectura es Nemotron H en variante Cascade 3, un diseño híbrido que combina capas de atención con capas tipo Mamba y mezcla de expertos. El proceso de conversión documentado indica que el importador mapea 401 tensores GGUF a 6.243 entradas de checkpoint: separa expertos fusionados, reconstruye el parámetro A_log de Mamba y separa las porciones de entrada. Además, aplica relleno de ceros para expandir el ancho de experto de 1.856 a 1.920 con vistas a kernels alineados.

No se dispone de información sobre el entrenamiento original de NVIDIA (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La variante "abliterated" de BoldingBuilds modifica el comportamiento de rechazo del modelo original, pero no se detalla la metodología empleada. La auditoría del pack compara códigos y escalas FP16 de las 6.016 matrices Q8_0 con el GGUF de origen, con 31.212.797.952 valores cuantizados coincidentes; se advierte explícitamente de que es una auditoría de pesos y que no se ha medido equivalencia de logits extremo a extremo con llama.cpp.

## Capacidades

- Generación de texto en inglés (el pack es solo texto; no incluye visión ni audio).
- Razonamiento con modo "thinking" configurable: la plantilla usa thinking desactivado por defecto.
- Capacidad de recuperación de información en contexto muy largo: en una petición de 254.228 tokens recuperó tres hechos colocados al 10 %, 50 % y 90 % del prompt.
- Ejecución de tareas de programación y depuración en sesiones de tipo agente (se documenta una sesión de coding con corrección de un bug).
- Aritmética y recuperación con temperatura cero y thinking desactivado (probado en el pack).
- Soporte de razonamiento de esfuerzo medio ("medium reasoning effort") en las pruebas realizadas.
- No se documenta soporte de tool calling, function calling ni multimodalidad en la información disponible.

## Casos de uso

- Depuración de código en sesiones largas: con 262.144 tokens de contexto y una tasa de generación de ~130 tokens/s en dos R9700, el modelo puede mantener sesiones de coding extensas con el repositorio completo en el prompt, como demuestra la sesión de 99.743 tokens documentada.
- Análisis de documentos muy largos con recuperación de hechos: la prueba de 254.228 tokens con hechos al 10 %, 50 % y 90 % indica que es adecuado para extracción de información en prompts de cientos de miles de tokens.
- Evaluación de modelos sin censura en investigación: la variante abliterated permite estudiar el comportamiento de rechazo y los sesgos de un MoE de 30B en entornos controlados de investigación.
- Procesamiento por lotes en hardware AMD: el pack está optimizado para ROCm con Radiance, por lo que encaja en infraestructuras con Radeon AI PRO R9700 donde no se quiera depender de CUDA.
- Experimentación con arquitecturas híbridas Mamba-MoE: útil para investigadores que quieran estudiar el rendimiento de Nemotron H en runtime Radiance con el plugin específico.
- Servidor local de chat en dos GPUs: la configuración incluida (4 secuencias, KV BF16, 16.384 tokens de salida máxima) sirve para desplegar un endpoint compatible con la API de chat completions en local.
- Pruebas de estrés de contexto largo: el pack documenta métricas de prefill (~2.158 tokens/s) y generación (~130 tokens/s) que permiten planificar cargas de trabajo con prompts de ~100.000 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento del runtime en dos AMD Radeon AI PRO R9700 con Radiance 2.11.0, plugin Cascade, límite de batch de 4.096 tokens y decodificación ordinaria (enlaces PCIe x16 y x4 con memoria de host fijada):

| Metrica (sesion de coding) | Temperatura 0.2 (por defecto) | Temperatura 1.0 |
|---|---:|---:|
| Prompt nuevo | 99.743 tokens | 99.743 tokens |
| Prefill inicial | 46,214 s | 45,961 s |
| Tasa de prefill | 2.158,3 tokens/s | 2.170,1 tokens/s |
| Prompt de retorno, mediana | 0,947 s | 0,569 s |
| Generacion agrupada | 129,32 tokens/s | 132,00 tokens/s |
| Tokens generados | 1.460 | 1.284 |

Resultados cualitativos de esa sesión: a temperatura 0.2 el modelo corrigió el bug pero identificó mal el llamador en la pregunta de seguimiento; a temperatura 1.0 alcanzó el límite de pasos sin corregir el bug. El autor advierte de que la muestra es pequeña y la shell simulada devolvía salidas de test predefinidas. En la petición de 254.228 tokens, el pico de VRAM fue de 20,38 GiB y 20,33 GiB, y la carga del modelo tardó unos 12 segundos.

## Requisitos de hardware

- VRAM estimada: el pack Q8_0 ocupa 34.999.319.552 bytes (~32,6 GiB) en disco; el pico medido en inferencia fue de ~20,4 GiB por GPU en la configuración de dos GPUs con paralelismo de tensores exacto.
- GPUs recomendadas: el autor lo probó en dos AMD Radeon AI PRO R9700 con ROCm. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta funcionamiento en GPUs de consumo; el tamaño del archivo (~32,6 GiB) y la necesidad de dos GPUs en la configuración de referencia lo hacen inviable en tarjetas de 24 GB o menos sin cuantización adicional.
- Despliegue: runtime Radiance 2.11.0 con el plugin `nemotronh.so` compilado específicamente (C++20, fuentes fijadas de Radiance), contenedor Docker `stilldeadcode/radiance@sha256:b56da29...`, dispositivos `/dev/kfd` y `/dev/dri`, `ROCR_VISIBLE_DEVICES` para seleccionar dos GPUs. También existe el GGUF de origen, ejecutable con llama.cpp, aunque la equivalencia de logits no se ha medido.
- Latencia y throughput: prefill de ~2.158-2.170 tokens/s y generación de ~129-132 tokens/s en la configuración de dos R9700 descrita; carga del modelo en ~12 s.
- Requisitos de compilación: compilador C++20 compatible; un compilador con libstdc++ o glibc más nuevas que el runtime puede producir un binario incompatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance (este) | 30B totales, ~3B activos | 262.144 | OpenMDW 1.1 | Hugging Face, formato RAD2 | Pack para Radiance/ROCm; sin benchmarks estándar |
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B | 30B totales, ~3B activos | no disponible | no disponible | Hugging Face (nvidia) | Modelo original de NVIDIA, base del abliterated |
| BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF | 30B totales, ~3B activos | no disponible | no disponible | Hugging Face, GGUF Q8_0 | Variante abliterated en GGUF; base directa de este pack |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única diferencia documentada es el formato y el runtime objetivo.

## Limitaciones y advertencias

- Modelo sin censura: el autor advierte de que puede generar contenido inexacto, ofensivo o dañino; es responsabilidad del usuario revisar las salidas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; en la única sesión de coding documentada, a temperatura 0.2 el modelo identificó mal el llamador y a temperatura 1.0 no llegó a corregir el bug.
- Solo texto: no hay soporte de visión ni audio.
- Idiomas: no se especifican los idiomas soportados; la documentación y las pruebas están en inglés.
- Contexto: aunque se declaran 262.144 tokens, la prueba más larga documentada es de 254.228 tokens y con un único caso; no hay evaluación sistemática de degradación con la longitud.
- Dependencia de runtime: requiere el plugin `nemotronh.so` específico; Radiance 2.11.0 estándar apunta a otra variante de Nemotron H y no sirve.
- Equivalencia no verificada: la auditoría es de pesos; no se ha medido equivalencia de logits extremo a extremo con llama.cpp.
- Licencia: OpenMDW 1.1 (etiquetada como `other` en Hugging Face); deben revisarse las condiciones para uso comercial en el enlace de la licencia.
- Advertencia de compilación: usar un compilador con libstdc++ o glibc más nuevas que el runtime puede generar binarios incompatibles.
- Repositorio con muy poca tracción (22 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Danielkgr/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-Radiance
- GGUF base (BoldingBuilds): https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF
- GGUF concreto Q8_0: https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF/blob/51687bedba0fbf5cab15e182d48938f0f2c784a3/Cascade3-30B-A3B-Abliterated-Q8_0.gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Metadatos fijados de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
