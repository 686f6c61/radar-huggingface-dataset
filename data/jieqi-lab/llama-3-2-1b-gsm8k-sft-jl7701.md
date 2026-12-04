# Jieqi-lab/Llama-3.2-1B-gsm8k-sft-jl7701

## Resumen

Llama-3.2-1B-gsm8k-sft-jl7701 es un adaptador LoRA de rango 8 construido sobre Llama-3.2-1B y entrenado mediante supervisión completa (SFT) sobre el conjunto de datos GSM8K. Lo desarrolla Jieqi Li (usuario jl7701) en el contexto de la asignatura COMS 4705 (Assignment 4), partiendo de una copia del modelo base proporcionada por el curso (coms4705-hewitt/Llama-3.2-1B). El objetivo es especializar un modelo de 1.200 millones de parámetros en la resolución de problemas aritméticos de varios pasos y en la producción de una respuesta numérica final en el formato `#### <ANSWER>`.

El repositorio contiene únicamente el adaptador PEFT y el tokenizador, no los pesos completos del modelo base, por lo que requiere descargar Llama-3.2-1B por separado para su uso. El entrenamiento empleó los 7.473 ejemplos de entrenamiento de GSM8K durante dos épocas, con una longitud máxima de secuencia de 400 tokens y una única GPU Tesla T4. La validación final alcanzó una entropía cruzada de 0,5902 sobre la muestra de 100 ejemplos del curso.

