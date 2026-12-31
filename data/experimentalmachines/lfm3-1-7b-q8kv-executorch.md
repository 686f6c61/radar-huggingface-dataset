# experimentalmachines/LFM3-1.7B-q8kv-ExecuTorch

## Resumen

LFM3-1.7B-q8kv-ExecuTorch es una cuantización especifica de LiquidAI/LFM3-1.7B (revision `ac2586a34f1a`) distribuida en formato ExecuTorch para ejecución en CPU mediante el backend XNNPACK, pensada para dispositivos Android. El autor es el usuario independiente experimentalmachines y su aportación principal es mantener la caché KV en 8 bits en lugar de 32, lo que reduce memoria y acelera la escritura de respuestas en ventanas de contexto grandes.

El modelo base tiene 1.700 millones de parámetros, y en esta release los pesos se almacenan en 4 bits (esquema 8da4w con GPTQ) mientras la caché KV usa 8 bits. El repositorio ofrece cinco ficheros `.pte` con ventanas de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens; el ancho de caché queda fijado dentro de cada fichero, de modo que no se puede cambiar en tiempo de ejecución.

Su relevancia es práctica: permite desplegar un modelo de 1,7B en telefonos o equipos sin GPU con una huella de 1,24-1,27 GB por fichero. Segun los datos del autor, con la ventana casi llena la caché de 8 bits escribe respuestas entre 1,2 y 3,4 veces más rápido que la versión de caché de 32 bits, con ganancias mayores en ventanas largas. No obstante, es un proyecto experimental, con escasas descargas (59) y sin mediciones en telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de LiquidAI/LFM3-1.7B (no se detalla en la informacion disponible si es pura o hibrida) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens segun el fichero `.pte` |
| Tipos de cuantizacion | Pesos 4 bits (8da4w-GPTQ) y cache KV de 8 bits |
| Idiomas soportados | no disponibles |
| Licencia | lfm1.0 (etiquetada como "other"; los ficheros de licencia upstream se incluyen sin cambios) |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK), cinco variantes por ventana |

Datos adicionales del repositorio: biblioteca `executorch`, pipeline `text-generation`, tamano del repo 6,3 GB, etiquetas android, executorch, int8-kv-cache, on-device, openweights, xnnpack, creado el 2026-12-28 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

La ficha no aporta detalles propios sobre la arquitectura interna del modelo base ni sobre su entrenamiento: no se especifican números de tokens, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se documenta es la transformación aplicada para esta release: pesos cuantizados a 4 bits con el esquema `8da4w-gptq`, idénticos a los de la release previa de caché de 32 bits (experimentalmachines/LFM3-1.7B-ExecuTorch), y caché KV almacenada en 8 bits en lugar de 32. La caché de 8 bits es una innovación de eficiencia en memoria e inferencia, no un cambio en la arquitectura del modelo.

Los ficheros se compilan para CPU con XNNPACK y requieren ExecuTorch 1.5.1 o superior, con los operadores personalizados de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. El autor indica que cinco ficheros de caché de 8 bits, procedentes de cinco familias de modelos, también funcionaron en 1.6.0 y 1.7.0 sobre x86.

## Capacidades

- Generacion de texto autoregresiva en ingles/otros idiomas segun el modelo base, idiomas no confirmados en la informacion disponible.
- Ejecucion en dispositivo (on-device) sobre CPU Android/x86 mediante XNNPACK, sin GPU.
- Contexto configurable por fichero: hasta 32.768 tokens con la variante de 32k.
- Compatible con las apps openweights y ExecuServe (en esta ultima el nombre corto del modelo termina en `-q8kv`).
- No se documentan tool calling, function calling, agentes, modo pensamiento, vision, audio ni capacidades multiturno específicas más allá de la ventana de contexto.
- La model card menciona etiquetas think, pero no describe el comportamiento de razonamiento del modelo base.

## Casos de uso

- Asistentes offline en Android: empaquetar el fichero `2k` (1,24 GB) en una app para respuestas de texto sin conexión ni GPU, aprovechando que la caché de 8 bits reduce memoria frente a la de 32 bits.
- Resumen y continuación de notas largas en el propio telefono: usar la variante `16k` o `32k` (1,25-1,27 GB) para procesar documentos de varias páginas con la ventana ampliada, donde la ganancia de velocidad de escritura de la caché de 8 bits es mayor.
- Corrección y reescritura de textos en editores móviles: el modelo de 1,7B cuantizado cabe en 1,24 GB y puede servir para sugerencias de reescritura o autocompletado de párrafos.
- Automatización de formularios y correos en aplicaciones nativas: generar borradores y variaciones de mensajes sin enviar datos a la nube, útil en escenarios con requisitos de privacidad.
- Clasificación y etiquetado de texto en pipelines locales: usar prompts con etiquetas predefinidas para categorizar entradas, con la ventaja de que el coste de inferencia es cero por token en servidores.
- Pruebas de integración de motores ExecuTorch: este repositorio sirve como artefacto de referencia para validar el stack ExecuTorch 1.5.1+ con `llama::custom_quantized_sdpa` y kernels cuantizados en x86 y Android.
- Chat de bajo consumo en single-board computers x86 o ARM con XNNPACK: alternativa sin GPU para demos y prototipos con ventana de 2k-4k.

