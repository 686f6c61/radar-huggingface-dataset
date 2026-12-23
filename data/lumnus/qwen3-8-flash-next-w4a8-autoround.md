# Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound

## Resumen

Qwen3.8-Flash-Next-W4A8-AutoRound es un checkpoint cuantizado del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario Lumnus. Se trata de una cuantización W4A8 generada con un fork de Intel AutoRound y empaquetada en formato compressed-tensors: los expertos enrutados del MoE se almacenan en INT4, el resto de tensores cuantizados en INT8 (W8A8) con activaciones INT8 dinámicas por token, y el router, los embeddings y la torre de visión permanecen en BF16 como en el modelo base.

La relevancia de este checkpoint radica en que reduce el peso del modelo base a aproximadamente la mitad en la parte más pesada (la tabla PLE de n-gramas pasa de 102,4 GB en BF16 a 52,5 GB en INT8 con un 0,66 % de error relativo L2), lo que permite servir el modelo en GPUs con matemática INT8 e INT4 (Intel, AMD, NVIDIA Ampere en adelante). El repositorio ocupa 232,5 GB e incluye soporte de pipeline image-text-to-text, lo que indica capacidades multimodales heredadas del base.

El modelo está pensado para despliegue en producción con vLLM, concretamente con el fork Lumnus/vllm (rama l35) que añade el loader de la tabla PLE en INT8. El vLLM estándar no puede cargar esa tabla en ninguna GPU, por lo que su uso fuera del ecosistema Intel requiere portar el loader.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con torre de visión y tabla PLE de n-gramas; cuantización compressed-tensors |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | 262.144 tokens (según los presets del kit en Intel Arc Pro B70) |
| Tipos de cuantización | W4A8: INT4 en expertos enrutados, INT8 (W8A8) en el resto de tensores cuantizados, activaciones INT8 dinámicas por token; router, embeddings y torre de visión en BF16; tabla PLE en INT8 con escala float32 por fila |
| Idiomas soportados | No disponibles |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (compressed-tensors); tabla PLE en safetensors INT8 (`ple_ngram_int8_rowscale.safetensors`, 52,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo MoE con una torre de visión integrada (pipeline image-text-to-text) y una tabla PLE (n-gram embedding) de gran tamaño que actúa como memoria de n-gramas. La cuantización se realizó con un fork de Intel AutoRound de Lumnus, incorporando el redondeo de activaciones INT8 dentro del bucle de ajuste (tuning loop). El resultado se serializa en formato compressed-tensors, compatible con motores que soporten matemática INT8 e INT4.

La innovación técnica más destacable de este checkpoint es la tabla PLE en INT8: cada fila contiene sus valores int8 seguidos de una escala float32 (`x = q * scale`), lo que reduce el tamaño de 102,4 GB (BF16) a 52,5 GB con un 0,66 % de error relativo L2. El formato, el builder y el loader están documentados en el repositorio b70-flash-next y en la rama l35 de Lumnus/vllm. Existe también una etiqueta `v1` con la tabla BF16 estándar (176,6 GB) para motores que no soporten la tabla INT8. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Cuantización W4A8 con activaciones INT8 dinámicas por token, orientada a inferencia de bajo coste.
- Decodificación especulativa mediante el drafter Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8, integrado en los presets del kit.
- Memoria de n-gramas (tabla PLE) para recuperación de patrones léxicos y de contexto largo.
- Contexto de hasta 262.144 tokens en los presets de 4 tarjetas Intel Arc Pro B70.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no listados).
- Modo thinking: el autor indica que las mediciones se tomaron con thinking off, pero no detalla el mecanismo.

## Casos de uso

- Servicio de chat multimodal en producción: el modelo acepta imagen y texto y mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar documentos largos o historiales extensos sin truncar.
- Despliegue en clústeres con GPUs Intel Arc Pro B70: el kit Lumnus/b70-flash-next incluye presets de 2 y 4 tarjetas con contexto de 262.144 tokens; con 4 tarjetas se miden 294,1 tok/s en decodificación de código y 126,6 tok/s en prosa con un solo stream.
- Inferencia de alta concurrencia: con 16 streams concurrentes y prompts de 2K se alcanzan 898,4 tok/s agregados, adecuado para APIs de atención al cliente o asistentes internos con muchas sesiones simultáneas.
- Procesamiento de prompts largos: el prefill de un prompt de 32K sin caché rinde 7.529 tok/s, útil para análisis de documentos, resúmenes de contratos o extracción de información sobre entradas extensas.
- Evaluación de calidad en tareas de conocimiento: MMLU (subconjunto de 300 preguntas) 0,913 y TruthfulQA MC1 (200 preguntas) 0,890, lo que lo hace apto para asistentes de conocimiento general con verificación de veracidad.
- Generación de código asistida con decodificación especulativa: el drafter DFlash2-INT8 acelera la decodificación de código hasta 294,1 tok/s en un solo stream, adecuado para autocompletado en IDE o generación de tests.
- Despliegue en GPUs NVIDIA Ampere (RTX 3090) o AMD: el checkpoint es universal y no está atado a una GPU concreta, siempre que el motor soporte INT8 e INT4 y se porte el loader de la tabla PLE INT8.

