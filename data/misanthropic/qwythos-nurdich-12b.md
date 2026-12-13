# MisAnthropic/qwythos-nurdich-12b

## Resumen

qwythos-nurdich-12b es un modelo de lenguaje multimodal de 12.870 millones de parámetros (12,87B) creado por MisAnthropic mediante un *frankenmerge* de tipo passthrough con mergekit. No se trata de un modelo entrenado desde cero, sino de una fusión por replicación y apilamiento de capas que combina dos modelos base de 9B de la familia Qwen3.5: empero-ai/Qwythos-9B-Claude-Mythos-5-1M y nurdich/Qwen3.8-9B-Distill-uncensored-heretic. El resultado expande el backbone de texto de 32 a 48 capas, manteniendo la arquitectura híbrida de atención de Qwen3.5.

El modelo resuelve un problema concreto: obtener un checkpoint de mayor profundidad efectiva sin necesidad de un entrenamiento completo, partiendo de dos modelos ya ajustados. Su ventana de contexto configurada es de 262.144 tokens (256K), con rope_type por defecto, y conserva el codificador visual de Qwen3.5, por lo que admite entrada image-text-to-text además de generación de texto.

Es relevante ahora como punto de partida para *fine-tuning* o preentrenamiento continuado: el autor lo presenta explícitamente como un candidato para convertir las capas replicadas en un modelo de 12B plenamente adaptado. No se han publicado benchmarks formales, y el propio autor advierte de posibles repeticiones o mezcla de estilos en inferencia directa al no haberse aplicado entrenamiento posterior a la fusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (híbrida linear_attention + full_attention, full_attention_interval: 4) |
| Parámetros totales | 12.869.594.608 (12,87B) en BF16 multimodal |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), rope_type default |
| Tipos de cuantización | GGUF Q4_K_M (precuantizado), GGUF BF16; otras no disponibles |
| Idiomas soportados | en, multilingual |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers), GGUF |
| Hidden size | 4096 |
| Capas ocultas | 48 (expandido desde 32) |
| Desglose de parámetros | LM 11,40B; lm_head 1,02B; vision encoder 0,46B |
| Parámetros GGUF text-only | 12.413.584.128 (~12,41B) |
| Tamaño repo | 25,8 GB |
| Tamaño GGUF Q4_K_M | ~7,27 GiB (5,0279 BPW) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer híbrido que intercala atención lineal y atención completa con un intervalo de full_attention de 4 (patrón 3x linear_attention + 1x full_attention). El modelo no se ha entrenado: se ha construido con mergekit usando merge_method passthrough (replicación y apilamiento de capas, layer replication) a partir de dos modelos base de 9B, sin entrenamiento posterior a la fusión.

El layout de capas es el siguiente: el bloque 1 toma las capas [0, 16] (16 capas) de empero-ai/Qwythos-9B-Claude-Mythos-5-1M para entrada y razonamiento inicial; el bloque 2 toma las capas [8, 24] (16 capas) de nurdich/Qwen3.8-9B-Distill-uncensored-heretic como capas medias replicadas; y el bloque 3 toma las capas [16, 32] (16 capas) del mismo modelo para salida y generación final. La configuración base (módulo default, embeddings, lm_head, norms y codificador visual) proviene íntegramente de nurdich/Qwen3.8-9B-Distill-uncensored-heretic, de ahí que la ventana configurada sea de 256K con rope_type default. Todos los límites de corte son múltiplos de 4 para preservar la estructura nativa de bloques de atención de Qwen3.5.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal image-text-to-text gracias al codificador visual heredado de Qwen3.5 (0,46B de parámetros).
- Ventana de contexto larga de 256K tokens, adecuada para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües (en y multilingual).
- Uso como agente: el autor indica que superó su comprobación de cordura agentica, aunque no detalla la metodología.
- Compatible con endpoints (tag endpoints_compatible).
- Exportación text-only a GGUF para despliegue ligero.
- Punto de partida para fine-tuning y preentrenamiento continuado (depth upscaling).

## Casos de uso

