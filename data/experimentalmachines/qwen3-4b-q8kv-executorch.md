# experimentalmachines/Qwen3-4B-q8kv-ExecuTorch

## Resumen

Qwen3-4B-q8kv-ExecuTorch es una versión cuantizada de Qwen/Qwen3-4B preparada por Experimental Machines (usuario `experimentalmachines`) para su ejecución en CPU mediante ExecuTorch y el backend XNNPACK, con el objetivo de desplegar un modelo de 4.000 millones de parámetros en dispositivos Android. La aportación principal frente a la versión anterior de 32 bits de caché KV es que la caché KV se almacena en 8 bits, lo que reduce el consumo de memoria y acelera la escritura de respuestas en ventanas largas.

El repositorio incluye cinco ficheros `.pte` con pesos cuantizados a 4 bits (esquema 8da4w con GPTQ) y ventanas de contexto fijas de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens, con tamaños que van de 2,66 a 2,72 GB. Los pesos 4-bit son idénticos a los de la versión con caché de 32 bits del mismo autor, de modo que la única variable es la anchura de la caché KV, fijada dentro de cada fichero.

La relevancia es práctica: permite ejecutar un modelo de la familia Qwen3 en móviles sin GPU dedicada, manteniendo el 93,6 % de primeros tokens y el 91,4 % de tokens en respuestas respecto al modelo original en fp32, según las mediciones del autor. El repositorio es muy reciente (creado el 28 de diciembre de 2026) y tiene un uso todavía marginal (5 descargas, 0 likes).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, derivado cuantizado para ExecuTorch) |
| Parámetros totales | 4.000 millones (modelo base Qwen3-4B); pesos cuantizados a 4 bits en los ficheros distribuidos |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según fichero `.pte` |
| Tipos de cuantización | Pesos 4-bit (esquema 8da4w, GPTQ); caché KV en 8 bits (int8-kv-cache) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK CPU) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de Qwen/Qwen3-4B (revisión `1cfa9a720891`), por lo que hereda la arquitectura transformer del original, con la particularidad de que los pesos se han cuantizado a 4 bits aplicando GPTQ en un esquema 8da4w (activaciones de 8 bits y pesos de 4 bits) y se han empaquetado en el formato `.pte` de ExecuTorch para el backend XNNPACK. La caché KV se almacena en enteros de 8 bits en lugar de 32 bits, y su anchura está fijada dentro de cada fichero, lo que fuerza a disponer de una variante por cada longitud de ventana (2k, 4k, 8k, 16k y 32k).

No se publican detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, ya que el autor no reentrena el modelo base: únicamente aplica cuantización y conversión de formato. La innovación técnica destacable es el uso de la caché KV en 8 bits con las kernels cuantizadas de ExecuTorch (`llama::custom_quantized_sdpa`), que requiere ExecuTorch 1.5.1 o superior. Según el estudio del autor sobre otros cuatro modelos, la caché de 8 bits escribía respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, con mayores ganancias en ventanas largas, y usando menos memoria; la lectura del prompt costaba un tiempo similar o algo menor. No se incluyen tiempos medidos en teléfono para estos ficheros concretos.

## Capacidades

- Generación de texto autoregresiva con ventanas de contexto de hasta 32.768 tokens en la variante de mayor tamaño.
- Ejecución en CPU mediante XNNPACK y ExecuTorch, sin requerir GPU.
- Compatible con las operaciones LLM personalizadas (`llama::custom_quantized_sdpa`) y kernels cuantizados de ExecuTorch 1.5.1 o superior.
- Integración con las aplicaciones Android openweights y ExecuServe (en esta última el nombre corto del modelo termina en `-q8kv`).
- Calidad medida: en pruebas con 141 prompts reservados y 1.388 tokens a lo largo de las respuestas del original, el 93,6 % de los primeros tokens y el 91,4 % de los tokens en respuestas coinciden con el modelo fp32 original, con una KL media de 0,204 y 0,183 respectivamente frente a 0,164 y 0,180 de la caché de 32 bits.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de texto locales en Android: el fichero de 2k (2,66 GB) permite generar respuestas en CPU dentro de una aplicación móvil sin conexión a la nube, aprovechando la reducción de memoria de la caché KV en 8 bits.
- Chat con contexto amplio en dispositivo: la variante de 32.768 tokens (2,72 GB) permite mantener conversaciones multi-turno largas o procesar documentos extensos completamente en local, aunque a costa de una ventana fija y no dinámica.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo con pesos abiertos y licencia Apache 2.0, es adecuado para casos donde no se pueden enviar datos a servidores externos (notas personales, resúmenes de correo, dictado).
- Prototipado de pipelines ExecuTorch: sirve como referencia para desarrolladores que quieran validar el flujo de conversión y despliegue de un modelo de 4B con caché KV cuantizada antes de llevar sus propios modelos a producción.
- Evaluación de trade-offs de cuantización: al compartir pesos con la versión de caché de 32 bits, permite comparar directamente 8 bits frente a 32 bits en memoria y velocidad manteniendo constantes los pesos.
- Integración en aplicaciones Android existentes mediante openweights o ExecuServe, que ya soportan estos ficheros y las kernels requeridas, sin necesidad de escribir el runtime desde cero.
- Generación offline en entornos sin red (trabajo de campo, dispositivos aislados) con CPU como único recurso de cálculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de fidelidad frente al modelo fp32 original, medidas en el fichero de 2k con ExecuTorch 1.5.1 sobre x86:

