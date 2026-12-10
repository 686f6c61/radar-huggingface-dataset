# Cyclone-Labs/Luminescent-Kitchoon-31B

## Resumen

Luminescent-Kitchoon-31B es un modelo de lenguaje de 31.273.088.876 parámetros (31B) resultante de una fusión experimental de pesos entre dos checkpoints: Luminescent-Void-31B (modelo base) y Kitchoon-31B (modelo donante, obra de SubMaroon). Lo desarrolla Cyclone-Labs y se distribuye bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino un merge selectivo de tensores sobre una arquitectura Gemma 4 de 31B que se mantiene intacta.

El objetivo declarado del autor es modificar la prosa de Luminescent-Void preservando su base: se interpolan linealmente solo 230 tensores (180 proyecciones MLP y 50 proyecciones de valor de atención), dejando el resto de pesos, embeddings atados, tokenizer y pesos de visión sin tocar. El resultado es un modelo orientado a roleplay, narrativa y conversación, con pipeline image-text-to-text, lo que indica que conserva la torre de visión heredada del checkpoint original.

Su relevancia es acotada: se trata de un experimento de fusión de bajo perfil, sin benchmarks publicados, sin datos de entrenamiento propios y sin adopción comunitaria en el momento de la ficha (0 descargas, 0 likes). Resulta útil como caso de estudio de merges selectivos por capas y como base para experimentation con escritura creativa, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 31B (sin modificar) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es la del checkpoint Luminescent-Void-31B, descrita en la model card como "Gemma 4 31B" sin modificaciones: tokenizer heredado, embeddings y LM head atados, proyecciones Q, K y O de atención intactas, capas de normalización y pesos de visión sin cambios. No hay entrenamiento adicional durante la fusión; el proceso es puramente de interpolación de pesos.

La fusión se realizó con un script propio en Python/PyTorch que opera directamente sobre los shards de safetensors copiados. Se aplicó interpolación lineal selectiva con contribución del donante del 33 % en `mlp.gate_proj.weight`, `mlp.up_proj.weight` y `mlp.down_proj.weight` (180 tensores), y del 25 % en `self_attn.v_proj.weight` (50 tensores). El cálculo se hizo en FP32 y el resultado se almacenó en BF16. Los 230 tensores seleccionados son la única diferencia respecto al modelo base; el recuento de parámetros y la topología permanecen idénticos. La model card aclara que la configuración mostrada es descriptiva y no un YAML de MergeKit.

## Capacidades

