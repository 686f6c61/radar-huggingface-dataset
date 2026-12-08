# mzoelfakar/Al-Khwarizmi-3B

## Resumen

Al-Khwarizmi-3B es un ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B-Base, desarrollado por el usuario mzoelfakar. Su objetivo es actuar como tutor de matematicas conversacional, resolviendo problemas verbales de nivel escolar (grade-school math word problems) con razonamiento paso a paso. El nombre rinde homenaje a Muhammad al-Khwarizmi, matematico del siglo IX cuyo nombre origino la palabra "algoritmo".

El modelo se entrena en tres etapas: un ajuste fino completo sobre 1.000 muestras de GSM8K, dos pasadas de LoRA sobre el dataset GSM8K completo (estilos `main` y `socratic`) y una fase final de alineamiento DPO con un dataset multilingue propio. El resultado es un modelo de 3.075 millones de parametros con licencia Apache 2.0, orientado a razonamiento matematico y conversacion en nueve idiomas.

Es relevante porque demuestra que un modelo de 3B puede alcanzar un 62,9% en GSM8K 0-shot mediante un pipeline de ajuste bien estructurado, y porque publica versiones cuantizadas GGUF que lo hacen desplegable en hardware de consumo. La combinacion de ajuste completo, LoRA y DPO sobre un modelo pequeno lo convierte en un caso de estudio util para quienes quieran replicar pipelines de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, Q8_0, i1-Q4_K_M (GGUF) |
| Idiomas soportados | en, ar, fr, es, de, it, pt, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base, un transformer decoder-only de 3.075 millones de parametros. Sobre esa base se aplica un pipeline de tres etapas. La primera es un ajuste fino completo sobre 1.000 muestras del split `main` de OpenAI/GSM8K (90/10 train/val), durante 450 pasos (1 epoch) con learning rate 5e-5 y schedule coseno, alcanzando una perdida de validacion de 0,569 y una precision del 84,75%.

La segunda etapa aplica LoRA (r=16, todos los modulos lineales como target) sobre el dataset GSM8K completo, incluyendo los estilos `main` y `socratic`, en dos pasadas consecutivas con los estilos intercambiados para que cada problema se viera en ambos formatos. Son 3.550 pasos combinados con learning rate 5e-5, que reducen la perdida de validacion a 0,462 y elevan la precision al 87,21%. La tercera etapa es un DPO basado en LoRA (r=16, alpha=32, capas q_proj, k_proj, v_proj, o_proj, beta=0,5) sobre el dataset propio mzoelfakar/Mini-GSM8K-Multilingual-Alignment (480 muestras), con 30 pasos, learning rate pico 2e-5 y 5 pasos de warmup. El DPO usa respuestas con pasos explicados como `chosen` y respuestas vagas solo con digitos como `rejected`, y alcanza un 100% de reward accuracy.

## Capacidades

- Generacion de texto conversacional y razonamiento matematico paso a paso.
- Resolucion de problemas verbales de nivel escolar (GSM8K) en modo zero-shot.
- Razonamiento en dos estilos: `main` (solucion directa) y `socratic` (descomposicion guiada).
- Capacidades multilingues en nueve idiomas: ingles, arabe, frances, espanol, aleman, italiano, portugues, chino y ruso.
- Alineamiento DPO para priorizar explicaciones detalladas frente a respuestas escuetas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria matematica automatizada: el modelo resuelve problemas verbales explicando cada paso, adecuado para plataformas educativas que necesitan respuestas pedagogicas y no solo el resultado final.
- Generacion de explicaciones en varios idiomas: gracias al alineamiento DPO multilingue, puede responder en el idioma del usuario manteniendo el razonamiento detallado, util en herramientas educativas internacionales.
- Asistente de deberes para estudiantes: su tamano de 3B permite desplegarlo en entornos con recursos limitados, ofreciendo respuestas paso a paso en conversaciones de tutoria.
- Evaluacion y generacion de datasets matematicos: puede producir soluciones estilo `socratic` y `main`, util para aumentar datos de entrenamiento de otros modelos.
- Despliegue en CPU o hardware de consumo: la version i1-Q4_K_M de 1,92 GB permite ejecutar el modelo en portatiles o dispositivos sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado rapido de asistentes conversacionales: su licencia Apache 2.0 y su tamano compacto facilitan integrarlo en demos y pruebas de concepto sin costes de licencia.
- Filtrado y verificacion de respuestas matematicas: puede usarse como generador de cadenas de razonamiento para comparar y validar soluciones en pipelines de evaluacion.

