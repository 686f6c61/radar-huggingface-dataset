# Mihir1729/indra-k2-horizon-3.7b-v2-GGUF

## Resumen

Indra K2-Horizon-3.7B v2 es un ajuste fino mediante QLoRA de 4 bits del modelo base IFM/K2-Horizon-3.7B, desarrollado por el usuario Mihir1729 y publicado en formato GGUF para su uso con llama.cpp. El modelo está orientado específicamente al uso de herramientas (tool calling) y function calling en agentes locales, con integración prevista en el framework Indra Setu (versión 2.0.0-setu) y en clientes compatibles con la API de OpenAI.

El modelo resuelve el problema de que los modelos base pequeños rara vez generan llamadas a herramientas con esquemas JSON válidos de forma fiable: el ajuste eleva la precisión de tool calling del 3,1 % del modelo base al 90,6 % en un conjunto de evaluación retenido de 32 casos, con una tasa de esquemas válidos también del 90,6 % y cero errores de parseo. Está pensado para ejecutarse en GPUs de consumo, habiéndose probado en una RTX 3050 de portátil con 6 GB de VRAM a 32K de contexto.

Con 3.700 millones de parámetros nominales (según el nombre del modelo base), licencia Apache 2.0 y un único archivo GGUF Q4_K_M de 2,93 GB, es una opción práctica para agentes locales de bajo coste que necesiten invocar herramientas de forma estructurada sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `k2-horizon` según llama.cpp; detalles internos no disponibles) |
| Parametros totales | 3.700 millones (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada y probada) |
| Tipos de cuantizacion | Q4_K_M (GGUF, generada con llama.cpp CUDA 12.4, build b13548) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `indra-k2-horizon-3.7b-v2-Q4_K_M.gguf`, 2,93 GB) |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-3.7B (commit `2934d95c436feafc7f31d6185681bc05f0cd08e6`, Apache 2.0) y se ajusta mediante QLoRA de 4 bits con SFT, usando rango r=16, alpha=32 y 33.914.880 parámetros entrenables. El entrenamiento se realizó durante 3 épocas (129 pasos, grad_accum=4) en 2 GPUs Kaggle T4, con una duración de aproximadamente 69,6 minutos (4177,8 s) y un pico de VRAM de 10,94 GiB. La pérdida de validación final fue de 0,7126, con un mínimo de 0,68486 en el paso 80.

Los datos de entrenamiento consistieron en 3 sesiones reales de agente Hermes y 12 sesiones sintéticas de uso de herramientas (340 muestras de entrenamiento y 64 de validación, tokenizadas con `max_length=3072`), cubriendo 56 herramientas registradas, restricciones negativas y turnos de calibración directa sin herramientas. Se empleó entropía cruzada dispersa solo sobre el asistente y troceada. La plantilla de chat requiere los kwargs `{"tool_call_format":"json","reasoning_effort":"low"}` para reproducir las condiciones de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat compatible con llama.cpp (`--jinja`).
- Tool calling y function calling con esquemas JSON: el ajuste eleva la precisión del 3,1 % al 90,6 % en el conjunto retenido.
- Restricciones negativas: el modelo respeta instrucciones del tipo "no uses esta herramienta" (0,0 % de llamadas innecesarias en evaluación).
- Calibración sin herramientas: capacidad de responder directamente sin invocar herramientas cuando la tarea no lo requiere.
- Soporte de agentes multi-paso: en la suite end-to-end de Indra Setu superó 7 de 10 pruebas funcionales, incluyendo enrutamiento a terminal local, escritura y verificación de archivos, generación de presentaciones PPTX, escaneo de secretos, parcheo quirúrgico de código Python y comprobación honesta de archivos inexistentes.
- Modo de razonamiento configurable mediante `reasoning_effort` (recomendado `low` con `--reasoning-budget 0 --no-reasoning-preserve`).
- Sin capacidades de visión: el modelo es solo texto; el autor recomienda emparejarlo con Qwen2-VL u OCR para imágenes.
- Multiidioma: no disponible (solo inglés).

## Casos de uso

- Agentes locales de automatización de escritorio: el modelo enruta correctamente entre herramientas locales (terminal, escritura de archivos) y evita `web_search` cuando la instrucción lo prohíbe, lo que lo hace adecuado para flujos que deben permanecer offline.
- Asistentes de línea de comandos con function calling: con un `llama-server` en local y la API compatible con OpenAI, puede integrarse en herramientas CLI que necesiten invocar funciones estructuradas (leer archivos, ejecutar comandos, parchear código) con temperatura 0,2 y esquemas JSON válidos al 90,6 %.
- Depuración de código en pipelines locales: la suite end-to-end demuestra la capacidad de ejecutar un test `unittest` que falla, aplicar un parche quirúrgico y verificar que pasa, lo que permite usarlo en bucles de corrección automática de tests.
- Generación de documentos y presentaciones: el caso de las 3 diapositivas PPTX con fondo oscuro (`bg_rgb == 0B1220`) muestra que puede rellenar plantillas de herramientas especializadas (skills pack de Indra Setu) para generar artefactos ofimáticos.
- Escaneo y redacción de secretos: puede ejecutar herramientas de búsqueda de credenciales y redactar los resultados, útil en revisiones previas a commit en entornos locales.
- Asistente de terminal multiplataforma: con el skill `cli-win-linux-cheatsheet` puede responder consultas sobre comandos de PowerShell y Bash; el autor advierte usar barras normales (`C:/...`) en Windows para evitar que el shell elimine las barras invertidas.
- Prototipado de agentes en hardware de consumo: al caber en 6 GB de VRAM a 32K de contexto, sirve para desarrollar y probar flujos de agente Hermes/Indra Setu en portátiles antes de desplegar en modelos mayores.