## Benchmarks y rendimiento

El autor publica mediciones de calidad de cuantización (no de tareas) sobre el fichero 2k frente al modelo original en fp32, en x86 con ExecuTorch 1.5.1, con 141 prompts reservados y 2038 tokens generados a lo largo de las respuestas originales:

| Metrica (fichero 2k frente a fp32) | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Prompt reservado: primer token original conservado | 67,4 % | 63,1 % |
| Prompt reservado: KL media | 0,305 | 0,369 |
| A lo largo de respuestas: token original conservado | 86,7 % | 86,7 % |
| A lo largo de respuestas: KL media | 0,105 | 0,108 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte de que las cifras anteriores son medidas de primera elección y de distribución, no de precisión en tareas. Sobre velocidad: los ficheros no se han cronometrado en telefono; en un estudio del autor con otros cuatro modelos, la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, y la lectura del prompt duró lo mismo o algo menos.

## Requisitos de hardware

- VRAM: no aplica (ejecución en CPU vía XNNPACK); el fichero ocupa entre 1,24 GB (2k/4k) y 1,27 GB (32k).
- GPU recomendadas: ninguna; el formato está orientado a CPU (XNNPACK) y los kernels cuantizados requieren ExecuTorch 1.5.1+.
- Cabe en hardware de consumo: si, en equipos x86 y Android con CPU suficiente; no hay GPU involucrada. No se indica en la información disponible la necesidad de RAM exacta ni los modelos de telefono soportados.
- Opciones de despliegue: ExecuTorch 1.5.1 o superior; apps openweights y ExecuServe (nombre corto con sufijo `-q8kv`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en telefono; solo se conocen las estimaciones relativas del autor, 1,2 a 3,4 veces más rápido en escritura de respuestas que la caché de 32 bits con ventana casi llena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| experimentalmachines/LFM3-1.7B-q8kv-ExecuTorch (esta release) | 1,7B | 2k-32k segun fichero | 8 bits | lfm1.0 | Hugging Face, 59 descargas, 1 like |
| experimentalmachines/LFM3-1.7B-ExecuTorch | 1,7B | no detallado en la informacion disponible | 32 bits | lfm1.0 | Hugging Face (referenciado por el autor) |
| LiquidAI/LFM3-1.7B (modelo base) | 1,7B | no detallado en la informacion disponible | fp32 | lfm1.0 | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base; no se dispone de datos para comparar frente a modelos de otras familias.

## Limitaciones y advertencias

- Release experimental: 59 descargas, 1 like, creada y actualizada el mismo día; no hay validación externa conocida.
- Calidad: con la caché de 8 bits el primer token original solo se conserva en el 67,4 % de los prompts reservados; no es una medición de precisión en tareas.
- El ancho de caché está fijado dentro de cada fichero `.pte`; no se puede cambiar en tiempo de ejecución y hay que elegir la variante por ventana antes del despliegue.
- Dependencia estricta de ExecuTorch 1.5.1 o superior con `llama::custom_quantized_sdpa` y kernels cuantizados; versiones anteriores no son compatibles.
- No se han cronometrado en telefono; las cifras de velocidad son relativas y proceden de un estudio del autor con otros cuatro modelos.
- Idiomas soportados no disponibles; no hay confirmación de rendimiento multilingüe.
- Licencia lfm1.0 ("other"): se distribuye como derivado cuantizado bajo los mismos términos que LiquidAI/LFM3-1.7B; conviene revisar el archivo LICENSE incluido antes de uso comercial.
- Riesgo de alucinación y sesgos del modelo base no cuantificados en la información disponible.
- No se documentan capacidades de tool calling, agentes ni razonamiento explícito; el uso en producción como asistente conversacional avanzado no está respaldado por datos.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM3-1.7B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Release previa con caché de 32 bits: https://huggingface.co/experimentalmachines/LFM3-1.7B-ExecuTorch
- Estudio del autor sobre caché KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- App openweights: https://github.com/alpharomercoma/openweights
- Ficheros de licencia upstream: dentro del repositorio, archivo `LICENSE`
