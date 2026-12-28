# aikexue170/rewrite3-4b-shorter-nvfp4

## Resumen

rewrite3-exp-4B es un modelo de reescritura de texto en chino desarrollado por el usuario aikexue170, basado en el modelo Qwen3.5-4B. Su tarea principal es "humanizar" textos generados por IA (AIGC) en el contexto de novelas web en chino: recibe un texto original con marcas de puntuación por frase (scores de "jevnovel") y produce una reescritura que preserva el significado original pero elimina los patrones estilísticos típicos de la escritura generada por IA, como estructuras repetitivas, explicaciones innecesarias y exceso emocional.

La versión exp (experimental) se enfoca en la "variante de acortamiento": el texto de salida es sistemáticamente más corto que el de entrada (ratio entre 0,4 y 1,0, mediana en 0,7). La innovación principal es la inclusión de cadena de pensamiento (CoT) entrenada: el modelo primero analiza cada frase y luego reescribe el texto completo. El modelo usa LoRA SFT sobre Qwen3.5-4B, seguido de fusión de pesos, y está disponible en cuantización NVFP4 (W4A4) de ModelOpt con un MTP head en bf16 para decodificación especulativa acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con LoRA SFT fusionado y MTP head para decodificación especulativa |
| Parametros totales | 4B (nombre del modelo indica 4B; tamaño del repo 4.2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (configurado en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A4, ModelOpt, calibración AWQ); MTP head en bf16 |
| Idiomas soportados | Chino (principal); no se especifican otros idiomas |
| Licencia | No disponible explícitamente; el autor indica que los pesos siguen la licencia de la base Qwen3.5 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como base, sobre la que se aplica LoRA SFT y posterior fusión de pesos. Adicionalmente se entrena un MTP head embebido en los pesos para decodificación especulativa (teacher-forced top1 del 72,8 %, accept_proxy del 83,7 %). La cuantización es NVFP4 W4A4 de ModelOpt con calibración AWQ, orientada a minimizar el uso de VRAM dentro de la familia de 4B.

El entrenamiento se realizó sobre 20 000 textos originales de novelas web chinas de calidad, que se "degradaron" a textos AIGC mediante el modelo deepseek v4.1 flash 1017, cubriendo más de 100 patologías estilísticas documentadas (estructuras repetitivas, ritmo, tono, imágenes, transiciones). Un modelo profesor jevnovel3 27B asignó puntuaciones por frase sobre los textos degradados; gemini 4 argon construyó cadenas de análisis (CoT) que conectan el texto degradado, el tipo específico de patología, la puntuación jevnovel y el texto correcto. El modelo aprende así tanto los patrones a eliminar como a interpretar las puntuaciones jevnovel para decidir el grado de reescritura.

## Capacidades

- Reescritura de texto en chino orientada a eliminar patrones de AIGC (八股) manteniendo el significado original.
- Cadena de pensamiento (CoT) entrenada: el modelo genera primero un análisis (etiquetas think) y después la reescritura.
- Modo de acortamiento: compresión del texto a un ratio de 0,4–1,0 respecto al original (mediana 0,7).
- Capacidades multilingües: no disponible más allá del chino.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el CoT interno sí es multi-paso).
- Decodificación especulativa con MTP head embebido.
- Acepta entradas con puntuaciones jevnovel por frase en formato 【0.04】 o 【NA】.
- Sistema de prompt específico suministrado en `INSTRUCTION.txt`.

## Casos de uso

- **Reescritura de novelas web generadas por IA**: el modelo puede procesar directamente textos de miles de caracteres sin segmentación previa (gracias a la generalización del CoT en longitud), presumiblemente con ventana de 32768 tokens, y comprimir el texto a la ratio 0,4–1,0 definida en la tarea.
- **Integración con backend de servidor de ficción**: conectado al backend `bei-leng/rewrite`, el modelo puede prestar servicio a autores en una plataforma de escritura en red, exponiendo la reescritura como API HTTP y permitiendo asistentes editor en tiempo real en la interfaz web.
- **Edición automática acoplada a SillyTavern (酒馆)**: el repositorio menciona soporte de integración "un clic" con SillyTavern, lo que facilita su uso como módulo de post-procesado en flujos de escritura interactiva.
- **Antesala de corrección humana**: el análisis CoT que precede a la reescritura se puede extraer (separado por la etiqueta `</think>`) y usar como feedback para el autor (qué frases se detectan como AIGC y por qué), reduciendo el coste de revisión.
- **Evaluación de detección de AIGC**: al requerir las puntuaciones jevnovel por frase, el modelo actúa como motor de segunda pasada frente a la detección de texto generado (jevnovel 0.8B es suficiente para la puntuación previa, lo que reduce el coste total del pipeline).
- **Producción con requisitos de latencia estrictos**: con el MTP head y decodificación especulativa (`--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`), el modelo puede servir en vLLM ≥ 0,28 con menor tiempo por token en GPU de gama baja.
- **Generación de variantes de reescritura para datos de entrenamiento**: el modelo puede usarse para construir corpus paralelos "texto AIGC → texto humanizado", útiles para entrenar clasificadores de detección o modelos de rewriting posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Se mencionan, como métricas internas del MTP head:

