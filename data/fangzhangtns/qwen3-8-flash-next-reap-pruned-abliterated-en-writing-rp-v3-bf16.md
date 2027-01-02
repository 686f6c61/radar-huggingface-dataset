# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V3-BF16

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V3-BF16 es un checkpoint derivado y modificado por FangZhangTNS a partir de Qwen/Qwen3.8-Flash-Next, pensado específicamente para escritura creativa en inglés y roleplay conversacional. El modelo parte de una arquitectura MoE (Mixture of Experts) y ha sido sometido a un proceso de poda de expertos mediante REAP (expert pruning), eliminando la mitad de los expertos enrutados por capa, además de un proceso de abliteración y ajuste orientado a escritura en inglés.

El checkpoint conserva capacidades de entrada imagen-texto (pipeline image-text-to-text), incluye el codificador de visión y una cabeza de decodificación especulativa (MTP), y se distribuye en BF16 con un tamaño total de tensor de 236,62 GB repartidos en 131 shards de safetensors. Su relevancia práctica radica en que ofrece una variante reducida del modelo base con menores requisitos de cómputo, especializada en personajes, diálogos y lorebooks en inglés.

La licencia es qwen-community-1.0 (declarada como "other" en los metadatos del Hub), y el autor advierte explícitamente de que los resultados de evaluación en chino no son aplicables a este checkpoint, que el razonamiento general y la generación de código pueden degradarse, y que la decodificación especulativa no ha sido evaluada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos (REAP); incluye codificador de visión y capa MTP |
| Parámetros totales | 118.311.600.019 (según metadatos del Hub) |
| Parámetros activos | no disponible (enrutamiento activa 10 expertos de 256 retenidos por capa, en 48 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint distribuido en BF16; no se declaran otras variantes) |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-community-1.0 (metadata: other) |
| Formato de pesos | safetensors (131 shards), configuración y tokenizer de Transformers |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.8-Flash-Next (commit 812d96e10a0dd82b69d749e68693698cf6c36daa), una arquitectura MoE. Cada una de las 48 capas principales retiene 256 de los 512 expertos enrutados originales, y el enrutamiento sigue activando 10 expertos por token. La capa MTP (multi-token prediction) reutiliza los índices retenidos de la última capa principal para coincidir con la configuración exportada. Se incluye la tabla PLE completa, el codificador de visión y la cabeza de draft, pero el rendimiento de la decodificación especulativa no ha sido evaluado.

El proceso de ajuste incluye la aplicación del parche Huihui V2 sobre las proyecciones no enrutadas originales, y la integración de escalas de recuperación por experto en las proyecciones "down" antes del redondeo a BF16. La versión en inglés (V3) emplea una pasada de calibración en inglés separada y recuperación de router fijo, con implementación CPU, secuencias de entrada y precisión numérica distintas de la ejecución en chino. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y escritura creativa en inglés: ficción, diálogo y desarrollo de personajes.
- Roleplay conversacional con tarjetas de personaje, lorebooks y prompts de sistema, con plantilla de chat integrada.
- Entrada imagen-texto (pipeline image-text-to-text) gracias al codificador de visión incluido.
- Decodificación especulativa mediante cabeza MTP, aunque su rendimiento no está evaluado.
- Conversación multi-turno con plantilla de chat embebida.
- Capacidades multilingües: únicamente inglés declarado; el autor advierte de posible regresión en otros idiomas.
- Razonamiento general y generación de código: presentes en el modelo base, pero con riesgo de regresión según el propio autor.
- Soporte de tool calling / function calling: no declarado en la información disponible.
- Modo de razonamiento: la model card menciona plantillas y requisitos de razonamiento en inglés, pero no se confirma un modo thinking dedicado; no disponible.

## Casos de uso

