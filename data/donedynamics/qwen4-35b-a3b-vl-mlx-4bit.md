# donedynamics/Qwen4-35B-A3B-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-VL-MLX-4bit es una conversión cuantizada a 4 bits del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La conversión la firma el usuario donedynamics y está optimizada específicamente para Apple Silicon mediante el framework MLX, incorporando la torre de visión del modelo original. El modelo base cuenta con 35.000 millones de parámetros totales, de los cuales 3.000 millones se activan por token, y una ventana de contexto de 1.048.576 tokens.

El problema que resuelve esta build concreta es doble: por un lado, permite ejecutar un modelo MoE multimodal de gran tamaño en hardware Apple Silicon con memoria unificada, algo inviable con los pesos en bf16 (112 GB); por otro, corrige las pérdidas de calidad que produce la cuantización uniforme a 4 bits en esta arquitectura, que según el autor degrada la perplejidad en un tercio. La receta mixta (4,5 bits por peso de media) mantiene los mezcladores de hiperconexión en bf16, embeddings y lm_head en 8 bits y grupo de cuantización 32, logrando una perplejidad de 8,926 frente a 8,913 del modelo en bf16.

La relevancia actual radica en que demuestra que es posible servir un modelo multimodal de 35B con contexto de un millón de tokens en una estación de trabajo Mac Studio con 512 GB, con velocidades de decodificación de 61,4 tok/s (110,1 tok/s con decodificación especulativa mediante la cabeza de predicción multi-token). La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (qwen4_moe) |
| Parametros totales | 57.840.380.563 (según safetensors); 35B nominales, 3B activos por token |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso de media): mezcladores de hiperconexión en bf16, embeddings y lm_head en 8 bits, resto grupo 32; torre de visión en bf16. Existen builds 6-bit, 8-bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 37,2 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, diseñado para mantener eficiencia computacional con contextos de hasta 1.048.576 tokens. La variante aquí descrita incorpora además una torre de visión, lo que la convierte en un modelo image-text-to-text, y una cabeza de predicción multi-token (MTP) compuesta por una capa MoE y 31 tensores, publicada por Qwen el 7 de diciembre de 2026. La arquitectura introduce lo que el autor denomina mezcladores de hiperconexión, que combinan cuatro flujos residuales y son especialmente sensibles a la cuantización.

La conversión a 4 bits sigue una receta no uniforme documentada por el autor: mantener los mezcladores de hiperconexión en bf16 evita la mayor parte de la degradación (perplejidad baja de 11,945 a 9,361), poner embeddings y lm_head en 8 bits la reduce a 9,201, y usar grupo de cuantización 32 la lleva a 8,926, prácticamente indistinguible del bf16 (8,913 ± 0,151). La torre de visión se mantiene en bf16 porque una build anterior que la cuantizó malinterpretaba formas geométricas. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 1.048.576 tokens.
- Comprensión de imágenes (image-text-to-text): descripción, reconocimiento de formas geométricas y lectura de texto en imágenes; la build supera una prueba sintética 4/4 (círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026").
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat, con posibilidad de desactivarlo mediante `enable_thinking=False` para respuestas directas.
- Decodificación especulativa mediante cabeza de predicción multi-token (MTP): el modelo completo verifica en una sola pasada los tokens borrador, acelerando la generación hasta 214,5 tok/s en M3 Ultra.
- Capacidades multilingües: la prueba de sanidad incluye prompts en turco y ruso, superados en 6/6 casos junto con aritmética, código, JSON e instrucciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo lo habilitan de forma indirecta.

## Casos de uso

- Análisis de documentos extensos con imágenes intercaladas: gracias al contexto de 1.048.576 tokens y a la torre de visión, el modelo puede procesar informes completos con gráficos y tablas en una sola pasada sin fragmentación.
- Asistencia al desarrollador en local: la prueba de sanidad confirma generación de código y JSON válidos; con tool calling no confirmado, se usaría principalmente para generación y revisión de fragmentos en un IDE sobre Apple Silicon.
- Procesamiento de imágenes en flujos de accesibilidad: descripción de fotografías y lectura de texto en pantalla para generar alt-text o resúmenes, aprovechando que la torre de visión se conserva en bf16 y mantiene precisión en formas y texto.
- Razonamiento matemático y aritmético asistido: el modo thinking permite cadenas de razonamiento largas antes de responder, útil en tutoría o verificación de cálculos, con la precaución de ajustar max_tokens para no truncar la respuesta.
- Atención al cliente multilingüe: los prompts en turco y ruso superados en la prueba de sanidad, junto con el contexto largo, permiten gestionar conversaciones multi-turno con historial extenso en varios idiomas.
- Investigación y prototipado en estaciones Mac: con 39,2 GB de memoria pico a 16K de contexto, un Mac Studio con 512 GB puede servir el modelo para experimentos de evaluación sin depender de GPU en la nube.
- Generación aumentada por recuperación (RAG) sobre corpus masivos: el millón de tokens de contexto permite inyectar grandes volúmenes de documentación recuperada sin recortes agresivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de perplejidad y velocidad medidas en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamano | Decodificacion | Decodificacion @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit (esta build) | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

La decodificación con MTP alcanza 214,5 tok/s en las mismas condiciones (prompt de 4K, thinking desactivado). El autor advierte que son ejecuciones únicas en una sola máquina y deben tomarse como orientación, no como suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 39,2 GB de pico a 16K de contexto para la build 4-bit; 37,2 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se realizaron en un Mac Studio con M3 Ultra y 512 GB. No hay datos para GPU NVIDIA ni AMD.
- ¿Cabe en GPU de consumo? No en el sentido tradicional: requiere Apple Silicon con al menos 48 GB de memoria unificada para contexto moderado; no es compatible con CUDA.
- Opciones de despliegue: MLX (mlx-lm) con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141; oMLX para aprovechar la cabeza MTP. La versión publicada de mlx-lm (0.32.2) no reconoce la arquitectura `qwen4_moe`.
- Latencia y throughput: 61,4 tok/s de decodificación y 2604,9 tok/s de prefill a 16K de contexto; 110,1 tok/s de decodificación y 214,5 tok/s con MTP en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-4bit (esta build) | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-VL-MLX-6bit | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-VL-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 1.048.576 | No confirmado | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos de otros fabricantes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La versión publicada de mlx-lm (0.32.2) no soporta la arquitectura `qwen4_moe`; es necesario instalar una rama concreta de un PR abierto, lo que introduce riesgo de inestabilidad y de cambios incompatibles.
- El tokenizador requiere código remoto (`trust_remote_code`), lo que implica ejecutar código no auditado del repositorio.
- El modo thinking está activado por defecto: con max_tokens bajo se puede devolver solo el razonamiento y ninguna respuesta final.
- La cuantización uniforme a 4 bits degrada gravemente la perplejidad en esta arquitectura; usar recetas genéricas como `mlx_lm.convert -q` produce pérdida de calidad.
- La torre de visión debe permanecer en bf16; cuantizarla provoca errores de interpretación de formas.
- Las métricas de rendimiento proceden de ejecuciones únicas en una sola máquina y no constituyen una suite de benchmarks reproducible.
- No hay información sobre sesgos, tasas de alucinación ni cobertura de idiomas más allá de las pruebas de sanidad en turco y ruso.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B por si impone restricciones adicionales.
- El contexto de un millón de tokens exige memoria proporcional; a 16K ya se alcanzan 39,2 GB de pico, por lo que contextos muy largos pueden superar la memoria disponible en configuraciones menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio de builds y scripts: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados en bruto: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