- Generación de texto narrativo y conversacional orientado a roleplay: interacciones con personajes, escenarios inmersivos y relaciones evolutivas.
- Escritura creativa y storytelling, según la sección de uso previsto de la model card.
- Procesamiento image-text-to-text: el pipeline declarado indica que conserva la torre de visión del checkpoint Gemma 4 original.
- Conversación multi-turno (tag `conversational`).
- Contenido NSFW: el modelo está etiquetado explícitamente como `nsfw` y `not-for-all-audiences`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Roleplay de personajes persistente: el modelo está afinado por fusión para mantener voces de personaje y relaciones a lo largo de conversaciones multi-turno; su uso natural es un front-end de chat con system prompt de personaje y memoria de sesión.
- Escritura creativa asistida: generación de ficción, diálogos y descripciones donde se busca una prosa distinta a la del checkpoint base, que es precisamente el efecto que el autor persigue con la interpolación de las proyecciones MLP.
- Prototipado de narrativa interactiva: motores de ficción interactiva o videojuegos textuales que necesiten respuestas con tono literario y coherencia de personaje, desplegando el modelo en BF16 o cuantizado en un servidor con GPU de 80 GB.
- Experimentación con merges de pesos: sirve como referencia reproducible para estudiar cómo afecta la interpolación selectiva de MLP y V-projection al estilo de generación, comparando salidas contra Luminescent-Void-31B con los mismos prompts.
- Análisis de imágenes con contexto conversacional: al conservar la torre de visión, puede emplearse en prototipos que combinen descripción de imágenes con respuestas narrativas, siempre que se validen los pesos de visión heredados.
- Generación de contenido para adultos en entornos controlados: el etiquetado NSFW lo hace apto para plataformas de ficción para adultos con moderación propia, no para productos dirigidos al público general.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y mantener la arquitectura Gemma 4 intacta, puede servir de punto de partida para ajustes con LoRA sobre estilos narrativos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones de escritura, y tampoco ofrece comparaciones cuantitativas con el modelo base o el donante.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y KV cache; en la práctica requiere GPU de 80 GB (A100 80GB, H100 80GB) para inferencia cómoda.
- Cuantización a 8 bits: en torno a 31-33 GB de pesos; encaja en A100 40GB o en dos RTX 4090 de 24 GB con tensor parallelism.
- Cuantización a 4 bits (si se generan pesos GGUF/AWQ, no publicados): aproximadamente 16-18 GB, lo que permitiría ejecución en una RTX 4090 o RTX 3090 de 24 GB, con pérdida de calidad no evaluada.
- GPU consumer: no cabe en BF16 en ninguna GPU de consumo; solo sería viable cuantizado a 4 bits en tarjetas de 24 GB.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints (tag `endpoints_compatible`); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Luminescent-Kitchoon-31B | 31,27B | no disponible | Merge selectivo para roleplay/escritura | Apache 2.0 | Hugging Face, 0 descargas |
| Luminescent-Void-31B | 31B (heredado) | no disponible | Modelo base del merge | no disponible | Hugging Face |
| Kitchoon-31B | 31B (heredado) | no disponible | Modelo donante del merge | no disponible | Hugging Face |
| Gemma 4 31B (original) | 31B | no disponible | Modelo generalista multimodal | no disponible | no disponible |

La comparación cuantitativa de rendimiento no está disponible: ninguno de los cuatro modelos tiene benchmarks publicados en la información proporcionada. La diferencia funcional entre Luminescent-Kitchoon y Luminescent-Void se limita a los 230 tensores interpolados, de modo que cualquier evaluación comparativa tendría que hacerse empíricamente con prompts de estilo.

## Limitaciones y advertencias

- No hay evaluación objetiva: cero benchmarks, cero descargas y cero likes; el modelo no ha sido validado por la comunidad.
- Riesgo de alucinación: al ser un modelo de 31B sin datos de entrenamiento propios documentados, hereda los sesgos y las tasas de alucinación del checkpoint base, no medidas.
- Contenido NSFW: etiquetado `not-for-all-audiences`; no debe desplegarse en productos accesibles a menores ni sin moderación explícita.
- Idiomas no declarados: se desconoce el soporte real multilingüe; no asumir buen rendimiento en castellano sin pruebas.
- Contexto desconocido: la longitud de ventana no se especifica, lo que impide planificar casos de uso con documentos largos.
- Naturaleza experimental: es un merge artesanal de interpolación lineal, no un modelo entrenado; el autor no documenta evaluación de regresiones respecto al base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el donante podrían arrastrar condiciones adicionales no verificadas en esta ficha; conviene revisar sus respectivas model cards antes de producción.
- Pesos de visión heredados sin validar: aunque el pipeline es image-text-to-text, no hay evidencia de que la fusión preserve la calidad multimodal.
- Fecha de creación futura (2026-12-09) en los metadatos: indica que el registro puede ser reciente o sintético; tratar los datos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyclone-Labs/Luminescent-Kitchoon-31B
- Modelo base Luminescent-Void-31B: https://huggingface.co/Cyclone-Labs/Luminescent-Void-31B
- Modelo donante Kitchoon-31B: https://huggingface.co/SubMaroon/Kitchoon-31B
- Perfil del autor del donante: https://huggingface.co/SubMaroon
