# aikexue170/rewrite2-4b-nvfp4

## Resumen

Rewrite2 4B NVFP4 es una cuantización de 4 bits (formato NVFP4 W4A4, generada con ModelOpt) del modelo Rewrite2 4B, un ajuste fino de tipo LoRA sobre Qwen/Qwen3.5-4B orientado exclusivamente a la reescritura de texto en chino. El autor original del ajuste es beileng; el repositorio aikexue170/rewrite2-4b-nvfp4 es una redistribución de la variante NVFP4. El modelo está entrenado sobre un conjunto de 25.647 ejemplos de datos de reescritura pura (V12.5) con LoRA de rango 32 y alpha 64.

Su propósito es comprimir y reescribir fragmentos narrativos (novela) sin ampliarlos: la salida ocupa aproximadamente entre 0,6 y 0,9 veces la longitud del texto original y se genera en modo sin razonamiento (etiquetas think vacías), por lo que produce directamente el texto final. Es un modelo de archivo histórico, con una recomendación explícita del autor de migrar a la familia rewrite4-flash para nuevos desarrollos.

La relevancia práctica reside en su reducido tamaño: un único archivo de 3,70 GiB y unos 3,92 GiB de VRAM en inferencia, pensado para GPUs Blackwell con soporte de FP4 nativo (por ejemplo, serie RTX 50). No obstante, su alcance es muy restringido (solo chino, solo reescritura, sin tool calling ni agentes) y su uso en producción debería limitarse a tareas de reescritura acotadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B), cuantizado NVFP4 W4A4 con ModelOpt |
| Parámetros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (según el comando de despliegue del autor; no se especifica el máximo nativo del modelo base) |
| Tipos de cuantización | NVFP4 W4A4 (4 bits pesos y activaciones); el autor publica además BF16, FP8 W8A8 y GGUF Q8_0/Q4_K_M |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes GGUF disponibles en otro repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros, y se ajusta mediante LoRA con rango 32 y alpha 64 sobre 25.647 ejemplos de un conjunto de datos de reescritura pura denominado V12.5. El ajuste es específico de tarea: no se documentan fases de RLHF, DPO ni entrenamiento multilingüe, y el propio autor indica que el modelo solo realiza reescritura y no ampliación.

La variante NVFP4 aplica cuantización de punto flotante de 4 bits con ModelOpt, con pesos y activaciones en 4 bits (W4A4) y escalado por bloque. El resultado es un único archivo safetensors de 3,70 GiB, frente a los 8,45 GiB de la versión BF16 o los 5,15 GiB de la FP8. El autor advierte que está orientada a GPUs Blackwell y que, si la cuantización no se detecta automáticamente, debe indicarse `--quantization modelopt_fp4` en vLLM.

El entrenamiento utilizó únicamente mensajes de rol user con una plantilla fija de etiquetas think vacías, de modo que el modelo emite texto sin fase de razonamiento. La instrucción de reescritura se aporta desde un archivo externo (INSTRUCTION_rewrite.txt) concatenado con el texto original.

## Capacidades

- Reescritura de texto narrativo en chino: reformula fragmentos de novela manteniendo el contenido y reduciendo la longitud a entre 0,6 y 0,9 veces el original.
- Generación de texto conversacional en formato de un solo turno de usuario (pipeline text-generation).
- Salida directa sin razonamiento: no requiere activar modo think ni produce cadena de pensamiento.
- Procesamiento multimodal declarado en los tags del repositorio (image-text-to-text), aunque la model card no documenta casos de uso de visión.
- No soporta ampliación de texto (expansión), tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de audio ni de visión documentadas en la model card.

## Casos de uso

