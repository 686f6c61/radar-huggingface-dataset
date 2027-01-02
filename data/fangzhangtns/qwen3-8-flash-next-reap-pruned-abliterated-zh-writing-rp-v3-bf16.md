# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V3-BF16

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V3-BF16 es un ajuste fino derivado del modelo base Qwen/Qwen3.8-Flash-Next, publicado por el usuario FangZhangTNS en Hugging Face. Se trata de una mezcla de expertos (MoE) podada mediante la técnica REAP, con las proyecciones no enrutadas parcheadas ("abliterated") y orientada específicamente a escritura creativa y roleplay en chino. El checkpoint se distribuye íntegramente en BF16, con especial atención a la recuperación de escalas tras la poda.

El modelo conserva 256 de los 512 expertos enrutados en cada una de sus 48 capas principales, manteniendo 10 expertos activos por token, e incluye la tabla PLE completa, codificador visual y una cabeza de decodificación especulativa (MTP). El pipeline declarado es image-text-to-text, por lo que mantiene capacidad multimodal de entrada.

Su relevancia radica en ofrecer un checkpoint consolidado y autocontenido para generación de ficción, diálogo y fichas de personaje en chino, con el parche Huihui V2 aplicado para atenuar rechazos. El modelo no tiene descargas ni likes registrados y no publica benchmarks de rendimiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capa MTP y codificador visual; compatible con `qwen4_exp` |
| Parametros totales | 118.311.600.019 (~118,3 mil millones) |
| Parametros activos | 10 expertos enrutados por token (valor numérico total no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (exportación completa); el autor advierte que recuantizar puede dar resultados distintos a los GGUF previos |
| Idiomas soportados | Chino (zh) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (131 shards, 236,6 GB) |

## Arquitectura y entrenamiento

El modelo es una poda MoE del padre Qwen/Qwen3.8-Flash-Next (commit `812d96e10a0dd82b69d749e68693698cf6c36daa`). Cada una de las 48 capas principales retiene 256 de los 512 expertos enrutados, manteniendo 10 expertos activos por token. La capa MTP (multi-token prediction) reutiliza los índices retenidos de la última capa principal para alinearse con la configuración exportada; su rendimiento en decodificación especulativa no ha sido evaluado.

Sobre la poda se aplicó el parche Huihui V2 en las proyecciones no enrutadas ("abliterated"), y las escalas de recuperación por experto se plegaron en las proyecciones "down" antes del redondeo a BF16. El export incluye la tabla PLE completa, el codificador visual y la cabeza de draft. El payload de tensores es de 236,62 GB. No se publican datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en chino orientada a narrativa y ficción.
- Diálogo multi-turno para roleplay y fichas de personaje.
- Manejo de lorebooks y system prompts en chino (uso recomendado por el autor).
- Entrada multimodal (image-text-to-text) gracias al codificador visual incluido.
- Decodificación especulativa vía capa MTP (rendimiento no evaluado).
- Capacidad de razonamiento explícito mediante etiquetas think, aunque el autor recomienda solicitar el razonamiento en chino para evitar deriva de idioma.
- No se declara soporte de tool calling ni de agentes.

## Casos de uso

- Escritura de ficción en chino: el modelo genera escenas, capítulos y diálogos manteniendo un registro literario, adecuado para novelas o guiones por su enfoque declarado en creative-writing.
- Roleplay y personajes interactivos: permite mantener fichas de personaje y lorebooks en system prompts, con conversaciones multi-turno coherentes en chino.
- Generación de fichas de personaje: ideal para producir descripciones, trasfondo y arcos narrativos a partir de una plantilla de system prompt.
- Asistencia a guionistas de narrativa interactiva: puede redactar ramificaciones y diálogos sobre un lore predefinido, aunque la longitud de contexto no está especificada y debe validarse.
- Sistemas de chat con personajes (chatbots de rol): el parche abliterated reduce rechazos, lo que favorece personajes con mayor libertad de expresión, con las advertencias éticas correspondientes.
- Prototipado de RP multimodal: al incluir codificador visual, puede combinarse una imagen de referencia con una ficha para generar descripciones consistentes.
- Localización creativa (de inglés a chino): puede emplearse para adaptar textos con tono literario, aunque la calidad fuera del chino no está garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor indica explícitamente que la verificación cubre integridad de shards, disposición de tensores y plantilla de chat, y que no reclama ningún benchmark end-to-end en BF16; mediciones de checkpoints cuantizados no establecen el rendimiento del BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload es de 236,62 GB en BF16, por lo que se requiere aproximadamente 240-260 GB de VRAM para cargar el modelo completo en memoria (estimación basada en el tamaño del tensor payload).
- GPU recomendadas para BF16 completo: clústeres con múltiples A100 80 GB, H100 80 GB o similares; al menos 4 GPU para repartir los 236,6 GB.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en consumer de gama alta sin cuantización agresiva adicional no oficial.
- Opciones de despliegue: el autor recomienda transformers con soporte para `qwen4_exp`; llama.cpp, Ollama, vLLM y TGI no están confirmados como compatibles con este export específico.
- Latencia y throughput: no disponibles; el autor no ha evaluado la decodificación especulativa de la capa MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V3-BF16 | ~118,3 B (MoE) | no disponible | sin benchmarks | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (modelo base) | ~118,3 B (MoE, 512 expertos) | no disponible | no disponible en la ficha | no disponible | Hugging Face |
| Otras variantes REAP/abliterated del mismo padre | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes sobre modelos alternativos en la información proporcionada para una comparación numérica rigurosa.

## Limitaciones y advertencias

- Solo chino declarado: otros idiomas, generación de código y razonamiento general pueden degradarse.
- Si el idioma deriva, el autor recomienda mantener la plantilla embebida y solicitar explícitamente el razonamiento en chino.
- Alucinación: como todo LM sin benchmarks publicados, el riesgo es desconocido y debe validarse en producción.
- El parche abliterated puede favorecer respuestas menos filtradas; revisar políticas de contenido antes de uso comercial.
- La poda de 512 a 256 expertos puede afectar tareas fuera de escritura/roleplay.
- Licencia qwen-community-1.0 con términos "other"; revisar LICENSE y NOTICE para uso comercial y atribución.
- Recuantizar a GGUF u otros formatos puede producir resultados distintos a los del BF16 export.
- El rendimiento de la capa MTP no ha sido evaluado; no asumir decodificación especulativa fiable.
- Sin descargas ni likes registrados; el proyecto no está validado por la comunidad.
- Requiere una versión de transformers compatible con `qwen4_exp`.

## Enlaces

- Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V3-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia (referenciada en el repo): `LICENSE`
- Atribución: `NOTICE`
- No se han encontrado paper, blog, repositorio ni demo adicionales en la información proporcionada.
