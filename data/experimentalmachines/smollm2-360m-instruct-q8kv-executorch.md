# experimentalmachines/SmolLM2-360M-Instruct-q8kv-ExecuTorch

## Resumen

SmolLM2-360M-Instruct-q8kv-ExecuTorch es una exportación del modelo instructivo SmolLM2-360M de HuggingFaceTB, preparada por experimentalmachines para ejecución en dispositivo mediante ExecuTorch con backend XNNPACK (CPU) y una caché KV cuantizada a 8 bits en lugar de 32. Los pesos se mantienen en fp32, igual que en la versión con caché de 32 bits del mismo autor, y la anchura de la caché queda fijada dentro de cada fichero `.pte`.

El modelo resuelve el problema del consumo de memoria y del ancho de banda en la lectura de la caché KV durante la generación autoregresiva en móviles Android, sin recurrir a cuantización de pesos. Se publican cinco variantes de ventana de contexto (de 2.048 a 32.768 tokens), todas con un tamaño de fichero de aproximadamente 1,50-1,51 GB.

Es relevante porque permite desplegar un LLM de 360 millones de parámetros con ventanas de hasta 32k tokens en hardware de consumo, usando el runtime de PyTorch para edge (ExecuTorch 1.5.1 o superior) y las aplicaciones openweights y ExecuServe. El repositorio tiene 54 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), exportado a ExecuTorch con backend XNNPACK |
| Parámetros totales | 360 millones (modelo base SmolLM2-360M-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según el fichero `.pte` elegido (la ventana queda fijada en cada fichero) |
| Tipos de cuantización | Caché KV en int8; pesos en fp32; kernels cuantizados de ExecuTorch |
| Idiomas soportados | No disponible (la model card no detalla idiomas; hereda los del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK) |

Detalle de ficheros publicados:

| Fichero | Ventana | Tamaño | Primer token del original conservado |
|---|---|---|---|
| `xnnpack/SmolLM2-360M-Instruct-q8kv-fp32-2k.pte` | 2.048 tokens | 1,50 GB | 2 de 2 |
| `xnnpack/SmolLM2-360M-Instruct-q8kv-fp32-4k.pte` | 4.096 tokens | 1,50 GB | 2 de 2 |
| `xnnpack/SmolLM2-360M-Instruct-q8kv-fp32-8k.pte` | 8.192 tokens | 1,50 GB | 2 de 2 |
| `xnnpack/SmolLM2-360M-Instruct-q8kv-fp32-16k.pte` | 16.384 tokens | 1,50 GB | 2 de 2 |
| `xnnpack/SmolLM2-360M-Instruct-q8kv-fp32-32k.pte` | 32.768 tokens | 1,51 GB | 2 de 2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. Esta release no reentrena el modelo: parte de la revisión `a10cc1512eab` de HuggingFaceTB/SmolLM2-360M-Instruct y aplica una transformación de exportación a ExecuTorch dirigida al backend XNNPACK para CPU.

La innovación técnica concreta es la caché KV en 8 bits: la caché de claves y valores se almacena con precisión de 8 bits mientras los pesos permanecen en fp32. El grafo exportado utiliza el operador personalizado `llama::custom_quantized_sdpa` y los kernels cuantizados de ExecuTorch. Los ficheros se construyeron con ExecuTorch 1.5.1 y requieren esa versión o posterior; cinco ficheros con caché de 8 bits (uno por familia de modelo) también se ejecutaron en 1.6.0 y 1.7.0 sobre x86. No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generación de texto instructiva en un único turno o en conversaciones multi-turno, heredada de SmolLM2-360M-Instruct.
- Ejecución completamente en dispositivo (on-device) sobre CPU mediante XNNPACK, sin GPU ni acelerador dedicado.
- Ventanas de contexto configurables por fichero, de 2.048 a 32.768 tokens, con el mismo conjunto de pesos en todas las variantes.
- Reducción de memoria y de tiempo de escritura de la caché KV gracias a la caché de 8 bits, con ganancias mayores en ventanas largas.
- Integración con las aplicaciones Android openweights y ExecuServe (en esta última el nombre corto del modelo termina en `-q8kv`).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible en la información proporcionada.

## Casos de uso

- Asistentes en móvil Android sin conexión: el modelo se ejecuta en CPU con XNNPACK y la caché KV en int8 reduce la memoria frente a la variante de 32 bits, lo que permite ofrecer un asistente local con ventanas de 2k a 8k tokens en dispositivos de gama media.
- Autocompletado y redacción en aplicaciones de notas: con la variante de 2.048 tokens basta para mantener el contexto del documento corto; la escritura de la caché es entre 1,2 y 3,4 veces más rápida que con caché de 32 bits cuando la ventana está casi llena.
- Procesamiento de documentos largos en dispositivo: la variante de 32.768 tokens (1,51 GB) permite resumir o consultar textos extensos localmente, con la advertencia de que el tiempo de lectura del prompt es aproximadamente igual o algo menor que con caché de 32 bits.
- Clasificación y extracción de información en pipelines de edge: respuestas cortas con prompts de pocas decenas de tokens, donde el coste dominante es la lectura del prompt y la caché de 8 bits reduce el consumo de memoria.
- Integración en prototipos de IA embebida con ExecuTorch: desarrolladores que ya usan ExecuTorch 1.5.1 o superior pueden sustituir la variante de caché de 32 bits por esta sin cambiar los pesos ni el runtime, cambiando únicamente el fichero `.pte`.
- Evaluación de cuantización de la caché KV en investigación: el par de releases del mismo autor (caché de 32 bits y caché de 8 bits, ambos con pesos fp32) permite medir el impacto de la precisión de la caché de forma aislada mediante las métricas de KL y de coincidencia del primer token.
- Demos educativas sobre LLMs en dispositivo: el tamaño de fichero de 1,50 GB y la ejecución sobre CPU facilitan demostraciones en portátiles x86 y móviles sin requisitos de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones de fidelidad respecto al modelo original en fp32, realizadas sobre el fichero de 2k en x86 con ExecuTorch 1.5.1, con 141 prompts reservados (primer token) y 856 tokens a lo largo de las propias respuestas del original. Un KL menor indica mayor cercanía al original.

| Métrica | Caché de 8 bits | Caché de 32 bits |
|---|---|---|
| Reservados: primer token del original conservado | 97,9 % | 98,6 % |
| Reservados: KL medio | 0,001 | 0,000 |
| A lo largo de respuestas: token del original conservado | 99,3 % | 99,2 % |
| A lo largo de respuestas: KL medio | 0,001 | 0,000 |
| Primer token del original conservado (todas las ventanas) | 2 de 2 | 2 de 2 |

El propio autor indica que se trata de un conjunto pequeño de mediciones de primera elección y de distribución, no de precisión en tareas.

## Requisitos de hardware

- Tamaño de fichero de 1,50 GB (ventanas de 2k a 16k) y 1,51 GB (ventana de 32k); pesos en fp32 con caché KV en int8.
- Ejecución sobre CPU x86 y Android mediante el backend XNNPACK; no requiere GPU.
- Los ficheros no se han cronometrado en un teléfono según la model card.
- Ritmo de escritura de la caché: entre 1,2 y 3,4 veces más rápido que la caché de 32 bits con la ventana casi llena, medido en el estudio del autor sobre otros cuatro modelos, con mayores ganancias en ventanas largas.
- Tiempo de lectura del prompt: aproximadamente igual o algo menor que con la caché de 32 bits.
- Runtime necesario: ExecuTorch 1.5.1 o superior, con los operadores personalizados de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. Cinco ficheros con caché de 8 bits se ejecutaron correctamente también en 1.6.0 y 1.7.0 sobre x86.
- Opciones de despliegue: aplicaciones Android openweights y ExecuServe; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- GPU recomendadas: no aplica; el formato está orientado a CPU. No hay datos de latencia absoluta ni de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-q8kv-ExecuTorch (esta release) | 360 M | 2k a 32k según fichero | ExecuTorch `.pte`, pesos fp32, caché KV int8 | Apache-2.0 | Coincidencia del primer token 97,9 % y KL medio 0,001 frente al original; velocidad de escritura de caché 1,2x a 3,4x frente a caché de 32 bits |
| SmolLM2-360M-Instruct-ExecuTorch (mismo autor, caché de 32 bits) | 360 M | No disponible | ExecuTorch `.pte`, pesos fp32, caché KV fp32 | Apache-2.0 | Coincidencia del primer token 98,6 % y KL medio 0,000 frente al original; base de comparación en velocidad |
| HuggingFaceTB/SmolLM2-360M-Instruct (original) | 360 M | No disponible en la información proporcionada | Pesos PyTorch/safetensors | Apache-2.0 | Referencia de calidad en las métricas KL y de coincidencia |
| Otros LLM en dispositivo de ~300-500 M con formato GGUF/ExecuTorch | No disponible | No disponible | GGUF o ExecuTorch | Variable | No disponible en la información proporcionada |

## Limitaciones y advertencias

- La calidad medida corresponde a un conjunto pequeño de 141 prompts reservados y 856 tokens; no es una medición de precisión en tareas y no debe extrapolarse a aplicaciones sensibles.
- El fichero de 2k muestra una coincidencia de primer token del 97,9 % (98,6 % con caché de 32 bits); el 2,1 % de discrepancia puede afectar a generaciones con formatos estrictos.
- La ventana de contexto está fijada en cada fichero `.pte`; no se puede cambiar dinámicamente sin cargar otro fichero.
- Ligero incremento de tamaño en la variante de 32k (1,51 GB frente a 1,50 GB).
- Requiere ExecuTorch 1.5.1 o superior con operadores personalizados y kernels cuantizados; versiones anteriores no son compatibles.
- No se han publicado mediciones de latencia o de velocidad en teléfonos; las cifras de velocidad proceden de un estudio sobre otros cuatro modelos.
- El modelo base es de 360 millones de parámetros, por lo que sus capacidades de razonamiento, código y matemáticas son las de un modelo de ese tamaño.
- Idioma: la model card no lista idiomas soportados; se heredan los del modelo base, que tampoco se detallan en la información disponible.
- Sesgos: no se documentan sesgos específicos en la información proporcionada, pero se heredan los del dataset del modelo base.
- Riesgo de alucinación: inherente a un modelo de 360 M; conviene validar las salidas en aplicaciones de producción.
- Licencia Apache-2.0, la misma que el modelo base; no se mencionan restricciones adicionales de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/SmolLM2-360M-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Release con caché de 32 bits del mismo autor: https://huggingface.co/experimentalmachines/SmolLM2-360M-Instruct-ExecuTorch
- Estudio sobre caché KV de 8 bits del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicación openweights: https://github.com/alpharomercoma/openweights
