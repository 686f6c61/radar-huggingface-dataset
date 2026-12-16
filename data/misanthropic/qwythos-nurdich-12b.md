# MisAnthropic/qwythos-nurdich-12b

## Resumen

`qwythos-nurdich-12b` es un modelo de lenguaje multimodal de 12,87 mil millones de parámetros publicado por MisAnthropic, construido mediante un *frankenmerge* de replicación de capas (`merge_method: passthrough` en mergekit) a partir de dos modelos de 9B de la familia Qwen3.5: `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` y `nurdich/Qwen3.8-9B-Distill-uncensored-heretic`. El proceso apila y duplica bloques de capas para pasar de 32 a 48 capas en el backbone de texto, lo que eleva el total de parámetros sin necesidad de entrenamiento posterior.

El modelo conserva la arquitectura híbrida de Qwen3.5 (`linear_attention` combinada con `full_attention` cada 4 capas) y una ventana de contexto configurada de 262.144 tokens (256K) con RoPE por defecto. Hereda de sus bases la licencia Apache 2.0 y capacidades conversacionales y multilingües, además del codificador visual de 456 millones de parámetros.

Su relevancia radica en que demuestra una técnica de escalado de profundidad de bajo coste (sin *continued pre-training*) sobre modelos híbridos, y se ofrece como punto de partida para *fine-tuning* o *depth upscaling* real. No obstante, al ser un merge crudo sin entrenamiento posterior, puede presentar repeticiones o mezcla de estilos en inferencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (hibrida: linear_attention + full_attention, full_attention_interval = 4) |
| Parametros totales | 12.869.594.608 (12,87B en BF16 multimodal); 12.413.584.128 (~12,41B) en GGUF solo texto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), rope_type: default |
| Tipos de cuantizacion | Q4_K_M (GGUF pre-cuantizado, ~7,27 GiB, 5,0279 BPW); BF16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face), GGUF (llama.cpp) |

Detalle adicional: hidden size de 4096, 48 capas ocultas (expandidas desde 32). Desglose de parametros en BF16: LM (48 capas + embeddings/norms) 11.396.465.408 (~11,40B), lm_head 1.017.118.720 (~1,02B), codificador visual 456.010.480 (~0,46B). Tamano del repositorio: 25,8 GB.

## Arquitectura y entrenamiento

El modelo parte de `Qwen3_5ForConditionalGeneration`, una arquitectura hibrida que alterna bloques de atención lineal con bloques de atención completa cada cuatro capas. El merge se realizó con mergekit en modo `passthrough` (replicación y apilado de capas), sin ningún entrenamiento posterior al merge. La disposición resultante es:

- Bloque 1: capas [0, 16] de `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` (16 capas, entrada y razonamiento inicial).
- Bloque 2: capas [8, 24] de `nurdich/Qwen3.8-9B-Distill-uncensored-heretic` (16 capas, capas intermedias replicadas).
- Bloque 3: capas [16, 32] de `nurdich/Qwen3.8-9B-Distill-uncensored-heretic` (16 capas, salida y generación final).
- Base (`default` + `visual`): `nurdich/Qwen3.8-9B-Distill-uncensored-heretic` completo para embeddings, lm_head, normas y visión.

Los límites de cada corte son múltiplos de 4 (0, 16, 8, 24, 16, 32) para preservar la estructura nativa de bloques 3x linear_attention + 1x full_attention de Qwen3.5. No se aplicó RLHF, DPO ni preentrenamiento continuado tras el merge; el autor indica que el modelo es un candidato adecuado para *fine-tuning* o *continued pre-training* si se desea convertir las capas replicadas en un modelo *depth-upscaled* plenamente adaptado.

## Capacidades

- Generación de texto conversacional y razonamiento en inglés y multilingüe.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador visual heredado de 456M de parámetros.
- Ventana de contexto de 256K tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Capacidad de actuar como agente: el autor reporta que el modelo superó su comprobación de cordura agéntica (agentic sanity check), aunque no detalla el conjunto de pruebas.
- Compatible con endpoints y con la librería transformers.
- Exportación a GGUF verificada en `llama-cli` (carga limpia, sin discrepancias de tensores, generación coherente).
- Soporte de plantilla de chat (`chat_template.jinja` disponible en el repo GGUF).

## Casos de uso

