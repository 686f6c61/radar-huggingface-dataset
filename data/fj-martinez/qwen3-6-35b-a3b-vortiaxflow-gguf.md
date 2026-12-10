# FJ-Martinez/Qwen3.6-35B-A3B-VortiaxFlow-GGUF

## Resumen

Qwen3.6-35B-A3B-VortiaxFlow-GGUF es un reempaquetado del modelo Qwen3.6-35B-A3B de Alibaba Qwen, en su cuantización dinámica UD-IQ2_XXS publicada por Unsloth, preparado por FJ-Martinez para el motor Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo. El objetivo es ejecutar un modelo de aproximadamente 35.000 millones de parámetros totales (unos 3.000 millones activos por token) en un iPhone con 12 GB de RAM, donde el modelo completo no cabe en la memoria que iOS concede a una aplicación. Los pesos conservan exactamente los valores del fichero original de Unsloth: no se ha recuantizado nada, solo se han reordenado los tensores y se han añadido un cabezal de salida podado y tres predictores de expertos entrenados.

La arquitectura subyacente combina 40 capas, de las cuales 30 son Gated DeltaNet y 10 son atención, con 256 expertos por capa, 8 activos más un experto compartido. El resultado declarado es de aproximadamente 43 tokens por segundo en generación en un iPhone 18 Pro Max (A20 Pro, 12 GB), completamente offline, con un tiempo hasta el primer token de 0,35 s para un prompt de 48 tokens. Es relevante ahora porque demuestra una vía práctica para llevar modelos MoE de escala media a hardware móvil mediante streaming de expertos desde almacenamiento, con decodificación especulativa opcional vía MTP.

El modelo se distribuye en dos ficheros GGUF (10,95 GB sin MTP y 11,43 GB con capa MTP), bajo licencia Apache 2.0, y está pensado para el asistente privado Zion. No se trata de un modelo nuevo entrenado desde cero, sino de una optimización de despliegue sobre un modelo base existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 atención), 256 expertos por capa con 8 activos más un experto compartido |
| Parametros totales | 35.025.455.584 (~35B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin recuantizar) |
| Idiomas soportados | no disponible (el cabezal podado limita la salida a escritura latina, ASCII, símbolos, puntuación, emoji y tokens de byte; sin chino, japonés ni cirílico salvo que se active el cabezal completo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: sin MTP y con MTP); predictores también en VPR y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida con 40 capas: 30 capas Gated DeltaNet (un tipo de atención lineal/SSM) y 10 capas de atención convencional, configuradas como mezcla de expertos con 256 expertos por capa, 8 activos por token más un experto compartido. Esta combinación reduce el coste computacional por token manteniendo una capacidad de parámetros totales elevada, lo que hace viable el streaming de expertos desde disco.

Sobre el modelo base, este repositorio aplica tres modificaciones de despliegue sin alterar los valores de los pesos: reordenación del layout (tensores residentes primero, expertos enrutados al final; router en bf16 con valores idénticos al F32 original; matrices gate y up de cada experto concatenadas en `ffn_gate_up_exps` para una sola lectura); un cabezal de salida podado (`output.kept`) que conserva 147.561 de los 248.320 tokens; y tres predictores de expertos aprendidos (`vx.pred.n1`, `vx.pred.reuse`, `vx.pred.mtp`) almacenados como bytes en tensores I8, entrenados sobre 163 conversaciones trazadas con este modelo. El predictor de siguiente capa acierta el 83,2 % del top 8 en conversaciones de texto retenidas (84,6 % en código). No se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a un asistente personal en dispositivo.
- Razonamiento y respuesta en escritura latina, ASCII, símbolos, puntuación y emoji (con el cabezal podado por defecto).
- Capacidad de código: el predictor de expertos reporta mejor precisión en conversaciones de código (84,6 % frente a 83,2 % en texto).
- Decodificación especulativa mediante capa MTP (borrador de 2 tokens verificados en una pasada) en el fichero con MTP.
- Streaming de expertos MoE desde SSD con caché en memoria GPU compartida (142 de 256 expertos por capa, ~4,7 GB de caché).
- Ejecución completamente offline en iOS, sin dependencia de red.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas por el cabezal podado; el cabezal completo se activa con `LLAMA_VOCAB_FULL_HEAD=1`.

