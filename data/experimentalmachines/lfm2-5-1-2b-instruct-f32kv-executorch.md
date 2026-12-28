# experimentalmachines/LFM2.5-1.2B-Instruct-f32kv-ExecuTorch

## Resumen

LFM2.5-1.2B-Instruct-f32kv-ExecuTorch es una exportación cuantizada del modelo LiquidAI/LFM2.5-1.2B-Instruct preparada por experimentalmachines para ejecutarse en dispositivos móviles Android mediante ExecuTorch y el backend XNNPACK (CPU). El paquete contiene pesos de 4 bits (esquema 8da4w con GPTQ) junto con una caché KV en precisión fp32 de 32 bits, y se ofrece en cinco variantes de ventana de contexto: 2k, 4k, 8k, 16k y 32k tokens.

El modelo base es un transformer de 1.200 millones de parámetros orientado a generación de texto e instrucciones, aquí convertido a un formato `.pte` de ExecuTorch para inferencia on-device sin GPU. Esta variante f32kv forma parte de un estudio comparativo sobre el impacto de la cuantización de la caché KV (fp32 frente a int8) en velocidad y memoria en un teléfono real (POCO X8 Pro Max, Dimensity 9500s, 12 GB de RAM), por lo que su interés principal es como referencia de calidad y rendimiento para despliegues móviles.

La relevancia actual radica en que permite ejecutar un LLM de 1.2B en CPU de smartphone con ventanas de hasta 32.768 tokens, con métricas publicadas de velocidad (tok/s), memoria (MB) y fidelidad frente al modelo fp32 original, y con los ficheros verificados por SHA-256 contra los usados en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-1.2B-Instruct); exportado a ExecuTorch con backend XNNPACK |
| Parametros totales | 1.200 millones (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens (un fichero `.pte` por ventana) |
| Tipos de cuantizacion | Pesos 4 bits (8da4w-GPTQ); caché KV en fp32 (32 bits) en esta variante |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia "other" del modelo base, heredada) |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK), ficheros de 0,80 a 0,83 GB; repo de 4,0 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión de formato, no a un entrenamiento nuevo. El modelo subyacente es LiquidAI/LFM2.5-1.2B-Instruct (revisión `0f604ada3f76`), un transformer de 1.2B parámetros ajustado para instrucciones. Sobre esos pesos se aplica una cuantización de 4 bits con GPTQ en el esquema 8da4w (activaciones de 8 bits, pesos de 4 bits) y se compila con ExecuTorch 1.5.1 para el backend XNNPACK de CPU. La caché KV se mantiene en fp32 (32 bits), a diferencia de la variante q8kv del mismo autor que usa caché int8.

Los detalles de arquitectura interna (número de capas, cabezas de atención, dimensión oculta), el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La innovación técnica destacable de esta publicación es la comparación controlada entre caché KV fp32 e int8 con los mismos códigos de pesos, medida tanto en calidad (KL frente al modelo fp32 y porcentaje de primer token conservado) como en velocidad y memoria en un teléfono Android.

## Capacidades

- Generación de texto e instrucciones en modo chat, heredadas del modelo base LFM2.5-1.2B-Instruct.
- Razonamiento y respuesta a prompts de usuario en ventanas de hasta 32.768 tokens (según la variante `.pte` elegida).
- Ejecución on-device en CPU Android mediante ExecuTorch y XNNPACK, sin necesidad de GPU.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales offline en Android: el modelo puede gestionar diálogos multi-turno en el propio teléfono usando la variante de 2k u 8k, con 15,7 tok/s en escritura a 8k y 1.212 MB de memoria en el dispositivo de referencia, sin conexión a red.
- Procesamiento de documentos largos en el dispositivo: con la variante de 32k se pueden resumir o consultar textos extensos localmente, aunque el rendimiento cae a 3,7 tok/s en fp32 KV y la memoria sube a 1.782 MB.
- Estudios de cuantización de caché KV: el paquete sirve como referencia fp32 para comparar contra la variante q8kv (mismos pesos, caché int8) y medir el compromiso entre velocidad (hasta 2,85x a 32k) y fidelidad (KL 0,118 en held-out frente a 0,119 en int8).
- Integración en aplicaciones Android con ExecuServe u OpenWeights: los ficheros `.pte` se cargan directamente en el runtime de ExecuTorch, lo que permite distribuir un asistente de texto embebido en apps nativas.
- Evaluación de fidelidad de cuantización en pipelines de CI: los datos publicados (85,1% de primer token conservado en held-out, 89,4% a lo largo de las respuestas) permiten usar el modelo como caso de prueba reproducible para validar exportaciones ExecuTorch.
- Prototipado de features de texto en dispositivos de gama media: al requerir solo CPU y ~1 GB de RAM en ventanas cortas, es adecuado para pruebas de concepto en teléfonos sin aceleración GPU/NPU dedicada.

## Benchmarks y rendimiento

Rendimiento en POCO X8 Pro Max (Dimensity 9500s, 12 GB), ExecuServe 0.1.2, solo CPU, ventana casi llena. Velocidad mediana de cuatro prompts; recall sobre seis prompts.

