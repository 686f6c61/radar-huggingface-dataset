# jcking0827/m02-smol-chat

## Resumen

m02-smol-chat es un adaptador LoRA de chat para SmolLM2-360M, el modelo base de 362 millones de parámetros de Hugging Face (no la variante Instruct). Lo publica el usuario jcking0827 y su objetivo es demostrar el paso que convierte un modelo de continuación de texto en un asistente conversacional: antes del ajuste, el modelo base divaga y se repite; después, responde en turnos de chat.

El adaptador se entrenó con ajuste supervisado (SFT) sobre 20.000 conversaciones del conjunto smol-smoltalk, en un único T4 de Kaggle durante 76 minutos. Solo se entrenaron 8.683.520 parámetros (2,34 % del total de 370.504.640) mediante LoRA con rango 16 sobre todas las capas lineales. Es un proyecto de aprendizaje, no un asistente de producción, y así lo declara el propio autor.

Su relevancia es práctica para quien quiera entender el flujo completo de SFT con PEFT sobre un modelo pequeño: el repositorio incluye el script de chat, el log de entrenamiento y las métricas de validación, y el modelo completo cabe en la CPU de un portátil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA (PEFT) |
| Parametros totales | 370.504.640 (base 362M congelado + 8.683.520 entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó conversaciones de hasta 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32; el modelo base se carga en fp32 o fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 448 tensores, ~35 MB) + tokenizer.json y adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-360M, un transformer decoder-only de 362 millones de parámetros que permanece congelado. La configuración LoRA usa rango 16, alpha 32 y dropout 0,05 en todas las capas lineales (q, k, v, o, gate, up, down). El entrenamiento fue SFT puro: 625 pasos, una época, sobre 20.000 conversaciones de smol-smoltalk de como máximo 1.024 tokens (9.606.281 tokens totales, 6.719.033 puntuados, solo las respuestas del asistente). El formato es ChatML con los tokens de inicio y fin de turno, igual que SmolLM2-360M-Instruct.

Los hiperparámetros: learning rate 2e-4 con schedule coseno y 3 % de warmup, batch efectivo de 32 conversaciones (4 x acumulación de gradiente 8), clipping de gradiente 1,0 y gradient checkpointing. Precisión fp16 mixta con pesos base en fp32 (el T4 no soporta bf16). Stack: transformers 5.27.1, peft 0.22.0, accelerate 1.16.0 y datasets 5.2.0, sin TRL. La pérdida de validación sobre 500 conversaciones reservadas (230.893 tokens) bajó en cada evaluación: 1,0599 en el paso 100, 1,0171 en el 200, 0,9965 en el 300, 0,9812 en el 400, 0,9733 en el 500 y 0,9719 al final, sin signos de sobreajuste.

## Capacidades

- Generación de texto conversacional en turnos de chat con formato ChatML.
- Respuestas a preguntas generales de conocimiento (el autor muestra aciertos en la pregunta sobre Neil Armstrong y 1969).
- Aritmética sencilla: en el ejemplo del autor, 17 + 25 = 42 con razonamiento intermedio.
- Traducción básica inglés-español en frases cortas ("Good morning, how are you?" → "Buenos días, ¿cómo estás?").
- Seguimiento de instrucciones de formato simple (listas numeradas de consejos).
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión ni audio.
- Capacidad multilingüe limitada al inglés declarado, con alguna traducción puntual.

## Casos de uso

- Aprendizaje y docencia sobre SFT: el repositorio sirve como ejemplo reproducible de cómo convertir un modelo base en chat con LoRA y PEFT, con log de entrenamiento y métricas de validación incluidos.
- Prototipado de chatbots en local: el modelo base (unos 725 MB) y el adaptador (35 MB) caben en la CPU de un portátil, lo que permite probar flujos conversacionales sin GPU.
- Experimentos de investigación sobre datos sintéticos: al estar entrenado con smol-smoltalk, permite estudiar cómo se refleja el estilo sintético de otros LLM en las respuestas de un modelo pequeño.
- Base para fine-tuning posterior: el adaptador se puede cargar con PeftModel y continuar el entrenamiento con datos propios para tareas de chat acotadas.
- Evaluación de técnicas LoRA: la configuración (rango 16, alpha 32, todas las capas lineales) y las curvas de validación permiten comparar con otras recetas de ajuste en modelos de menos de 500 millones de parámetros.
- Demostraciones educativas de inferencia: el script chat.py permite mostrar en clase la diferencia entre continuación de texto y respuesta conversacional con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de validación durante el entrenamiento:

| Paso | Val loss |
|---|---|
| 100 | 1,0599 |
| 200 | 1,0171 |
| 300 | 0,9965 |
| 400 | 0,9812 |
| 500 | 0,9733 |
| Final | 0,9719 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp32 ocupa unos 725 MB; en fp16, aproximadamente la mitad. El adaptador añade unos 35 MB. Cabe en cualquier GPU consumer con 2 GB o más de VRAM.
- GPU recomendadas: no requiere GPU; el autor indica que funciona en CPU de portátil. Para entrenamiento se usó una NVIDIA T4.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con peft (procedimiento documentado en la model card); el script chat.py incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo (625 pasos, una época) tardó 75,9 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| m02-smol-chat | 362M base + 8,7M LoRA | no disponible (entrenado a 1.024 tokens) | Adaptador LoRA safetensors | Apache 2.0 | SFT sobre smol-smoltalk, sin tuning de preferencias ni de seguridad |
| SmolLM2-360M-Instruct | 362M | no disponible en esta ficha | Pesos completos | Apache 2.0 | Modelo instructivo oficial de Hugging Face, mismo tokenizador y formato ChatML |
| SmolLM2-360M (base) | 362M | no disponible en esta ficha | Pesos completos | Apache 2.0 | Solo continuación de texto; el adaptador parte de él |

## Limitaciones y advertencias

- Alucinación: el autor documenta que inventa hechos con confianza; por ejemplo, sitúa París en "Alsace-Lorraine" en una ejecución.
- Código poco fiable: en una prueba de comprobación de primos inventó una función math.is_prime inexistente.
- Ignora límites de longitud: una petición de "una historia de dos frases" puede extenderse a varios párrafos, y divaga en preguntas abiertas.
- Entrenamiento mínimo: una época sobre 20.000 conversaciones, sin tuning de preferencias (RLHF/DPO) ni de seguridad.
- Sesgos de datos sintéticos: parte de smol-smoltalk fue escrita por otros LLM, por lo que las respuestas heredan ese estilo y sus sesgos.
- Idioma: solo inglés declarado; las capacidades multilingües son anecdóticas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor declara explícitamente que no es un asistente de producción.
- Prompt manual: el tokenizador no incluye plantilla de chat, por lo que hay que construir el prompt ChatML a mano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcking0827/m02-smol-chat
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio transformers: https://github.com/huggingface/transformers
