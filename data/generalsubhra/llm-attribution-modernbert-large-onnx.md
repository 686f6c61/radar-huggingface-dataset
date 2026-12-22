# generalsubhra/llm-attribution-modernbert-large-onnx

## Resumen

El modelo `generalsubhra/llm-attribution-modernbert-large-onnx` es una exportación a ONNX con pesos de 8 bits del clasificador de atribución de autoría `generalsubhra/llm-attribution-modernbert-large`, desarrollado por el usuario generalsubhra. Su tarea es, dado un fragmento de texto breve, predecir cuál de 18 modelos de lenguaje concretos lo generó. Se trata de una tarea de clasificación de texto multietiqueta (18 clases) construida sobre ModernBERT-large, un transformer encoder de última generación optimizado para contextos largos y despliegue eficiente.

La relevancia de esta versión concreta reside en su orientación al despliegue en navegador: un único archivo de 380 MB con pesos int8 que puede ejecutarse con Transformers.js o directamente con ONNX Runtime, sin necesidad de GPU. El modelo original completo consta de cinco folds en fp16 de 792 MB cada uno; esta build corresponde a un único fold (`fold0`) cuantizado.

La licencia es Apache 2.0, igual que el modelo base, y los datos etiquetados de entrenamiento son públicos bajo CC BY-SA 4.0. El modelo está pensado exclusivamente para inglés y para pasajes cortos de prosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el tokenizador) |
| Tipos de cuantizacion | int8 con una escala por canal de salida (pesos); activaciones y aritmética en fp32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), 380 MB |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en ModernBERT-large, orientado a clasificación de texto con 18 clases correspondientes a modelos de lenguaje concretos (`claude-fable-5`, `claude-opus-4-6`, `claude-opus-4-8`, `claude-opus-5`, `claude-sonnet-5`, `gemini-3.1-pro-preview`, `gemini-3.6-flash`, `gemini-3.7-flash`, `gemini-3.8-flash`, `glm-5.3`, `glm-5.3-flash`, `gpt-5.5`, `gpt-5.6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-6-astra`, `kimi-k3`, `qwen3.8-max`). El modelo original se entrenó en cinco folds; esta build exporta únicamente el `fold0`. Los datos de entrenamiento son pasajes etiquetados de dominio público bajo CC BY-SA 4.0, generados a partir de 30 prompts por fold y 18 modelos, con pasajes de entre 40 y 230 palabras.

La compresión aplicada es una cuantización de solo pesos: las 113 capas lineales y el embedding de tokens se almacenan como int8 con una escala por canal de salida, y un nodo `DequantizeLinear` los devuelve a fp32 al cargar el modelo. La aritmética permanece en fp32. Según el autor, la cuantización dinámica habitual de ONNX Runtime (que también redondea activaciones a 8 bits) perdía entre 6 y 8 puntos de balanced accuracy, mientras que una build de 4 bits perdía 1 punto y no cargaba en el runtime de navegador.

## Capacidades

- Clasificación de autoría: dado un pasaje en inglés, devuelve una de 18 etiquetas correspondientes a modelos de lenguaje concretos, con puntuación de confianza por clase.
- Salida top-k: soporta devolver las k clases más probables (`top_k`), útil para inspeccionar incertidumbre.
- Ejecución en navegador y en Node.js mediante Transformers.js (`dtype: "q8"`).
- Ejecución en Python mediante ONNX Runtime con el tokenizador de Hugging Face.
- No es un detector genérico de texto generado por IA: solo distingue entre las 18 clases del conjunto cerrado.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento extendido; es un clasificador puro.

## Casos de uso

- Auditoría de contenido en navegador: integrar el modelo en una extensión o aplicación web que, al pegar un fragmento de prosa en inglés, muestre las tres atribuciones más probables y su confianza, sin enviar datos a un servidor.
- Análisis de corpus mixtos: clasificar grandes conjuntos de pasajes generados por distintos modelos para estudiar diferencias de estilo entre proveedores, ejecutando el modelo en local con ONNX Runtime multihilo (0,2 s por pasaje de 110 tokens).
- Investigación en atribución de autoría: usar el clasificador como línea base o componente de un pipeline mayor (por ejemplo, combinado con el par reader de Qwen3-0.6B en la demo del autor) para estudiar confusión entre modelos hermanos.
- Filtrado previo en datasets de evaluación: etiquetar automáticamente pasajes de benchmarks para separar contribuciones por modelo antes de analizar rendimiento.
- Docencia y demostraciones: explicar en un taller cómo funciona la atribución estadística de autoría y sus límites, con una demo que corre íntegramente en el navegador.
- Monitorización de drift de estilo: comparar pasajes nuevos con la distribución aprendida para detectar cambios en las versiones de los modelos del conjunto, sabiendo que las etiquetas pueden quedar obsoletas.