- Reescritura de capítulos de novela en chino: el modelo recibe la instrucción de reescritura más un fragmento de 500 a 1.200 caracteres y devuelve una versión condensada; es adecuado por su entrenamiento específico en 25.647 ejemplos de reescritura narrativa.
- Edición y limpieza de manuscritos: reducir la verbosidad de pasajes manteniendo la trama, con salida de 0,6 a 0,9 veces la longitud original; útil en flujos editoriales de prepublicación.
- Generación de variantes estilísticas de un mismo fragmento: con temperatura 0,7 y top_p 0,9 se obtienen reformulaciones alternativas para comparar estilos en un proceso de curación editorial.
- Prototipado de pipelines de reescritura en local: al ocupar unos 3,92 GiB de VRAM, permite iterar en una GPU Blackwell de gama consumer sin depender de servicios en la nube.
- Investigación sobre cuantización FP4: sirve como referencia para evaluar la pérdida de calidad de NVFP4 W4A4 frente a BF16 y FP8 en una tarea concreta de generación de texto.
- Servicio interno de reescritura vía API compatible con OpenAI: el ejemplo de la model card muestra un despliegue con vLLM en el puerto 8000 y consumo mediante el cliente OpenAI, adecuado para integraciones ligeras de un solo turno.
- Archivado y reproducción de experimentos: al ser un modelo histórico con versiones BF16, FP8, NVFP4 y GGUF publicadas, permite reproducir comparativas de cuantización sobre el mismo ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,92 GiB según el autor (archivo de pesos de 3,70 GiB).
- GPU recomendadas: GPUs Blackwell con soporte de FP4 nativo (por ejemplo, serie RTX 50); el autor indica que la variante está orientada a Blackwell y requiere `--quantization modelopt_fp4` si no se detecta automáticamente.
- Cabe en GPU consumer: sí, en GPUs Blackwell de gama consumer; en arquitecturas anteriores la cuantización NVFP4 puede no ser compatible y habría que usar las variantes FP8 (5,15 GiB) o GGUF Q4_K_M (2,71 GB).
- Opciones de despliegue: vLLM (comando de ejemplo con `--trust-remote-code`, `--max-model-len 4096` y `--gpu-memory-utilization 0.40`), transformers; para las variantes GGUF, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewrite2 4B NVFP4 (este) | 4B | 4096 (según despliegue) | Reescritura en chino | Apache 2.0 | Hugging Face (aikexue170 y beileng) |
| Rewrite2 4B BF16 / FP8 / GGUF | 4B | No disponible | Reescritura en chino | Apache 2.0 | Hugging Face (beileng) |
| rewrite4-flash (checkpoint intermedio) | No disponible | No disponible | Reescritura en chino | No disponible | Hugging Face (colección beileng) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Generación de texto general | No disponible | Hugging Face |

Los datos de rendimiento comparativo entre estas variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de archivo histórico: el propio autor recomienda usar rewrite4-flash en su lugar si el hardware lo permite.
- Solo reescritura: no admite ampliación de texto ni otras tareas generativas; usarlo fuera de ese dominio producirá resultados degradados.
- Solo chino: no hay entrenamiento ni evaluación documentada en otros idiomas.
- Riesgo de repetición: el autor exige activar repetition_penalty (1,08) y limitar max_tokens a 1200-1600 para evitar bucles de repetición.
- Longitud de entrada acotada: se recomiendan fragmentos de 500 a 1.200 caracteres chinos; por encima de 1.500 deben dividirse en segmentos.
- Contexto limitado a 4096 tokens en el despliegue de ejemplo, lo que restringe conversaciones largas o documentos extensos.
- Compatibilidad de hardware restringida: NVFP4 W4A4 está pensado para Blackwell; en otras GPUs puede no funcionar o requerir las variantes FP8/GGUF.
- Sin datos de benchmarks ni evaluaciones de sesgo o alucinación publicados.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe explícitamente usos ilegales o indebidos.
- Recuento de parámetros sin verificar y solo 64 descargas en el repositorio redistribuido, lo que indica escasa validación comunitaria.

## Enlaces

- Repositorio Hugging Face (redistribución NVFP4): https://huggingface.co/aikexue170/rewrite2-4b-nvfp4
- Repositorio original NVFP4: https://huggingface.co/beileng/rewrite2-4b-nvfp4
- Variante BF16: https://huggingface.co/beileng/rewrite2-4b-bf16
- Variante FP8 W8A8: https://huggingface.co/beileng/rewrite2-4b-fp8
- Variante GGUF: https://huggingface.co/beileng/rewrite2-4b-gguf
- Colección Rewrite2: https://huggingface.co/collections/beileng/rewrite2-6addc8ba5cf87498190c1ed5
- Colección rewrite4-flash (recomendada por el autor): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
