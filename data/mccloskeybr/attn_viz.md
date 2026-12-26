# mccloskeybr/attn_viz

## Resumen

`mccloskeybr/attn_viz` es un modelo de lenguaje decoder-only de 69,6 millones de parámetros entrenado desde cero por el usuario mccloskeybr con un propósito exclusivamente educativo: servir como motor de un visualizador interactivo de mecanismos de atención en navegador. No es un modelo de uso general, sino una herramienta de inspección que expone tensores intermedios (puntuaciones de atención pre-softmax, pesos post-softmax, estados ocultos por capa y máscara de ablación de cabezas) para que quien lo use pueda entender cómo funciona la atención.

El diseño es deliberadamente didáctico y evita las técnicas de los modelos fundacionales actuales: no emplea RoPE, GQA, SwiGLU, RMSNorm ni atención de ventana deslizante. Usa codificación posicional sinusoidal, Pre-LayerNorm, proyecciones explícitas `W_q`, `W_k`, `W_v` y `W_o`, un MLP GELU de dos capas y embeddings atados. La arquitectura tiene 12 capas, 10 cabezas, `d_model = 640`, `d_head = 64` y una longitud de contexto de 512 tokens con un tokenizador BPE a nivel de byte de 16.384 tokens.

Se entrenó durante aproximadamente 10.750 millones de tokens en tres fases de warmup-stable-decay sobre texto en inglés procedente de FineWeb-Edu, Cosmopedia-v2, Wikipedia, Simple Wikipedia, FineMath-4plus y TinyStories, alcanzando una pérdida de validación final de 2,48 (perplejidad 11,96). Su relevancia radica en que democratiza la visualización de la atención en un formato ligero (ONNX int8 de unos 69 MB ejecutable con `onnxruntime-web` en WASM) sin necesidad de infraestructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (sin RoPE, GQA, SwiGLU, RMSNorm ni sliding-window) |
| Parámetros totales | 69,6 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | Weight-only int8 (opset 17 `DequantizeLinear`, activaciones float32); checkpoint PyTorch en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_69m.onnx`, ~69 MB) y PyTorch (`model_69m.pt`, ~265 MB) |

Especificaciones adicionales de la arquitectura: 12 capas, 10 cabezas de atención, `d_model = 640`, `d_head = 64`, tokenizador Byte-Level BPE de 16.384 tokens, codificación posicional sinusoidal, Pre-LayerNorm, MLP GELU de dos capas con expansión 4x y embeddings atados.

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de transformer decoder-only con atención multi-cabeza completa. Cada capa contiene Pre-LayerNorm, proyecciones separadas `W_q`, `W_k`, `W_v` y `W_o`, y un MLP de dos capas con activación GELU y factor de expansión 4x. Los embeddings de entrada y salida están atados. La elección de codificación posicional sinusoidal en lugar de RoPE y de RMSNorm en lugar de LayerNorm estándar (precisamente el contrario) responde al objetivo didáctico de mantener la arquitectura fácil de inspeccionar manualmente.

El entrenamiento consumió aproximadamente 10,750B tokens en tres fases warmup-stable-decay sobre un corpus en inglés compuesto por FineWeb-Edu, Cosmopedia-v2, Wikipedia, Simple Wikipedia, FineMath-4plus y TinyStories. No se menciona RLHF, DPO ni ningún tipo de ajuste por instrucciones. La pérdida de validación final es de 2,48, equivalente a una perplejidad de 11,96.

La innovación principal no está en la arquitectura sino en la interfaz de inferencia: el grafo ONNX expone como salidas los `logits` (`[1, T, 16384]`), las puntuaciones de atención pre-softmax (`attn_scores`, `[12, 10, T, T]`), los pesos post-softmax (`attn_weights`, `[12, 10, T, T]`) y los estados ocultos del flujo residual (`hidden_states`, `[26, T, 640]`, que incluyen embedding de token, post-codificación posicional y estados post-atención y post-MLP de cada capa). Además acepta una entrada `head_mask` (`[12, 10]`) que permite poner a cero la salida de cabezas concretas antes de `W_o` para realizar experimentos de ablación de cabezas directamente en el navegador.

## Capacidades

- Generación de texto autoregresiva en inglés con ventanas de hasta 512 tokens.
- Inspección de patrones de atención: pesos pre-softmax y post-softmax por capa y cabeza.
- Ablación de cabezas de atención mediante la entrada `head_mask`.
- Extracción de estados ocultos intermedios por capa (26 estados del flujo residual).
- Razonamiento básico y generación de código o matemáticas elementales, limitada por el tamaño (69,6 M parámetros) y por no estar ajustado a instrucciones.
- Ejecución en navegador vía `onnxruntime-web` sobre WASM.
- No dispone de tool calling, function calling, modo thinking, visión, audio ni capacidades de agente; no es un modelo ajustado a instrucciones.

## Casos de uso

- Visualización educativa de mecanismos de atención: el grafo ONNX expone directamente `attn_scores` y `attn_weights` por capa y cabeza, de modo que una web de docencia puede renderizar mapas de calor de la atención sobre una frase de entrada.
- Experimentos de ablación de cabezas: gracias a la entrada `head_mask`, un investigador o estudiante puede desactivar cabezas concretas y observar el impacto en la salida o en la perplejidad sin reentrenar ni modificar el modelo.
- Enseñanza de transformers sin infraestructura: al ejecutarse sobre WASM con apenas 69 MB de pesos int8, se puede cargar en un navegador para mostrar paso a paso cómo se generan los estados ocultos y cómo evolucionan las representaciones.
- Análisis de flujo residual: los 26 tensores de `hidden_states` permiten trazar cómo cambia la norma de la representación a lo largo de las capas, útil para explicar Pre-LayerNorm y el efecto de las conexiones residuales.
- Prototipado rápido de demos docentes: proyectos de blog o asignaturas de NLP pueden integrar el modelo como componente interactivo ligero sin depender de GPU ni de APIs externas.
- Estudio comparativo del efecto de codificación posicional sinusoidal frente a alternativas modernas: al carecer de RoPE, es un caso controlado para comparar patrones posicionales con modelos actuales en elicitaciones didácticas.
- Generación de continuaciones cortas en inglés con TinyStories: la inclusión de TinyStories en el corpus lo hace razonablemente competente en textos narrativos simples, útil como demo de longitud corta en el visualizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de entrenamiento reportado es pérdida de validación 2,48 / perplejidad 11,96; no se reportan MMLU, HumanEval, GSM8K ni otras evaluaciones.

## Requisitos de hardware

- Inferencia con el grafo ONNX int8 (~69 MB): cabe holgadamente en CPU mediante `onnxruntime-web` sobre WASM, sin GPU.
- Checkpoint PyTorch (265 MB): carga en precisión completa en CPU o en cualquier GPU de 2 GB o más.
- GPU recomendadas: no aplica en la práctica; cualquier RTX 4090, A100, H100 o incluso integrada puede ejecutarlo sobradamente. Se trata de un modelo de menos de 0,1 B, muy por debajo de los umbrales de consumo de VRAM habituales.
- Opciones de despliegue: `onnxruntime-web` (WASM) en navegador como destino principal; también `onnxruntime` en Python o el módulo `transformer.py` con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| mccloskeybr/attn_viz | 69,6 M | 512 | Inglés | MIT | Educación / visualización de atención |
| GPT-2 small (referencia arquitectónica) | 124 M | 1024 | Inglés | MIT | LM de propósito general |
| SmolLM-135M (referencia de tamaño cercano) | 135 M | 8192 | Inglés | Apache-2.0 | LM de propósito general |
| TinyStories-33M (referencia de tamaño menor) | 33 M | 512 | Inglés | MIT / según variante | LM narrativo para entrenamiento educativo |

La comparativa con modelos similares no está documentada en la información proporcionada; las cifras anteriores de GPT-2 small, SmolLM-135M y TinyStories son puntos de referencia de categoría y no aparecen citadas en la model card.

## Limitaciones y advertencias

- No está ajustado a instrucciones: no debe esperarse formato de respuesta tipo chat ni seguimiento fiable de consignas complejas.
- Puede cometer errores factuales; la propia model card lo advierte.
- Entrenado exclusivamente en inglés; no se garantiza calidad en otros idiomas.
- Ventana de contexto limitada a 512 tokens, lo que descarta tareas de contexto largo.
- Ausencia deliberada de técnicas modernas (RoPE, GQA, SwiGLU, RMSNorm, sliding-window), lo que lo hace estructuralmente inferior a modelos actuales de tamaño similar en calidad de generación.
- En el uso previsto (visualización y docencia) no supone un riesgo; en producción como LM de propósito general no es adecuado.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright. Aun así, por su carácter educativo y tamaño reducido no se recomienda su uso en aplicaciones de producción reales.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la información; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mccloskeybr/attn_viz
- Repositorio unificado con pesos PyTorch, ONNX y `transformer.py`: contenido en el propio repositorio de Hugging Face del modelo.
- Datasets citados en la model card: HuggingFaceFW/fineweb-edu, HuggingFaceTB/smollm-corpus, wikimedia/wikipedia, HuggingFaceTB/finemath, roneneldan/TinyStories.
