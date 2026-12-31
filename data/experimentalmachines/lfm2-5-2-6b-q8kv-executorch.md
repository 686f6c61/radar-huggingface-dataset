# experimentalmachines/LFM2.5-2.6B-q8kv-ExecuTorch

## Resumen

LFM2.5-2.6B-q8kv-ExecuTorch es una distribución cuantizada del modelo LiquidAI/LFM2.5-2.6B (revisión `654f9463ce32`) publicada por el usuario experimentalmachines, pensada para ejecutar inferencia en CPU mediante ExecuTorch y el backend XNNPACK, con pesos en GPTQ de 4 bits y caché KV almacenada en formato INT8 en lugar de 32 bits. El cambio de precisión de la caché reduce la memoria ocupada por el estado de atención y acelera la escritura de respuestas con ventanas largas llenas, manteniendo los pesos idénticos a la versión de caché de 32 bits del mismo autor.

Es relevante porque ilustra una técnica de despliegue on-device orientada a Android y a entornos sin GPU: el repositorio incluye archivos `.pte` para ventanas de 2K, 4K, 8K, 16K y 32K tokens, cada uno de aproximadamente 1,8 GB, con un ancho de caché fijo embebido por archivo. El modelo base pertenece a una familia Liquid Foundation Model de aproximadamente 2,6B parámetros, y la publicación está pensada para que desarrolladores puedan integrar un LLM de 2,6B en una app Android sin infraestructura cloud.

La ficha se centra en las capacidades documentadas de esta distribución concreta y del modelo base; cuando un dato no está disponible en la información proporcionada, se indica explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base LFM2.5-2.6B; transformador no especificado en detalle en la información; distribución empaquetada para ExecuTorch/SDPA cuantizado (`llama::custom_quantized_sdpa`) |
| Parámetros totales | ~2,6B (según el nombre del modelo base) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 32.768 tokens en los archivos incluidos (2K, 4K, 8K, 16K y 32K) |
| Tipos de cuantización | Pesos 8da4w GPTQ (4 bits) y caché KV INT8 (q8kv); comparado en la documentación con caché de 32 bits |
| Idiomas soportados | No disponible |
| Licencia | LFM1.0 (`lfm1.0`), heredada del upstream |
| Formato de pesos | `.pte` (ExecuTorch) para XNNPACK |

## Arquitectura y entrenamiento

La distribución es una conversión cuantizada para execucion en CPU: los pesos 8da4w-GPTQ se mantienen idénticos a los de la publicación `experimentalmachines/LFM2.5-2.6B-ExecuTorch`, y la única variación funcional respecto a ella es el ancho de la caché KV, reducido de 32 bits a 8 bits. El binario se compila para el backend XNNPACK de ExecuTorch y requiere las custom ops de LLM (`llama::custom_quantized_sdpa`) además de los kernels cuantizados. Se construyó con ExecuTorch 1.5.1 y exige esa versión o posterior; según la documentación, otros cinco archivos de caché de 8 bits de cinco familias de modelos también se ejecutaron en 1.6.0 y 1.7.0 en x86.

No se documenta el esquema de entrenamiento del modelo base en esta información (datos de entrenamiento, número de tokens, uso de RLHF o DPO). El único proceso de preparación descrito es la cuantización a 8da4w-GPTQ y la recompilación del grafo de ExecuTorch con caché KV de 8 bits; el ancho de la caché queda fijado dentro de cada archivo. Se ofrecen cinco ventanas a igualdad de pesos y el modelo original se compara con 12 de 12 primeros tokens conservados en la comprobación preliminar.

## Capacidades

- Generación de texto en modo decoder-only (pipeline `text-generation`).
- Ejecución on-device en CPU vía ExecuTorch/XNNPACK, orientada a Android y a x86.
- Ventanas de contexto escalonadas de 2.048 a 32.768 tokens mediante archivos específicos.
- Caché KV en 8 bits para reducir el consumo de memoria y acelerar la decodificación con ventanas llenas.
- Compatibilidad con las aplicaciones openweights y ExecuServe Android (en esta última el nombre corto termina en `-q8kv`).
- Tool calling, function calling, agentes, razonamiento multi-paso o capacidades multimodales: no documentados en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de texto integrado en una app Android: el `.pte` de 2K o 4K (1,78–1,79 GB) se carga en el proceso de la app y ejecuta generación en CPU con XNNPACK, sin dependencia de un servidor externo.
- Autocompletado y redacción de correos o notas largas en escritorio x86: el archivo de 8K (1,79 GB) permite mantener en contexto el hilo completo de un documento y acelerar la escritura gracias a la caché KV INT8.
- Resumen de documentos extensos: el archivo de 16K (1,80 GB) o 32K (1,81 GB) permite ingerir artículos largos o conversaciones previas y resumirlos localmente en CPU.
- Clasificación y etiquetado de texto en un pipeline ETL local: el modelo puede correr por lotes en servidores sin GPU usando ExecuTorch, con un footprint inferior a 2 GB de pesos.
- Chatbot offline para dispositivos con conectividad intermitente: la ejecución en XNNPACK permite que la app mantenga una ventana de 4K y comporte memoria por debajo de lo que exigiría una caché de 32 bits llena.
- Prototipado rápido de aplicaciones de LLM sin GPU: los archivos son portables y se integran en las apps de referencia del autor para probar comportamiento y calidad antes de escalar a un backend con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se reportan métricas de fidelidad de caché frente al modelo original en fp32, medidas en x86 con ExecuTorch 1.5.1 sobre el archivo de 2K, con 141 prompts retenidos (primer token) y 1.353 tokens a lo largo de las respuestas del original:

