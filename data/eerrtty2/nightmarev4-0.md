# eerrtty2/NightmareV4.0

## Resumen

Nightmare V4.0 es un modelo de lenguaje de tipo decoder-only con arquitectura Mixture of Experts (MoE) desarrollado por el usuario eerrtty2 para escenarios de chat en directo con danmaku (comentarios sobre el vídeo) en la plataforma china Bilibili. Se trata de una instantánea de pesos preentrenados, sin ajuste fino supervisado (SFT) ni optimización por preferencias (DPO), construida sobre la arquitectura MiniMind de jingyaogong. Con 1.492 millones de parámetros totales y 576 millones activos por token, ocupa un espacio intermedio entre los modelos pequeños densos y los MoE de mayor escala.

El modelo emplea 16 capas transformer con hidden de 1536, 16 cabezas de atención (8 para KV, head_dim 96) y un esquema MoE de 8 expertos enrutados más 1 compartido con selección Top-2. Incorpora innovaciones como Hash Routing en las tres primeras capas, GQA, RoPE, RMSNorm y QK-Norm. Su vocabulario es deliberadamente reducido (6.400 tokens), lo que penaliza la eficiencia de codificación pero simplifica el entrenamiento.

Es relevante ahora como ejemplo de modelo MoE de escala reducida orientado a un dominio muy concreto (chat en vivo en chino), y como base para la versión V5, que amplía el vocabulario a 64.000 tokens y el contexto a 2048. No obstante, al ser pesos puramente preentrenados, no es apto para uso conversacional directo sin un post-entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only MoE Causal LM (basada en MiniMind) |
| Parametros totales | 1.492M |
| Parametros activos | 576M por token |
| Longitud de contexto | no disponible (V5 usa 2048; V4 no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos en FP16; entrenamiento en BF16) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | .pth (PyTorch), 2.98 GB |
| Capas / hidden / heads | 16 / 1536 / 16 (KV 8, head_dim 96) |
| MoE | 8 expertos enrutados + 1 compartido, Top-2, intermediate 2048 |
| Vocabulario | 6.400 tokens |
| Precisión | BF16 entrenamiento, FP16 almacenamiento |
| Otros | Hash Routing en 3 primeras capas, SwiGLU clamping, GQA, RoPE, RMSNorm, QK-Norm |

## Arquitectura y entrenamiento

El modelo sigue la topología MiniMind: un transformer decoder-only con 16 capas, atención multi-cabeza con grouped-query attention (16 cabezas de consulta, 8 de clave/valor, head_dim 96), RoPE para codificación posicional y RMSNorm con QK-Norm para estabilidad. La capa MoE combina 8 expertos enrutados más 1 compartido, con enrutamiento Top-2 y un intermediate de 2048 por experto. Las tres primeras capas emplean Hash Routing, una técnica que fija la asignación de tokens a expertos de forma determinista para reducir el coste de enrutamiento en las capas iniciales. Se añade SwiGLU con clamping.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; de hecho, la model card indica explícitamente que se trata de pesos preentrenados sin post-entrenamiento. El vocabulario de 6.400 tokens implica una eficiencia de codificación baja (aproximadamente 1,15 caracteres por token), lo que encarece el procesamiento de emojis y emoticonos, habituales en el dominio de danmaku. La versión V5 reutiliza estos pesos como inicialización de embeddings tras expandir el vocabulario a 64.000.

## Capacidades

- Generación de texto autoregresiva en chino e inglés, orientada a continuación de secuencias más que a diálogo.
- Razonamiento básico y modelado de lenguaje derivado del preentrenamiento, sin ajuste instructivo.
- Capacidad multilingüe limitada a chino e inglés.
- No soporta tool calling ni function calling de forma nativa.
- No incorpora modo de razonamiento explícito (thinking mode), visión ni audio.
- No está diseñado para agentes multi-paso ni para seguir instrucciones complejas.
- El repositorio incluye un pool de system prompts y una plantilla de chat (chat_template_nightmare.jinja), pero el modelo no ha sido entrenado para respetarlos.

## Casos de uso

- Investigación sobre arquitecturas MoE de escala reducida: sirve como banco de pruebas para estudiar enrutamiento Top-2, Hash Routing y balanceo de expertos en un modelo de 1.492M parámetros.
- Base para post-entrenamiento: punto de partida para aplicar SFT y DPO orientados a chat en vivo, aprovechando que la licencia Apache-2.0 permite uso comercial y modificación.
- Generación de texto en dominio danmaku: continuación de comentarios y respuestas breves en chino, siempre que se realice un ajuste previo.
- Experimentación con tokenizadores compactos: permite medir el impacto de un vocabulario de 6.400 tokens en la eficiencia de codificación frente a V5 (64.000).
- Reproducción de pipelines de entrenamiento: el repositorio incluye definición del modelo, tokenizador y script de carga, útil para replicar el entrenamiento en entornos con recursos limitados.
- Estudio comparativo de generaciones: la relación documentada con V5 permite analizar cómo afecta la expansión de vocabulario y contexto a las curvas de loss (no directamente comparables entre versiones).
- Despliegue en entornos con VRAM reducida: al activar solo 576M parámetros por token, es viable en GPUs de gama media para inferencia de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 2,98 GB; con overhead de activaciones y caché KV, se estiman entre 4 y 6 GB en FP16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia en FP16; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16; con cuantización a 8 bits podría caber en 6 GB (aunque no se documentan cuantizaciones oficiales).
- Opciones de despliegue: el repositorio proporciona un script de carga con PyTorch y Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el formato .pth requiere adaptación para estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nightmare V4.0 | 1.492M | 576M | no disponible | Apache-2.0 | Hugging Face |
| MiniMind (base) | ~26M–100M según variante | denso | variable | Apache-2.0 | GitHub / HF |
| Nightmare V5 | misma topología | 576M | 2048 | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B | 1.5B | denso | 32.768 | Apache-2.0 | Hugging Face |

La comparación con MiniMind y V5 es la más directa por compartir arquitectura y linaje. Frente a modelos densos de tamaño similar como Qwen2.5-1.5B, Nightmare V4.0 activa menos parámetros por token pero carece de post-entrenamiento y de un contexto documentado, por lo que no es comparable en calidad conversacional.

## Limitaciones y advertencias

- No es apto para diálogo directo: al no tener SFT ni DPO, trata las preguntas como material de continuación de texto.
- Vocabulario de 6.400 tokens: eficiencia de codificación baja (~1,15 caracteres/token), con coste elevado en emojis y emoticonos.
- Contexto no documentado: no se especifica la longitud máxima de contexto entrenada, lo que dificulta su uso en producción.
- Riesgo de alucinación alto por ausencia de ajuste y de datos de preferencia.
- Sesgos potenciales derivados del corpus de preentrenamiento, no documentado; el dominio Bilibili puede introducir sesgos culturales y de registro.
- Idiomas limitados a chino e inglés; no se garantiza calidad en castellano.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base MiniMind y los pesos derivados deben cumplir sus atribuciones.
- Formato .pth no estándar para motores de inferencia populares; requiere conversión a safetensors o GGUF para despliegue eficiente.
- Las comparaciones de loss con V5 no son válidas por el cambio de tokenizador y contexto.

## Enlaces

- Hugging Face: https://huggingface.co/eerrtty2/NightmareV4.0
- Repositorio GitHub: https://github.com/eerrtty2-bili/NightmareV4.0
- Versión sucesora V5: https://huggingface.co/eerrtty2/NightmareV5
- Arquitectura base MiniMind: https://github.com/jingyaogong/minimind