- Atención al cliente automatizada: con 256K tokens de contexto puede mantener conversaciones multi-turno muy largas y consultar historiales completos sin truncar, manteniendo coherencia en hilos extensos.
- Procesamiento de documentos largos con imagen: al ser multimodal, permite extraer y razonar sobre texto de capturas, escaneos o diagramas junto a documentos extensos en una misma ventana de contexto.
- Punto de partida para *depth upscaling*: equipos que quieran entrenar un modelo de 12B con backbone de 48 capas pueden usar este checkpoint como inicialización y aplicar *continued pre-training* para corregir las repeticiones típicas de un merge crudo.
- Generación de código y asistencia técnica en inglés: el backbone Qwen3.5 y el ajuste conversacional de las bases permiten usarlo como asistente de programación en pipelines internos, aunque requiere validación por la falta de benchmarks.
- Despliegue en local con cuantización Q4_K_M (~7,27 GiB): cabe en GPUs de consumo con 8-12 GB de VRAM, útil para prototipos, demos y entornos con requisitos de privacidad.
- Investigación sobre merges y replicación de capas: sirve como caso de estudio reproducible de `passthrough` en arquitecturas híbridas de atención lineal, con layout de capas documentado.
- Evaluación comparativa de modelos híbridos: al conservar la estructura 3:1 de atención, es útil para estudiar cómo la profundidad adicional afecta a la perplejidad y a la calidad de generación frente a los modelos base de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta comprobaciones de cordura: superación de una prueba agéntica propia y verificación de carga y generación coherente en `llama-cli` tras la conversión a GGUF (BF16 y Q4_K_M). No hay datos de MMLU, HumanEval, GSM8K ni mediciones de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 25-26 GB de pesos más overhead de contexto KV; se recomienda GPU con 40-80 GB para contexto largo.
- VRAM estimada con GGUF Q4_K_M (~7,27 GiB): alrededor de 8-10 GB incluyendo overhead, viable en GPUs de consumo de 12 GB o superiores.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y contextos de 256K; RTX 4090 (24 GB) para BF16 con contexto moderado o Q4_K_M con contexto amplio; RTX 3090/4080 para Q4_K_M.
- Cabe en GPU de consumo en cuantización Q4_K_M (RTX 3060 12 GB en adelante, con margen ajustado).
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server) con GGUF; transformers para BF16; el repo GGUF incluye `mmproj-Qwen3.5-9B-BF16.gguf` para el proyector visual y `chat_template.jinja`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor sugiere `--temp 0.7 --repeat-penalty 1.15` en `llama-cli` para mitigar repeticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| qwythos-nurdich-12b | 12,87B (BF16) / 12,41B (GGUF) | 256K | Merge passthrough, hibrido multimodal | Apache 2.0 | Sin benchmarks publicados; 48 capas |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | ~9B | No disponible | Base de la familia Qwen3.5 | No disponible | Modelo base del bloque 1 |
| nurdich/Qwen3.8-9B-Distill-uncensored-heretic | ~9B | No disponible | Base de la familia Qwen3.5 | No disponible | Base de bloques 2-3, embeddings, lm_head y vision |
| nurdich-qwythos-12b | ~12B | 1M (yarn) | Merge passthrough, hibrido multimodal | No disponible | Variante del mismo autor con contexto de 1M |

La comparativa se limita a los modelos base y a la variante hermana del mismo autor, ya que no hay datos de benchmarks ni de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Al ser un merge `passthrough` sin entrenamiento posterior, pueden aparecer repeticiones y mezcla de estilos en inferencia directa; el autor recomienda `repeat-penalty` elevado.
- No hay benchmarks formales ni mediciones de perplejidad, por lo que el rendimiento real frente a los modelos base de 9B es incierto.
- Riesgo de alucinación no cuantificado; la falta de evaluación dificulta estimar su fiabilidad en tareas sensibles.
- El contexto de 256K está configurado con RoPE por defecto; para 1M hay que usar la variante `nurdich-qwythos-12b` con escalado yarn.
- Idiomas: la model card declara inglés y multilingüe, pero no hay evaluación por idioma; el español no está verificado explícitamente.
- Licencia Apache 2.0 heredada de las bases: permite uso comercial, pero conviene revisar las condiciones de los modelos base originales por si imponen restricciones adicionales no reflejadas en la card.
- El codificador visual procede de Qwen3.5-9B y el proyector GGUF es el original; la compatibilidad visual tras el merge no está evaluada con benchmarks.
- El modelo tiene muy pocas descargas (111) y ningún like en el momento de la consulta, lo que indica escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MisAnthropic/qwythos-nurdich-12b
- Repo GGUF y proyector visual: https://huggingface.co/MisAnthropic/qwen3.5-12b-frankenmerge-gguf
- Modelo base 1: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo base 2: https://huggingface.co/nurdich/Qwen3.8-9B-Distill-uncensored-heretic
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
