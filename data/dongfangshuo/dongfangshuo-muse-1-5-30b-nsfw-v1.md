# dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1

## Resumen

Dongfangshuo-Muse-1.5-30B-NSFW-v1 es un ajuste fino (fine-tune) en chino de `Muse-Glimmer-1.5-30B`, un modelo multimodal de ~30B de parámetros con capacidad nativa de visión (pipeline `image-text-to-text`). Lo desarrolla el usuario `dongfangshuo` y está derivado de `meta-models/Muse-Glimmer-1.5-30B` a través de `Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster`, mediante LoRA sobre las capas MLP `L14..51` con atención y torre visual congeladas.

El modelo está especializado en prosa creativa en chino de temática adulta (NSFW): novelas largas, escritura de guiones a partir de imágenes, continuación de textos extensos y partidas de rol de mesa (TRPG) con contexto largo. El autor afirma que rinde mejor que alternativas de 27B, 35B y "Flash Next" en ficción NSFW en chino, si bien no aporta cifras de benchmarks en la información disponible.

Es relevante ahora porque se publica en un repo de 59,8 GB con pesos BF16 ya fusionados y un LoRA independiente, y porque el autor recomienda ajustes de muestreo muy concretos (temperatura 1,00, `top_p` 0,95, `top_k` 64, `min_p` desactivado, `repetition_penalty` 1,05, `max_tokens` 16 384 y presupuesto de CoT de 4096) para evitar bucles infinitos, frases fragmentadas y degradación de razonamiento. Se distribuye bajo licencia Apache-2.0 y soporta chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`muse_glimmer`) con torre de visión; fine-tune LoRA sobre capas MLP `L14..51` |
| Parámetros totales | ~30B (según el nombre del modelo; no verificado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 64K–128K recomendado (128K máximo estable recomendado); el autor menciona 384K como límite/reserva de contexto |
| Tipos de cuantización | BF16 (repo principal); GGUF `Q3_K_M`, `IQ4_XS`, `Q4_K_M`, `Q4_K_L`, `Q5_K_L`, `Q6_K_L`, `Q8_0`, `mmproj` BF16/F16; Basalt NVFP4 (solo RTX 50 con 24 GB+ o doble GPU de 16 GB) |
| Idiomas soportados | chino (`zh`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards BF16, 55,5 GiB) + LoRA independiente (`lora/lora_step020`, 185,3 MiB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un transformer multimodal con soporte de imagen y texto (`pipeline_tag: image-text-to-text`), y pasa por el ajuste intermedio `Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster`. El fine-tune final se realizó con LoRA exclusivamente sobre las capas MLP de los bloques 14 a 51 (`L14..51`), manteniendo congeladas las capas de atención y la torre visual. El repositorio publica tanto el LoRA aislado (`lora_step020`, 185,3 MiB) como los pesos BF16 fusionados.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni sobre innovaciones técnicas concretas. La única orientación operativa del autor es la recomendación de parámetros (`reasoning_effort=high`, presupuesto de CoT de 4096), que sugiere un modo de razonamiento configurable con etiquetas think y un presupuesto de pensamiento ajustable.

## Capacidades

- Generación de texto creativo largo en chino (novela adulta, ficción, continuación de relatos) con ventanas de contexto de 64K–128K.
- Comprensión de imágenes y texto (`image-text-to-text`): descripción de imágenes para generar esquemas o guiones de escritura.
- Modo de razonamiento configurable (`reasoning_effort` con valores `low`/`medium`/`high`/`xhigh`, y presupuesto de CoT de 4096 recomendado).
- Escritura de esquemas (outlines) detallados a partir de una idea o de una imagen.
- Partidas de rol de mesa (TRPG) de contexto largo, con estado de partida y continuidad entre turnos.
- Conversación multi-turno orientada a rol y narrativa.
- Soporte multilingüe limitado a chino e inglés (el pensamiento interno tiende a salir en inglés según el autor).
- Nota: el autor indica que el ingreso de nuevo prompt de texto después de una generación previa de imagen puede no estar correctamente adaptado ("not well adapted to prompts after image generation").

## Casos de uso

- Escritura de novelas adultas en chino: el modelo está ajustado específicamente en estilo de prosa china y acepta continuaciones con ventanas de 64K–128K; el autor recomienda bloques de 4 000–6 000 caracteres por pasada y continuar por capítulos según esquema.
- Generación de esquemas narrativos a partir de imágenes: gracias al soporte `image-text-to-text`, un escritor puede subir una ilustración y pedir un esquema de capítulo o de personaje; requiere cargar el `mmproj` en GGUF o usar el checkpoint BF16 con transformers.
- Continuación de textos extensos: con contexto de 128K y `max_tokens` de 16 384, se puede cargar un manuscrito y pedir su continuación manteniendo personajes, tono y trama.
- Partidas de TRPG de larga duración: el autor documenta uso con barras de estado HTML y recomienda aplicar regex de colapso de turnos antiguos para mantener la ventana manejable; `max_tokens` de 8 192 para rol y `repetition_penalty` de 1,03.
- Chat de rol en personaje: conversación multi-turno con `temperature` 1,00 y penalización de repetición moderada para evitar repetición sin fragmentar el estilo.
- Investigación sobre fine-tuning con LoRA en modelos multimodales: el repositorio incluye el LoRA graduado (`lora_step020`) y los pesos fusionados, lo que permite replicar el pipeline sobre el modelo base y comparar efectos del adaptador.
- Complemento editorial de borradores en chino: para expandir o reescribir fragmentos con parámetros de muestreo documentados, útil en flujos de edición asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor afirma cualitativamente que el modelo es "el mejor para ficción NSFW en chino" en comparación con modelos de 27B, 35B y "Flash Next", pero no aporta cifras ni metodología de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia (según las tablas del autor):
  - BF16: 55,5 GiB en 13 shards; requiere una GPU de 80 GB o reparto en varias.
  - GGUF `Q3_K_M` (12,7 GiB): "primera opción para 16 GB de VRAM", permitiendo contexto de 128K.
  - GGUF `IQ4_XS` (14,2 GiB): "punto dulce 4-bit para 16 GB de VRAM", KV de 32K–64K.
  - GGUF `Q4_K_M` (15,8 GiB, recomendado): "principal para 24 GB de VRAM"; mínimo viable indicado "8G+32G".
  - GGUF `Q4_K_L` (16,7 GiB): 24 GB para mejor calidad en 4-bit.
  - GGUF `Q5_K_L` (19,2 GiB): 24–32 GB de VRAM o 36 GB+ de memoria unificada.
  - GGUF `Q6_K_L` (21,9 GiB): 32 GB de VRAM o 48 GB+ de memoria unificada.
  - GGUF `Q8_0` (27,6 GiB): 32–48 GB+ de VRAM.
  - `mmproj` BF16 (3,59 GiB): obligatorio para uso con imágenes, además de los pesos del modelo; hay versión F16.
  - Basalt NVFP4 (18,0 GiB): solo GPU RTX 50 de 24 GB+ o doble GPU de 16 GB.
- GPU recomendadas: el autor orienta los GGUF a GPU de 16 GB, 24 GB, 32 GB y 48 GB+; no cita modelos concretos como A100, H100 o RTX 4090, pero el rango de 24 GB encaja con RTX 4090, L4 de 24 GB o A10.
- Cabe en GPU consumer: sí, en 16 GB con `Q3_K_M` o `IQ4_XS`, y en 24 GB con `Q4_K_M`/`Q4_K_L`.
- Opciones de despliegue: transformers y vLLM para los pesos BF16; GGUF para llama.cpp/Ollama (el autor enlaza los GGUF en un repo aparte); los pesos están marcados como `endpoints_compatible`.
- Latencia y throughput: no disponible.
- Consideraciones adicionales: el autor advierte que por debajo de 2 048 tokens de `max_tokens` el comportamiento se degrada, y recomienda no bajar de 4 096.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dongfangshuo-Muse-1.5-30B-NSFW-v1 | ~30B (no verificado) | 64K–128K recomendado (hasta 384K según el autor) | Afirmación cualitativa del autor sobre superioridad en ficción NSFW en chino; sin cifras | Apache-2.0 | Hugging Face (repo principal BF16 + repo GGUF) |
| Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster | ~30B | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base directo) |
| meta-models/Muse-Glimmer-1.5-30B | ~30B | no disponible | no disponible | no disponible en la información | Hugging Face (modelo raíz) |
| Modelos de "27B", "35B" y "Flash Next" mencionados por el autor | no disponible | no disponible | no disponible | no disponible | no disponible (sin enlaces ni identificadores en la información) |

No hay datos de benchmarks comparativos en la información proporcionada. Las tres entradas de la familia Muse-Glimmer son el mismo linaje; el único diferenciador documentado es el ajuste LoRA en chino NSFW, la licencia Apache-2.0 y la publicación de GGUF con `mmproj`.

## Limitaciones y advertencias

- El contenido es NSFW y el autor restringe el uso a adultos (18+) y a ficción; prohíbe contenido sexual con menores, deepfakes de personas reales no consentidas, violencia real y usos ilegales. La responsabilidad se atribuye al usuario.
- El ajuste es específicamente de estilo chino: es probable que el rendimiento en inglés y en otros idiomas sea sensiblemente inferior.
- El autor advierte de inestabilidad con parámetros de muestreo distintos de los recomendados: bucles infinitos, oraciones fragmentadas y pérdida de calidad (bajada de "IQ"). Prohibido `temperature` ≤ 0,80 (`repetition_penalty` ≤ 1,00 o > 1,06, `min_p` distinto de 0 o `max_tokens` ≤ 2 048).
- El proceso de pensamiento tiende a salir en inglés; puede aparecer alguna variante en chino tradicional. El autor recomienda indicar "全程严格使用简体中文" (usar estrictamente chino simplificado) al final del prompt.
- Ventana de escritura recomendada de 4 000–6 000 caracteres por pasada; las novelas de más de 10 000 caracteres necesitan dividirse en dos rondas según esquema.
- En TRPG con barras de estado HTML, conviene aplicar regex para colapsar turnos antiguos y dejar solo 1–2 turnos recientes.
- El autor indica que el ingreso de prompt de texto después de una generación previa de imagen puede no funcionar bien.
- Licencia Apache-2.0: permitiría uso comercial con las obligaciones de la licencia, pero el propio aviso del autor restringe el uso al ámbito de ficción para adultos; conviene revisar las implicaciones legales y de política de contenido antes de desplegarlo, especialmente en servicios expuestos a usuarios.
- El recuento de parámetros no está verificado en la información disponible y el tamaño real de los pesos no debe inferirse de él.
- Riesgo de alucinación y de contenido dañino no evaluado de forma independiente; no hay benchmarks públicos ni evaluaciones de sesgo.

## Enlaces

- Hugging Face (pesos BF16 y LoRA): https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1
- Hugging Face (cuantizaciones GGUF, `mmproj` y Basalt NVFP4): https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF
- LoRA independiente: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1/tree/main/lora/lora_step020
- Repositorio GGUF `Q4_K_M` recomendado: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Muse-1.5-30B-NSFW-v1-Q4_K_M.gguf
- Repositorio `mmproj`: https://huggingface.co/dongfangshuo/Dongfangshuo-Muse-1.5-30B-NSFW-v1-GGUF/blob/main/mmproj-Dongfangshuo-Muse-1.5-30B-NSFW-v1-BF16.gguf
- Modelo base: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Modelo raíz: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
