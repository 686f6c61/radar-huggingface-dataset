# Bayhakl1/MiniGrimm-Social

## Resumen

MiniGrimm-Social es un modelo de lenguaje de 48,29 millones de parámetros (42,00 M sin contar embeddings) desarrollado por Bayhakl1 como especialización del modelo base MiniGrimm. Está post-entrenado mediante SFT de parámetro completo y DPO on-policy para una tarea muy concreta: simular feeds de redes sociales, timelines de NPC y conversaciones multi-personaje en videojuegos o aplicaciones offline. No es un chatbot de propósito general, sino un modelo de dominio orientado a generar publicaciones y respuestas con arquetipo, tono y relación social controlados.

Técnicamente emplea el layout de pesos de `Qwen3ForCausalLM` (28 capas, `d_model = 384`, GQA con QK-Norm), por lo que carga de forma nativa en `transformers` sin `trust_remote_code`. Su ventana de contexto es de 512 tokens, suficiente para el protocolo `[SIM]` que define el autor y que mantiene prompts y respuestas en torno a 60-140 tokens. Se distribuye en safetensors BF16 (96,6 MB) y un GGUF Q8_0 de 49,6 MB que rinde a 350-480 tokens por segundo en CPU de 4 hilos.

Su relevancia radica en el nicho: modelos sub-50M que sustituyen el prompt libre por un protocolo estructurado (`mode`, `arch`, `style`, `rel`) y etiquetas de actitud (`[+]`, `[-]`, `[!]`, `[~]`) para que un motor de juego pueda actualizar grafos de relación de forma determinista. La licencia CC-BY-NC-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (`Qwen3ForCausalLM`), 28 capas, `d_model = 384`, GQA + QK-Norm |
| Parametros totales | 48.292.736 (48,29 M); 42,00 M sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (49,6 MB incluido en el repo); safetensors BF16 (96,6 MB); FP32 disponible en el modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

MiniGrimm-Social hereda la arquitectura del modelo base MiniGrimm, un transformer causal denso con layout compatible con Qwen3: 28 capas, dimensión de modelo 384, atención con query-key normalization y grouped-query attention. Al usar el mismo esquema de pesos que `Qwen3ForCausalLM`, no requiere código de modelado personalizado y funciona en `transformers >= 4.51.0` con su plantilla Jinja de chat integrada.

El post-entrenamiento combina dos fases: SFT de parámetro completo sobre el dominio social y DPO on-policy para alinear las respuestas con preferencias de actitud y formato. El autor indica que se conserva aproximadamente un 5 % de replay conversacional general durante el SFT para no perder del todo la capacidad de Q&A casual sin system prompt. El efecto declarado sobre el modelo base es notable en el dominio: la perplejidad de validación social baja de 84,46 a 21,40, la tasa de emisión correcta de etiquetas de actitud pasa de 0,0 % a 100,0 %, y la terminación limpia con `<|end|>` a temperatura 0,5 pasa de 40,0 % a 100,0 %. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto breve (1-2 frases) orientada a publicaciones y respuestas de redes sociales.
- Protocolo `[SIM]` con campos `mode` (`post`, `reply`, `quote`), `arch` (arquetipo), `style` (2-3 rasgos de tono) y `rel` (`ally`, `rival`, `chaotic`, `neutral`).
- Emisión determinista de etiquetas de actitud al inicio de cada respuesta: `[+]` (apoyo), `[-]` (sarcasmo o confrontación), `[!]` (reacción exagerada o conspirativa), `[~]` (neutral o deadpan).
- Soporte de estímulos de tendencia autónoma (`trend: ...`), respuestas directas (`@usuario: ...`) y comentarios anidados de un salto (`-> @usuario: ...`).
- Terminación consistente con `<|end|>` para facilitar el parseo en motores de juego.
- Replay conversacional general (~5 %) que permite Q&A casual sin system prompt.
- Capacidad multilingüe limitada: solo inglés.
- Sin soporte declarado de tool calling, function calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Simulación de feed social en videojuegos single-player: el motor envía un `trend` y un arquetipo y recibe una publicación con etiqueta de actitud, que se usa para actualizar un contador de likes o un grafo de relaciones.
- NPC con timeline viva: cada NPC mantiene su arquetipo y estilo en el system prompt y recibe estímulos del jugador en modo `reply`, generando comentarios coherentes con su personalidad sin salirse del personaje.
- Sistemas de reputación y "ratio" deterministas: la etiqueta `[+]`, `[-]`, `[!]` o `[~]` permite al motor aplicar reglas cuantitativas (subir o bajar relación, disparar eventos) sin analizar el texto con otro modelo.
- Prototipado rápido de mecánicas sociales: al caber en CPU y móvil, permite iterar sobre diseño de feeds y personalidades sin infraestructura GPU.
- Generación de contenido de relleno en mundos abiertos: posts autónomos de fondo para dar sensación de actividad en un mundo simulado, con coste de cómputo mínimo.
- Herramientas de escritura creativa para guiones de redes ficticias: generación de hilos y respuestas con tono controlado (sarcástico, wholesome, conspirativo) para guionistas o diseñadores narrativos.
- Evaluación de pipelines de agentes sociales: banco de pruebas barato para estudiar cómo se propagan rumores o se forman alianzas entre personajes en un grafo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparación con el modelo base MiniGrimm):