## Benchmarks y rendimiento

Mediciones del autor en 4 x Intel Arc Pro B70, motor del kit l35 (línea vLLM 0.35.0rc2), preset de 4 tarjetas con drafter, thinking off:

| Medida | Resultado |
|---|---|
| MMLU (subconjunto de 300 preguntas) | 0,913 |
| TruthfulQA MC1 (200 preguntas) | 0,890 |
| Decode, 1 stream, código | 294,1 tok/s |
| Decode, 1 stream, prosa | 126,6 tok/s |
| Decode, 16 streams concurrentes (prompts de 2K), agregado | 898,4 tok/s |
| Prefill, prompt de 32K sin caché | 7.529 tok/s |
| Capacidad de KV cache | 1.003.328 tokens |

El autor advierte que las filas de calidad se tomaron en una build anterior de la misma línea de motor. No se han publicado resultados de benchmarks del modelo base ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 232,5 GB y la tabla PLE INT8 pesa 52,5 GB. La variante `v1` con tabla BF16 ocupa 176,6 GB solo en la tabla.
- GPUs recomendadas: cualquier GPU con matemática INT8 e INT4, es decir, Intel (Arc Pro B70 con kit específico), AMD y NVIDIA Ampere (RTX 3090) o posteriores.
- Configuración medida: 4 x Intel Arc Pro B70 con preset de 4 tarjetas y drafter; también hay preset de 2 tarjetas con contexto de 262.144 tokens.
- Cabe en GPU de consumo: sí, en RTX 3090 o superior, siempre que el motor soporte el formato y se haya portado el loader de la tabla PLE INT8.
- Opciones de despliegue: vLLM con el fork Lumnus/vllm (rama l35) y el flag `--engram-config` con `cpu_offload: true` e `int8_table_path`; el kit Lumnus/b70-flash-next para Intel Arc Pro B70. vLLM estándar no tiene loader para la tabla PLE INT8 en ninguna GPU.
- Latencia y throughput: 294,1 tok/s (código, 1 stream) y 126,6 tok/s (prosa, 1 stream) en 4 x Arc Pro B70; 898,4 tok/s agregados con 16 streams; prefill de 32K a 7.529 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W4A8-AutoRound (este) | No disponible | 262.144 tokens | MMLU 0,913; TruthfulQA 0,890 | qwen-community-1.0 | Hugging Face, 152 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible | No disponible | No disponible | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2-INT8 (drafter) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de parámetros ni de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Pueden aparecer caracteres Han sueltos en prompts que no sean en chino, igual que en el modelo base; los presets del kit los enmascaran con `B70_CJK_MASK=1`.
- Las mediciones de rendimiento y calidad se tomaron en Intel Arc Pro B70 con el motor del kit; no hay datos de rendimiento en NVIDIA o AMD.
- vLLM estándar no puede cargar la tabla PLE INT8 en ninguna GPU; para usarlo en NVIDIA o AMD hay que portar el loader desde la rama l35 de Lumnus/vllm.
- La tabla PLE INT8 introduce un 0,66 % de error relativo L2 respecto a la BF16; si el motor exige la tabla BF16 hay que usar la etiqueta `v1` (176,6 GB).
- La licencia qwen-community-1.0 no es una licencia open source estándar; conviene revisar sus restricciones de uso comercial antes de desplegar en producción.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica de este checkpoint.
- Lumnus no está afiliado a Qwen, Intel ni al proyecto vLLM; el soporte del fork no está garantizado por los proyectos originales.

## Enlaces

- Hugging Face: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-W4A8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter especulativo: https://huggingface.co/Lumnus/Qwen3.8-Flash-Next-DFlash2-INT8
- Fork de AutoRound: https://github.com/Lumnus/auto-round
- Kit Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next
- Documentación de la tabla PLE INT8: https://github.com/Lumnus/b70-flash-next/blob/main/docs/ple-int8.md
- Fork de vLLM (rama l35): https://github.com/Lumnus/vllm/tree/l35
- Intel AutoRound original: https://github.com/intel/auto-round
