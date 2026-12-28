# mseo3/qwen35-9b-base-nemoterm-sft-s8000

## Resumen

qwen35-9b-base-nemoterm-sft-s8000 es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mseo3 en Hugging Face. Se trata del paso 8000 de un entrenamiento planificado de 10 épocas sobre el corpus nvidia/Nemotron-Terminal-Corpus (licencia CC-BY-4.0), orientado a tareas de terminal, y construido a partir del conjunto de datos mseo3/nemotron-terminal-sft-qwen35-le64k con 365.856 filas multiturno y 6,45 mil millones de tokens, con longitud máxima de 65.536 tokens.

El modelo cuenta con 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 18,8 GB. La arquitectura subyacente es qwen3_5, que según los metadatos del modelo incluye 24 capas Gated DeltaNet con tensores almacenados en F32 (linear_attn.A_log y linear_attn.norm.weight). La licencia es Apache 2.0.

Su relevancia radica en que demuestra un flujo de entrenamiento reproducible y documentado en detalle (framework verl, FSDP, FlashAttention, Liger) sobre un corpus específico de terminal, con el razonamiento preservado en cada turno del asistente mediante etiquetas think. No obstante, al ser un checkpoint intermedio (paso 8000 de 28.580 planificados) con 0 descargas y 0 likes, debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer con 24 capas Gated DeltaNet y atención lineal) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, con 48 tensores en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, con 48 tensores en F32) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B-Base (commit @68c46c4b), con un overlay de tokenizer y plantilla de chat denominado mseo3/qwen35-9b-base-opd-overlay (@76383896). La configuración heredada incluye 24 capas Gated DeltaNet cuyo estado se almacena parcialmente en F32 (linear_attn.A_log y linear_attn.norm.weight), lo que sugiere un mecanismo de atención híbrido con estado recurrente. La cabeza MTP (Multi-Token Prediction) no está incluida: text_config.mtp_num_hidden_layers = 0. El config no fija attn_implementation.

El entrenamiento es un SFT completo sobre nvidia/Nemotron-Terminal-Corpus (CC-BY-4.0), materializado como mseo3/nemotron-terminal-sft-qwen35-le64k (@ac877ee2) con 365.856 filas multiturno, 6,45B tokens y secuencias de hasta 65.536 tokens, conservando las etiquetas think en cada turno del asistente (tokenizer sfttok-preserve). La receta emplea verl sft_trainer_ray (mopdRL nemoterm-q35 @cb5ee536): 10 épocas equivalentes a 28.580 pasos planificados, batch 128, learning rate 2e-5 con decaimiento coseno (ratio mínimo 0,1), warmup 100, weight decay 0,01, gradient clipping 1,0, longitud máxima 65.536 y dynamic batch de 65.536 tokens por GPU con gradient checkpointing. Los pasos 1-5000 se ejecutaron en 4x H200 (FSDP, DP4) con Liger RMSNorm/SwiGLU, FlashAttention-3 y cross-entropy fusionada de verl (tritón); desde el paso 5001 se reanudó en 4x B200 (FSDP, DP4) con FlashAttention-2, Liger RMSNorm/SwiGLU y cross-entropy estándar, conservando optimizador, scheduler y orden de datos.

Los pesos se fusionaron de los shards FP32 de FSDP a bf16, salvo los 48 tensores que el modelo base también guarda en F32. El checkpoint corresponde al paso 8000, por lo que el entrenamiento no está completado.

## Capacidades

