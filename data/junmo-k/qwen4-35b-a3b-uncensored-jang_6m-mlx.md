# junmo-k/Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX es un repack en formato MLX del modelo dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M, una variante "uncensored" (abliterated) del Qwen4-35B-A3B del equipo Qwen de Alibaba Cloud. El autor del repack es junmo-k, que adapta los pesos cuantizados originales al layout estándar de mlx-vlm y oMLX sin recuantizar, de modo que el checkpoint carga de forma nativa en Apple Silicon. La arquitectura subyacente es un transformer MoE multimodal (qwen4_moe) con torre de visión, predicción multi-token (MTP) y ventana de contexto de hasta 1M tokens.

El modelo resuelve el problema de desplegar un modelo grande con capacidades de visión, vídeo, razonamiento y tool calling en hardware Apple, manteniendo los pesos cuantizados a 8 bits del bundle JANG_6M original. La revisión v2 incorpora la cabeza MTP actualizada de Qwen (1207), que según el autor eleva la tasa de aceptación de la decodificación especulativa del 70,9% al 82,6% en un M5 Ultra.

Es relevante porque combina tres factores poco habituales: un modelo MoE de gran tamaño con contexto de 1M, un proceso de "de-alineación" que elimina los rechazos del modelo base, y un empaquetado específico para MLX que evita la recuantización. El repo ocupa 45,9 GB y declara 56.823.261.843 parámetros reales en safetensors, aunque la nomenclatura "35B-A3B" sugiere 35B totales y 3B activos en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con torre de visión, atención híbrida y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors del repo); el nombre del modelo base indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (tag 1m-context) |
| Tipos de cuantizacion | 8 bits (MLX affine, uint32 empaquetado con scales y biases); el bundle base es JANG_6M |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (el modelo upstream Qwen4-35B-A3B es Apache 2.0) |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con componentes multimodales: una torre de visión (vision_tower) con patch embedding Conv3d, un mezclador de hiperconexión (hyper_connection_mixer), capas de atención con normalización RMSNorm exponencial (Qwen4ExpRMSNorm y Qwen4ExpRMSNormGated) y una cabeza de predicción multi-token (MTP) para decodificación especulativa. Incluye además un módulo PLE (ngram_embedding, layer_multipliers, ngram_heads) que apunta a mecanismos de embedding por n-gramas. El tag "dflash2" sugiere atención lineal o eficiente, aunque no se detalla en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Lo que sí documenta la model card es el proceso de "de-alineación" aplicado por DealignAI sobre Qwen4-35B-A3B para producir la variante uncensored, y el repack posterior de junmo-k: remapeo de claves al layout mlx-vlm, transposición del Conv3d de visión, reforma del Conv1d del módulo PLE, alineación de la convención RMSNorm, conversión de scales y biases a BF16, y sustitución de la cabeza MTP por la versión 1207 de Qwen (76 tensores mtp.* reemplazados). La innovación técnica destacable es la preservación bit-exacta de los pesos cuantizados sin recuantización, verificada contra mlx-community/Qwen4-35B-A3B-oQ6e-mtp.

## Capacidades