| Ventana | Escritura tok/s (32-bit / 8-bit) | Ganancia escritura | Ganancia lectura | Recall (32-bit / 8-bit) | Memoria MB (32-bit / 8-bit) |
|---|---|---|---|---|---|
| 2k | 30,9 / 36,5 | 1,18x | 1,01x | 5 / 5 | 1052 / 1020 |
| 4k | 23,2 / 30,8 | 1,33x | 0,97x | 5 / 5 | 1110 / 1038 |
| 8k | 15,7 / 23,4 | 1,49x | 1,00x | 4 / 4 | 1212 / 1074 |
| 16k | 8,8 / 16,0 | 1,82x | 1,09x | 2 / 1 | 1382 / 1114 |
| 32k | 3,7 / 10,8 | 2,85x | 1,10x | 0 / 0 | 1782 / 1236 |

Calidad medida en x86 con ExecuTorch 1.5.1 sobre los dos ficheros de 2k (mismos códigos de pesos, caché int8 y fp32) frente al modelo fp32 de Hugging Face, con 141 prompts held-out (primer token) y 1.639 tokens a lo largo de las respuestas del modelo fp32. KL respecto al modelo fp32; menor es mejor.

| Métrica | Caché int8 | Caché fp32 |
|---|---|---|
| Held-out: primer token del fp32 conservado | 83,0% | 85,1% |
| Held-out: KL medio | 0,119 | 0,118 |
| A lo largo de respuestas: token del fp32 conservado | 89,9% | 89,4% |
| A lo largo de respuestas: KL medio | 0,088 | 0,091 |

El autor advierte que son medidas de primera elección y distribución sobre un conjunto pequeño, no de precisión en tareas. Las ventanas más largas comparten los mismos pesos y no se evaluaron por separado.

## Requisitos de hardware

- Inferencia solo en CPU (XNNPACK); no requiere GPU.
- Memoria en dispositivo de referencia: 1.052 MB a 2k, 1.110 MB a 4k, 1.212 MB a 8k, 1.382 MB a 16k y 1.782 MB a 32k con caché fp32.
- Tamaño de fichero `.pte`: 0,80 GB (2k, 4k, 8k), 0,81 GB (16k) y 0,83 GB (32k).
- Dispositivo validado: POCO X8 Pro Max (Dimensity 9500s, 12 GB), Android 16 para 2k–8k y Android 17 para 16k–32k.
- Runtime: ExecuServe 0.1.2 u OpenWeights; en otros entornos, ExecuTorch con los custom ops de LLM y kernels cuantizados. Compilado con ExecuTorch 1.5.1.
- GPU recomendadas (A100, H100, RTX 4090): no aplica; el paquete está orientado a CPU móvil. No hay datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato `.pte`.
- Throughput medido: de 30,9 tok/s (2k) a 3,7 tok/s (32k) en escritura con caché fp32; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-f32kv-ExecuTorch (este) | 1,2B | hasta 32.768 | ExecuTorch `.pte`, CPU XNNPACK, caché fp32 | lfm1.0 | 30,9 tok/s a 2k; 1.052 MB |
| LFM2.5-1.2B-Instruct-q8kv-ExecuTorch | 1,2B | hasta 32.768 | ExecuTorch `.pte`, CPU XNNPACK, caché int8 | lfm1.0 | 36,5 tok/s a 2k; 1.020 MB; KL held-out 0,119 |
| LFM2.5-1.2B-Instruct-ExecuTorch (estándar) | 1,2B | no disponible | ExecuTorch `.pte`, CPU XNNPACK | lfm1.0 | Pesos 4 bits resueltos por separado; sin métricas en la información disponible |
| LiquidAI/LFM2.5-1.2B-Instruct (fp32) | 1,2B | no disponible | Hugging Face (safetensors) | lfm1.0 | Modelo de referencia de calidad; no ejecutable en móvil como `.pte` |

## Limitaciones y advertencias

- Es una conversión de formato y cuantización, no un modelo nuevo: hereda las limitaciones del modelo base LFM2.5-1.2B-Instruct, cuyos detalles de sesgos y alucinación no están disponibles en la información proporcionada.
- La cuantización 4 bits introduce desviación frente al fp32: solo el 85,1% de primeros tokens y el 89,4% de tokens a lo largo de respuestas coinciden con el modelo fp32 (KL medio 0,118 y 0,091).
- El recall cae con la ventana: 5/5 a 2k y 4k, 4/4 a 8k, 2/1 a 16k y 0/0 a 32k, lo que sugiere degradación en ventanas largas con la ventana casi llena.
- La velocidad en escritura cae de 30,9 tok/s a 2k hasta 3,7 tok/s a 32k con caché fp32, y la memoria crece de 1.052 MB a 1.782 MB.
- Las métricas de calidad se midieron solo en los ficheros de 2k y sobre un conjunto pequeño (141 prompts, 1.639 tokens); no son medidas de precisión en tareas.
- Licencia lfm1.0 ("other"): es necesario revisar los términos del modelo base antes de uso comercial; la información proporcionada no detalla restricciones concretas.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Requiere ExecuTorch con custom ops de LLM y kernels cuantizados; otros runtimes (llama.cpp, vLLM, Ollama, TGI) no son compatibles con `.pte` según la información disponible.
- El repo ocupa 4,0 GB por incluir las cinco variantes de ventana; en producción conviene descargar solo el `.pte` necesario.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-f32kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante con caché int8: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-q8kv-ExecuTorch
- Variante estándar 32-bit: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-ExecuTorch
- Estudio de caché KV en apps Android: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio OpenWeights: https://github.com/ExperimentalMachines/openweights
- Licencia (en el repo): LICENSE