## Benchmarks y rendimiento

Evaluación sobre 540 pasajes held-out del propio fold (30 prompts no vistos, 18 modelos; azar = 0,056).

| Modelo | Balanced accuracy | Top-3 accuracy | Family correct | Log loss |
|---|---|---|---|---|
| Fold en precisión completa | 0,615 | 0,906 | 0,854 | 1,36 |
| Este archivo (pesos 8 bits) | 0,611 | 0,906 | 0,852 | 1,36 |

Ambas versiones coinciden en el 98,5 % de los pasajes. El modelo completo (media de los cinco folds, evaluado out-of-fold sobre 2.699 pasajes) alcanza 0,621 de balanced accuracy. El autor advierte que estos números tienen una incertidumbre de unos 2 puntos y que son optimistas respecto a prompts nuevos.

Rendimiento de inferencia: 2 a 4 s por pasaje de 110 tokens en Chrome sobre CPU de escritorio (WebAssembly, un hilo), y 0,2 s en ONNX Runtime con todos los hilos en la misma CPU.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 380 MB, pero el runtime puede expandir los pesos a fp32 al cargar, hasta aproximadamente 1,6 GB; los móviles pueden no soportarlo.
- GPU: no requiere GPU; está diseñado para CPU.
- Consumer GPU: irrelevante para el caso de uso previsto; puede ejecutarse en cualquier equipo con CPU moderna.
- Despliegue: Transformers.js (navegador y Node.js), ONNX Runtime (Python, C++, etc.).
- Latencia: 2-4 s por pasaje de 110 tokens en navegador con WebAssembly a un hilo; 0,2 s en ONNX Runtime multihilo.
- Throughput: no disponible de forma agregada; se deduce de la latencia por pasaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (fold0 ONNX int8) | no disponible | 512 tokens | Atribución entre 18 LLM | Apache 2.0 | Hugging Face, 380 MB |
| `generalsubhra/llm-attribution-modernbert-large` | no disponible | 512 tokens | Atribución entre 18 LLM (5 folds, fp16) | Apache 2.0 | Hugging Face, 792 MB por fold |
| `generalsubhra/llm-attribution-qwen3-0.6b-pair-onnx` | no disponible | no disponible | Pair reader en la demo de atribución | no disponible | Hugging Face |
| Detectores genéricos de texto IA | variable | variable | Detección binaria IA/humano | variable | variable |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la referencia al pair reader de Qwen3-0.6B que se usa junto a este modelo en la demo del autor.

## Limitaciones y advertencias

- Conjunto cerrado: el modelo siempre responde con una de las 18 clases; texto humano, otros modelos o versiones nuevas reciben una etiqueta errónea sin aviso. No es un detector de texto generado por IA.
- Un solo fold: es algo más débil que la media de cinco folds (0,615 frente a 0,621 en precisión completa) y su benchmark se apoya en 540 pasajes, con unos 2 puntos de incertidumbre.
- Confusión entre modelos hermanos: la mayoría de errores quedan dentro del mismo proveedor; `gemini-3.7-flash` y `gemini-3.8-flash` se confunden entre sí, y `glm-5.3`, `glm-5.3-flash` y `claude-fable-5` forman otro grupo confundido.
- Solo prosa breve en inglés: entrenado y probado con pasajes de 40 a 230 palabras, truncados a 512 tokens; no se probó con código, documentos largos, otros idiomas ni texto editado o parafraseado.
- Números optimistas: las métricas son de validación cruzada sobre pasajes de la misma distribución de prompts; cabe esperar algunos puntos menos con prompts nuevos.
- Instantánea temporal: los proveedores actualizan modelos bajo el mismo nombre y los hábitos de escritura aprendidos derivarán con el tiempo.
- No apto para decisiones sobre personas: una atribución es una conjetura estadística y no debe usarse como evidencia de quién o qué escribió un texto.
- Licencia: Apache 2.0 permite uso comercial; los datos etiquetados de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y share-alike sobre derivados que redistribuyan esos datos.

## Enlaces

- Hugging Face: https://huggingface.co/generalsubhra/llm-attribution-modernbert-large-onnx
- Modelo base: https://huggingface.co/generalsubhra/llm-attribution-modernbert-large
- Pair reader Qwen3-0.6B ONNX: https://huggingface.co/generalsubhra/llm-attribution-qwen3-0.6b-pair-onnx
- Demo en navegador: https://huggingface.co/spaces/generalsubhra/llm-attribution
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