- Generación de texto y razonamiento multi-paso (tag reasoning).
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Comprensión de vídeo (tag video).
- Tool calling y function calling.
- Capacidades de agente y razonamiento multi-turno.
- Decodificación especulativa mediante cabeza MTP (versión 1207 en v2), con tasa de aceptación reportada del 82,6% en M5 Ultra.
- Multilingüe en en, zh, ja, ko, de, fr, es.
- Modo "uncensored": el proceso de abliteración elimina los rechazos del modelo base.
- Contexto largo de hasta 1M tokens.
- Etiquetas think para modos de razonamiento explícito (según tags del modelo base).

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo carga nativamente en oMLX y mlx-vlm, permitiendo conversaciones con imágenes y vídeo sin depender de la nube, aprovechando la cuantización a 8 bits para reducir el uso de memoria.
- Análisis de documentos y capturas: al combinar visión y contexto de 1M tokens, puede procesar lotes grandes de imágenes o PDFs renderizados y responder preguntas sobre su contenido en una sola sesión.
- Generación de código con decodificación especulativa: la cabeza MTP 1207 acelera la decodificación de código (el autor reporta +14,3% en decode de código y +11,2% en contexto largo de código), lo que lo hace adecuado para asistentes de programación en local.
- Agentes autónomos con tool calling: el soporte de function calling y razonamiento multi-paso permite construir pipelines de agentes que consultan APIs, ejecutan código y encadenan acciones.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazos, comparar respuestas frente al modelo base y analizar sesgos residuales.
- Procesamiento de vídeo para resumen y descripción: el tag video y la torre de visión permiten generar descripciones, resúmenes o extracción de información de clips.
- Atención al cliente multilingüe: cubre siete idiomas y mantiene conversaciones multi-turno con contexto largo, útil para desplegar un asistente en hardware Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la decodificación especulativa MTP en un Apple M5 Ultra: aceptación MTP del 70,9% (v1) al 82,6% (v2), +14,3% en decode de código, +11,2% en contexto largo de código y +0,4% en prosa coreana, con salidas greedy byte-idénticas entre v1 y v2.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 45,9 GB en safetensors a 8 bits; se recomienda al menos 48 GB de memoria unificada para cargar el modelo completo, y 64 GB o más para contexto largo.
- Hardware objetivo: Apple Silicon (tag apple-silicon), con pruebas del autor en un M5 Ultra; también debería funcionar en M2/M3/M4 Max y Ultra con memoria suficiente.
- No cabe en GPUs consumer con 24 GB (RTX 4090) en esta cuantización de 8 bits; requeriría cuantizaciones más agresivas no incluidas en este repo.
- Opciones de despliegue: oMLX (v0.8.5 / v0.8.6rc1+) y mlx-vlm. Requiere trust_remote_code: true por los ficheros Python del tokenizer y procesador de Qwen4.
- Latencia y throughput: no disponibles de forma absoluta; solo se conocen las ganancias relativas de la cabeza MTP v2 frente a v1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| junmo-k/Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX | 56,8B (35B-A3B según nombre) | 1M | dealignai-community-v0.3 | MLX, Apple Silicon |
| dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M | 35B-A3B | 1M (heredado) | dealignai-community-v0.3 | JANG, requiere loader custom |
| Qwen/Qwen4-35B-A3B | 35B-A3B | 1M | Apache 2.0 | safetensors, ecosistema amplio |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B-A3B | 1M | Apache 2.0 | MLX 8-bit |

La diferencia principal frente al modelo oficial de Qwen es la eliminación de alineación de seguridad (uncensored) y el empaquetado MLX específico; frente al bundle JANG original, este repack evita el loader custom y actualiza la cabeza MTP. Los datos de rendimiento comparativo entre estas variantes no están disponibles.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o sesgado; no es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en contexto de 1M tokens donde la recuperación puede degradarse.
- Licencia dealignai-community-v0.3: no es Apache 2.0 pese a que el modelo upstream sí lo sea; revisar los términos antes de uso comercial.
- Requiere trust_remote_code: true, lo que implica ejecutar código Python del repositorio; auditar los ficheros encoding_qwen4.py, processing_qwen4.py, tokenization_qwen4.py y qwen4_detector.py antes de cargar.
- Soporte limitado a Apple Silicon vía MLX/oMLX; no hay pesos GGUF ni compatibilidad con vLLM, TGI o llama.cpp en este repo.
- Idiomas cubiertos: en, zh, ja, ko, de, fr, es; el rendimiento en otros idiomas no está documentado.
- El conteo de parámetros del safetensors (56,8B) no coincide con la nomenclatura 35B-A3B del modelo base; conviene verificar el uso real de memoria antes de desplegar.
- El autor del repack no está afiliado a DealignAI, OsaurusAI ni Alibaba Cloud; los cambios son responsabilidad de junmo-k.

## Enlaces

- Hugging Face: https://huggingface.co/junmo-k/Qwen4-35B-A3B-UNCENSORED-JANG_6M-MLX
- Modelo base (uncensored): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Base de cuantización: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_6M
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabeza MTP 1207 (MLX 8-bit): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Repositorio oMLX: https://github.com/jundot/omlx
- Perfil del autor: https://huggingface.co/junmo-k
