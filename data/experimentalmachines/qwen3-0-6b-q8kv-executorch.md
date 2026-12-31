# experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch

## Resumen

`experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch` es una exportación cuantizada del modelo Qwen3-0.6B de Alibaba para su ejecución en dispositivos con el runtime ExecuTorch (backend XNNPACK de CPU). El cambio principal frente a la exportación previa del autor es que la caché KV se almacena en 8 bits en lugar de 32 bits, mientras que los pesos del modelo se mantienen en fp32. Con ello se consigue reducir el ancho de la caché y acelerar la escritura de respuestas en ventanas largas.

El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parámetros de la familia Qwen3, pensada para razonamiento y generación de texto. Esta variante está orientada a inferencia on-device en Android mediante los archivos `.pte` del runtime ExecuTorch 1.5.1 o superior, con soporte de operadores personalizados (`llama::custom_quantized_sdpa`) y kernels cuantizados.

Su relevancia ahora es doble: por un lado, demuestra que es viable reducir la caché KV a 8 bits en un runtime móvil; por otro, el autor advierte explícitamente de que esta versión no supera sus controles de calidad, por lo que recomiendan la versión de caché de 32 bits para uso práctico. Se distribuye bajo licencia Apache 2.0, con los archivos de licencia del modelo original sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B), exportado a ExecuTorch con backend XNNPACK en CPU |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens, segun el archivo `.pte` elegido (la ventana esta fijada dentro de cada archivo) |
| Tipos de cuantizacion | Caché KV en 8 bits (int8) y pesos en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (archivos ExecuTorch); tamaños de 2,55 GB a 2,61 GB segun la ventana; repositorio total de 12,8 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B, un transformer denso con 0,6 mil millones de parámetros. Sobre ella, el autor ha aplicado una exportación a ExecuTorch para ejecución en CPU con XNNPACK, sustituyendo la caché KV de 32 bits por una caché KV de 8 bits. Los pesos permanecen en fp32, igual que en la versión previa con caché de 32 bits (`experimentalmachines/Qwen3-0.6B-ExecuTorch`). El ancho de la caché está fijado dentro de cada archivo `.pte`, de modo que la elección de ventana (de 2.048 a 32.768 tokens) condiciona el archivo a cargar.

No se proporcionan detalles sobre el conjunto de datos de entrenamiento, el número de tokens o las fases de ajuste (RLHF, DPO) de esta exportación; se trata de una derivativa cuantizada del modelo base. La innovación técnica destacada es la caché KV int8: según el estudio del autor sobre cuatro modelos, con la ventana casi llena la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits, con mayores ganancias en ventanas largas y menor consumo de memoria, mientras que la lectura del prompt fue similar o ligeramente más rápida. Requiere ExecuTorch 1.5.1 o posterior, los operadores personalizados `llama::custom_quantized_sdpa` y los kernels cuantizados; cinco de sus archivos con caché de 8 bits, procedentes de cinco familias de modelos, también se ejecutaron en 1.6.0 y 1.7.0 sobre x86.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles; dependen del modelo base).
- Razonamiento y respuesta en modo de pensamiento del modelo base Qwen3 (con etiquetas think), según las capacidades heredadas de Qwen3-0.6B.
- Ejecución en dispositivo (on-device) en Android y x86 mediante el runtime ExecuTorch.
- Gestión de ventanas de contexto configurables de 2k, 4k, 8k, 16k y 32k tokens seleccionando el archivo `.pte` correspondiente.
- Soporte de operadores cuantizados para atención (`llama::custom_quantized_sdpa`) con caché KV int8.
- Compatibilidad con las aplicaciones openweights y ExecuServe Android (en ExecuServe, el nombre corto del modelo termina en `-q8kv`).
- No se documentan capacidades de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en móviles Android: integrar el archivo `.pte` en una aplicación mediante ExecuTorch para generar texto sin conexión en CPU, aprovechando XNNPACK y la caché KV int8.
- Asistentes conversacionales en dispositivo con respuestas cortas: usar la ventana de 2k o 4k para conversaciones multi-turno ligeras con menor huella de memoria.
- Procesamiento de documentos en el propio dispositivo: la ventana de 16k o 32k permite resumir o responder preguntas sobre textos extensos sin enviar datos a la nube.
- Evaluación de runtimes móviles: servir como banco de pruebas para medir latencia, memoria y throughput de ExecuTorch con operadores cuantizados en Android y x86.
- Prototipado de aplicaciones de privacidad: ejecutar generación de texto en dispositivos con requisitos de soberanía de datos, sin depender de servicios externos.
- Investigación sobre cuantización de caché KV: comparar el comportamiento de la caché int8 frente a la de 32 bits en tareas controladas con prompts de referencia.
- Educación y demos: desplegar demos en aplicaciones Android como openweights o ExecuServe para mostrar modelos locales de 0,6B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica, en cambio, métricas de fidelidad respecto al modelo original, medidas en el archivo de 2k con ExecuTorch 1.5.1 sobre x86, con 141 prompts reservados (primer token) y 1.505 tokens a lo largo de las propias respuestas del original:

