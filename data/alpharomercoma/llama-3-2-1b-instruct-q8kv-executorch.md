# alpharomercoma/Llama-3.2-1B-Instruct-q8kv-ExecuTorch

## Resumen

Llama-3.2-1B-Instruct-q8kv-ExecuTorch es una exportación experimental del modelo Llama 3.2 1B Instruct de Meta al formato `.pte` de ExecuTorch, preparada por el usuario alpharomercoma para ejecución en CPU mediante el backend XNNPACK. Su rasgo diferencial es que la caché KV se almacena en int8 (mediante `quantize_kv_cache` de ExecuTorch) en lugar de fp32, lo que reduce el consumo de memoria residente y acelera la decodificación en dispositivos móviles.

El modelo base es un transformer decoder-only de 1.000 millones de parámetros con ventana de contexto de 128.000 tokens en su versión original; esta exportación concreta está construida únicamente para una ventana de 2.048 tokens. Los pesos se cuantizan a 4 bits con GPTQ (grupo 32), las activaciones a int8 dinámico y los embeddings a int8, siguiendo el esquema de otras exportaciones ExecuPack.

Es relevante porque demuestra una técnica práctica para reducir el coste de memoria de la caché KV en inferencia local sobre móviles, un cuello de botella habitual en modelos de 1B. El autor lo etiqueta explícitamente como experimento, no como modelo publicado de ExecuPack, y las mediciones proceden de una única familia de teléfonos y una muestra pequeña.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), exportado a ExecuTorch con backend XNNPACK |
| Parámetros totales | 1.000 millones (modelo base Llama-3.2-1B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en esta exportación (el modelo base soporta 128.000) |
| Tipos de cuantización | Pesos 4-bit GPTQ (grupo 32), activaciones int8 dinámico, embeddings int8, caché KV int8 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Llama 3.2 Community License (etiqueta `llama-3.2`, campo `license: other`) |
| Formato de pesos | `.pte` (ExecuTorch) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta; esta ficha no dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

La innovación de esta exportación está en la inferencia: la caché KV se cuantiza a int8 mediante la utilidad `quantize_kv_cache` de ExecuTorch, y el grafo se compila para CPU con XNNPACK. La anchura de la caché forma parte del propio archivo `.pte`, por lo que no existe un interruptor en tiempo de ejecución para cambiarla. El autor verificó la exportación con ExecuTorch 1.5.1 mediante una prueba de humo en host (generación greedy con el `TextLLMRunner` en C++).

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (no se detallan idiomas concretos en la información disponible).
- Razonamiento y respuesta a instrucciones, heredados de la variante Instruct de Llama 3.2.
- Generación de código y matemáticas básicas propias de un modelo de 1B.
- Ejecución en CPU de dispositivos móviles arm64 (Android) mediante ExecuTorch y XNNPACK.
- Carga con `LlmModule` de ExecuTorch o con ExecuServe (`execuserve --model <carpeta>`), colocando `tokenizer.json` junto al `.pte`.
- No se documentan tool calling, function calling, modo thinking, visión ni audio en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en móvil: el modelo cabe en un `.pte` de aproximadamente 1 GB y se ejecuta en CPU arm64, lo que permite respuestas locales sin conexión en un teléfono MediaTek Dimensity con Android 16.
- Autocompletado y resumen de notas en aplicaciones Android: con 2.048 tokens de ventana se pueden procesar notas breves o correos y generar resúmenes en el propio dispositivo.
- Clasificación y etiquetado de texto en el borde: tareas de categorización de mensajes o comentarios que no requieren contexto largo y se benefician de la caché KV en int8 para reducir memoria residente (1.057 MB tras la carga según la medición del autor).
- Prototipado de pipelines ExecuTorch: sirve como referencia para validar la cuantización de caché KV y el flujo de exportación antes de integrar un modelo en una aplicación móvil.
- Chat de soporte de bajo coste en dispositivos con recursos limitados: la decodificación a unos 40 tok/s en el teléfono probado permite interacciones en tiempo real para respuestas cortas.
- Evaluación de calidad de cuantización: útil para investigadores que comparan la degradación de la caché int8 frente a fp32 en distintos niveles de profundidad de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de inferencia:

| Medición | Valor |
|---|---|
| Generación en MediaTek Dimensity (arm64, Android 16, CPU) | 47 tokens a ~40 tok/s, respuesta coherente |
| Decodificación con caché int8 vs fp32 (estudio en tres teléfonos Android, profundidad 1,9k) | 40 → 56 tok/s |
| Prefill con caché int8 vs fp32 (primeros 2k tokens) | 335 → 336 tok/s (sin cambios) |
| Memoria residente tras carga, int8 vs fp32 | 1.156 → 1.057 MB |
| KL por token frente al modelo fp32 de Hugging Face, profundidad 1,9k | −0,011 (IC 95%: −0,020 a −0,001) |
| KL por token a profundidad 32,5k (fuera de esta ventana) | +0,028 (peor con int8) |

El autor advierte que estas cifras proceden de una sola familia de teléfonos y una muestra pequeña, y deben considerarse provisionales.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,0 GB; la memoria residente medida tras la carga en teléfono es de 1.057 MB con caché int8.
- GPU recomendadas: no aplica; la exportación está orientada a CPU con XNNPACK.
- Compatibilidad con GPU de consumo: no disponible para esta exportación concreta (está compilada para CPU).
- Opciones de despliegue: ExecuTorch (`LlmModule`), ExecuServe 0.1.2 (`execuserve --model <carpeta>`), con `tokenizer.json` junto al `.pte`.
- Latencia y throughput: ~40 tok/s en decodificación y ~335 tok/s en prefill sobre un MediaTek Dimensity con Android 16; en el estudio comparativo, 56 tok/s de decodificación con caché int8 frente a 40 tok/s con fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-q8kv-ExecuTorch (esta ficha) | 1B | 2.048 tokens | `.pte` (ExecuTorch, CPU XNNPACK) | Llama 3.2 Community License | Hugging Face, experimental |
| Llama-3.2-1B-Instruct (original de Meta) | 1B | 128.000 tokens | safetensors (PyTorch) | Llama 3.2 Community License | Hugging Face |
| Exportaciones ExecuPack de Llama 3.2 1B (referenciadas por el autor) | 1B | No disponible | `.pte` (ExecuTorch) | Llama 3.2 Community License | No disponible en la información proporcionada |

La diferencia principal frente al modelo original es el contexto reducido (2.048 frente a 128.000 tokens) y el formato de despliegue en CPU móvil. Frente a otras exportaciones ExecuPack, esta añade la caché KV en int8, con la mejora de decodificación y memoria descrita arriba.

## Limitaciones y advertencias

- Estado experimental: el autor indica explícitamente que no es un modelo publicado de ExecuPack y que las mediciones son provisionales.
- Ventana de contexto limitada a 2.048 tokens; el modelo base soporta 128.000.
- La cuantización int8 de la caché KV empeora la calidad a profundidades largas: a 32,5k tokens el KL frente a fp32 es +0,028, aunque esa profundidad queda fuera de esta ventana.
- La anchura de la caché está fijada en el archivo `.pte`; no se puede cambiar en tiempo de ejecución.
- Riesgo de alucinación propio de un modelo de 1B, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: los pesos son de Meta y están sujetos a la Llama 3.2 Community License; es necesario revisar sus términos antes de uso comercial.
- Las mediciones de rendimiento provienen de una única familia de teléfonos y una muestra pequeña; no deben extrapolarse sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpharomercoma/Llama-3.2-1B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Estudio sobre caché KV: https://experimentalmachines.org/research/kv-cache/
- Repositorio ExecuTorch: no disponible en la información proporcionada
- ExecuServe: no disponible en la información proporcionada