- Escritura de ficción en inglés: generación de escenas, capítulos y narraciones con control estilístico mediante prompts de sistema; adecuado por su ajuste específico en "creative writing".
- Roleplay con personajes persistentes: uso de tarjetas de personaje, lorebooks y system prompts en inglés; la plantilla de chat embebida facilita mantener la consistencia del personaje entre turnos.
- Generación de guiones y diálogos para videojuegos narrativos: creación de árboles de diálogo y respuestas alternativas de NPC, aprovechando el enfoque conversacional del checkpoint.
- Asistente de escritura en inglés para autores: continuación de borradores, reescritura de diálogos y generación de descripciones a partir de texto, con la ventaja de un checkpoint BF16 de referencia.
- Investigación sobre efecto de la poda de expertos: el checkpoint permite comparar un MoE reducido a la mitad de expertos por capa frente al modelo base, útil para estudiar degradación y escalado.
- Evaluación de abliteración y ajuste de estilo: útil para estudiar el efecto de procesos de abliteración sobre la calidad de escritura y la adherencia a system prompts.
- Análisis de entradas con imagen en inglés: descripciones narrativas de imágenes o generación de texto contextual a partir de entradas multimodales, gracias al codificador de visión incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica que solo se han realizado comprobaciones de integridad de shards, diseño de tensores y plantilla de chat, y que no se declara ningún benchmark end-to-end en BF16. El autor advierte además que las mediciones sobre checkpoints cuantizados no establecen el rendimiento del modelo en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el tensor payload es de 236,62 GB; con overhead de ejecución y caché KV, se necesitan del orden de 250 GB o más de memoria total, lo que requiere múltiples GPUs o nodos con agregación de memoria.
- GPU recomendadas: no disponibles datos específicos del autor; por el tamaño en BF16, configuraciones de varias GPUs (por ejemplo, varios H100 o A100) o despliegue multi-nodo.
- Viabilidad en GPU de consumo: no cabe en su forma BF16 en GPUs de consumo (por ejemplo, RTX 4090 con 24 GB); no se ha publicado ninguna cuantización que lo permita.
- Opciones de despliegue: el autor indica explícitamente el uso de Transformers con soporte para `qwen4_exp`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la decodificación especulativa (MTP) no ha sido evaluada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V3-BF16 | 118.311.600.019 totales (256/512 expertos por capa) | no disponible | qwen-community-1.0 | Variante podada y abliterada, orientada a escritura en inglés |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | Modelo original; referencia de arquitectura y punto de partida del ajuste |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; el modelo es un ajuste de escritura en inglés con abliteración, por lo que los datos de ajuste pueden introducir sesgos de estilo.
- Riesgo de alucinación: aplicable al ser un modelo generativo; no se publican evaluaciones sobre tasas de alucinación.
- Idioma: solo inglés. El autor advierte de que otros idiomas pueden sufrir regresiones.
- Degradación probable en generación de código y razonamiento general, según la advertencia explícita del autor.
- Evaluación en chino: los resultados de la ejecución en chino no aplican a este checkpoint, porque la calibración y la implementación numérica son distintas.
- Deriva de idioma: si el modelo deriva de idioma, el autor recomienda conservar la plantilla embebida y solicitar explícitamente razonamiento en inglés.
- Decodificación especulativa: el rendimiento de la cabeza MTP no ha sido evaluado.
- Rendimiento BF16: no se declara ningún benchmark end-to-end; las mediciones de checkpoints cuantizados no son extrapolables.
- Licencia: qwen-community-1.0, que puede imponer restricciones adicionales de uso comercial; es necesario consultar LICENSE y NOTICE en el repositorio.
- Compatibilidad: requiere una versión de Transformers que soporte `qwen4_exp`; es necesario descargar los 131 shards, el índice, la configuración y el tokenizer.
- Atribución: el modelo deriva de Qwen/Qwen3.8-Flash-Next; es necesario respetar los términos de la licencia y los avisos de atribución.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V3-BF16
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- LICENSE y NOTICE dentro del repositorio del modelo (citados en la model card; no se proporcionan URLs directas en la información disponible).