| Métrica | Caché de 8 bits | Caché de 32 bits |
|---|---|---|
| Prompt reservado: primer token del original mantenido | 56,7 % | 98,6 % |
| Prompt reservado: KL medio | 0,545 | 0,000 |
| A lo largo de las respuestas: token del original mantenido | 97,8 % | 100,0 % |
| A lo largo de las respuestas: KL medio | 0,023 | 0,000 |

El autor señala que estas métricas miden la primera elección y la distribución de salida, no la precisión en tareas. Además, los archivos con caché de 8 bits fallan su control de decisión (mantener el primer token original en el 90 % de los prompts seguros: obtienen 3 de 4) y no cumplen sus límites de calidad (KL medio de 0,55 frente al 0,00 de la caché de 32 bits, con un límite de 0,10). La versión con caché de 32 bits aprueba con 4 de 4 y es la recomendada por el autor como opción más segura.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para CPU con XNNPACK. Los archivos `.pte` ocupan entre 2,55 GB (2k) y 2,61 GB (32k), más la memoria de la caché KV en 8 bits.
- GPU recomendadas: no disponible; esta exportación está orientada a CPU (XNNPACK) y Android, no a GPU.
- Ejecución en GPU de consumo: no aplica a esta exportación por estar pensada para CPU.
- Opciones de despliegue: runtime ExecuTorch 1.5.1 o superior (probado hasta 1.7.0 en x86 para estos archivos); aplicaciones openweights y ExecuServe en Android; backend XNNPACK.
- Latencia y throughput estimados: los archivos no se han cronometrado en un teléfono. Según el estudio del autor con otros cuatro modelos, la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, con ganancias mayores en ventanas más largas, y usó menos memoria; la lectura del prompt fue similar o algo más rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-q8kv-ExecuTorch (esta ficha) | 0,6B | 2k–32k según archivo | Falla controles de fidelidad del autor (KL 0,545 en primer token) | Apache 2.0 | Hugging Face, 51 descargas |
| experimentalmachines/Qwen3-0.6B-ExecuTorch (caché KV de 32 bits) | 0,6B | 2k–32k según archivo | Supera los controles de calidad (4 de 4, KL 0,000) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (original) | 0,6B | Según configuración original del modelo | Referencia base fp32 | Apache 2.0 | Hugging Face |

La alternativa directa recomendada por el propio autor es la versión con caché KV de 32 bits, que mantiene los pesos en fp32 y supera los controles de fidelidad, a cambio de más memoria y menor velocidad de escritura en ventanas largas. El modelo original Qwen/Qwen3-0.6B sirve como referencia de fidelidad en las métricas del autor.

## Limitaciones y advertencias

- La caché KV de 8 bits no supera los controles de calidad del autor: mantiene el primer token del original en el 56,7 % de los prompts reservados frente al 98,6 % de la caché de 32 bits, y su KL medio (0,545) supera ampliamente el límite de 0,10.
- El autor recomienda usar los archivos con caché de 32 bits como opción más segura para producción.
- Las métricas de calidad se han medido solo en el archivo de 2k; las ventanas más largas solo pasaron el control de primer token (3 de 4).
- La ventana de contexto está fijada dentro de cada archivo `.pte`, por lo que cambiar de longitud exige cargar otro archivo.
- No hay datos de idiomas soportados ni de rendimiento en tareas estándar; las métricas publicadas no miden precisión en tareas.
- Riesgo de alucinación inherente a un modelo de 0,6B parámetros y sesgos desconocidos del modelo base (no documentados en esta ficha).
- Los archivos no se han cronometrado en un teléfono; las cifras de velocidad proceden de un estudio con otros cuatro modelos.
- Requiere ExecuTorch 1.5.1 o superior con operadores personalizados y kernels cuantizados; el uso de versiones anteriores no está soportado.
- La licencia Apache 2.0 permite uso comercial con las obligaciones de atribución y avisos correspondientes; los archivos de licencia del modelo original se incluyen sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-0.6B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Versión con caché KV de 32 bits: https://huggingface.co/experimentalmachines/Qwen3-0.6B-ExecuTorch
- Estudio del autor sobre caché KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicación openweights en Android: https://github.com/alpharomercoma/openweights
- Licencia: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