- Fine-tuning específico de dominio: al ser un checkpoint sin entrenamiento posterior, sirve como base para ajustar las capas replicadas a una tarea concreta (legal, médico, código) y convertir el frankenmerge en un 12B plenamente adaptado.
- Preentrenamiento continuado para depth upscaling: el autor lo señala explícitamente como candidato para entrenar las 16 capas replicadas del bloque 2 y consolidar la profundidad extra.
- Procesamiento de documentos largos: con 256K tokens de contexto puede ingerir contratos, informes o bases de código completas en una sola pasada sin trocear.
- Experimentación en investigación sobre merges: útil para estudiar el efecto de la replicación de capas en coherencia, repetición y mezcla de estilos frente a modelos base de 9B.
- Asistente conversacional autoalojado: desplegable con llama.cpp en formato GGUF Q4_K_M (~7,27 GiB), cabe en GPU de consumo para prototipos y demos.
- Tareas image-text-to-text: clasificación o descripción de imágenes combinada con razonamiento textual, usando el proyector visual original de Qwen3.5-9B.
- Evaluación comparativa de arquitecturas híbridas: base para medir perplejidad y comportamiento de atención lineal frente a atención completa en modelos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que ambos modelos superaron una comprobación de cordura agentica y que la conversión a GGUF (BF16 y Q4_K_M) se verificó en llama-cli con carga limpia, cero discrepancias de tensores y generación de tokens coherente. No hay datos de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 25,8 GB de pesos, por lo que se necesitan GPUs de 32 GB o más (A100 40GB, H100, RTX A6000) para carga completa.
- VRAM estimada en GGUF Q4_K_M: ~7,27 GiB de pesos; cabe en GPUs de consumo de 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4090) con margen para contexto.
- GPU recomendadas: A100/H100 para BF16 y contexto largo; RTX 4090 o RTX 3090 para cuantización Q4_K_M con contexto extendido.
- Despliegue: llama.cpp (verificado por el autor), Ollama y otros runners compatibles con GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| qwythos-nurdich-12b | 12,87B | 256K | Frankenmerge passthrough | no disponible | 48 capas, multimodal |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | ~9B | no disponible | Base Qwen3.5 | no disponible | Fuente del bloque 1 |
| nurdich/Qwen3.8-9B-Distill-uncensored-heretic | ~9B | 256K (config base) | Base Qwen3.5 | no disponible | Fuente de bloques 2 y 3 y config base |
| nurdich-qwythos-12b | ~12B | 1M (yarn) | Frankenmerge passthrough | no disponible | Permutación alternativa con rope scaling yarn |

La comparación directa con modelos entrenados de 12B no está disponible por ausencia de benchmarks publicados. Los tres modelos citados comparten arquitectura Qwen3.5 y sirven como referencia de linaje, no de rendimiento.

## Limitaciones y advertencias

- Al no haber entrenamiento posterior a la fusión, pueden aparecer repeticiones y mezcla de estilos en inferencia directa, según advierte el propio autor.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de fidelidad ni de perplejidad.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; hay que verificar las licencias de los modelos base antes de producción.
- El modelo hereda las características del base nurdich/Qwen3.8-9B-Distill-uncensored-heretic, etiquetado como uncensored y heretic, lo que puede implicar menores salvaguardas de contenido.
- Idiomas declarados en y multilingual, sin lista detallada ni evaluación por idioma; el rendimiento en castellano no está verificado.
- La ventana de 256K es la configuración declarada, pero no hay pruebas publicadas de recuperación efectiva a esa longitud.
- El codificador visual proviene del proyector de Qwen3.5-9B original; la compatibilidad con el merge está indicada por el autor, no evaluada de forma independiente.
- Solo 11 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MisAnthropic/qwythos-nurdich-12b
- GGUF y proyector visual: https://huggingface.co/MisAnthropic/qwen3.5-12b-frankenmerge-gguf
- Modelo base 1: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo base 2: https://huggingface.co/nurdich/Qwen3.8-9B-Distill-uncensored-heretic