| Métrica (archivo 2K) | Caché 8 bits | Caché 32 bits |
|---|---|---|
| Prompts retenidos: primer token del original conservado | 70,9 % | 72,3 % |
| Prompts retenidos: KL media | 0,122 | 0,117 |
| A lo largo de respuestas: token del original conservado | 93,3 % | 93,1 % |
| A lo largo de respuestas: KL media | 0,063 | 0,063 |

El autor indica que estos archivos no se han cronometrado en un móvil. En su estudio de otros cuatro modelos con la técnica, la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, con mayores ganancias a mayor ventana y menor memoria; la lectura del prompt tomó un tiempo comparable o ligeramente inferior.

## Requisitos de hardware

- Tamaño de pesos: 1,78–1,81 GB por archivo (2K a 32K), además del overhead del runtime de ExecuTorch y la caché KV INT8 en la ventana seleccionada.
- Cabe en hardware consumer: al ser ejecución en CPU, puede correr en portátiles y teléfonos; el autor no publica cifras de RAM total por dispositivo.
- GPU dedicadas (A100, H100, RTX 4090): no contempladas en esta distribución, que compila para CPU XNNPACK.
- Despliegue: ExecuTorch 1.5.1 o superior con las custom ops de LLM (`llama::custom_quantized_sdpa`) y kernels cuantizados; aplicaciones de referencia openweights y ExecuServe Android.
- Latencia y throughput: no medidas en móvil; en el estudio del autor con otros modelos, la escritura con caché de 8 bits fue entre 1,2 y 3,4 veces más rápida que con caché de 32 bits con la ventana casi llena.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| LFM2.5-2.6B-q8kv-ExecuTorch (esta ficha) | ~2,6B | Hasta 32.768 | `.pte`, 8da4w-GPTQ, KV INT8 | LFM1.0 | Repo de 9,0 GB, 40 descargas, 1 like |
| LFM2.5-2.6B-ExecuTorch (mismo autor) | ~2,6B | No disponible | `.pte`, 8da4w-GPTQ, KV 32 bits | LFM1.0 | Mismos pesos que la variante q8kv; caché de 32 bits |
| LiquidAI/LFM2.5-2.6B (upstream) | ~2,6B | No disponible | Pesos originales (fp32 y otras variantes) | LFM1.0 | Modelo base, revisión `654f9463ce32` |

No se dispone en la información proporcionada de comparativas con modelos de otras familias, ni de benchmarks que permitan comparar calidad de tarea con alternativas.

## Limitaciones y advertencias

- Las métricas de calidad publicadas (KL y ratio de tokens conservados) son medidas de primer elección y de distribución, no de exactitud en tareas; su utilidad para evaluar rendimiento real es limitada.
- Los archivos no se han cronometrado en teléfono; las cifras de velocidad de 1,2–3,4 veces proceden de un estudio con otros cuatro modelos, no de este.
- El ancho de la caché es fijo dentro de cada archivo; no se puede cambiar en tiempo de ejecución sin usar otro `.pte`.
- Requiere ExecuTorch 1.5.1 o superior con custom ops de LLM y kernels cuantizados; versiones anteriores no funcionarán.
- Licencia LFM1.0 heredada del modelo base: deben revisarse las restricciones para uso comercial y las condiciones de redistribución del upstream.
- Idiomas soportados, sesgos, riesgo de alucinación y límites de contexto del modelo base no se detallan en la información disponible; no hay datos para evaluar comportamiento en el idioma español.
- La ventana máxima práctica está limitada al archivo elegido (32.768 tokens como máximo).
- El repositorio se publica por cuenta de un tercero (`experimentalmachines`) sobre el modelo oficial; las cifras y garantías son del autor de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Variante con caché de 32 bits: https://huggingface.co/experimentalmachines/LFM2.5-2.6B-ExecuTorch
- Archivo 2K: `xnnpack/LFM2.5-2.6B-q8kv-8da4w-gptq-2k.pte`
- Archivo 4K: `xnnpack/LFM2.5-2.6B-q8kv-8da4w-gptq-4k.pte`
- Archivo 8K: `xnnpack/LFM2.5-2.6B-q8kv-8da4w-gptq-8k.pte`
- Archivo 16K: `xnnpack/LFM2.5-2.6B-q8kv-8da4w-gptq-16k.pte`
- Archivo 32K: `xnnpack/LFM2.5-2.6B-q8kv-8da4w-gptq-32k.pte`
- Estudio sobre caché KV en aplicaciones: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicación openweights: https://github.com/alpharomercoma/openweights
- Licencia upstream: `LICENSE` (LFM1.0)
