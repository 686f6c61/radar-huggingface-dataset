# AmberHeart/Uni-MOPD-Teacher-VQA

## Resumen

Uni-MOPD-Teacher-VQA es un especialista multimodal en respuesta visual a preguntas (VQA) de propósito general, desarrollado por AmberHeart como parte del banco de modelos Uni-MOPD. Se obtiene mediante post-entrenamiento del checkpoint base Qwen/Qwen3-VL-30B-A3B-Instruct, un modelo vision-lenguaje con arquitectura mixture-of-experts (MoE), y culmina con una fase de aprendizaje por refuerzo específica del dominio VQA. Su función dentro del banco es actuar como profesor de dominio en un proceso de destilación multi-profesor on-policy (MOPD) que integra cinco especialistas en un único modelo unificado.

El modelo resuelve el problema de consolidar capacidades especializadas dispersas en un solo estudiante: en lugar de partir de un base model o de un SFT multi-dominio, Uni-MOPD inicializa el estudiante con una fusión uniforme de los especialistas (sin entrenamiento) y la refina con una receta MOPD corta que emplea muestreo uniforme de dominios y KL inversa sobre todo el vocabulario. Este repositorio contiene únicamente el especialista VQA, no el modelo unificado.

Con 31.070.754.032 parámetros totales en formato bfloat16 y 62,2 GB de pesos repartidos en 14 shards de safetensors, es relevante para quienes necesitan un profesor de dominio VQA de alta calidad sobre una base MoE moderna, con licencia Apache 2.0 y compatible con el ecosistema transformers (>=4.57.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje con mixture-of-experts (qwen3_vl_moe) |
| Parametros totales | 31.070.754.032 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (14 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen3-VL-30B-A3B-Instruct: un transformer multimodal con mezcla de expertos que procesa entradas de imagen y texto y genera texto. Al compartir arquitectura y vocabulario con el resto de especialistas del banco, permite tanto la fusión en el espacio de pesos como la destilación a nivel de token. El repositorio contiene 14 shards en bfloat16 y requiere transformers>=4.57.1 para su carga mediante `Qwen3VLMoeForConditionalGeneration`.

El entrenamiento parte del checkpoint base instruction-tuned y sigue una ruta de post-entrenamiento propia del dominio VQA, que termina con una fase de aprendizaje por refuerzo sobre ese dominio. Según la model card, este especialista lidera su propio dominio entre los cinco del banco. La innovación metodológica del proyecto (Uni-MOPD) reside en combinar un "arranque fuerte" —fusión uniforme sin entrenamiento de los especialistas— con una "receta simple" de destilación MOPD corta, con muestreo uniforme de dominios y KL inversa sobre todo el vocabulario. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del esquema de RL.

## Capacidades

- Respuesta visual a preguntas (VQA) de propósito general sobre imágenes.
- Comprensión de imagen y texto conjuntamente en formato image-text-to-text.
- Conversación multimodal multi-turno mediante plantilla de chat.
- Especialización de dominio: actúa como profesor VQA dentro del banco Uni-MOPD.
- Generación de texto condicionada a imagen con instrucciones en lenguaje natural.
- Compatibilidad con el pipeline `image-text-to-text` de transformers.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en catálogos: el modelo recibe una imagen y una instrucción textual y genera una descripción en lenguaje natural, adecuado para enriquecer fichas de producto con metadatos.
- Moderación de contenido visual asistida: se le puede pedir que responda preguntas concretas sobre el contenido de una imagen (presencia de objetos, texto, personas) para triaje previo a revisión humana.
- Accesibilidad: generación de descripciones alternativas para imágenes en aplicaciones y sitios web, usando la plantilla de chat multimodal del procesador.
- Análisis de imágenes en investigación: servir como profesor VQA para destilar conocimiento hacia modelos más pequeños o unificados, que es precisamente su rol en el banco Uni-MOPD.
- Asistencia en tareas educativas: responder preguntas sobre diagramas, ilustraciones o fotografías en materiales de estudio, aprovechando su especialización en VQA general.
- Etiquetado y anotación semiautomática de datasets visuales: generar respuestas de referencia para pares imagen-pregunta que luego se revisan y corrigen por anotadores.
- Evaluación comparativa de modelos multimodales: usar este especialista como referencia de dominio VQA al medir el rendimiento del estudiante unificado Uni-MOPD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- En GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) no cabe en bfloat16; requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: transformers (>=4.57.1) con `Qwen3VLMoeForConditionalGeneration` y `AutoProcessor`; otros motores (vLLM, llama.cpp, Ollama, TGI) no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-MOPD-Teacher-VQA | 31,07 B (MoE) | no disponible | VQA general | apache-2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3-VL-30B-A3B-Instruct | ~30 B (MoE) | no disponible | Multimodal general | no disponible en la información | Hugging Face |
| Uni-MOPD-Teacher-STEM | mismo base | no disponible | Razonamiento STEM | apache-2.0 | Hugging Face, ModelScope |
| Uni-MOPD-Teacher-OCR | mismo base | no disponible | Documento/OCR/chart | apache-2.0 | Hugging Face, ModelScope |

La comparación con alternativas externas al banco (otros VQA de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un especialista de dominio: su rendimiento fuera de VQA general (STEM, OCR, GUI, embodied) es inferior al de los especialistas correspondientes del banco.
- No es el modelo unificado: para uso general multi-dominio debe emplearse Uni-MOPD, no este repositorio.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se documentan evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del checkpoint base Qwen3-VL.
- Idiomas soportados no declarados; se desconoce la cobertura multilingüe real.
- Longitud de contexto no declarada; conviene verificar experimentalmente antes de usarlo en producción con entradas largas.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y citarse el paper si se usa en trabajos derivados.
- Requiere transformers>=4.57.1; versiones anteriores no cargarán la arquitectura qwen3_vl_moe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-VQA
- Modelo en ModelScope: https://modelscope.cn/models/AmberHeart/Uni-MOPD-Teacher-VQA
- Paper: https://arxiv.org/abs/2611.34397
- Código: https://github.com/AmberHeart/Uni-MOPD
- Página del proyecto: https://amberheart.github.io/Uni-MOPD/
- Colección en Hugging Face: https://huggingface.co/collections/AmberHeart/uni-mopd
- Colección en ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Modelo unificado: https://huggingface.co/AmberHeart/Uni-MOPD
- Fusión inicial: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Especialista STEM: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-STEM
- Especialista OCR: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR
- Especialista OCR (Bank2): https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR-Bank2
- Especialista GUI: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-GUI
- Especialista Embodied: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-Embodied
