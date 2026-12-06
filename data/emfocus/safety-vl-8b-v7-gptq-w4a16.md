# Emfocus/safety-vl-8b-v7-gptq-w4a16

## Resumen

Safety-vl-8b-v7-gptq-w4a16 es un modelo de visión-lenguaje (VLM) especializado en la detección de riesgos en entornos de fabricación industrial, desarrollado por Emfocus. Se construye sobre Qwen/Qwen3-VL-8B-Instruct mediante un ajuste fino con LoRA y una destilación posterior desde Qwen3-VL-32B, seguido de una cuantización GPTQ W4A16. El modelo responde en formato JSON con la posición de trabajadores, carretillas, cargas, equipos y vehículos en una escena de CCTV de fábrica, además de identificar factores de riesgo como atrapamientos (pinchamientos), falta de equipo de protección o cargas inestables.

La relevancia del modelo radica en su objetivo de despliegue en hardware de consumo: gracias a la cuantización de 4 bits ocupa aproximadamente 7 GB y está validado en una única GPU RTX 4070 SUPER de 12 GB mediante vLLM. La model card declara resultados de detección de atrapamiento del 88 % (44/50) sobre el conjunto de validación AI Hub 71679, con una tasa de falsos positivos del 6 % (3/50) en vídeos normales, si bien estas cifras son autoinformadas y no verificadas.

El modelo está etiquetado con idioma coreano y licencia Apache 2.0. Su ámbito es muy específico (seguridad industrial en vídeo), por lo que no compite como modelo de propósito general sino como componente vertical dentro de un pipeline de videovigilancia con análisis por muestreo temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-language), cuantizado GPTQ |
| Parametros totales | 2.743.841.512 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16, grupo 128, calibración de 256 filas; vision encoder y lm_head en BF16; KV cache en fp8 recomendado |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto. Sobre esa base se aplicó un ajuste fino LoRA (versión v7) y se destiló el comportamiento de Qwen3-VL-32B como profesor, generando respuestas objetivo en formato JSON estructurado. Posteriormente se fusionaron los adaptadores y se cuantizó a GPTQ W4A16 con grupo de 128 y 256 filas de calibración a partir de fotografías de campo de resolución igual o inferior a 960x540. El codificador visual y la cabeza de lenguaje (lm_head) se mantienen en BF16 para preservar la calidad de la representación visual.

La evolución por versiones documentada en la model card muestra un entrenamiento iterativo con datos propios: imágenes de campo, fotos públicas de carretillas y construcción, escenas de recreación de atrapamientos y caídas, seis categorías de equipo de protección (chaleco, casco, guantes, manos desnudas) y frases de reglas de seguridad del sitio. La versión v7 añade específicamente escenas de atrapamiento de pie procedentes de AI Hub 71679, elevando la detección de 25/200 a 154/200 en ese conjunto. No se documentan detalles sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto e imagen-a-texto con salida estructurada en JSON sobre posiciones y factores de riesgo.
- Detección de personas (trabajadores) y objetos industriales: carretillas elevadoras, cargas, equipos y vehículos.
- Detección de atrapamientos (pinchamientos) en secuencias de vídeo mediante muestreo de fotogramas y reglas temporales (dos escenas en 4,5 segundos o una escena con postura compatible).
- Detección de caídas y de equipo de protección personal (chaleco, casco, guantes, manos desnudas).
- Análisis de postura corporal (persona agachada con manos fijas, forcejeo) como señal complementaria.
- Procesamiento de vídeo mediante extracción de un fotograma por segundo y consulta selectiva al modelo.
- Capacidad multilingüe limitada al coreano según la etiqueta de idioma del repo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking, audio o visión extendida más allá de lo descrito: no disponible.

## Casos de uso

- Videovigilancia de seguridad industrial en fábrica: el modelo analiza fotogramas muestreados de cámaras CCTV y devuelve JSON con la posición de trabajadores y la presencia de atrapamientos, integrándose en un pipeline que decide cuándo escalar una alerta.
- Detección de atrapamientos en líneas de producción: con análisis cada 5 segundos y reglas temporales de 4,5 segundos, el modelo alcanza el 88 % de detección en el conjunto de validación declarado, adecuado para alertas tempranas en puestos de riesgo.
- Control de equipo de protección personal: verifica chaleco, casco y guantes en cada escena, con resultados declarados de 46/46 en chaleco y casco tras la versión v4, útil para auditoría de cumplimiento.
- Detección de caídas de trabajadores: la versión v3 reporta 6/6 en escenas de caída, lo que permite activar protocolos de emergencia automáticos.
- Inventario y localización de activos en planta: el modelo identifica carretillas, cargas y vehículos, lo que sirve para monitorizar flujos logísticos y detectar cargas inestables.
- Despliegue en edge con GPU de consumo: al ocupar unos 7 GB y funcionar en una RTX 4070 SUPER de 12 GB con vLLM, es viable en servidores locales de planta sin depender de la nube, reduciendo latencia y coste de ancho de banda.
- Análisis retrospectivo de incidentes: procesar grabaciones históricas para etiquetar automáticamente segmentos de riesgo y generar informes de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). El conjunto de validación AI Hub 71679 contiene 50 vídeos con atrapamiento y 50 vídeos normales.

