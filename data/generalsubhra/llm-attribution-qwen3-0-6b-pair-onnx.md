# generalsubhra/llm-attribution-qwen3-0.6b-pair-onnx

## Resumen

El modelo `generalsubhra/llm-attribution-qwen3-0.6b-pair-onnx` es la exportación a ONNX con pesos de 8 bits del "pair reader" de atribución de autoría de LLM desarrollado por el usuario generalsubhra. Se trata de un clasificador de texto de 18 clases que, dada una respuesta generada y opcionalmente una segunda respuesta ("partner") al mismo prompt, predice cuál de 18 modelos de lenguaje concretos (Claude, Gemini, GPT, GLM, Kimi, Qwen) produjo el texto.

Está construido sobre Qwen3-0.6B (uno de los pliegues de un entrenamiento con LoRA fusionada, `fold0`) y empaquetado como un único archivo ONNX de 512 MB con pesos int8 por canal y aritmética fp32, pensado para ejecutarse íntegramente en navegador mediante Transformers.js o en cualquier entorno con ONNX Runtime. Su relevancia actual radica en que permite la detección de autoría de LLM en cliente, sin servidor, con una latencia de 2 a 7 segundos en CPU de escritorio con WebAssembly.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen3-0.6B con cabeza de clasificación de 18 clases (arquitectura custom, pooling de media sobre tokens del pasaje) |
| Parámetros totales | 0.6B (modelo base Qwen3-0.6B); tamaño del archivo ONNX: 512 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Partner: hasta 256 tokens; pasaje: hasta 512 tokens; total máximo aproximado de 768 tokens más el token separador |
| Tipos de cuantización | int8 con una escala por canal de salida (los pesos se expanden a fp32 al cargar); exportación ONNX con `dtype: "q8"` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo es un clasificador derivado de Qwen3-0.6B con un adaptador LoRA fusionado (un pliegue concreto, `fold0`, de un entrenamiento con validación cruzada de 5 pliegues). La entrada se compone de un "partner" truncado a 256 tokens, un token separador `<|im_start|>` (id 151644) y el pasaje a atribuir truncado a 512 tokens. El pooling está integrado en el grafo: se calcula la media del último estado oculto sobre los tokens del pasaje (los posteriores al primer `<|im_start|>`, o todos si no hay separador) y se aplica una cabeza lineal de 18 salidas.

Solo los pesos se almacenan en 8 bits (int8 con escala por canal); la aritmética se ejecuta en fp32. El modelo se entrenó para atribución de autoría de LLM con la etiqueta de clase correspondiente a 18 modelos: `claude-fable-5`, `claude-opus-4-6`, `claude-opus-4-8`, `claude-opus-5`, `claude-sonnet-5`, `gemini-3.1-pro-preview`, `gemini-3.6-flash`, `gemini-3.7-flash`, `gemini-3.8-flash`, `glm-5.3`, `glm-5.3-flash`, `gpt-5.5`, `gpt-5.6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-6-astra`, `kimi-k3` y `qwen3.8-max`. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens empleados ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto en 18 clases cerradas para atribuir la autoría de un pasaje a un modelo de lenguaje concreto.
- Modo con "partner": acepta una segunda respuesta al mismo prompt (de cualquier autor) para mejorar la precisión de la atribución.
- Modo sin partner: atribuye el pasaje de forma aislada, con menor precisión pero sin necesitar la respuesta de referencia.
- Salida de logits de 18 valores, aptos para combinar con otros clasificadores (por ejemplo, la media de vectores de probabilidad con el build de ModernBERT).
- Ejecución en navegador vía Transformers.js (WebAssembly) y en Python/Node vía ONNX Runtime.
- Soporte de batching con padding a la derecha y attention_mask de unos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Detección de autoría en formularios web: integrar el modelo en una página con Transformers.js para clasificar respuestas de usuarios en el cliente, sin enviar datos a un servidor, gracias a su ejecución en WebAssembly.
- Moderación de contenido generado: en plataformas que admiten contribuciones de múltiples LLM, usar el clasificador para etiquetar automáticamente fragmentos y auditar qué modelo produjo cada texto.
- Investigación sobre huellas de LLM: en estudios de atribución, combinar este clasificador con el build de ModernBERT (media de probabilidades) para obtener una precisión equilibrada de 0.631 con partner y 0.607 sin partner.
- Aplicaciones de escritorio o extensiones de navegador: desplegar el archivo ONNX de 512 MB en una extensión o app Electron para analizar textos sin conexión, con latencia de 0.3 a 0.5 s en ONNX Runtime con todos los hilos.
- Verificación de integridad en pipelines de evaluación: clasificar respuestas de distintos modelos en un benchmark interno y comprobar que las etiquetas coinciden con el modelo declarado.
- Forense de contenido educativo: analizar ensayos o tareas para estimar el modelo que los generó y apoyar procesos de revisión académica.
- Selección de modelo en producción: usar el clasificador como filtro previo para decidir si un texto cumple las políticas de uso de un proveedor concreto antes de publicarlo.