- Generación de texto multiturno con razonamiento intermedio preservado mediante etiquetas think en cada turno del asistente.
- Especialización en tareas de terminal y línea de comandos, derivada del corpus Nemotron-Terminal-Corpus.
- Manejo de contextos largos de hasta 65.536 tokens, adecuado para sesiones extensas de terminal o trazas de comandos.
- Razonamiento de múltiples pasos (multi-step reasoning) dentro de un mismo turno, gracias a las trazas de pensamiento conservadas en el entrenamiento.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Soporte de tool calling / function calling: no disponible (no se documenta explícitamente).
- Soporte de agentes: no disponible (no se documenta explícitamente).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia interactiva en terminal: el modelo puede resolver secuencias de comandos de shell de varios pasos con hasta 65.536 tokens de contexto, manteniendo el razonamiento entre turnos gracias a las etiquetas think preservadas en el SFT.
- Generación de scripts de automatización: útil para producir scripts bash, herramientas de administración de sistemas y pipelines de CI/CD a partir de descripciones en lenguaje natural, dado el entrenamiento sobre el corpus de terminal.
- Depuración de errores de línea de comandos: puede analizar salidas de error extensas y proponer correcciones iterativas dentro de una misma sesión conversacional.
- Agente de operaciones de sistema: en entornos donde se requiera razonamiento encadenado sobre comandos y salidas, el modelo puede servir de núcleo para bucles de ejecución y verificación.
- Investigación en SFT sobre dominios específicos: como checkpoint documentado de la receta verl, sirve de referencia reproducible para estudiar el efecto de pasos intermedios (8000 de 28.580) en el rendimiento.
- Evaluación de razonamiento en tareas de terminal: útil para medir cómo afecta la preservación de etiquetas think al comportamiento en entornos de consola.
- Fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede usarse como punto de partida para ajustes adicionales o destilaciones sobre dominios relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB de pesos más overhead de activaciones y KV cache, lo que exige GPUs con 24 GB o más para secuencias cortas, y más memoria para contextos cercanos a 65.536 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, B200; para despliegue con contextos largos conviene al menos 40 GB.
- Compatibilidad con GPU consumer: el modelo en bf16 no cabe completo en una RTX 4090 de 24 GB con contexto largo; en cuantización de 8 bits o inferior (no disponible en el repo, pero generable con llama.cpp o similar) podría caber en GPUs de 16-24 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles a priori con safetensors y arquitecturas Qwen; conviene verificar el soporte de las capas Gated DeltaNet y del tokenizer overlay. No se documenta ningún despliegue concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-9b-base-nemoterm-sft-s8000 | 9.409.813.744 | 65.536 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B-Base | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-Coder-7B | ~7B | 32.768 | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite | ~16B MoE | 128.000 | no disponible | Hugging Face |

Nota: los datos de los modelos comparativos proceden de conocimiento general y no de la documentación proporcionada; úsalos con cautela.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 8000 de 28.580 pasos planificados), por lo que puede presentar un comportamiento inconsistente respecto al modelo final.
- No se han publicado benchmarks, por lo que se desconoce su rendimiento frente al modelo base o a alternativas.
- No se declaran idiomas soportados; la cobertura multilingüe no está garantizada.
- No se documentan capacidades de tool calling ni de agentes; integrarlo en flujos agenticos requeriría validación previa.
- El corpus de entrenamiento es específico de terminal (Nemotron-Terminal-Corpus), lo que puede sesgar el modelo hacia ese dominio y degradar tareas generales.
- El tokenizer overlay y la plantilla de chat asociados deben usarse conjuntamente; su omisión puede degradar la calidad de las respuestas.
- La cabeza MTP está desactivada (mtp_num_hidden_layers = 0), y el config no especifica attn_implementation, por lo que el rendimiento de atención puede variar entre backends.
- Riesgo de alucinación no evaluado; no hay información sobre mitigaciones.
- Aunque la licencia Apache 2.0 permite uso comercial, los datos de entrenamiento (CC-BY-4.0) pueden imponer atribución adicional; conviene revisar la licencia del corpus antes de producción.
- Con 0 descargas y 0 likes, el modelo carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/qwen35-9b-base-nemoterm-sft-s8000
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Overlay de tokenizer: https://huggingface.co/mseo3/qwen35-9b-base-opd-overlay
- Corpus de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Conjunto SFT intermedio: https://huggingface.co/datasets/mseo3/nemotron-terminal-sft-qwen35-le64k
- Repositorio verl: https://github.com/volcengine/verl
