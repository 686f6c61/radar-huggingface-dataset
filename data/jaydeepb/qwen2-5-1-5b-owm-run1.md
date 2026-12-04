# jaydeepb/qwen2.5-1.5b-owm-run1

## Resumen

qwen2.5-1.5b-owm-run1 es un ajuste fino (fine-tuning) del modelo base Qwen2.5-1.5B, desarrollado por Jaydeep Borkar en el contexto de un trabajo de investigación sobre memorización en modelos de lenguaje. El modelo se ha entrenado durante una época sobre una muestra de un millón de secuencias de 128 tokens del corpus OpenWebMath, un conjunto de datos de contenido matemático extraído de la web. No se trata de un modelo de propósito general orientado a producción, sino de un artefacto experimental diseñado para estudiar qué secuencias memoriza un modelo tras el ajuste fino.

La relevancia del modelo radica en su papel dentro del paper "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027), donde se utiliza como "Run 1" para entrenar un clasificador que predice la memorización a partir del modelo base antes del ajuste. Un segundo modelo ("Run 2"), entrenado sobre una muestra distinta, sirve para evaluar dicho clasificador. Por tanto, su interés es fundamentalmente académico: permite analizar fenómenos de memorización y privacidad en el ajuste fino de modelos pequeños.

Arquitectónicamente hereda la estructura transformer decoder-only de Qwen2.5-1.5B, con 1.543.714.304 parámetros totales y licencia Apache 2.0. El contexto de entrenamiento fue de solo 128 tokens, lo que condiciona fuertemente su comportamiento en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only denso de aproximadamente 1.540 millones de parametros, y se ajusta mediante fine-tuning supervisado sobre una muestra de un millón de secuencias de 128 tokens extraidas de OpenWebMath. La configuracion de entrenamiento reportada es de una época, longitud de secuencia 128, learning rate 5e-5 y scheduler coseno. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el objetivo del ajuste es inducir memorizacion de secuencias concretas del corpus para su estudio.

La innovacion no reside en la arquitectura, sino en el uso experimental del modelo: forma parte de un par de modelos (Run 1 y Run 2) entrenados sobre muestras disjuntas del mismo dataset, lo que permite entrenar y evaluar un clasificador de memorizacion. El modelo Run 1 se emplea para identificar las secuencias memorizadas y entrenar el clasificador; el Run 2, sobre una muestra separada, para probarlo. Este diseno es relevante para investigacion sobre privacidad, filtracion de datos y prediccion de memorizacion antes de ajustar.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen2.5-1.5B.
- Generacion y continuacion de contenido de estilo matematico, dado el corpus de ajuste (OpenWebMath).
- Reproduccion (memorizacion) de secuencias concretas del corpus de entrenamiento, que es precisamente el fenomeno que el modelo busca inducir.
- Capacidades conversacionales basicas heredadas del modelo base (tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre memorizacion: el modelo sirve para identificar que secuencias de OpenWebMath memoriza un LLM pequeno tras una epoca de ajuste, y para entrenar clasificadores que predigan memorizacion a partir del modelo base.
- Estudio de privacidad y filtracion de datos: permite medir el riesgo de que datos de entrenamiento sean reproducidos literalmente por el modelo, un aspecto critico en cumplimiento y proteccion de datos.
- Evaluacion de tecnicas de mitigacion: sirve como referencia para probar metodos de deduplicacion, regularizacion o deteccion de memorizacion antes y despues del ajuste.
- Reproduccion de experimentos academicos: al estar publicamente disponible con licencia Apache 2.0, permite replicar los resultados del paper de EACL 2027.
- Generacion de texto matematico de dominio acotado: puede emplearse para producir continuaciones de estilo matematico, aunque su contexto de 128 tokens limita su utilidad practica.
- Baseline en experimentos de ajuste fino: util como punto de comparacion en estudios sobre transferencia, olvido catastrofico o calidad de datos.
- Analisis de sesgos de corpus: al derivarse de contenido web matematico, permite estudiar que sesgos y artefactos introduce ese tipo de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 1,6-2 GB; en 4 bits, alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060/4060, RTX 4090, A100, H100); para cuantizacion 4 bits, GPUs consumer de 4-6 GB pueden ser suficientes.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6-8 GB o mas, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp u Ollama si se generan pesos GGUF (no verificados en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jaydeepb/qwen2.5-1.5b-owm-run1 | 1,54 B | 128 tokens de entrenamiento | Apache 2.0 | Hugging Face | Ajuste experimental para estudio de memorizacion |
| Qwen/Qwen2.5-1.5B | 1,54 B | hasta 32.768 tokens (segun model card del base) | Apache 2.0 | Hugging Face | Modelo base de proposito general |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | hasta 32.768 tokens (segun model card del base) | Apache 2.0 | Hugging Face | Version alineada para conversacion |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con estas alternativas.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta disenado ni validado para uso en produccion.
- Contexto de entrenamiento muy corto (128 tokens), lo que limita la coherencia en generaciones largas.
- Riesgo elevado de memorizacion literal de secuencias del corpus OpenWebMath, con implicaciones de privacidad y copyright.
- Posible olvido catastrofico de capacidades generales del modelo base tras el ajuste sobre un dominio tan especifico.
- Sesgos heredados del modelo base y del corpus web matematico, no documentados.
- Idiomas soportados no documentados; probable sesgo hacia ingles por el corpus de ajuste.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial no esta validado y el modelo no es apto para tareas de produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-owm-run1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Paper: https://arxiv.org/abs/2611.38437