| Metrica | Base MiniGrimm | MiniGrimm-Social |
|---|---|---|
| Perplejidad de validación en dominio social | 84,46 | 21,40 |
| Emisión correcta de etiqueta de actitud | 0,0 % | 100,0 % |
| Terminación limpia con `<\|end\|>` (temp=0,5) | 40,0 % | 100,0 % |
| Fuga de direcciones de escena o emotes | Frecuente | 0,0 % |
| Formato de pesos y tamano | Safetensors FP32 (193 MB) | BF16 96,6 MB + GGUF Q8_0 49,6 MB |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (96,6 MB de pesos más overhead de activaciones y KV cache); en Q8_0 GGUF alrededor de 50 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo no requiere GPU y está pensado para CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, y también en móvil y dispositivos embebidos.
- Opciones de despliegue: `transformers >= 4.51.0` (nativo, sin `trust_remote_code`), `llama.cpp` con el GGUF Q8_0 incluido, y `text-generation-inference` por los tags del repo.
- Latencia y throughput estimados: 350-480+ tokens por segundo en CPU de 4 hilos con el GGUF Q8_0, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniGrimm-Social | 48,29 M | 512 | Simulación social con protocolo `[SIM]` | CC-BY-NC-4.0 | Hugging Face (safetensors + GGUF) |
| MiniGrimm (base) | ~48 M | No disponible | LLM tiny de propósito general | No disponible | Hugging Face |
| Qwen3 (familia) | Desde ~0,6 B | Hasta 32 K en variantes mayores | LLM generalista multilingüe | Apache 2.0 en la mayoría de variantes | Hugging Face |
| SmolLM2-135M | 135 M | 8 K | LLM generalista en inglés | Apache 2.0 | Hugging Face |

La comparación directa con modelos generalistas no es del todo justa: MiniGrimm-Social sacrifica amplitud por control de dominio y por tamaño mínimo. Frente a SmolLM2-135M o variantes pequeñas de Qwen3, su ventaja es el coste de cómputo y la salida estructurada; su desventaja es el contexto reducido, el idioma único y la licencia no comercial.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin permiso del autor.
- Solo inglés; no hay soporte declarado de otros idiomas.
- Ventana de contexto de 512 tokens, insuficiente para conversaciones largas o documentos.
- Especializado en dominio social: el rendimiento fuera del protocolo `[SIM]` es limitado y depende del replay conversacional residual.
- Riesgo de alucinación y de deriva de personaje si el prompt no sigue el formato esperado.
- No dispone de tool calling, visión, audio ni modo de razonamiento.
- El parseo de la etiqueta de actitud debe hacerse con expresiones regulares tolerantes; el autor proporciona un ejemplo de función `parse_sim_output`.
- Los datos de benchmarks se limitan a métricas internas del dominio; no hay evaluación en tareas generales.
- Modelo de autor individual con pocas descargas (686) y un solo like en el momento de la consulta: no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bayhakl1/MiniGrimm-Social
- Modelo base: https://huggingface.co/Bayhakl1/MiniGrimm
- Repositorio de `transformers`: https://github.com/huggingface/transformers
- `llama.cpp`: https://github.com/ggerganov/llama.cpp
