# diffbot/Qwen4-35B-A3B

## Resumen

Diffbot/Qwen4-35B-A3B es un paquete de despliegue y un cabezal de borrador (draft head) ajustado para el modelo base Qwen/Qwen4-35B-A3B-FP8, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos. No es un modelo entrenado desde cero: el repositorio contiene un cabezal de predicción multi-token (MTP) afinado, una pila de servicio con kernels y configuraciones optimizadas para vLLM, y scripts de compilación, todo orientado a un caso de uso concreto: codificación agéntica multi-turno sobre una única GPU de estación de trabajo (RTX PRO 6000 Blackwell) o un único DGX Spark.

El problema que resuelve es el coste de decodificación en flujos agénticos, donde las peticiones crecen turno a turno y las respuestas de llamada a herramientas son cortas. Mediante decodificación especulativa con el cabezal MTP afinado, almacenamiento de expertos en INT6, caché KV en NVFP4 y kernels fusionados, el paquete reporta aceleraciones de 1,84x a 2,33x en tiempo total y de 2,09x a 2,58x en decodificación frente a vLLM estándar, con una divergencia KL de 0,0321 nats respecto al modelo BF16.

Es relevante ahora porque demuestra que se puede servir un modelo MoE de 35B con ventana de 1.048.576 tokens en hardware de escritorio con vLLM sin recompilar la imagen oficial, manteniendo la distribución de salida verificada por el modelo completo. La licencia es Apache 2.0 y el modelo base es de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con GatedDeltaNet, atención dispersa (sparse attention), hiperconexiones y cabezal MTP; basada en Qwen4-35B-A3B-FP8 |
| Parametros totales | 35B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | 3B (según el nombre del modelo; no se detalla desglose) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Base FP8; expertos enrutados en INT6 (grupos de 32, activaciones de 16 bits); proyecciones densas en FP8 con activaciones de 16 bits; caché KV en NVFP4; capa de salida del borrador en 4 bits limitada a los 98.304 tokens más usados; en DGX Spark, capa de salida empaquetada sin pérdida en 12 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint oficial Qwen, revisión 4d35041fcd017a5608bd83bb65388757919d029c); cabezal MTP en 26 tensores, 100 MB |
| Libreria | vllm |
| Pipeline | image-text-to-text |
| Tamano del repo | 0,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (relación: adapter) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que incorpora GatedDeltaNet, atención dispersa con un indexador que selecciona top-512, hiperconexiones y un cabezal de predicción multi-token (MTP) para decodificación especulativa. El paquete de Diffbot no reentrena el modelo: ajusta únicamente el cabezal MTP sobre generaciones del propio Qwen4 en tareas de codificación agéntica, de modo que se aceptan más tokens borrador en cada paso de especulación. Cada token sigue siendo verificado por el modelo completo, por lo que la distribución de salida no cambia.

La pila de servicio modifica el almacenamiento y la ejecución sin alterar la aritmética: los expertos enrutados pasan de FP8 a INT6 en grupos de 32 con activaciones de 16 bits; las proyecciones densas (GatedDeltaNet, atención dispersa y experto compartido) se ejecutan en FP8 con activaciones de 16 bits para lotes pequeños (1-8 filas en RTX PRO 6000; 1-24 filas en DGX Spark); en RTX PRO 6000, las capas 6-33 usan además activaciones FP8 en prefill de 4.096 filas o más. Se añaden kernels fusionados o re-tileados para hiperconexiones, el indexador de atención dispersa, tiles de prefill de dos filas y GEMM de expertos en prompts largos, además de un frontend que evita recodificar segmentos de prompt ya procesados en turnos anteriores y una política de caché de prefijos adaptada a prompts largos y crecientes.

La regla de calidad aplicada fue mantener la divergencia KL de la distribución del siguiente token frente al modelo BF16 dentro de umbrales fijados antes del trabajo, en conjuntos retenidos de codificación agéntica, texto general y código. Los benchmarks se usan como comprobación adicional.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento expuesto a través de la API OpenAI (etiquetas think).
- Codificación agéntica multi-turno: prompts largos que crecen turno a turno con respuestas cortas de llamada a herramientas.
- Soporte de tool calling / function calling mediante la API compatible con OpenAI en `/v1/chat/completions`.
- Entrada de imágenes (pipeline image-text-to-text).
- Ventana de contexto de 1.048.576 tokens para conversaciones y repositorios extensos.
- Decodificación especulativa con cabezal MTP afinado para reducir la latencia de decodificación.
- Reutilización de caché de prefijos entre turnos para no recodificar segmentos ya procesados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Codificación agéntica multi-turno en estación de trabajo: el modelo gestiona conversaciones que crecen turno a turno con respuestas cortas de tool calling; el cabezal MTP afinado y la caché de prefijos reducen el tiempo total (1,84x en RTX PRO 6000, 2,33x en DGX Spark frente a vLLM estándar).
- Asistentes de edición de código en IDE: con 1.048.576 tokens de contexto puede mantener en memoria un repositorio grande y reutilizar segmentos de prompt ya codificados entre ediciones sucesivas.
- Automatización de pipelines de CI/CD con agentes: el soporte de tool calling permite invocar comandos, leer resultados y encadenar pasos de razonamiento multi-paso con respuestas breves y verificadas por el modelo completo.
- Análisis de documentación técnica con imágenes: al aceptar entrada de imagen y texto, puede revisar diagramas de arquitectura o capturas de errores junto con el código asociado.
- Despliegue en hardware de escritorio: una única RTX PRO 6000 Blackwell (Max-Q, 300 W) o un DGX Spark sirven el modelo con vLLM y la API OpenAI, sin recompilar la imagen oficial.
- Evaluación de decodificación especulativa: el repositorio incluye fuentes y scripts de compilación de cada librería compilada, útil para reproducir y medir el efecto de cada interruptor de la pila.
- Servicio de atención técnica con contexto largo: la ventana de 1M tokens permite arrastrar historiales extensos de incidencias sin truncar.