Su relevancia es acotada: se trata de un artefacto académico con 18 descargas y sin likes, útil como referencia de cómo aplicar LoRA a un modelo pequeño para tareas de razonamiento matemático, pero no como modelo de producción. El resultado publicado (19,0 % de coincidencia exacta en los primeros 200 problemas del test de GSM8K) es modesto y el propio autor advierte que no constituye una evaluación sobre el split completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA de rango 8 sobre las proyecciones de atención |
| Parametros totales | 1.200 millones (modelo base Llama-3.2-1B); el adaptador LoRA añade un número reducido de parámetros entrenables (no cuantificado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 400 tokens de secuencia máxima durante el entrenamiento; la ventana nativa del modelo base Llama-3.2-1B es de 128.000 tokens, aunque no se ha validado en este adaptador |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors en precisión de entrenamiento; el ejemplo de uso carga en float16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + tokenizador; requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-1B, un transformer decoder-only con atención causal estándar (no se documentan modificaciones arquitectónicas en la model card). Las matrices LoRA se insertan en `q_proj`, `k_proj`, `v_proj` y `o_proj`, con rango 8, alpha 32 y dropout 0,05. El entrenamiento usa entropía cruzada únicamente sobre la respuesta (response-only cross-entropy), lo que concentra el aprendizaje en la generación de la solución y no en el prompt.

Los datos son los 7.473 ejemplos de entrenamiento de openai/gsm8k, recorridos durante dos épocas, con un límite de 400 tokens por secuencia, learning rate 2e-4, batch efectivo de 16 y semilla 42. El entrenamiento se ejecutó en una Tesla T4. No se menciona RLHF, DPO ni ninguna fase de alineación adicional; el proceso es exclusivamente SFT supervisado. La validación final sobre la muestra de 100 ejemplos del curso arrojó una entropía cruzada de 0,5902. El notebook de referencia usa Transformers 5.22.2 y PEFT 0.22.0.

## Capacidades

- Generación de texto en inglés orientada a la resolución de problemas matemáticos de primaria (estilo GSM8K).
- Razonamiento aritmético de varios pasos con formato de respuesta forzado: el modelo cierra la solución con una línea `#### <ANSWER>`.
- Generación de cadenas de razonamiento paso a paso ("Solve the math problem step by step").
- Decodificación greedy reproducible (el ejemplo de la model card usa `do_sample=False`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena aritmética.
- Capacidad multilingüe: no disponible; el modelo declara únicamente inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Evaluación académica de técnicas de fine-tuning: el adaptador sirve como referencia reproducible para comparar LoRA frente a full fine-tuning en un modelo de 1B sobre GSM8K, con hiperparámetros y semilla documentados.
- Prototipado de tutores de matemáticas básicas: se puede integrar en un cuaderno o demo local que reciba un enunciado aritmético y devuelva la solución paso a paso, aceptando la tasa de acierto del 19 % como suficiente para un prototipo no crítico.
- Generación de datos sintéticos de razonamiento: el modelo puede producir cadenas de solución etiquetadas con `#### <ANSWER>` que luego se filtran por verificación numérica y se reutilizan para aumentar un dataset de entrenamiento.
- Pruebas de pipelines de verificación numérica: el formato de respuesta fijo permite validar de extremo a extremo un verificador automático de respuestas (parseo de `####`, comparación numérica) en un entorno controlado.
- Experimentos de cuantización y despliegue en hardware modesto: al ser un adaptador sobre un modelo de 1B, cabe en GPU de consumo y permite medir latencia y throughput en configuraciones como llama.cpp u Ollama tras fusionar el adaptador.
- Docencia y demostraciones de PEFT: el repositorio ejemplifica el flujo completo (carga con `AutoPeftModelForCausalLM`, generación con `transformers`) y sirve como material de clase para mostrar cómo se aplica un adaptador LoRA a un modelo base.
- Investigación sobre sobreajuste en datasets pequeños: con dos épocas sobre 7.473 ejemplos y una validación de solo 100 muestras, el modelo es un caso de estudio útil para analizar la brecha entre pérdida de validación y exactitud en test.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GSM8K test (primeros 200 problemas) | Decodificación greedy, límite de 300 tokens, verificador numérico del curso | 38/200 coincidencias exactas (19,0 %) |
| GSM8K validación (muestra de 100 ejemplos del curso) | Entropía cruzada | 0,5902 |

El autor advierte explícitamente que el resultado de 19,0 % corresponde a un subconjunto (200 de los 1.319 problemas del test) y no a una evaluación sobre el split completo. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, el modelo base de 1B ocupa aproximadamente 2,5 GB de pesos, más overhead de activaciones y caché KV; con el adaptador cargado en float16 se puede ejecutar en GPUs con 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float16; una Tesla T4 (16 GB) fue suficiente para el entrenamiento y sirve para inferencia; también A100, H100 o RTX 4090 sin problema.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 y similares. En GPUs de 4-6 GB sería necesario cuantizar o usar CPU.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor), y tras fusionar el adaptador con el modelo base, vLLM, llama.cpp, Ollama o TGI. La model card no proporciona recetas para estas herramientas.
- Latencia y throughput estimados: no disponible. El autor solo documenta el uso de una Tesla T4 para entrenamiento y una generación con `max_new_tokens=300` en el ejemplo, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-gsm8k-sft-jl7701 (este) | 1,2 B (base) + LoRA r8 | 400 tokens en entrenamiento; 128k nativo del base | 19,0 % en 200 problemas del test | Llama 3.2 Community | Hugging Face, 18 descargas |
| Llama-3.2-1B (base, sin adaptador) | 1,2 B | 128k | no disponible en la información proporcionada | Llama 3.2 Community | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8 B | 128k | no disponible en la información proporcionada | Llama 3.1 Community | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible. La diferencia principal frente al base es la especialización en formato GSM8K y el sobreajuste controlado al estilo de respuesta del curso; frente a un modelo de 8B, la diferencia esperable es de capacidad de razonamiento, aunque este dato no está documentado aquí.

## Limitaciones y advertencias

- El resultado de 19,0 % se calcula sobre 200 problemas del test, no sobre el split completo; no debe citarse como exactitud oficial en GSM8K.
- La validación se realizó sobre solo 100 ejemplos del curso, lo que hace la métrica de entropía cruzada (0,5902) poco representativa.
- El adaptador está entrenado con un límite de 400 tokens de secuencia; entradas más largas pueden degradar el comportamiento y no se ha validado el uso con el contexto nativo de 128k del modelo base.
- El modelo solo declara inglés; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en el razonamiento aritmético: el verificador numérico del curso solo comprueba la respuesta final, no la validez de los pasos intermedios.
- Sesgos conocidos: no documentados en la model card, pero al derivar de Llama 3.2 hereda los sesgos del modelo base y de los datos de GSM8K (problemas de primaria con sesgo cultural y de dominio).
- Restricciones de licencia: Llama 3.2 Community License, que impone condiciones de uso comercial y obligaciones de atribución; el repositorio incluye `LICENSE.txt` y `NOTICE` con la atribución original.
- El repositorio no contiene los pesos completos; requiere descargar el modelo base `coms4705-hewitt/Llama-3.2-1B` (copia del curso) o el Llama-3.2-1B oficial, con el riesgo de incompatibilidad si los pesos difieren.
- Es un artefacto académico con 18 descargas y sin mantenimiento documentado; no hay garantías de soporte ni de actualizaciones.
- El ejemplo de la model card usa `dtype=torch.float16` y Transformers 5.22.2 con PEFT 0.22.0; versiones distintas pueden requerir ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jieqi-lab/Llama-3.2-1B-gsm8k-sft-jl7701
- Modelo base (copia del curso): https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio PEFT: https://github.com/huggingface/peft
