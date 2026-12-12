# FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4e-mtp es una conversión cuantizada en formato MLX del modelo nokeepai/Qwen4-35B-A3B-Unbound (v1.3), que a su vez es un finetune del base Qwen/Qwen4-35B-A3B. La publica FoxSleeper y emplea la herramienta oQ del proyecto oMLX para aplicar una cuantización mixta de precisión mejorada (oQ4e) junto con una cabeza de decodificación especulativa MTP (multi-token prediction). El resultado es un checkpoint de 56.823 millones de parámetros lógicos almacenados en 32,8 GiB, con un promedio efectivo de 4,958 bits por peso.

El modelo mantiene la arquitectura MoE del Qwen4 original (35B de backbone con aproximadamente 3B activos, según la nomenclatura A3B), incorpora un codificador de visión en BF16 y una tabla de embeddings n-gram PLE de 20B parámetros cuantizada a 4 bits. Está pensado para ejecutarse en hardware Apple Silicon mediante oMLX, aunque la model card menciona parches para mlx-cuda que permiten su uso en GPU NVIDIA con MLX 0.32.5.

Su relevancia actual radica en que ofrece capacidades multimodales (image-text-to-text), razonamiento con niveles de esfuerzo configurables, soporte de tool calling y una variante sin censura (uncensored), todo ello en un tamaño que cabe en equipos de consumo de gama alta con 32-64 GB de memoria unificada. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza uncensored exige controles adicionales en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con mezclador de hiperconexión, cabeza MTP y embeddings n-gram PLE |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | Aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el upstream reporta RULER-32K al 100%) |
| Tipos de cuantizacion | oQ4e mixta: affine 4-bit grupo 64, 6-bit grupo 64, 8-bit grupo 64 y 128, BF16 sin cuantizar, n-gram affine 4-bit grupo 32 |
| Idiomas soportados | Inglés, chino y multilingüe (18 idiomas según pruebas del upstream) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (escalas y sesgos en bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token, al que se le añade un mezclador de hiperconexión (hyper_connection_mixer) y una cabeza de predicción multi-token (MTP) de 0,859B parámetros que habilita decodificación especulativa tipo Lightning MTP en oMLX. Incorpora además un codificador de visión de 0,447B parámetros en BF16 y una tabla de embeddings n-gram PLE de 20,48B parámetros que actúa como memoria asociativa de recuperación.

El finetune upstream (nokeepai/Qwen4-35B-A3B-Unbound v1.3) aplica un ajuste ligero de preferencias orientado a uso agéntico de herramientas, pureza lingüística, código y roleplay, reportando 0,0% de fugas de chino en 18 idiomas, 4,19 en RP-Bench R4 y 100% en RULER-32K. La cuantización oQ4e se realizó con un barrido de sensibilidad sobre las 40 capas en los pesos BF16 v1.3, una matriz de importancia de 512 muestras × 512 tokens con cobertura del 99,962% de expertos activos (788 entradas capturadas, 0 faltantes), refit por mínimos cuadrados ponderados y refinamiento de redondeo MACaQ sobre 725 tensores con reducción del error Hessiano del 7,87%.

## Capacidades

- Generación de texto multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas textuales.
- Razonamiento con esfuerzo configurable: parámetro reasoning_effort con valores "low", "high" y "off", con presupuesto de pensamiento recomendado de ~5.000 tokens en modo "low".
- Generación de código y agentes de programación: el upstream incluye ajuste específico para uso agéntico de herramientas y código.
- Tool calling / function calling: soportado y reforzado en el finetune v1.3.
- Razonamiento multi-paso y uso de agentes: gracias al modo de pensamiento alto y a la cabeza MTP para acelerar la decodificación.
- Capacidades multilingües: entrenado para inglés, chino y 18 idiomas, con pruebas explícitas de pureza lingüística.
- Decodificación especulativa: cabeza MTP de 0,859B parámetros compatible con Lightning MTP de oMLX.
- Modo sin censura: sin capa de rechazo añadida, heredado del upstream.
- Roleplay y escritura creativa: ajuste de preferencias específico con puntuación RP-Bench R4 de 4,19.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: desplegado con oMLX en un Mac Studio o MacBook Pro con 32-64 GB de memoria unificada, permite consultas sobre imágenes y texto sin conexión a servicios externos, aprovechando el codificador de visión en BF16.
- Agente de código en pipelines de CI/CD: el soporte de tool calling y el modo reasoning_effort "high" permiten integrarlo en flujos de revisión automática de parches, generación de tests y corrección de errores, con la cabeza MTP reduciendo la latencia de decodificación.
- Atención al cliente multi-turno: el contexto largo (RULER-32K verificado al 100%) y la pureza multilingüe en 18 idiomas lo hacen adecuado para conversaciones prolongadas con usuarios de distintos países, aunque requiere filtros adicionales por ser uncensored.
- Generación de documentación técnica multilingüe: la combinación de capacidades de código y multilingüismo permite traducir y mantener documentación de APIs entre inglés, chino y otros idiomas con bajo riesgo de mezcla lingüística.
- Roleplay y escritura creativa asistida: el ajuste de preferencias del upstream y los parámetros de muestreo recomendados (temperatura 0,6-0,8, top_p 0,95, top_k 20) ofrecen respuestas coherentes en narrativa interactiva.
- Investigación sobre cuantización: el checkpoint sirve como caso de estudio reproducible de cuantización mixta oQ4e con matrices de importancia y refinamiento MACaQ, ya que el repositorio incluye la carpeta repro/ con los parches de mlx-cuda.
- Procesamiento de documentos con imágenes en entornos con requisitos de privacidad: al ejecutarse localmente con pesos abiertos y licencia Apache 2.0, permite tratar facturas, formularios o capturas sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card cita métricas del upstream v1.3 que conviene interpretar con cautela:

| Metrica | Valor reportado (upstream v1.3) |
|---|---|
| RP-Bench R4 | 4,19 |
| RULER-32K | 100% |
| Fugas de chino en 18 idiomas | 0,0% |
| Cobertura de expertos activos en calibración | 99,962% |
| Reducción de error Hessiano (MACaQ) | -7,87% |

No se dispone de resultados de MMLU, HumanEval, GSM8K ni de comparativas estandarizadas con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: 35,2 GB (32,8 GiB) con la tabla n-gram en memoria; 22,4 GB (20,9 GiB) con SSD N-gram Offload activado en oMLX. El KV cache y los buffers de ejecución se suman a estas cifras.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o más (M2 Max, M3 Max, M4 Pro/Max, M2/M3 Ultra). La model card menciona un parche para mlx-cuda sobre MLX 0.32.5, lo que abre la puerta a GPU NVIDIA, aunque no se detallan modelos concretos.
- GPU de consumo: cabe en equipos Apple con 32 GB de memoria unificada usando SSD N-gram Offload; en el resto de plataformas consumer (RTX 4090 de 24 GB) no cabría sin offloading adicional no documentado.
- Opciones de despliegue: oMLX (recomendado, con soporte de Lightning MTP y SSD N-gram Offload), mlx-vlm, mlx-lm y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada. La cabeza MTP está diseñada para acelerar la decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ4e-mtp (este) | 56,823B lógicos (≈3B activos) | No disponible (RULER-32K verificado) | Apache 2.0 | Safetensors MLX 4-bit mixto | Cuantización oQ4e con MTP y visión |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B backbone (≈3B activos) | No disponible | Apache 2.0 | Safetensors BF16 | Modelo base sin cuantizar, mayor huella de memoria |
| Qwen/Qwen4-35B-A3B | 35B (≈3B activos) | No disponible | Apache 2.0 | Safetensors BF16 | Modelo original con capa de rechazo |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: no incluye capa de rechazo, por lo que puede generar contenido inapropiado, peligroso o ilegal. Requiere moderación externa en producción.
- Riesgo de alucinación: como todo modelo generativo, puede inventar hechos, especialmente en modo reasoning_effort "off" o con temperatura alta.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio (tokenization_qwen4.py, processing_qwen4.py, encoding_qwen4.py), lo que supone un riesgo de seguridad si no se audita.
- Dependencia de oMLX: las funciones avanzadas (Lightning MTP, SSD N-gram Offload) solo están disponibles en oMLX; en otros runtimes MLX se pierden esas optimizaciones.
- Compatibilidad limitada: el formato es MLX safetensors, no GGUF, por lo que no es directamente usable en llama.cpp u Ollama sin conversión.
- Idiomas: aunque soporta 18 idiomas, el entrenamiento se centra en inglés y chino; el rendimiento en otras lenguas puede degradarse.
- Longitud de contexto: no se documenta explícitamente en la model card, solo la verificación RULER-32K del upstream.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al ser un finetune uncensored, los sesgos del corpus original pueden amplificarse.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de filtros de seguridad traslada toda la responsabilidad legal al desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
- Changelog del upstream: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/CHANGELOG.md
