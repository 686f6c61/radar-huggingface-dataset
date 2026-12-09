# Danielkgr/CYBER-FROST-3.8-iq3t-radiance

## Resumen

CYBER-FROST 3.8 IQ3T Radiance es un contenedor cuantizado de un solo archivo (formato RAD2, extensión `.rad`) del modelo Blackfrost-AI/CYBER-FROST-3.8-BF16, un ajuste de seguridad (security tune) sobre Qwen/Qwen3.8-Flash-Next. Lo publica Danielkgr y está pensado para ejecutarse en el motor Radiance, un runtime de inferencia especializado que no guarda compatibilidad con llama.cpp, Ollama, LM Studio, vLLM ni transformers. El checkpoint original ocupa 335 GiB en BF16 repartidos en 131 shards; este contenedor lo reduce a 101 GiB.

El modelo es un transformer de tipo MoE con 180 000 millones de parámetros, 48 capas, 512 expertos y 10 expertos activos por token. Incorpora una cabeza MTP (multi-token prediction) propia que actúa como draft head para decodificación especulativa, con una aceptación de borradores de 0,776 y una aceleración de decodificación de 1,79 veces. La ventana de contexto alcanza los 262 144 tokens.

La relevancia de esta ficha está en que demuestra que un modelo de 180B puede servirse en dos GPU de escritorio de 32 GB (AMD Radeon AI PRO R9700, arquitectura RDNA4) con tensor parallel, a 218-243 t/s en un solo stream y 570 t/s en 8 streams, apoyándose en unos 77 GiB de RAM de sistema. Está orientado a investigación en ciberseguridad (red team, blue team, purple team) y uso de herramientas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP para decodificación especulativa |
| Parametros totales | 180B |
| Parametros activos | 10 expertos de 512 por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | IQ3T (expertos enrutados en códigos trellis de 3 bits, calibrados con GPTQ); KV cache en i8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | `.rad` (formato RAD2, contenedor de un solo archivo para el motor Radiance) |

Otras especificaciones: 48 capas; tamaño del archivo 101 GiB; repo de 108,6 GB; biblioteca `radiance`; pipeline `text-generation`.

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 48 capas, 512 expertos y 10 expertos activos por token. Los expertos enrutados se cuantizan a 3 bits mediante códigos trellis elegidos por GPTQ, con matrices de Hessian registradas sobre más de un millón de tokens de texto de seguridad y código de este mismo ajuste, lo que da una calibración específica para el dominio. Los pesos no enrutados y la KV cache se mantienen en mayor precisión (i8 para la caché).

El modelo base es Qwen3.8-Flash-Next, sobre el que Blackfrost-AI aplicó un ajuste de seguridad. La cabeza MTP incluida en el checkpoint actúa como draft head para decodificación especulativa con 3 tokens de borrador, lo que acelera la generación 1,79 veces. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La receta de cuantización, la revisión del código fuente y un checksum SHA-256 están documentados en el repositorio para reproducibilidad.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `xhigh`), con `xhigh` por defecto.
- Conocimiento y razonamiento especializado en ciberseguridad: identificación de CWEs, análisis de vulnerabilidades, tareas de red team y blue team.
- Uso de herramientas (tool calling / function calling): 50 de 50 llamadas correctas con herramienta y argumentos adecuados en la evaluación reportada.
- Procesamiento de contexto largo: una prompt de 147 000 tokens se procesa en 43 segundos y un prefijo cacheado se recupera en aproximadamente medio segundo.
- Decodificación especulativa integrada mediante cabeza MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think gestionado por el motor (el template de chat controla el esfuerzo de razonamiento).

## Casos de uso

