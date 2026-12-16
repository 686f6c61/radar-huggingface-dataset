# Bayhakl1/MiniGrimm-Social

## Resumen

MiniGrimm-Social es un modelo de lenguaje de 48,29 millones de parámetros (42,00 millones sin contar los embeddings) desarrollado por Bayhakl1 como especialización del modelo base MiniGrimm. No está pensado como un asistente conversacional genérico, sino como un motor de simulación social: genera publicaciones, respuestas y citas de personajes (NPC) en feeds de redes sociales simuladas, con roles, estilos y relaciones definidos mediante un protocolo de control compacto denominado `[SIM]`.

El modelo se ha post-entrenado con ajuste fino supervisado de parámetros completos (SFT) y optimización directa de preferencias en política (DPO), lo que reduce la perplejidad en el dominio social de 84,46 a 21,40 y elimina el sangrado de acotaciones de rol (por ejemplo, descripciones entre asteriscos) que aparece en modelos pequeños de propósito general. Su relevancia actual radica en que cabe y se ejecuta completamente en CPU de consumo y dispositivos móviles: el GGUF Q8_0 incluido ocupa 49,6 MB y alcanza entre 350 y 480 tokens por segundo en una CPU de 4 hilos.

Usa el diseño de pesos estándar de `Qwen3ForCausalLM` (28 capas, `d_model = 384`, GQA con QK-Norm), por lo que se carga de forma nativa en `transformers` sin código personalizado y funciona directamente en `llama.cpp`. La ventana de contexto es de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (`Qwen3ForCausalLM`), 28 capas, `d_model = 384`, GQA con QK-Norm |
| Parametros totales | 48.292.736 (42,00 M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF Q8_0 incluido (49,6 MB); BF16 (96,6 MB); el modelo base se distribuye en FP32 (193 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Bayhakl1/MiniGrimm y conserva su arquitectura causal estándar de tipo Qwen3: 28 capas, dimensión oculta de 384, atención con query grouping (GQA) y normalización QK-Norm. No emplea mezcla de expertos ni mecanismos de estado recurrente; el tamaño reducido (48,29 M de parámetros totales, 42,00 M sin embeddings) es el factor que permite la inferencia en CPU y móvil.

El post-entrenamiento combina SFT de parámetros completos con DPO en política. La model card indica que durante el SFT se incluyó aproximadamente un 5 % de repeticiones conversacionales generales para preservar la capacidad de responder preguntas casuales sin el protocolo `[SIM]`. La innovación principal no es arquitectónica sino de protocolo: en lugar de instrucciones libres en el prompt de sistema, se usa un encabezado `[SIM]` con campos `mode` (`post`, `reply`, `quote`), `arch` (arquetipo del personaje), `style` (dos o tres rasgos de tono) y `rel` (`ally`, `rival`, `chaotic`, `neutral`). Cada respuesta empieza con una etiqueta de actitud de tres caracteres (`[+]`, `[-]`, `[!]`, `[~]`) que la aplicación anfitriona puede parsear de forma determinista para actualizar grafos de relaciones, contadores de likes o ratios.

## Capacidades

- Generación de texto en inglés orientada a publicaciones de feed social, respuestas directas y citas con comentario.
- Simulación de personajes (NPC) con arquetipo y estilo definidos por el usuario en el prompt de sistema.
- Emisión determinista de etiquetas de actitud (`[+]`, `[-]`, `[!]`, `[~]`) al inicio de cada respuesta, con una tasa de acierto del 100 % según la model card.
- Terminación limpia del turno con `[|end|]` en el 100 % de los casos a temperatura 0,5 (frente al 40 % del modelo base).
- Soporte de respuestas anidadas de un salto (comentario sobre comentario) en modo `reply`.
- Conversación casual sin protocolo `[SIM]` (preguntas y respuestas simples), preservada por el replay conversacional del SFT.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como inglés.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Videojuegos con NPC en línea: el motor del juego genera un prompt `[SIM]` con el arquetipo y la relación del personaje respecto al jugador, y el modelo produce una respuesta con etiqueta de actitud que actualiza el grafo de reputación del NPC sin lógica adicional.
- Simulación de redes sociales de un jugador: cada tick del feed se genera con `mode=post` a partir de una tendencia (`trend: ...`), produciendo publicaciones autónomas de decenas de personajes en CPU de consumo.
- Feed multi-personaje caótico: en modo `quote` o `reply` con `rel=chaotic` o `rel=rival`, el modelo genera comentarios sarcásticos o conspirativos coherentes con el estilo del personaje, útil para prototipos de juegos sociales.
- Inferencia en dispositivo móvil: el GGUF Q8_0 de 49,6 MB y la ventana de 512 tokens lo hacen apto para aplicaciones móviles o embebidas que necesiten generar texto sin conexión y sin GPU.
- Generación de contenido de rol para prototipado rápido: desarrolladores que necesiten un feed sintético de publicaciones y respuestas con personalidades distintas pueden generar lotes en CPU a 350-480 tokens por segundo.
- Pruebas de sistemas de moderación o análisis de sentimiento: la etiqueta de actitud explícita permite construir conjuntos etiquetados de publicaciones sintéticas con polaridad conocida para evaluar clasificadores.
- Chatbot casual de baja latencia: el replay conversacional del 5 % permite usar el modelo para preguntas y respuestas simples en inglés, aunque fuera de su dominio principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas internas comparando el modelo con su base:

| Metrica | Base MiniGrimm | MiniGrimm-Social |
|---|---|---|
| Perplejidad en validación del dominio social | 84,46 | 21,40 |
| Emision correcta de etiqueta de actitud | 0,0 % | 100,0 % |
| Terminacion limpia con `[|end|]` (temp=0,5) | 40,0 % | 100,0 % |
| Sangrado de acotaciones de rol | Frecuente en personas | 0,0 % |
| Formato de distribucion | safetensors FP32 (193 MB) | BF16 (96,6 MB) + GGUF Q8_0 (49,6 MB) |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en BF16 (96,6 MB de pesos más activaciones y caché KV para 512 tokens); aproximadamente 50 MB de pesos en GGUF Q8_0.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) ejecuta el modelo sin dificultad, pero el caso de uso principal es CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, y también en CPU de 4 hilos y dispositivos móviles.
- Opciones de despliegue: `transformers >= 4.51.0` (nativo, sin `trust_remote_code`), `llama.cpp` con el GGUF Q8_0 incluido y, según las etiquetas del Hub, `text-generation-inference` y endpoints compatibles.
- Latencia y throughput estimados: 350-480+ tokens por segundo en CPU de 4 hilos con el GGUF Q8_0, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio social | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniGrimm-Social | 48,29 M (42,00 M sin embeddings) | 512 tokens | Perplejidad 21,40; etiqueta de actitud 100 % | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| MiniGrimm (base) | 48,29 M (mismo esqueleto) | 512 tokens | Perplejidad 84,46; etiqueta de actitud 0 % | Apache 2.0 | Hugging Face (safetensors FP32) |
| Modelos de chat pequeños de propósito general (sub-50M) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no está disponible en la información proporcionada; la única referencia cuantitativa publicada es frente al modelo base MiniGrimm.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; al entrenarse en inglés y en un dominio de simulación social, puede reproducir estereotipos propios de los arquetipos incluidos en los prompts.
- Riesgo de alucinación: alto en conocimiento factual, ya que es un modelo de 48 M de parámetros especializado en generación social y no en recuperación de hechos.
- Limitaciones de contexto: ventana de 512 tokens; las conversaciones o hilos más largos deben truncarse o resumirse antes de la inferencia.
- Limitaciones de idioma: solo inglés; no hay garantía de coherencia en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Bayhakl1/MiniGrimm, cuyas condiciones deben verificarse antes de redistribuir.
- Caveat de producción: el modelo depende del protocolo `[SIM]` para su comportamiento esperado; fuera de ese formato solo se ha preservado aproximadamente un 5 % de conversación general durante el SFT, por lo que el rendimiento como asistente genérico será limitado.
- El parseo de la etiqueta de actitud debe tolerar respuestas sin etiqueta o con texto adicional; la model card incluye una función de parseo de referencia que conviene reutilizar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las métricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bayhakl1/MiniGrimm-Social
- Modelo base: https://huggingface.co/Bayhakl1/MiniGrimm
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
