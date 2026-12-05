# agk4444/telugu-poem-model

## Resumen

telugu-poem-model es un ajuste fino de un modelo de lenguaje de 278 millones de parámetros especializado en la generación de poesía en telugu, desarrollado por AGK FIRE INC. Parte de la base Udgam Labs Vemana-Base, un transformer de arquitectura Gemma-4 text con tokenizador SentencePiece propio de 32.000 tokens, y se ha entrenado sobre un corpus de 15.361 poemas en telugu para reproducir la forma métrica del verso telugu, en particular el estilo Vemana satakam.

El modelo resuelve un problema acotado: dado el primer verso de un poema, continuar en forma de verso telugu de cuatro líneas, incluyendo el estribillo final tradicional (makutam) y, cuando se le pide, una sección de significado. No está diseñado para recuperar poemas concretos de memoria; de hecho, la propia model card documenta un resultado de 0/40 en coincidencia exacta sobre poemas no vistos, tanto en el modelo base como en el ajustado.

Es relevante ahora por su tamaño reducido y su licencia Apache-2.0, que permiten ejecutarlo en CPU con cuantización GGUF Q8_0 (~285 MB) a unas 22 tokens por segundo en 4 hilos. Es un caso práctico de ajuste fino de bajo coste (dos T4 de Kaggle, menos de dos horas) sobre un modelo base pequeño para una tarea creativa y culturalmente específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, layout Gemma-4 text |
| Parametros totales | 278.214.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (~570 palabras en telugu) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; pesos originales en fp32 |
| Idiomas soportados | telugu (te) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con el layout de texto de Gemma-4 y un tokenizador SentencePiece propio de 32.000 tokens, heredado de Vemana-Base (278.214.144 parámetros, Apache-2.0). El ajuste fino se realizó durante 3 épocas con tasa de aprendizaje 5e-5, decaimiento coseno y un 3% de warmup, con batch efectivo de 32 (micro-batch 2 × 2 GPU × 8 pasos de acumulación). Los pesos se mantuvieron en fp32 con autocast fp16 (las T4 no soportan bf16) y checkpointing de activaciones. El entrenamiento se ejecutó en 2 × NVIDIA T4 de Kaggle en aproximadamente 1 hora y 56 minutos, con una pérdida final de 2,58 (medias por época de 2,94 / 2,51 / 2,15). El software utilizado fue transformers 5.23.0 junto con torch, datasets y accelerate.

El corpus de entrenamiento consta de 15.361 poemas en telugu (v3) separados por líneas en blanco, con autores como Vemana (572 poemas), Bhagavatam, Sumati y Dasu, entre otros. Se generaron 16.385 documentos de entrenamiento: 15.321 poemas en bruto, 532 pares de primer verso → poema y 532 pares de poema → significado. Los 40 poemas de evaluación se excluyeron de todos los tipos de documento. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre texto.

## Capacidades

- Generación de texto en telugu en forma de verso, con estructura de cuatro líneas y estribillo final (makutam).
- Continuación a partir de un primer verso proporcionado como señal (cue).
- Generación de secciones de significado cuando se solicita en el prompt.
- Reproducción de la forma métrica del estilo Vemana satakam.
- Inferencia en CPU mediante llama.cpp con el GGUF Q8_0.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento, visión ni audio.
- Capacidad multilingüe limitada al telugu; no se documenta soporte de otros idiomas.

## Casos de uso

- Generación creativa de poesía en telugu: dado un primer verso, el modelo produce un poema de cuatro líneas con makutam, útil para talleres literarios o aplicaciones de escritura asistida en telugu.
- Herramienta educativa para el estudio del estilo Vemana: permite mostrar la estructura formal del satakam a estudiantes, generando ejemplos que respetan la métrica y el estribillo.
- Prototipado rápido en CPU: con el GGUF Q8_0 (~285 MB) y 22 tokens/s en 4 hilos, se puede desplegar en portátiles o servidores sin GPU para demos interactivas.
- Generación de variaciones poéticas a partir de un verso semilla: útil para explorar continuaciones alternativas en aplicaciones de co-creación literaria.
- Producción de texto de relleno temático en telugu para maquetas de libros o aplicaciones culturales, siempre con revisión humana por el riesgo de invención de versos.
- Investigación sobre ajuste fino de bajo coste: sirve como referencia reproducible de un pipeline de fine-tuning en 2 × T4 con transformers y exportación a GGUF.
- Generación de explicaciones de significado aproximadas: cuando se solicita, el modelo produce una sección de significado plausible, adecuada como borrador que un humano debe validar.

## Benchmarks y rendimiento

La model card solo publica una evaluación de coincidencia exacta literal sobre 40 poemas Vemana no vistos, con decodificación greedy y normalización Unicode y de espacios:

| Modelo | Coincidencia exacta literal |
|---|---|
| Vemana-Base (base) | 0 / 40 |
| telugu-poem-model (ajustado) | 0 / 40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El rendimiento de inferencia documentado es de aproximadamente 22 tokens por segundo en CPU con 4 hilos usando el GGUF Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en fp32 los pesos ocupan aproximadamente 1,1 GB y el repo completo 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para fp32; el entrenamiento se realizó en 2 × NVIDIA T4.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp con el GGUF Q8_0. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: ~22 tokens/s en CPU con 4 hilos y Q8_0; no se documentan cifras en GPU.
- Nota de uso: con llama.cpp debe usarse llama-completion en lugar de llama-cli, ya que este último envuelve el prompt en una plantilla de chat que el modelo base no espera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| telugu-poem-model | 278M | 1.024 | telugu | Apache-2.0 | safetensors, GGUF |
| Udgam Labs Vemana-Base | 278M | no disponible | telugu | Apache-2.0 | safetensors |
| Modelos de poesía en telugu de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de comparación documentado es su modelo base Vemana-Base, sobre el que mejora en adherencia a la forma poética (mantiene el verso señal, el makutam y produce líneas plausibles), aunque ambos obtienen 0/40 en coincidencia exacta literal.

## Limitaciones y advertencias

- Sin recuperación literal de poemas no vistos: 0/40 en coincidencia exacta; no debe usarse como fuente de citas.
- Modelo base pequeño (278M): inventa versos y en ocasiones mezcla líneas de otros poemas.
- Las secciones de "significado" pueden ser plausibles pero incorrectas.
- Solo telugu; no se documenta soporte de otros idiomas.
- Contexto limitado a 1.024 tokens (~570 palabras en telugu).
- La decodificación por muestreo se desvía rápidamente de la forma; se recomienda decodificación greedy.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan garantías de calidad para producción.
- No se documentan sesgos específicos en la información disponible.
- El dataset de ajuste fino es privado, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agk4444/telugu-poem-model
- Modelo base Vemana-Base: https://huggingface.co/udgamlabs/Vemana-Base
- Dataset de ajuste fino (privado): https://huggingface.co/datasets/agk4444/telugu-poems-finetune
- Demo Vemana RAG: https://vemana.socialnews.xyz
- llama.cpp: https://github.com/ggml-org/llama.cpp