- Análisis de vulnerabilidades y triaje de CVEs: el modelo puede recibir informes extensos, código y trazas de explotación en una ventana de 262k tokens y producir un análisis razonado con la CWE correspondiente, como demuestra el ejemplo de CWE-787 de la model card.
- Automatización de red team asistida: generación de hipótesis de ataque, revisión de configuraciones y apoyo a pruebas de penetración con tool calling para invocar escáneres y utilidades externas a través de la API compatible con OpenAI.
- Operaciones de blue team y respuesta a incidentes: correlación de logs, alertas y artefactos en contextos largos (hasta 147k tokens procesados en 43 s) para resumir y priorizar hallazgos.
- Evaluación de seguridad de código en pipelines CI/CD: integración del endpoint `/v1/chat/completions` en flujos automatizados para revisar diffs y parches antes de fusionar, aprovechando la latencia de prefijo cacheado (~0,5 s) para revisiones repetidas sobre el mismo repositorio.
- Investigación en seguridad con ejercicios purple team: simulación de conversaciones multi-turno entre atacante y defensor con contexto persistente y esfuerzo de razonamiento ajustable según la fase.
- Despliegue en estaciones de trabajo con hardware de consumo profesional: servir el modelo en dos Radeon AI PRO R9700 (32 GB cada una) más ~77 GiB de RAM de sistema, con 8 secuencias concurrentes a 570 t/s agregados para equipos pequeños de investigación.
- Asistencia a analistas SOC con contexto de incidentes largos: mantener el hilo de un incidente con miles de eventos y artefactos sin truncar, gracias a la ventana de 262k tokens y a la caché de prefijo.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| CyberMetric-500 | 96,4 % (482/500 preguntas correctas) |
| Tool calling (50 llamadas) | 50/50 con herramienta y argumentos correctos |
| Throughput, 1 stream | 218-243 t/s |
| Throughput, 8 streams | 570 t/s |
| Aceleración por decodificación especulativa | 1,79x (aceptación de borradores 0,776) |
| Prompt de 147k tokens | 43 s de procesamiento |
| Prefijo cacheado | ~0,5 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM: dos GPU de 32 GB (64 GB en total) para el archivo de 101 GiB con `placement: expert_tiered`; la configuración llena ambas tarjetas por completo.
- RAM de sistema: aproximadamente 77 GiB utilizados; se recomienda una máquina con 96 GB o más. El pool de host configurado es de 12 672 MiB y la caché de prefijo de 4096 MiB.
- GPU validadas: AMD Radeon AI PRO R9700 (RDNA4) en tensor parallel con `tp: 2` y `tp-wire: exact`. No se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en una única GPU de consumo convencional; el diseño requiere dos tarjetas de 32 GB más memoria de sistema.
- Despliegue exclusivamente mediante el motor Radiance (imagen Docker `stilldeadcode/radiance:2.5.0`), con acceso a `/dev/kfd` y nodos render de DRM. No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni transformers.
- Latencia y throughput medidos: 218-243 t/s por stream y 570 t/s con 8 secuencias; 43 s para una prompt de 147k tokens y ~0,5 s para prefijo cacheado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| CYBER-FROST 3.8 IQ3T Radiance | 180B (MoE, 10/512 activos) | 262k | IQ3T + KV i8 | qwen-community-license-1.0 | Radiance |
| Blackfrost-AI/CYBER-FROST-3.8-BF16 (upstream) | 180B (MoE) | 262k (según base) | BF16 (335 GiB) | qwen-community-license-1.0 | transformers / motores estándar |
| Danielkgr/Cyber-Frost-35B-iq8r-radiance (hermano) | 35B | no disponible | IQ8R | no disponible | Radiance |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 | qwen-community-license-1.0 | transformers / vLLM |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, salvo el resultado de CyberMetric-500 del modelo cuantizado.

## Limitaciones y advertencias

- El archivo solo carga en el motor Radiance; no funciona en llama.cpp, Ollama, LM Studio, vLLM ni transformers, lo que limita la portabilidad y obliga a usar la imagen Docker del proyecto.
- La cuantización IQ3T a 3 bits en los expertos puede degradar la calidad frente al BF16 original; no se han publicado comparativas de calidad entre ambas versiones.
- La licencia qwen-community-license-1.0 impone condiciones para uso comercial que deben revisarse antes de desplegar en producción; el repo la etiqueta como `other`.
- El modelo está especializado en ciberseguridad y puede producir contenido ofensivo o dual; su uso en red team requiere marcos de autorización y supervisión.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en referencias a CWEs, CVEs y detalles técnicos; conviene verificar las salidas contra fuentes primarias.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe fuera del inglés.
- El template de chat rechaza `high` y `max` con error 400 salvo que la configuración los mapee; el valor por defecto es `xhigh`, lo que puede aumentar coste y latencia si no se ajusta.
- La configuración llena ambas GPU por completo, impidiendo compartir las tarjetas con otras cargas; se necesita una máquina con al menos 96 GB de RAM.
- Un `top-k` de -1 rompe el muestreo en Radiance; deben usarse 0 o valores positivos.
- El modelo tiene 31 descargas y 0 likes en el momento de la ficha, con lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Danielkgr/CYBER-FROST-3.8-iq3t-radiance
- Modelo upstream: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Radiance (Docker Hub): https://hub.docker.com/r/stilldeadcode/radiance
- Modelo hermano de 35B: https://huggingface.co/Danielkgr/Cyber-Frost-35B-iq8r-radiance
