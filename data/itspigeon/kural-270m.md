# itspigeon/kural-270m

## Resumen

Kural 270M es un ajuste fino (SFT) del modelo Gemma 3 270M-it de Google, especializado en tamil y publicado por el desarrollador independiente itspigeon. Se trata de un modelo de lenguaje de 268 millones de parámetros (167,8 M en el embedding y 100,3 M en el transformer) que hereda la arquitectura Gemma 3 y el tokenizador original de 262 000 entradas, sin modificaciones. Su objetivo es dar un primer paso hacia un modelo pequeño centrado en tamil que pueda ejecutarse en cualquier portátil sin GPU.

El modelo parte del checkpoint instruction-tuned de Google y se entrena con instrucciones en tamil y en inglés, empleando un contexto de entrenamiento de solo 384 tokens. Es una versión experimental temprana (v0.1) que, según su propio autor, mejora de forma medible al modelo base en tamil pero sigue siendo limitada: comete errores factuales, divaga tras responder y no procesa todavía tamil romanizado (Tanglish).

Su relevancia actual reside en la escasez de modelos pequeños verdaderamente orientados al tamil: la mayoría de alternativas multilingües dedican una fracción mínima de su capacidad a esta lengua. Kural 270M demuestra que un ajuste fino ligero sobre un modelo de 270 M puede mejorar la modelización del lenguaje en tamil (reducción del 9,6 % en bits por byte) a un coste de cómputo mínimo, lo que lo hace útil para experimentación, prototipado y despliegue en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 268 098 176 (167,8 M embedding + 100,3 M transformer) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 384 tokens usados en entrenamiento (contexto nativo de Gemma 3 270M no especificado en la informacion disponible) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tamil (principal), ingles |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (model.safetensors, fp32, 1,07 GB) |

## Arquitectura y entrenamiento

Kural 270M es un transformer decoder-only denso que conserva íntegramente la arquitectura del Gemma 3 270M-it: mismo tokenizador de 262 000 entradas (sin cambios), misma plantilla de chat Gemma y mismos componentes internos. El ajuste se realizó mediante supervisión de instrucciones (SFT) sobre el checkpoint instruction-tuned de Google, obtenido a través del espejo sin restricciones `unsloth/gemma-3-270m-it`. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna otra etapa de alineación posterior.

Los datos de entrenamiento provienen de cuatro conjuntos: `abhinand/tamil-alpaca-orca` (instrucciones en tamil), `CohereForAI/aya_dataset` (multilingüe, con cobertura de tamil), `RajeevanL/tamil_squad-2.0` (comprensión lectora en tamil, solo split de entrenamiento) y `yahma/alpaca-cleaned` (instrucciones en inglés). El contexto de entrenamiento se limitó a 384 tokens, lo que constituye la restricción técnica más relevante del modelo: aunque la arquitectura base soporte ventanas mayores, el ajuste se hizo con secuencias cortas. La pérdida de validación SFT sobre 58 conversaciones reservadas fue de 2,364 (perplejidad 10,6). No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en tamil e inglés, con plantilla de chat Gemma incluida.
- Respuesta a instrucciones en tamil: explicaciones, resúmenes y respuestas a preguntas simples.
- Comprensión lectora básica en tamil (entrenado con el split de entrenamiento de Tamil SQuAD 2.0).
- Razonamiento de sentido común de elección múltiple en tamil, ligeramente por encima del azar (IndicCOPA-ta: 0,546 frente a 0,522 del base).
- Clasificación de sentimiento cero-disparo en tamil (IndicSentiment-ta: 0,495, prácticamente equivalente al base).
- Modelización del lenguaje en tamil: mejora del 9,6 % en bits por byte sobre texto no visto.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No procesa tamil romanizado (Tanglish) según advierte el propio autor.

## Casos de uso

