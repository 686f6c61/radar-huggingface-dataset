# Kuantum-ai1/TinyCode1.2-164M-Python-Instruct

## Resumen

TinyCode1.2-164M-Python-Instruct es un modelo de lenguaje especializado en generación de código Python, desarrollado por Kuantum-ai1. Se trata de un fine-tuning por instrucciones del modelo base Kuantum-ai1/TinyCode1.2-164M-Python, que a su vez deriva de la arquitectura GPT-BigCode de 164 millones de parámetros (la misma familia que bigcode/tiny_starcoder_py). El modelo responde a peticiones en lenguaje natural devolviendo un único bloque de código Python delimitado por vallas Markdown, sin explicaciones adicionales.

El problema que aborda es acotado pero concreto: ofrecer un generador de código Python extremadamente ligero (126-195 MB en cuantización GGUF) que pueda ejecutarse en hardware muy modesto, incluso en CPU, para tareas de autocompletado o generación de snippets en entornos con recursos limitados. Su ventana de contexto es de 1024 tokens, suficiente para instrucciones cortas y funciones de tamaño pequeño o medio.

Es relevante dentro del ecosistema open source por su tamaño reducido y su licencia permisiva (bigcode-openrail-m), así como por el cuidado en la limpieza del dataset de entrenamiento (filtrado de contaminación con HumanEval, MBPP y BigCodeBench). No obstante, sus cifras de rendimiento son modestas y el propio autor advierte que no debe usarse para código en producción sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-BigCode (transformer decoder-only, tipo GPT-2 con soporte multi-query) |
| Parametros totales | 164.144.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF: Q4_0, Q4_K_M, Q4_K_S, Q5_K_M, Q6_K, Q8_0; safetensors en fp16/bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-BigCode, un transformer decoder-only de 164 millones de parámetros con atención multi-query, la misma familia que bigcode/tiny_starcoder_py. El fine-tuning por instrucciones se realizó sobre 30 millones de tokens durante 2 épocas, combinando 21,4 millones de tokens de pares instrucción-respuesta (donde la respuesta es el bloque de código Python de la contestación y la pérdida se calcula solo sobre la respuesta) con 8,6 millones de tokens de Python plano para preservar la capacidad de completado.

Los datos de instrucciones provienen de iamtarun/python_code_instructions_18k_alpaca, nickrosh/Evol-Instruct-Code-80k-v1, bigcode/self-oss-instruct-sc2-exec-filter-50k e ise-uiuc/Magicoder-OSS-Instruct-75K; el Python plano procede de jon-tow/starcoderdata-python-edu. El pipeline de filtrado incluyó validación sintáctica con `ast.parse`, límites de longitud y de longitud de línea, comprobación de ratio alfabético, deduplicación exacta y eliminación de muestras que compartieran alguna línea normalizada (de 40 o más caracteres, excluyendo imports) con HumanEval, cualquier split de MBPP o BigCodeBench, además de la eliminación de 1217 muestras candidatas que contenían descripciones de tareas MBPP. El entrenamiento se ejecutó en 2x NVIDIA T4 con DDP, precisión mixta fp16, longitud de secuencia 1024, batch de 32k tokens, LR máximo 2e-05 y schedule coseno.

## Capacidades

- Generación de código Python a partir de instrucciones en lenguaje natural, devolviendo un único bloque de código delimitado por vallas Markdown.
- Completado de código Python (capacidad heredada del modelo base y reforzada con 8,6 millones de tokens de Python plano).
- Formato de prompt específico con `### Instruction:` / `### Response:`, soportado por `tokenizer.apply_chat_template`.
- Detención limpia tras cerrar el bloque de código (genera EOS).
- No incluye explicaciones en lenguaje natural: solo código.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo "thinking".
- Multilingüe limitado: solo inglés para las instrucciones.

## Casos de uso

- Autocompletado de código en editores ligeros: el modelo puede integrarse en plugins de IDE o entornos web para sugerir funciones Python cortas, gracias a su reducido tamaño (126-195 MB en GGUF) y a su capacidad de completado preservada durante el entrenamiento.
- Generación de snippets en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, es adecuado para dispositivos embebidos, Raspberry Pi o contenedores sin GPU donde no es viable un modelo mayor.
- Prototipado rápido de funciones utilitarias: para tareas como "escribe una función que devuelva el n-ésimo número de Fibonacci" o "parsea un CSV y devuelve un diccionario", el modelo produce código directamente ejecutable tras revisión.
- Educación y demostraciones: útil para mostrar el funcionamiento de un modelo de código pequeño en talleres, tutoriales o pruebas de concepto, dado su bajo coste de despliegue y su formato de salida predecible (un solo bloque de código).
- Generación de tests unitarios sencillos: puede generar funciones de prueba básicas para código Python existente, aunque el resultado requiere validación.
- Preprocesado en pipelines de datos: para generar transformaciones de datos en Python (limpieza, normalización, conversión de formatos) en flujos batch donde la latencia no es crítica y el coste por inferencia debe ser mínimo.
- Filtrado o clasificación auxiliar de código: su capacidad de completado permite usarlo como señal heurística en tareas de detección de código Python mal formado o incompleto.