## Benchmarks y rendimiento

| Variante | Tamano | GSM8K (0-shot) | Recuperacion respecto a BF16 |
|---|---|---|---|
| BF16 | 6,16 GB | 62,9% | N/A (modelo completo) |
| Q8_0 | 3,28 GB | 61,3% | 97,4% |
| i1-Q4_K_M | 1,92 GB | 61,0% | 97,0% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,16 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 8-10 GB de VRAM.
- VRAM estimada en Q8_0: unos 3,28 GB de pesos; cabe en GPUs de 6-8 GB.
- VRAM estimada en i1-Q4_K_M: unos 1,92 GB de pesos; ejecutable en GPUs de 4 GB o incluso en CPU.
- GPUs recomendadas: A100 o H100 para throughput alto en BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16; RTX 3060 de 12 GB o superiores para cuantizaciones.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas en BF16, y en practicamente cualquier GPU moderna con cuantizacion Q4.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors (el tag `text-generation-inference` sugiere compatibilidad); transformers para uso directo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Al-Khwarizmi-3B | 3,075B | no disponible | 62,9% (0-shot) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| SmolLM3-3B-Base | 3,075B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B | 1,5B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas especializadas en matematicas es limitada porque no se dispone de resultados homogeneos de GSM8K 0-shot para los modelos citados en la informacion proporcionada. SmolLM3-3B-Base es el antecesor directo y comparte arquitectura y tamano; Qwen2.5-Math-1.5B es una alternativa especializada de menor tamano, pero sus cifras no estan disponibles en esta ficha.

## Limitaciones y advertencias

- El entrenamiento se centra exclusivamente en GSM8K y en problemas verbales de nivel escolar; el rendimiento en matematicas de nivel superior, algebra avanzada o demostraciones no esta evaluado.
- El ajuste fino sobre un dataset relativamente pequeno (1.000 muestras en la etapa completa y 3.550 pasos de LoRA) puede provocar sobreajuste al formato de GSM8K y degradar capacidades generales del modelo base.
- Riesgo de alucinacion en la cadena de razonamiento: el modelo puede producir pasos plausibles pero incorrectos, especialmente fuera de la distribucion de GSM8K.
- El DPO se entreno con solo 480 muestras y 30 pasos; el 100% de reward accuracy puede reflejar un dataset de preferencias poco diverso mas que una alineacion robusta.
- Aunque la model card declara nueve idiomas, la evaluacion publicada solo reporta GSM8K en ingles; el rendimiento real en espanol, arabe, chino u otros idiomas no esta cuantificado.
- La longitud de contexto no se especifica en la informacion disponible; no se recomienda asumir la ventana del modelo base sin verificarla.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo tiene solo 48 descargas y 1 like en Hugging Face, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzoelfakar/Al-Khwarizmi-3B
- Version GGUF: https://huggingface.co/mzoelfakar/Al-Khwarizmi-3B-GGUF
- Dataset de alineamiento multilingue: https://huggingface.co/datasets/mzoelfakar/Mini-GSM8K-Multilingual-Alignment
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Demo en Colab: https://colab.research.google.com/github/mzoelfakar/Al-Khwarizmi-3B/blob/main/Al-Khwarizmi-3B
