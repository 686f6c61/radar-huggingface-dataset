# DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal

## Resumen

Qwen3.5-4B-3bit-Shift-Metal es una conversión experimental de solo texto del modelo Qwen/Qwen3.5-4B, publicada por el usuario DedalusMoonlight. Aplica una cuantización post-entrenamiento a 3 bits con un desplazamiento compartido (shared shift) sobre las matrices principales del camino de lenguaje, reduciendo el peso del modelo a exactamente 1.814.851.072 bytes (aproximadamente 1,8 GB) frente a los 8,412 GB de los pesos originales. La conversión emplea un decodificador Metal propio para Apple Silicon y un formato de ficheros (`constant.bin`, `constant.json`, `qwen-config.json`) incompatible con Transformers, MLX-LM y GGUF convencionales.

El modelo conserva 4.205.751.296 parámetros en la ruta de texto: se convirtieron 201 matrices a 3 bits (3,4375 bits por peso incluyendo etiquetas) y se mantuvieron 225 tensores pequeños en la precisión original. La torre de visión y el módulo de predicción multi-token del modelo base quedan excluidos, por lo que se trata de un modelo estrictamente textual.

Su relevancia es metodológica: el estudio compara el esquema de desplazamiento compartido con otras alternativas de cuantización a igual tamaño de fichero, mostrando una reducción de perplejidad del 0,68 % frente a Q3_K con feedback de error calibrado, a cambio de renunciar a throughput (35,2 pasos por segundo frente a 59,7 de MLX 4-bit). Es un prototipo de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B, ruta de texto; torre de visión y módulo MTP excluidos) |
| Parametros totales | 4.205.751.296 en la ruta de texto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con etiqueta compartida de 7 bits por grupo de 16 coeficientes (3,4375 bits/peso); 225 tensores pequeños en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `constant.bin` + `constant.json` + `qwen-config.json` (formato propio, incompatible con Transformers, MLX-LM y GGUF) |

## Arquitectura y entrenamiento

La conversión parte del checkpoint Qwen/Qwen3.5-4B y no realiza actualizaciones de gradiente: es una cuantización post-entrenamiento puramente de compresión. Sobre 201 matrices del camino de lenguaje se aplica un esquema en el que una etiqueta compartida de siete bits selecciona, para cada grupo de 16 coeficientes, una escala con signo y un desplazamiento de rejilla; los códigos de tres bits seleccionan los valores individuales. El resultado son 3,4375 bits por peso incluyendo las etiquetas. Los 225 tensores más pequeños se conservan a la precisión del checkpoint original.

El decodificador es una implementación propia en Metal para Apple Silicon, con un runtime que verifica la carga útil y no importa código Python suministrado por el modelo. La evaluación se realizó sobre 65.536 predicciones de siguiente token en 128 ventanas disjuntas de 512 objetivos usando el fichero de validación de WikiText-2 en PyTorch con evaluador FP32 común a todos los métodos comparados. No se aplicó RLHF, DPO ni ajuste fino adicional; la innovación técnica es el desplazamiento compartido por grupo como alternativa a la escala sola o al feedback de error calibrado.

## Capacidades

- Generación de texto en modo conversacional de un solo turno con un envoltorio de chat básico incluido en el ejemplo del repositorio.
- Decodificación greedy en el script de ejemplo; no se documentan estrategias de muestreo adicionales.
- Razonamiento, código, matemáticas y capacidades multilingües: heredadas del modelo base Qwen3.5-4B, pero no evaluadas en esta conversión (el autor indica explícitamente que no midió preferencia de chat, razonamiento, entrada visual, contexto largo ni throughput de prompt).
- Tool calling / function calling: no disponible en la documentación de esta conversión.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación de esta conversión.
- Capacidades especiales: sin visión (torre de visión excluida), sin módulo de predicción multi-token, sin modo thinking documentado.

## Casos de uso

- Investigación en compresión de modelos: el formato permite reproducir la comparativa a igual tamaño de fichero (1.814.851.072 bytes) frente a Q3_K con feedback, escala sola y MLX 4-bit, usando el protocolo fijado en el repositorio y el evaluador FP32 común.
- Inferencia local en Mac con presupuesto de memoria ajustado: el decodificador directo ocupa 1,825 GB de memoria MLX activa frente a 2,383 GB de MLX 4-bit, lo que resulta útil cuando los pesos consumen la mayor parte del presupuesto del dispositivo.
- Validación de metodologías de cuantización: la métrica de perplejidad sobre 65.536 predicciones en 128 ventanas de WikiText-2 sirve como banco de pruebas reproducible para comparar esquemas de cuantización de 3 bits.
- Experimentos de decodificación en Apple Silicon: el runtime Metal propio, sin compilador ni checkpoint original, permite estudiar el coste de throughput (35,2 pasos por segundo frente a 59,7 de MLX 4-bit) a cambio de ahorro de memoria.
- Docencia y divulgación sobre formatos de pesos: el formato `constant.bin` + `constant.json` con etiqueta compartida de 7 bits por grupo de 16 coeficientes es un caso práctico para explicar cuantización por grupos y desplazamiento de rejilla.
- Prototipado de pipelines de solo texto en local: al excluir visión y MTP, el modelo sirve para probar generación de texto greedy en entornos donde no se requiere multimodalidad ni contexto largo.

## Benchmarks y rendimiento

Evaluación sobre 65.536 predicciones de siguiente token en 128 ventanas disjuntas de 512 objetivos (WikiText-2 validación, evaluador FP32 común). Los bytes de modelo excluyen tokenizador, directorio de tensores y estado del runtime; 1 GB = 1.000.000.000 bytes.