## Benchmarks y rendimiento

Resultados publicados por el autor con un harness ligero propio (asserts en subproceso, timeout de 10 s, solo librerías preinstaladas en Kaggle, prompts de más de 1024 tokens cuentan como fallo). Pass@1 con decodificación greedy; pass@3 con estimador no sesgado de Chen et al. (2021) a partir de 5 muestras (temperatura 0.8, top_p 0.95), máximo 200 tokens nuevos.

| Modelo | Params | MBPP pass@1 | MBPP pass@3 |
|---|---|---|---|
| TinyCode1.2-164M-Python-Instruct (prompt crudo) | 164M | 14,0 | 19,84 |
| TinyCode1.2-164M-Python-Instruct (plantilla instruct) | 164M | 13,0 | 18,7 |
| TinyCode1.2-164M-Python (versión anterior) | 164M | 8,8 | 13,56 |
| Base: bigcode/tiny_starcoder_py | 164M | 4,8 | no disponible |

| Modelo | Params | MBPP+ pass@1 | MBPP+ pass@3 |
|---|---|---|---|
| TinyCode1.2-164M-Python-Instruct (prompt crudo) | 164M | 19,31 | 21,67 |
| TinyCode1.2-164M-Python-Instruct (plantilla instruct) | 164M | 16,93 | 23,12 |
| TinyCode1.2-164M-Python (versión anterior) | 164M | 11,9 | 16,06 |
| Base: bigcode/tiny_starcoder_py | 164M | 7,94 | 8,68 |

Mejora absoluta de la versión instruct (plantilla) frente a la anterior: +4,20 en MBPP pass@1, +5,14 en MBPP pass@3, +5,03 en MBPP+ pass@1 y +7,06 en MBPP+ pass@3. El harness de MBPP+ no es el pipeline oficial de EvalPlus, por lo que las cifras no son directamente comparables con su leaderboard; las soluciones de referencia superan el 99,7 % de los problemas en este harness.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 330 MB de pesos más overhead (menos de 1 GB en total); en GGUF Q4_0 (126 MB), Q4_K_M (134 MB), Q4_K_S (127 MB), Q5_K_M (145 MB), Q6_K (157 MB) y Q8_0 (195 MB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo se entrenó en 2x NVIDIA T4, pero para inferencia basta una T4, una GTX 1650 o incluso una iGPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), así como en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), text-generation-inference (el repo está marcado como endpoints_compatible). vLLM no está documentado explícitamente para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera una latencia muy baja incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCode1.2-164M-Python-Instruct | 164M | 1024 | 14,0 (crudo) / 13,0 (plantilla) | bigcode-openrail-m | Hugging Face (safetensors + GGUF) |
| Kuantum-ai1/TinyCode1.2-164M-Python (anterior) | 164M | 1024 | 8,8 | bigcode-openrail-m | Hugging Face |
| bigcode/tiny_starcoder_py (base) | 164M | 1024 | 4,8 | bigcode-openrail-m | Hugging Face |
| Alternativas de mayor tamaño (p. ej. StarCoderBase-1B, CodeLlama-7B) | 1B-7B | 2k-16k | no disponible en esta ficha | bigcode-openrail-m / Llama 2 | Hugging Face |

La comparación directa con modelos de mayor tamaño no está disponible en la información proporcionada. Frente a su base y su versión anterior, el modelo instruct mejora de forma consistente en MBPP y MBPP+, a costa de un formato de salida más rígido (solo código, sin explicaciones).

## Limitaciones y advertencias

- Modelo muy pequeño (164M parámetros): comete errores frecuentes y el propio autor desaconseja confiar en él para código en producción.
- Solo responde con código Python, sin explicaciones ni aclaraciones; no admite peticiones que requieran razonamiento en lenguaje natural.
- Contexto limitado a 1024 tokens: los prompts más largos se truncan o fallan en el harness de evaluación.
- Solo soporta inglés en las instrucciones.
- Riesgo de alucinación y de generar código sintácticamente válido pero semánticamente incorrecto; todo el código generado debe revisarse antes de su uso.
- Varios de los datasets de instrucciones son generados por LLM; el autor recomienda verificar sus licencias antes de un uso comercial.
- La licencia bigcode-openrail-m incluye restricciones de uso (cláusulas de uso aceptable y obligaciones de atribución); conviene revisar sus términos antes de desplegar el modelo en productos comerciales.
- Los benchmarks publicados usan un harness ligero no oficial (especialmente en MBPP+), por lo que no son directamente comparables con leaderboards estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode1.2-164M-Python-Instruct
- Modelo base: https://huggingface.co/Kuantum-ai1/TinyCode1.2-164M-Python
- Modelo base original de la familia: https://huggingface.co/bigcode/tiny_starcoder_py
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset nickrosh/Evol-Instruct-Code-80k-v1: https://huggingface.co/datasets/nickrosh/Evol-Instruct-Code-80k-v1
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset ise-uiuc/Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset jon-tow/starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- Dataset MBPP+: https://huggingface.co/datasets/evalplus/mbppplus