| Métrica | Valor |
|---|---|
| teacher-forced top-1 | 72,8 % |
| accept_proxy | 83,7 % |

## Requisitos de hardware

- **VRAM estimada**: al ser un modelo de 4B en NVFP4 (W4A4), su huella de pesos ronda los 2–2,5 GB (4,2 GB de repo completo), y con MTP head en bf16 y overhead de inferencia se puede estimar un rango aproximado de 4–8 GB de VRAM; no obstante, no hay dato oficial del autor para este punto y no debe tomarse como especificación.
- **GPU recomendadas**: no disponibles; el autor menciona "tarjetas de gama baja" como contexto de uso de speculative decoding.
- **Cabe en GPU de consumo**: previsiblemente sí (por tamaño de 4B en NVFP4), si bien no hay lista oficial de modelos validados.
- **Opciones de despliegue**: vLLM ≥ 0,28 con configuración MTP (comando de ejemplo en la model card), llama.cpp server (el autor menciona `reasoning_content` y `content` como campos separados).
- **Latencia y throughput**: no disponibles cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| aikexue170/rewrite3-4b-shorter-nvfp4 | 4B | 32768 | licencia Qwen3.5 (implícita) | Basado en Qwen3.5-4B, NVFP4, CoT entrenado, MTP head |
| beileng/rewrite2-4b | 4B | no disponible | no disponible | Generación anterior; sin CoT; peor generalización en longitud (según model card) |
| beileng/jev-novel-3-0.8b-fp8 | 0,8B | no disponible | no disponible | Puntuador por frase jevnovel, componente del pipeline |

## Limitaciones y advertencias

- **Sesgo de acortamiento**: la tarea de esta versión exp impone que la salida sea siempre más corta que la entrada (ratio 0,4–1,0). No es una limitación de truncado, sino de definición de tarea; para tareas donde se requiera preservar longitud, este modelo no es adecuado.
- **Versión experimental obsoleta**: el autor indica explícitamente que exp es un lote experimental previo a la versión formal, con mejora significativa en esta y sin actualizaciones posteriores. Se recomienda la versión formal para uso nuevo.
- **Dependencia del pipeline previo**: si se introducen 【NA】 en lugar de puntuaciones jevnovel reales, el modelo reescribe con menor agresividad; los resultados óptimos requieren puntuaciones por frase del jevnovel 0.8B.
- **Prompt del sistema obligatorio**: la model card enfatiza que debe utilizarse el prompt del sistema provisto en `INSTRUCTION.txt`; usar otro cambia el comportamiento.
- **Idiomanía**: el modelo está orientado a chino; otros idiomas no están documentados.
- **Riesgo de alucinación**: no se ha reportado; al ser reescritura condicionada a un texto previo, el riesgo se traslada a la fidelidad semántica, no evaluada con benchmarks públicos.
- **Licencia**: no se especifica de forma explícita en el repositorio; el autor remite a la licencia de Qwen3.5, cuyo uso comercial debe verificarse antes de desplegar.
- **Riesgo de seguridad**: la model card tiene como objetivo "ocultar" huellas de AIGC, lo que en determinados contextos editoriales o académicos puede considerarse uso problemático; el usuario debe evaluar su uso conforme a las políticas del servicio donde despliega.
- **CoT extenso**: la cadena de pensamiento puede ocupar 3–4 mil tokens; con `max_tokens` insuficiente se puede producir salida sin texto reescrito. Se recomienda `max_tokens=6144`.

## Enlaces

- Hugging Face: https://huggingface.co/aikexue170/rewrite3-4b-shorter-nvfp4
- Repositorio backend de referencia: https://github.com/bei-leng/rewrite
- Generación anterior rewrite2-4b: https://huggingface.co/beileng/rewrite2-4b-gguf
- Puntuador jevnovel 0.8B: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
