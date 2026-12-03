# Kuantum-ai1/TinyCode1.1-164M-Python-Instruct

## Resumen

TinyCode1.1-164M-Python-Instruct es un modelo de lenguaje especializado en generación de código Python, desarrollado por Kuantum-ai1. Se trata de un ajuste fino por instrucciones del modelo base Kuantum-ai1/TinyCode1.1-164M-Python, a su vez derivado de la arquitectura GPT-BigCode de 164 millones de parámetros. Su propósito es responder a peticiones en lenguaje natural devolviendo un único bloque de código Python delimitado por vallas de Markdown, sin explicaciones adicionales.

El modelo se ha entrenado sobre 25 millones de tokens (2 épocas) que combinan pares de instrucción-código (18,7 millones de tokens) con código Python plano (6,3 millones de tokens), con el objetivo de mantener tanto la capacidad de seguir instrucciones como la de completar código. Es relevante por su tamaño reducido (164 millones de parámetros), que permite ejecutarlo en hardware muy modesto, incluso en CPU, y por su enfoque estrictamente acotado a la generación de funciones Python a partir de descripciones.

Con una ventana de contexto de 1024 tokens y licencia bigcode-openrail-m, el modelo está pensado como una herramienta ligera para tareas de autocompletado o generación de fragmentos de código en entornos con recursos limitados, no como un asistente de programación de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-BigCode) |
| Parametros totales | 164.144.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF: Q4_0, Q4_K_M, Q4_K_S, Q5_K_M, Q6_K, Q8_0; safetensors en fp16 |
| Idiomas soportados | ingles (en) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only basada en GPT-BigCode, la misma familia que el modelo base bigcode/tiny_starcoder_py, con 164 millones de parámetros. El ajuste fino se realizó sobre el modelo Kuantum-ai1/TinyCode1.1-164M-Python, que a su vez parte del citado tiny_starcoder_py. El entrenamiento utilizó 2 GPUs NVIDIA T4 con paralelismo de datos (DDP) y precisión mixta fp16, longitud de secuencia de 1024 tokens, lotes de 32 000 tokens, tasa de aprendizaje máxima de 2e-05 y un scheduler coseno. La pérdida se calculó únicamente sobre la respuesta (el bloque de código), no sobre la instrucción.

Los datos de entrenamiento (25 millones de tokens en 2 épocas) provienen de cuatro conjuntos de pares instrucción-código: iamtarun/python_code_instructions_18k_alpaca, nickrosh/Evol-Instruct-Code-80k-v1, bigcode/self-oss-instruct-sc2-exec-filter-50k e ise-uiuc/Magicoder-OSS-Instruct-75K, complementados con 6,3 millones de tokens de código Python plano de jon-tow/starcoderdata-python-edu. El pipeline de filtrado incluyó validación sintáctica con `ast.parse`, límites de longitud y de longitud de línea, comprobación de ratio alfabético, deduplicación exacta y eliminación de muestras que compartieran alguna línea normalizada (de 40 o más caracteres, excluyendo imports) con HumanEval, cualquier split de MBPP o BigCodeBench, o que contuvieran una descripción de tarea de MBPP (se descartaron 1079 muestras candidatas). Tras la tokenización se volvió a escanear el conjunto empaquetado como comprobación final.

## Capacidades

- Generación de código Python a partir de instrucciones en lenguaje natural, devolviendo un único bloque de código delimitado.
- Completado de código Python (capacidad preservada mediante el entrenamiento con código plano).
- Seguimiento del formato de chat mediante `tokenizer.apply_chat_template`, que produce la plantilla `### Instruction:` / `### Response:`.
- Generación determinista con decodificación greedy (el modelo está pensado para `do_sample=False`).
- Finalización controlada: escribe el código y la valla de cierre y emite EOS.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explícito.
- No soporta visión ni audio.
- Capacidad multilingüe limitada al inglés en las instrucciones; el código generado es Python.

## Casos de uso

- Autocompletado de funciones en editores ligeros: el modelo recibe la descripción de una función y devuelve el bloque Python correspondiente, adecuado para entornos con pocos recursos donde no cabe un modelo mayor.
- Generación de utilidades Python en scripts de automatización: dada una petición breve ("escribe una función que devuelva el n-ésimo número de Fibonacci"), produce la función completa, como muestra el ejemplo de uso de la model card.
- Prototipado rápido en notebooks: sirve para generar fragmentos de código de apoyo en cuadernos Jupyter sin depender de servicios en la nube, gracias a su reducido tamaño.
- Docencia y experimentación: su tamaño de 164 millones de parámetros permite estudiar el comportamiento de un modelo ajustado por instrucciones en tareas de código con hardware de gama baja (por ejemplo, una única GPU T4 o incluso CPU).
- Generación de código en pipelines de bajo coste: al poder cuantizarse a GGUF Q4 (126-134 MB), se puede desplegar en dispositivos con memoria muy limitada para tareas de generación de fragmentos simples.
- Filtrado o generación de ejemplos sintéticos de código Python: útil para crear borradores de funciones que luego se revisan o se validan con tests, dado el bajo coste por inferencia.
- Evaluación comparativa de modelos pequeños: sirve como referencia de línea base en experimentos que midan la calidad de generación de código en la franja de los 100-200 millones de parámetros.