| Prueba | Equipo | Configuración | Resultado |
|---|---|---|---|
| Detección de atrapamiento (AI Hub 71679) | RTX 4070 SUPER | intervalo 5 s, sin repetición | 44/50 (88 %), recall 0,88 |
| Falsos positivos en vídeos normales | RTX 4070 SUPER | intervalo 5 s | 3/50 (6 %), FPR 0,06 |
| Detección de atrapamiento (AI Hub 71679) | H200 | intervalo 5 s, sin repetición | 43/50 (86 %), recall 0,86 |
| Falsos positivos en vídeos normales | H200 | intervalo 5 s | 3/50 (6 %) |
| Detección de segmentos de atrapamiento (cámara A) | RTX 4070 SUPER | 3 segmentos, 2 vídeos normales | 2/3 (66,7 %), 0 falsos positivos |
| Falsos positivos en 73 fotogramas normales | — | una foto por escena | 4/73 (5,5 %) |
| Detección de trabajadores | — | 29 fotos de campo | recall 0,95 |
| Comparación de cuantización GPTQ vs FP8 (v7) | — | 73 escenas normales | GPTQ 4/73 (5,5 %) frente a FP8 20/73 (27,4 %) |
| Comparación de cuantización GPTQ vs FP8 (v7, repetición 6 de 4) | — | AI Hub 50 vídeos | GPTQ 38/50 frente a FP8 31/50 |
| Tiempo de proceso / duración de vídeo | — | escena con pocas personas | 0,85 (tiempo real) |
| Tiempo de proceso / duración de vídeo | — | cámara A con mucha gente | 1,54–1,79 |

No se han publicado resultados en benchmarks estándar (MMMU, MMLU, HumanEval, GSM8K) en la información disponible; el autor indica explícitamente que no midió benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB de pesos en GPTQ W4A16, más KV cache en fp8; el modelo está validado en una RTX 4070 SUPER de 12 GB.
- GPU recomendadas: RTX 4070 SUPER (12 GB) como mínimo validado; H200 para comparativas de rendimiento; cualquier GPU con al menos 12 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4070 SUPER, RTX 4070 Ti, RTX 4080, RTX 4090 y equivalentes con 12 GB o más.
- Opciones de despliegue: vLLM 0.30 (probado en Windows con Docker Desktop); el formato compressed-tensors es leído directamente por vLLM. Otros motores no están documentados.
- Latencia y throughput: el autor reporta una relación tiempo de proceso / duración de vídeo de 0,85 en escenas con pocas personas y de 1,54–1,79 en escenas con mucha gente; el análisis se realiza muestreando un fotograma por segundo y consultando solo una parte de ellos al modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| safety-vl-8b-v7-gptq-w4a16 (este) | 2,74 B (cuantizado) sobre base 8 B | no disponible | Detección de riesgos industriales en vídeo, salida JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8 B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Qwen3-VL-32B (profesor de destilación) | 32 B | no disponible | VLM generalista de mayor tamaño | no disponible | Hugging Face |
| Versión FP8 de este modelo (v7 FP8) | 8 B (FP8) | no disponible | Misma tarea, cuantización de 8 bits | Apache 2.0 | Referenciada en la model card |

La comparativa con modelos de la misma categoría (detección de riesgos industriales) no está disponible; no se identifican alternativas públicas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Resultados autoinformados y marcados como no verificados en el model-index; no han pasado por una evaluación independiente.
- El modelo está entrenado y etiquetado únicamente para coreano; su rendimiento en castellano u otros idiomas no está documentado.
- Especialización estrecha: su uso fuera de la detección de riesgos industriales en vídeo no está validado y probablemente degrade la calidad.
- Riesgo de alucinación en la generación de JSON y en la identificación de objetos no presentes; el autor documenta falsos positivos en versiones anteriores (por ejemplo, 11 vehículos inexistentes detectados por el modelo base).
- Dependencia del pipeline externo: la detección de atrapamientos combina el modelo con reglas temporales y de postura externas; el rendimiento aislado del modelo es menor.
- La cuantización GPTQ reduce el tamaño pero introduce diferencias frente al BF16 original; el autor no midió la versión BF16 de v7.
- El análisis por muestreo (un fotograma por segundo, consultas selectivas) puede perder eventos breves entre fotogramas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct debe cumplir su propia licencia.
- Requiere vLLM 0.30 o compatible con compressed-tensors; otros motores de inferencia no están validados.
- El repositorio tiene muy poca tracción (78 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la comunidad de usuarios y el soporte son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/Emfocus/safety-vl-8b-v7-gptq-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo profesor de destilación: https://huggingface.co/Qwen/Qwen3-VL-32B
- Conjunto de datos AI Hub 71679: no disponible como enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