| Formato | Peso (GB) | PPL (menor es mejor) | Top-1 |
|---|---:|---:|---:|
| Pesos originales | 8,412 | 11,808 | 49,60 % |
| MLX 4-bit affine | 2,373 | 12,378 | 48,78 % |
| Q4_K con feedback | 2,373 | 11,960 | 49,39 % |
| Q3_K con feedback | 1,815 | 12,533 | 48,54 % |
| Solo escala | 1,815 | 12,506 | 48,52 % |
| Constant shift (este modelo) | 1,815 | 12,448 | 48,70 % |

A igual tamaño de 1.814.851.072 bytes, el desplazamiento compartido redujo la perplejidad de 12,533 a 12,448 frente a Q3_K con feedback de error calibrado; la reducción relativa fue del 0,68 % (intervalo de confianza pareado del 95 %: 0,22 % a 1,15 %) y ganó en 82 de las 128 ventanas. La diferencia de top-1 fue de +0,16 puntos porcentuales, con un intervalo que incluye el cero.

Memoria y velocidad tras la carga (decodificador directo en Apple M4 Pro): 1,825 GB de memoria MLX activa frente a 2,383 GB de MLX 4-bit; 35,2 pasos cacheados por segundo frente a 59,7.

## Requisitos de hardware

- VRAM/memoria unificada: 1,825 GB de memoria MLX activa tras la carga en el decodificador directo (medido en Apple M4 Pro); el fichero de pesos ocupa exactamente 1,814.851.072 bytes.
- GPU recomendadas: Apple Silicon con Metal; probado con Python 3.12 y Metal en un Apple M4 Pro. No se documentan pruebas en GPU NVIDIA ni AMD.
- GPU de consumo: no hay datos para tarjetas gráficas dedicadas; el formato es específico de Metal y no carga en llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: únicamente el runtime del repositorio `DedalusMoonlight/qwen3.5-3bit` (directorio `studies/4B`), con `uv`, Git y curl; el cargador usa `qwen-config.json`, `tokenizer.json`, `constant.bin` y `constant.json`. No se importa código Python suministrado por el modelo.
- Latencia y throughput: 35,2 pasos cacheados por segundo en Apple M4 Pro; el throughput de prompt no se midió (el ejemplo usa procesamiento de prompt de un solo token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-4B-3bit-Shift-Metal (este) | 4.205.751.296 (ruta de texto) | no disponible | 12,448 | Apache-2.0 | Pesos en formato propio, runtime Metal en GitHub |
| Qwen/Qwen3.5-4B (original) | no disponible | no disponible | 11,808 | Apache-2.0 | Hugging Face, formatos estándar |
| MLX 4-bit affine de Qwen3.5-4B | no disponible | no disponible | 12,378 | Apache-2.0 | Ecosistema MLX-LM |
| Q3_K con feedback de error | no disponible | no disponible | 12,533 | Apache-2.0 | Cuantizadores ggml con calibración propia del estudio |

La comparativa se limita a variantes de cuantización del mismo modelo base, que es lo que documenta el estudio. No se dispone de datos de benchmarks frente a modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- Formato propietario e incompatible con Transformers, MLX-LM y GGUF: requiere el runtime del repositorio y no funciona con las herramientas habituales de despliegue.
- Solo texto: la torre de visión y el módulo de predicción multi-token del modelo base están excluidos.
- Evaluación limitada: la perplejidad es una métrica restringida a un único conjunto de datos; el autor no midió preferencia de chat, razonamiento, entrada visual, rendimiento en contexto largo ni throughput de prompt.
- Throughput reducido: 35,2 pasos cacheados por segundo frente a 59,7 de MLX 4-bit; el prototipo sacrifica velocidad para ahorrar memoria.
- Diferencia de top-1 no concluyente: +0,16 puntos porcentuales con intervalo de confianza que incluye el cero.
- Los comparadores con feedback aplican calibración y compensación personalizadas alrededor de cuantizadores ggml y usan formatos de matriz uniformes; los resultados no describen un modelo GGUF mixto estándar.
- Idiomas soportados no documentados en la model card; no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache-2.0 en código, conversor y modelo; el estudio usa código del proyecto independiente qwen3.5-3bit y un checkpoint fijado de Qwen, por lo que conviene revisar `NOTICE.txt` y `LICENSE` antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en esta conversión; deben asumirse los del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Nota de investigación (Markdown): https://huggingface.co/DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal/blob/main/PAPER.md
- Nota de investigación (PDF): https://huggingface.co/DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal/resolve/main/PAPER.pdf
- Medidas: https://huggingface.co/DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal/resolve/main/metrics.json
- Índice legible por máquina: https://huggingface.co/DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal/resolve/main/llms.txt
- Repositorio GitHub: https://github.com/DedalusMoonlight/qwen3.5-3bit
- Protocolo fijado: https://github.com/DedalusMoonlight/qwen3.5-3bit/blob/ef7b27f/studies/4B/protocol.md
- Estudio previo de 0.8B: https://github.com/DedalusMoonlight/qwen3.5-3bit/blob/main/studies/0.8B/paper.md
- Etiqueta de descubrimiento compartida: https://github.com/topics/qwen35-3bit
- NOTICE: https://huggingface.co/DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal/blob/main/NOTICE.txt
- LICENSE: https://huggingface.co/DedalusMoonlight/Qwen3.5-4B-3bit-Shift-Metal/blob/main/LICENSE