## Benchmarks y rendimiento

Resultados publicados en la model card con decodificación greedy, pass@1 (%) y el mismo arnés para todas las filas. Los datos de MBPP provienen de una ejecución anterior del mismo arnés; BigCodeBench se midió solo para la versión anterior (raw prompt) y el modelo instruct (instruct template).

| Modelo | Parametros | MBPP |
|---|---|---|
| TinyCode1.1-164M-Python-Instruct (raw prompt) | 164M | 12,6 |
| TinyCode1.1-164M-Python-Instruct (instruct template) | 164M | 12,0 |
| TinyCode1.1-164M-Python (version anterior) | 164M | 9,8 |
| Base: bigcode/tiny_starcoder_py | 164M | 4,8 |

La comparación instruct (template) frente a la versión anterior arroja una mejora de +2,20 puntos en MBPP. En BigCodeBench (versión v0.1.4, 125 tareas) el modelo se evaluó con un arnés ligero de un prompt a la vez, hasta 500 tokens nuevos dentro del contexto de 1024 tokens, ejecutando cada solución con los tests unitarios de la tarea en un subproceso con 60 s de timeout. El arnés se validó con las soluciones canónicas: 120 de 125 tareas pasan en ese entorno y constituyen el subconjunto ejecutable. El autor advierte que, por tratarse de un arnés ligero, las cifras no son comparables con el leaderboard oficial. La model card no incluye la cifra numérica de BigCodeBench en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 330 MB solo para los pesos (164 millones de parámetros); en GGUF Q4_0, unos 126 MB; en Q8_0, unos 195 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo se entrenó en 2x NVIDIA T4 y cabe holgadamente en A100, H100, RTX 4090 o RTX 3060.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (referencia), llama.cpp y Ollama mediante los ficheros GGUF publicados, y text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia muy baja, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCode1.1-164M-Python-Instruct | 164M | 1024 | 12,6 (raw) / 12,0 (template) | bigcode-openrail-m | Hugging Face (safetensors + GGUF) |
| Kuantum-ai1/TinyCode1.1-164M-Python | 164M | no disponible | 9,8 | bigcode-openrail-m | Hugging Face |
| bigcode/tiny_starcoder_py | 164M | no disponible | 4,8 | bigcode-openrail-m | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma franja de tamaño en la información proporcionada; los tres modelos de la tabla comparten arquitectura y licencia, y las cifras de MBPP proceden del mismo arnés del autor.

## Limitaciones y advertencias

- Modelo pequeño: comete errores frecuentes y no debe usarse como código de producción sin revisión.
- Solo responde con código Python, sin explicaciones; no admite peticiones de otro tipo.
- Ventana de contexto de 1024 tokens, lo que limita instrucciones largas y la generación de funciones extensas.
- Idiomas: las instrucciones están en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: puede generar APIs, funciones o imports inexistentes, dado su tamaño y sus datos de entrenamiento parcialmente generados por LLM.
- Sesgos: no se documentan sesgos específicos en la model card, pero al entrenarse sobre código y datos generados por LLM puede heredar sesgos de esas fuentes.
- Licencia bigcode-openrail-m: permite uso comercial con condiciones (aceptación de los términos de OpenRAIL-M); conviene revisar las restricciones de uso antes de desplegarlo en producción.
- Varios de los datasets de entrenamiento son generados por LLM; el autor recomienda comprobar sus licencias antes de un uso comercial.
- Los resultados de benchmarks proceden de un arnés ligero y no son comparables con el leaderboard oficial de BigCodeBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode1.1-164M-Python-Instruct
- Modelo base: https://huggingface.co/Kuantum-ai1/TinyCode1.1-164M-Python
- Modelo original de partida: https://huggingface.co/bigcode/tiny_starcoder_py
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset nickrosh/Evol-Instruct-Code-80k-v1: https://huggingface.co/datasets/nickrosh/Evol-Instruct-Code-80k-v1
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset jon-tow/starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