## Casos de uso

- Asistente personal privado en iPhone: el modelo se ejecuta íntegramente en el dispositivo, sin enviar datos a la nube, adecuado para conversaciones sensibles donde la privacidad es prioritaria y el contexto cabe en la ventana disponible.
- Chat conversacional offline: con ~43 tok/s de generación y 0,35 s hasta el primer token en prompts cortos, es viable para interacción fluida en tiempo real en movilidad sin conectividad.
- Autocompletado y redacción en aplicaciones móviles: el cabezal podado y la caché de expertos reducen el coste por token, lo que permite generación de texto corto en apps de notas o correo dentro de las restricciones de memoria de iOS.
- Asistencia de código en dispositivo: la mayor precisión del predictor en código (84,6 %) y el soporte de escritura latina/ASCII lo hacen apto para sugerencias de código en editores móviles o terminales, sin salir del dispositivo.
- Investigación sobre streaming de expertos MoE: los predictores publicados por separado (`predictors/`) permiten estudiar, reutilizar o reentrenar la predicción de expertos sin parsear el GGUF, útil para experimentos de sistemas.
- Despliegue en hardware con memoria limitada: el enfoque de residentes en GPU más expertos en SSD sirve de referencia para llevar modelos de ~35B a dispositivos con 12 GB o menos, incluyendo escenarios de borde más allá de iOS.
- Evaluación de decodificación especulativa MTP: el fichero con MTP permite medir la ganancia de throughput (~44 frente a ~41 tok/s en chat) en entornos de recursos restringidos.

## Benchmarks y rendimiento

| Metrica | Prompt 48 tokens | Prompt 749 tokens | Prompt 2.357 tokens |
|---|---|---|---|
| Prefill | 139 tok/s | 301 tok/s | 340 tok/s |
| Tiempo hasta primer token | 0,35 s | 2,49 s | 6,92 s |
| Generación | 43,0 tok/s | 42,4 tok/s | 41,3 tok/s |

Medido en iPhone 18 Pro Max (12 GB, A20 Pro), decodificación greedy, generación medida sobre los tokens 10-149 de la respuesta. Con MTP: ~44 tok/s frente a ~41 sin MTP en el chat de Zion (medición de noviembre de 2026 con una build anterior del motor). Memoria: ~1,2 GB de pesos residentes en GPU y ~4,7 GB de caché de expertos (142 de 256 por capa). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: ~1,2 GB de pesos residentes en GPU más ~4,7 GB de caché de expertos en memoria compartida; el resto reside en SSD y se lee bajo demanda.
- Almacenamiento: 10,95 GB (sin MTP) o 11,43 GB (con MTP) para el fichero GGUF, más espacio para la caché.
- GPU recomendadas: el caso medido es un iPhone 18 Pro Max con A20 Pro y 12 GB; no se proporcionan recomendaciones para A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? El diseño apunta a dispositivos móviles con 12 GB; no se confirma compatibilidad con GPU de escritorio de consumo en la información disponible.
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD); otros motores como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: 43,0 tok/s de generación y 0,35 s hasta el primer token para prompts cortos; prefill de 139 a 340 tok/s según longitud.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-VortiaxFlow-GGUF | ~35B / ~3B | no disponible | ~43 tok/s en iPhone 18 Pro Max | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B (base) | ~35B / ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ2_XXS) | ~35B / ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El cabezal de salida podado por defecto impide escribir otros alfabetos (chino, japonés, cirílico); es necesario activar `LLAMA_VOCAB_FULL_HEAD=1` para usar el cabezal completo, con mayor coste de memoria y tiempo por token.
- Dependencia del motor Vortiax Flow: los predictores y el layout reordenado solo los lee este fork de llama.cpp; no es portable directamente a otros motores sin adaptación.
- Los predictores se entrenaron sobre solo 163 conversaciones, lo que puede limitar su generalización a dominios o plantillas distintas.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y el soporte multilingüe está restringido por el cabezal podado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B y de la cuantización de Unsloth.
- El rendimiento medido corresponde a un dispositivo concreto (iPhone 18 Pro Max); no se garantizan las mismas cifras en otros hardware.

## Enlaces

- Hugging Face: https://huggingface.co/FJ-Martinez/Qwen3.6-35B-A3B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- GGUF con MTP de Unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