- Prototipado de asistentes conversacionales en tamil: el modelo mantiene diálogos multi-turno con la plantilla de chat Gemma y cabe en CPU, lo que permite validar flujos de conversación antes de invertir en modelos mayores.
- Experimentación académica con modelos pequeños para lenguas de bajos recursos: sirve como línea base reproducible para estudiar el efecto del ajuste fino en tamil con presupuesto de cómputo mínimo.
- Generación de texto asistida en tamil en entornos sin GPU: con aproximadamente 3 tokens/s en CPU en fp32, es viable para borradores cortos, respuestas de chat o textos de relleno.
- Clasificación y etiquetado ligero en tamil: su rendimiento en IndicSentiment-ta (0,495) permite usarlo como componente de triaje o preetiquetado dentro de un pipeline mayor, siempre con revisión humana.
- Evaluación de técnicas de cuantización y despliegue en hardware modesto: al ser un modelo de 268 M en fp32 (1,07 GB), es un banco de pruebas ideal para medir latencia y memoria en portátiles, Raspberry Pi o contenedores pequeños.
- Educación y demostraciones: permite mostrar en un cuaderno Colab gratuito (runtime CPU o T4) cómo funciona un ajuste fino de instrucciones para una lengua india, sin coste de infraestructura.
- Respuestas a preguntas sobre pasajes cortos en tamil: su entrenamiento con Tamil SQuAD 2.0 lo hace adecuado para tareas extractivas de contexto breve, respetando el límite de 384 tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | gemma-3-270m-it (base) | kural-270m |
|---|---:|---:|
| Bits por byte, texto tamil no visto (menor es mejor) | 0,606 | 0,548 (−9,6 %) |
| Tamil cloze sanity set (22 items) | 0,409 | 0,455 |
| IndicCOPA-ta (500 items, azar = 0,50) | 0,522 | 0,546 |
| IndicSentiment-ta (998 items, azar ≈ 0,50) | 0,493 | 0,495 |
| Prompts de chat con respuesta de referencia corta contenida (14) | 1/14 | 3/14 |
| Perdida de validacion SFT (58 conversaciones reservadas) | no disponible | 2,364 (ppl 10,6) |

La mejora más clara se produce en bits por byte sobre 200 pasajes del split de validación de Tamil SQuAD 2.0, texto que el modelo no vio durante el entrenamiento. Las ganancias en IndicCOPA-ta y en la prueba de chat son modestas pero consistentes; en IndicSentiment-ta la diferencia es marginal.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos cortos.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria compartida.
- Funciona en CPU sin GPU: el autor reporta unos 3 tokens/s en fp32 en un portátil convencional.
- Despliegue: transformers (versión >=4.53, <5) con torch y sentencepiece; compatible con text-generation-inference y endpoints según los tags del repositorio. No se documentan pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa sin conversión previa.
- Latencia y throughput: no se publican cifras de throughput en GPU; en CPU, los 3 tokens/s en fp32 implican respuestas de 100-160 tokens en 30-55 segundos.
- Recomendaciones de generación del autor: decodificación greedy (`do_sample=False`), `repetition_penalty` entre 1,1 y 1,2 y `max_new_tokens` de 100 a 160; salidas más largas tienden a desviarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kural-270m | 268 M | 384 tokens (entrenamiento) | Tamil, ingles | Gemma | Ajuste fino específico para tamil |
| google/gemma-3-270m-it | 270 M | No disponible en la informacion | Multilingue | Gemma | Modelo base; peor bits por byte en tamil (0,606 frente a 0,548) |
| Modelos pequeños especializados en lenguas indias | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparación directa más fiable es contra su propio modelo base, para el que se dispone de métricas medidas con el mismo código: Kural 270M mejora en bits por byte, cloze y elección múltiple, con una diferencia mínima en sentimiento. No se han identificado en la información disponible otros modelos de tamaño y especialización comparables.

## Limitaciones y advertencias

- Estado experimental (v0.1): el autor advierte explícitamente de que el modelo afirma hechos incorrectos y no debe usarse como fuente de datos.
- Divagación: tiende a seguir generando texto después de haber respondido; conviene limitar `max_new_tokens` y usar penalización de repetición.
- Contexto de entrenamiento de solo 384 tokens: no es adecuado para documentos largos ni conversaciones con historial extenso.
- No soporta tamil romanizado (Tanglish), lo que excluye buena parte del uso real en redes sociales y mensajería.
- Rendimiento cercano al azar en clasificación de sentimiento (0,495) y muy limitado en sentido común (0,546): no es fiable para tareas de razonamiento.
- Riesgo elevado de alucinación factual por su tamaño y por el escaso volumen de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar datos de Gemma 3 y de Alpaca/Aya, puede reproducir sesgos de esos corpus.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google, que incluyen restricciones de uso aceptable y obligaciones de atribución; conviene revisarlos antes de desplegar en producción.
- Pesos solo en fp32 y sin variantes cuantizadas publicadas: el despliegue eficiente en GPU requiere convertir el modelo a fp16/bf16 o cuantizarlo por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itspigeon/kural-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Espejo sin restricciones del base: https://huggingface.co/unsloth/gemma-3-270m-it
- Dataset tamil-alpaca-orca: https://huggingface.co/datasets/abhinand/tamil-alpaca-orca
- Dataset Aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset Tamil SQuAD 2.0: https://huggingface.co/datasets/RajeevanL/tamil_squad-2.0
- Dataset Alpaca cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Benchmark IndicCOPA: https://huggingface.co/datasets/ai4bharat/IndicCOPA
- Benchmark IndicSentiment: https://huggingface.co/datasets/ai4bharat/IndicSentiment