## Benchmarks y rendimiento

Evaluación de tool calling retenida (N = 32):

| Metrica | Base (IFM/K2-Horizon-3.7B) | v1 SFT | v2 SFT (este modelo) |
|---|---|---|---|
| Precisión de herramienta | 3,1 % | 68,8 % | 90,6 % |
| Tasa de esquema válido | 3,1 % | 68,8 % | 90,6 % |
| Errores de parseo | 21 / 32 | no disponible | 0 / 32 |
| Llamadas innecesarias a herramientas | 0,0 % | 33,3 % | 0,0 % |

Prueba exacta de McNemar frente al modelo base: 28 victorias y 0 regresiones (p = 0,0).

Suite end-to-end en Indra Setu 2.0.0-setu (10 prompts, RTX 3050 de 6 GB): 7/10 aprobados funcionales (5/10 estrictos por un bug del callback del ejecutor de pruebas en P1/P3). Aprobados: enrutamiento a terminal local sin `web_search`, escritura y verificación de archivo, conteo de líneas de cheatsheet de PowerShell, PPTX oscuro de 3 diapositivas, escaneo de secretos redactados, fallo de `unittest` en Python con parche quirúrgico y comprobación honesta de archivo inexistente (9,03 s). Fallidos: confusión de puertos en servidor web local de 5+ pasos (P4), omisión del script auxiliar `eda_csv.py` (P6) y parada tras eliminar Bash las barras invertidas de Windows (P10).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el archivo Q4_K_M (2,93 GB) más la caché KV; el autor lo probó a 32K de contexto con caché KV en q8_0 en una RTX 3050 de portátil con 6 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para contexto moderado; RTX 3050 de 6 GB es el mínimo probado. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (probado en RTX 3050 de portátil).
- Opciones de despliegue: llama.cpp build b13548 o superior (builds anteriores fallan con `unknown model architecture: 'k2-horizon'`); `llama-server` con `--jinja`, `--flash-attn on`, `--cache-type-k q8_0 --cache-type-v q8_0`, `--ctx-size 32768`, `-np 1`, `--reasoning-budget 0`, `--no-reasoning-preserve` y `--temp 0.2`. Compatible con clientes de la API de OpenAI mediante la URL base `http://127.0.0.1:8100/v1`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el único dato de tiempo es una comprobación de archivo inexistente en 9,03 s dentro de la suite end-to-end.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indra K2-Horizon-3.7B v2 (este) | 3.700 M (nominal) | 32K | 90,6 % en conjunto retenido propio | Apache 2.0 | GGUF en HF |
| IFM/K2-Horizon-3.7B (base) | 3.700 M (nominal) | no disponible | 3,1 % en el mismo conjunto | Apache 2.0 | HF |
| v1 SFT (mismo autor) | 3.700 M (nominal) | no disponible | 68,8 % en el mismo conjunto | Apache 2.0 | no disponible como repo separado en la información |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 3-4B de la competencia (por ejemplo, familias Qwen, Llama o Phi) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está evaluado y probablemente sea degradado.
- Contexto efectivo de entrenamiento limitado: las muestras se tokenizaron con `max_length=3072`, aunque la ventana de inferencia recomendada sea de 32K; el comportamiento más allá de 3K tokens no está validado por el autor.
- Dataset de entrenamiento muy pequeño: 3 sesiones reales y 12 sintéticas (340 muestras de entrenamiento); el riesgo de sobreajuste a los formatos de herramientas de Indra Setu y a los esquemas concretos usados en entrenamiento es alto.
- Dependencia de la versión de llama.cpp: builds anteriores a b13548 fallan con `unknown model architecture: 'k2-horizon'`.
- Dependencia de kwargs de plantilla: es necesario pasar `{"tool_call_format":"json","reasoning_effort":"low"}` para reproducir el comportamiento de entrenamiento; sin ellos el rendimiento puede degradarse.
- Fallos documentados en tareas multi-paso: confusión de puertos en un servidor web local de 5+ pasos, omisión de scripts auxiliares y parada ante eliminación de barras invertidas por Bash en Windows.
- Sin visión: requiere emparejar con un modelo multimodal u OCR para tareas de imagen.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de 3,7B con ajuste en un dominio estrecho, la generación fuera de tool calling puede ser menos fiable.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base y los datos de entrenamiento (sesiones Hermes) deben cumplir sus propias condiciones.
- El recuento de parámetros no está verificado y el tamaño del repo (3,2 GB) incluye el archivo GGUF de 2,93 GB; no se deben inferir tamaños de pesos adicionales a partir del recuento.

## Enlaces

- Hugging Face: https://huggingface.co/Mihir1729/indra-k2-horizon-3.7b-v2-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Repositorio Indra Setu (GitHub): https://github.com/Artyfowl1710/indra_Origo-Labs