## Benchmarks y rendimiento

Evaluación sobre 540 pasajes de validación del pliegue (`fold0`: 30 prompts no vistos, 18 modelos, azar 0.056). La fila "full precision" corresponde al mismo pliegue en PyTorch sobre las mismas entradas.

| Configuración | Modelo | Balanced accuracy | Top-3 accuracy | Family correct | Log loss |
|---|---|---|---|---|---|
| Con partner | Pliegue en precisión completa | 0.602 | 0.907 | 0.839 | 1.17 |
| Con partner | Este archivo (8-bit) | 0.593 | 0.902 | 0.835 | 1.17 |
| Sin partner | Pliegue en precisión completa | 0.535 | 0.883 | 0.820 | 1.30 |
| Sin partner | Este archivo (8-bit) | 0.530 | 0.881 | 0.817 | 1.31 |

El archivo de 8 bits coincide con la precisión completa en el 98.0 % de los pasajes con partner y en el 98.0 % sin partner. En validación cruzada sobre los cinco pliegues (2,699 pasajes) el lector alcanza 0.610 con partner y 0.570 sin partner. Combinado con el build de ModernBERT (media simple de los vectores de probabilidad) sobre los mismos 540 pasajes: 0.631 balanced accuracy con partner y 0.607 sin partner (ModernBERT solo: 0.611); sin partner el log loss mejora a 1.13 frente a 1.36.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo ONNX pesa 512 MB; el runtime puede expandir los pesos a fp32 al cargar (hasta ~2 GB). En telefonos puede no caber.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cualquier GPU con ~2 GB de memoria libre puede ejecutar ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090), aunque el caso de uso principal es CPU.
- Despliegue: Transformers.js (navegador vía WebAssembly y Node.js), ONNX Runtime en Python. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: 2 a 7 s por pasaje en Chrome sobre CPU de escritorio (WebAssembly, un hilo; el partner añade tokens y la misma entrada varió por un factor de dos entre sesiones en un mismo PC); 0.3 a 0.5 s en ONNX Runtime sobre la misma CPU con todos los hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Balanced accuracy (con partner) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B pair reader ONNX 8-bit) | 0.6B | 256 partner + 512 pasaje | 0.593 (pliegue fold0) | Apache 2.0 | Hugging Face, Transformers.js, ONNX Runtime |
| `generalsubhra/llm-attribution-modernbert-large-onnx` | no disponible (ModernBERT-large) | no disponible | 0.611 (solo, 540 pasajes) | no disponible | Hugging Face, navegador |
| `generalsubhra/llm-attribution-qwen3-0.6b-pair` (precisión completa) | 0.6B | 256 partner + 512 pasaje | 0.602 (pliegue fold0) | Apache 2.0 | Hugging Face, PyTorch |

## Limitaciones y advertencias

- Conjunto cerrado: el modelo siempre responde con una de las 18 clases; no detecta modelos fuera de esa lista ni indica "desconocido".
- Solo inglés: el entrenamiento y la evaluación son en inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de confusión entre modelos de la misma familia: la precisión top-1 es moderada (0.593 con partner), aunque la top-3 alcanza 0.902.
- La precisión del pliegue evaluado (0.602 con partner) está por debajo de la media de los cinco pliegues (0.610), por lo que las cifras pueden variar según el pliegue.
- Sin partner, la precisión equilibrada cae a 0.530 y el modelo no mejora la exactitud de ModernBERT, aunque sí calibra mejor (log loss 1.13 frente a 1.36 tras la media).
- Consumo de memoria: el runtime puede expandir los pesos a fp32 (~2 GB), lo que puede impedir su uso en móviles.
- Arquitectura custom: Transformers.js muestra un aviso de clase de modelo desconocida y debe cargarse mediante la clase base.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan restricciones adicionales del autor.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni ejecutar herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/generalsubhra/llm-attribution-qwen3-0.6b-pair-onnx
- Modelo base (precisión completa): https://huggingface.co/generalsubhra/llm-attribution-qwen3-0.6b-pair
- Build de ModernBERT en navegador: https://huggingface.co/generalsubhra/llm-attribution-modernbert-large-onnx
- Demo en vivo: https://huggingface.co/spaces/generalsubhra/llm-attribution
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