## Benchmarks y rendimiento

Datos reportados por el autor en su propio entorno (no son benchmarks académicos):

| Metrica | RTX PRO 6000 Blackwell (Max-Q, 300 W) | DGX Spark (GB10) |
|---|---|---|
| Tiempo total en replay agéntico, 1 stream, vs vLLM estándar | 1,84x más rápido (155 s vs 285 s) | 2,33x más rápido (341 s vs 794 s) |
| Tiempo total en replay agéntico, 4 streams, vs vLLM estándar | 1,62x más rápido | 2,06x más rápido |
| Decodificación en replay, 1 stream, vs vLLM estándar | 2,09x más rápido (1,95 vs 4,07 ms/token) | 2,58x más rápido (8,3 vs 21,5 ms/token) |
| Decodificación mono-stream, prompt fijo de 2K / 32K tokens | 464 / 418 tokens/s (estándar 223 / 220) | 94 / 87 tokens/s (estándar 45 / 44) |
| Longitud de contexto | 1.048.576 tokens | 1.048.576 tokens |
| Calidad: divergencia KL al modelo BF16 (todos los conjuntos) | 0,0321 nats, coincidencia top-1 94,5% | 0,0314 nats, coincidencia top-1 94,6% |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica unos 40 GB para el checkpoint base más 8 GB para la copia con el cabezal MTP; el despliegue está pensado para una única GPU de 96 GB (RTX PRO 6000 Blackwell) o un DGX Spark (GB10).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (una tarjeta, configuración Max-Q a 300 W) y NVIDIA DGX Spark (GB10). No se documentan otras GPU.
- GPU de consumo: no disponible; el paquete está orientado a hardware de estación de trabajo y no se indica compatibilidad con GPU de consumo.
- Opciones de despliegue: vLLM (imagen oficial descargada por digest, con ficheros montados al arrancar), mediante los scripts `recipe/rtx-pro-6000/serve.sh` y `recipe/dgx-spark/serve.sh`. Requiere Docker con el NVIDIA container toolkit.
- Latencia y throughput: 464/418 tokens/s en decodificación mono-stream con prompts de 2K/32K en RTX PRO 6000; 94/87 tokens/s en DGX Spark; 1,95 ms/token (RTX PRO 6000) y 8,3 ms/token (DGX Spark) en el replay agéntico mono-stream.
- Arranque: el servidor tarda aproximadamente 2,5 minutos en estar listo en RTX PRO 6000.
- Configuración: todos los ajustes de `serve.sh` son sobrescribibles por variables de entorno (`UTIL`, `MAX_LEN`, `NUM_SPEC`, interruptores como `N81=`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffbot/Qwen4-35B-A3B (paquete sobre Qwen4-35B-A3B-FP8) | 35B totales / 3B activos | 1.048.576 | 1,84x-2,33x en tiempo total y 2,09x-2,58x en decodificación frente a vLLM estándar (datos del autor) | Apache 2.0 | Hugging Face, 11 descargas, 2 likes |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B totales / 3B activos | 1.048.576 | Referencia "estándar" en las mediciones del autor | Apache 2.0 (según el paquete) | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo independiente: requiere descargar el checkpoint Qwen/Qwen4-35B-A3B-FP8 en la revisión exacta 4d35041fcd017a5608bd83bb65388757919d029c y aplicar el cabezal con `apply_head.py`.
- Los datos de rendimiento son mediciones propias del autor en su entorno; no hay benchmarks académicos ni comparaciones independientes.
- La cuantización INT6 de expertos y NVFP4 de caché KV introduce una divergencia KL de 0,0321 nats respecto al BF16 (coincidencia top-1 de 94,5%); es una pérdida pequeña pero no nula.
- La capa de salida del borrador está limitada a los 98.304 tokens más usados y en 4 bits: solo afecta a la velocidad de borrador, no a la salida verificada, pero puede reducir la tasa de aceptación en dominios con vocabulario poco frecuente.
- El ajuste del cabezal MTP se hizo sobre generaciones de codificación agéntica; su ventaja puede ser menor en otras tareas.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 en el paquete; el uso comercial depende también de los términos del modelo base Qwen.
- Requiere Docker con NVIDIA container toolkit y una GPU Blackwell; no se documenta soporte para otras arquitecturas.
- El repositorio tiene 11 descargas y 2 likes, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diffbot/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión del checkpoint base: 4d35041fcd017a5608bd83bb65388757919d029c
