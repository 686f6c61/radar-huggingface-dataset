# ivanessalingren/BabyKrutishka-1.1

## Resumen

BabyKrutishka 1.1 es un modelo de conversación en ruso de 8.950 millones de parámetros publicado por ivanessalingren bajo el sello LINDGREN IDEA. Se trata de un ajuste fino del modelo abliterado lukey03/Qwen3.5-9B-abliterated, que a su vez deriva de Qwen/Qwen3.5-9B. El resultado es un modelo orientado a roleplay y diálogo persona, distribuido únicamente en formato GGUF con cuantización Q5_K_M.

La arquitectura subyacente es la de Qwen3.5-9B, un transformer híbrido que combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa (Full Gated Attention) y 32 bloques MLP con activación SwiGLU. El ajuste se realizó en dos etapas: un SFT con LoRA en BF16 (r=32, alpha=64 sobre los 12 tipos de proyección) y una segunda fase de alineamiento con SimPO constitucional on-policy más un ancla NLL.

El modelo es relevante para quien necesite un asistente conversacional en ruso con un tono de personaje concreto y desplegable en hardware de consumo, ya que el GGUF Q5_K_M ocupa unos 6,05 GiB. El repositorio incluye además el pipeline completo de entrenamiento y exportación, lo que permite reproducir el proceso con un dataset propio. La licencia Apache 2.0 heredada facilita el uso comercial, aunque el dataset original de ajuste se mantiene privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet (atención lineal) + 8 capas Full Gated Attention + 32 MLP SwiGLU |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa -c 4096 |
| Tipos de cuantizacion | Q5_K_M (GGUF, ~6,05 GiB); el pipeline de exportación admite otras cuantizaciones de llama.cpp |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q5_K_M); el pipeline de entrenamiento parte de LoRA BF16 y exporta a GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5-9B: 24 capas con Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en secuencias largas, combinadas con 8 capas de atención completa con compuertas (Full Gated Attention) y 32 bloques MLP SwiGLU. Esta mezcla busca mantener la calidad de la atención clásica en las capas críticas y ganar eficiencia en el resto.

El ajuste fino se estructuró en tres fases documentadas en el directorio `training/`. La primera es un SFT con LoRA en BF16 (r=32, alpha=64) aplicado a los 12 tipos de proyección, con entropía cruzada calculada solo sobre la completación. La segunda es un SimPO constitucional on-policy con un ancla NLL, que genera escenarios automáticamente a partir de un pool de prompts categorizados (por ejemplo, "banter"). La fase 2.5 es un SimPO de preferencias interactivo opcional con interfaz de un clic. La exportación final hace un merge sin pérdida del LoRA en BF16, corrige el token EOS y genera el GGUF mediante llama.cpp. El dataset de ajuste (conversaciones de grupo) es privado y no se distribuye; el número de tokens de entrenamiento no está disponible.

## Capacidades

- Generación de texto conversacional en ruso con un tono de personaje definido (roleplay).
- Diálogo multi-turno con formato de chat basado en las etiquetas de plantilla de Qwen (`<|im_end|>`, `<|endoftext|>`).
- Razonamiento y generación de código heredados del modelo base Qwen3.5-9B, aunque no están específicamente optimizados en este ajuste.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el ajuste está orientado a conversación.
- Capacidades multilingües: limitadas al ruso según la etiqueta de idioma declarada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Roleplay y personajes conversacionales: el ajuste SimPO sobre escenarios de "banter" y su naturaleza de persona lo hacen adecuado para chatbots de entretenimiento con un tono consistente en ruso, desplegables con llama-server en una sola GPU de consumo.
- Asistente de chat en ruso para comunidades y foros: el modelo puede gestionar conversaciones multi-turno con el formato de chat de Qwen y un contexto de 4096 tokens configurado en el ejemplo de despliegue, suficiente para hilos de discusión típicos.
- Prototipado rápido de productos conversacionales en ruso: al ser un GGUF Q5_K_M de ~6 GiB, se puede servir en local con Ollama o llama.cpp sin infraestructura de GPU dedicada, lo que acelera la validación de ideas.
- Generación de diálogo para videojuegos o narrativa interactiva: el tono de personaje y la naturaleza abliterada del base permiten respuestas menos restrictivas, útil para guiones de ficción, con la advertencia de revisar el contenido generado.
- Reproducción y experimentación con pipelines de alineamiento: el repositorio incluye `train_sft.py`, `train_auto_simpo.py` y `export_gguf.py`, de modo que un equipo puede sustituir el dataset privado por uno propio y reentrenar la persona sobre Qwen3.5-9B.
- Evaluación de modelos abliterados en ruso: sirve como punto de comparación para estudiar cómo afecta el proceso de abliteración y el ajuste SimPO a la calidad conversacional y a la seguridad del modelo base.

## Benchmarks y rendimiento

La model card incluye una imagen (`benchmarks.png`) con resultados, pero los valores numéricos no están disponibles como texto en la información proporcionada. No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,05 GiB para los pesos Q5_K_M, más overhead de contexto KV; con -c 4096 y -ngl 99 se recomienda al menos 8 GiB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el segmento profesional, A100 o H100 para servir varias instancias.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM con la cuantización Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-server, como en el ejemplo de la model card), Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI requerirían pesos en safetensors, no incluidos en el repo.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| BabyKrutishka 1.1 | 8,95 B | no disponible (ejemplo a 4096) | Ruso | Apache 2.0 | GGUF Q5_K_M | Ajuste de persona/roleplay sobre Qwen3.5-9B abliterado |
| Qwen3.5-9B (base) | 8,95 B | no disponible | Multilingüe | Apache 2.0 | safetensors | Modelo generalista original, sin ajuste de persona |
| lukey03/Qwen3.5-9B-abliterated | 8,95 B | no disponible | Multilingüe | Apache 2.0 | safetensors | Variante abliterada del base, sin ajuste conversacional en ruso |

No se dispone de datos de benchmarks comparativos numéricos en la información proporcionada para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para ruso; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Al derivar de un modelo abliterado, se han eliminado o atenuado los mecanismos de rechazo del base, lo que aumenta el riesgo de generar contenido inapropiado u ofensivo; requiere filtrado y moderación en producción.
- El dataset de ajuste es privado, por lo que no se puede auditar la composición ni los sesgos introducidos durante el SFT y el SimPO.
- Riesgo de alucinación inherente a un modelo de 9 B en tareas de conocimiento factual; no debe usarse como fuente de verdad sin verificación.
- La longitud de contexto real no está documentada; el ejemplo de despliegue usa 4096 tokens, y no se confirma si soporta ventanas mayores.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-9B y del abliterado para confirmar el cumplimiento en uso comercial.
- El repositorio solo distribuye pesos GGUF; para servir con vLLM o TGI habría que convertir los pesos, y el proceso no está documentado en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivanessalingren/BabyKrutishka-1.1
- Modelo base abliterado: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