| Métrica (fichero 2k) | Caché 8 bits | Caché 32 bits |
|---|---|---|
| Prompts reservados: primer token del original conservado | 93,6 % | 93,6 % |
| Prompts reservados: KL media | 0,204 | 0,164 |
| A lo largo de respuestas: token del original conservado | 91,4 % | 91,3 % |
| A lo largo de respuestas: KL media | 0,183 | 0,180 |

El propio autor advierte que se trata de un conjunto pequeño de mediciones de primera elección y distribución de probabilidad, no de precisión en tareas. Además, el "original's first token kept" de 12 de 12 aparece en la tabla de ficheros, indicando que los 12 casos de control pasan en todas las ventanas.

## Requisitos de hardware

- VRAM/RAM estimada: los cinco ficheros `.pte` ocupan entre 2,66 y 2,72 GB en disco; la memoria en tiempo de ejecución será superior por activaciones y estado del runtime, aunque no se publica una cifra exacta.
- GPU recomendadas: no aplica, el backend es XNNPACK sobre CPU. No se menciona soporte CUDA.
- Cabe en hardware de consumo y móvil: sí, es el objetivo declarado (Android). No se especifican modelos concretos de dispositivo compatibles.
- Opciones de despliegue: ExecuTorch 1.5.1 o superior con las operaciones LLM personalizadas y kernels cuantizados; aplicaciones Android openweights y ExecuServe. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato `.pte`.
- Latencia y throughput: no se han medido estos ficheros en teléfono. El autor cita que, en un estudio con otros cuatro modelos, la caché de 8 bits escribió entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, y que la lectura del prompt costó un tiempo similar o algo menor. Cinco ficheros de 8 bits de cinco familias distintas también se ejecutaron en ExecuTorch 1.6.0 y 1.7.0 sobre x86.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-q8kv-ExecuTorch (este) | 4B, pesos 4-bit | 2k a 32k (fijo) | ExecuTorch `.pte` (XNNPACK) | Apache 2.0 | HF, muy baja difusión (5 descargas) |
| experimentalmachines/Qwen3-4B-ExecuTorch | 4B, pesos 4-bit | según fichero | ExecuTorch `.pte` (caché KV 32 bits) | Apache 2.0 | HF, misma familia del autor |
| Qwen/Qwen3-4B (original) | 4B en fp32/bf16 | no disponible | safetensors | Apache 2.0 | HF, modelo base oficial |
| Otros modelos 4B en ExecuTorch | no disponible | no disponible | `.pte` | no disponible | no disponible |

No se dispone de datos que permitan comparar rendimiento frente a alternativas de 4B fuera del ecosistema ExecuTorch.

## Limitaciones y advertencias

- No hay datos de evaluación en tareas estándar; las únicas métricas publicadas son de fidelidad de distribución frente al modelo fp32 original en un conjunto reducido.
- La cuantización a 4 bits introduce divergencia frente al modelo de referencia (KL media de 0,204 en prompts reservados frente a 0,164 con la caché de 32 bits), por lo que tareas sensibles pueden degradarse.
- La ventana de contexto está fijada por fichero: no se puede ampliar sin elegir otra variante, lo que obliga a seleccionar el fichero correcto en despliegue.
- Requiere ExecuTorch 1.5.1 o superior y las operaciones `llama::custom_quantized_sdpa` y kernels cuantizados; no hay garantía de funcionamiento en versiones anteriores ni en otros runtimes.
- No se han medido tiempos reales en teléfono para estos ficheros; las cifras de velocidad proceden de un estudio con otros modelos.
- Los idiomas soportados no se declaran; no se puede asumir un rendimiento multilingüe sin validarlo previamente.
- Riesgo de sesgos y alucinación: herencia del modelo base Qwen3-4B; la model card no añade información al respecto.
- Licencia Apache 2.0 del modelo original (archivo LICENSE incluido sin cambios), lo que en principio permite uso comercial, pero no se incluyen advertencias específicas del autor sobre condiciones de uso.
- Repositorio muy reciente y con muy poca tracción (5 descargas, 0 likes): no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-4B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Versión hermana con caché KV de 32 bits: https://huggingface.co/experimentalmachines/Qwen3-4B-ExecuTorch
- Estudio del autor sobre caché KV en 8 bits: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicación Android openweights: https://github.com/alpharomercoma/openweights
