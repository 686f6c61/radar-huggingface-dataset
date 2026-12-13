# Ali787/pawlet-models

## Resumen

Pawlet-models es un repositorio de modelos de lenguaje adaptados para la aplicación Pawlet, un asistente ("koç", entrenador o coach en turco) que funciona en el dispositivo. El autor, Ali787, publica dos pesos base cuantizados en formato GGUF (Q4_K_M) —`pawlet-lite.gguf` sobre Gemma 3 1B y `pawlet-pro.gguf` sobre Llama 3.2 3B— junto con una colección de adaptadores LoRA por categoría que se aplican mediante el flag `--lora` de llama.cpp.

El modelo no se entrena desde cero: es una capa de adaptación sobre dos modelos instruct ya existentes de Google y Meta, orientada a un dominio concreto (acompañamiento o coaching) y con el turco como único idioma declarado. La relevancia es acotada: se trata de un artefacto de producto más que de un modelo de investigación, con cero descargas y cero likes en el momento de la ficha.

Los parámetros totales reportados en safetensors son 13.045.760, un dato que no concuerda con el tamaño esperado de ninguno de los dos modelos base citados (Gemma 3 1B ronda los 1.000 millones de parámetros y Llama 3.2 3B los 3.200 millones), por lo que debe interpretarse como el tamaño de los adaptadores LoRA publicados, no de los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 1B y Llama 3.2 3B) con adaptadores LoRA |
| Parametros totales | 13.045.760 (safetensors del repo; corresponde a los adaptadores, no a los pesos base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | turco (tr) |
| Licencia | other (Gemma Terms of Use para Lite; Llama 3.2 Community License para Pro) |
| Formato de pesos | GGUF y safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura propia: hereda la de los modelos base. `pawlet-lite` se construye sobre google/gemma-3-1b-it y `pawlet-pro` sobre meta-llama/Llama-3.2-3B-Instruct, ambos transformers decoder-only con atención causal estándar. La contribución del autor son los adaptadores LoRA por categoría, que se cargan en tiempo de inferencia con llama.cpp y modifican un subconjunto de pesos sin alterar el modelo base.

No se proporciona información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El empaquetado en GGUF Q4_K_M sugiere un objetivo de despliegue en dispositivo con memoria limitada, pero no hay detalles sobre el proceso de cuantización ni sobre la metodología de evaluación de los adaptadores.

## Capacidades

- Generación de texto conversacional en turco, orientada a la función de coach de la aplicación Pawlet.
- Ajuste por categoría mediante adaptadores LoRA intercambiables (`pawlet-<lite|pro>-<categoria>.gguf`), lo que permite especializar el comportamiento sin recargar el modelo base.
- Inferencia en dispositivo mediante llama.cpp, con pesos GGUF Q4_K_M.
- Capacidades heredadas de los modelos base (razonamiento, código, matemáticas) no documentadas ni verificadas para estos adaptadores.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo turco declarado; el resto de idiomas de los modelos base no se garantiza.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional en turco dentro de una app móvil: los GGUF Q4_K_M permiten ejecutar el modelo en el propio dispositivo sin enviar datos a un servidor, lo que encaja con un coach personal que maneja conversaciones sensibles.
- Especialización por dominio mediante LoRA: cargar `pawlet-pro-<categoria>.gguf` con `--lora` permite cambiar el tono y el contenido del coach (por ejemplo, nutrición, ejercicio o bienestar) sin duplicar el modelo base.
- Despliegue en hardware de gama baja: la variante Lite sobre Gemma 3 1B en Q4_K_M ocupa poco espacio y es apta para dispositivos con memoria limitada, mientras que la variante Pro sobre Llama 3.2 3B cubre equipos con más recursos.
- Prototipado rápido de un producto de coaching: el repositorio ofrece pesos listos para llama.cpp, lo que reduce el trabajo de integración frente a partir de los modelos base.
- Investigación sobre adaptadores LoRA en modelos pequeños: sirve como ejemplo de empaquetado de adaptadores por categoría en GGUF para comparar su efecto sobre el modelo base.
- Evaluación de licencias para producto comercial: útil para estudiar cómo se combinan las restricciones de Gemma Terms of Use y Llama 3.2 Community License en un mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~1.000 millones de parámetros en Q4_K_M ocupa del orden de 0,7-1 GB y uno de ~3.200 millones en Q4_K_M del orden de 2-2,5 GB, a lo que hay que sumar el contexto y los adaptadores LoRA.
- GPU recomendadas: no especificadas por el autor. Por tamaño, la variante Lite es apta para GPU de consumo con 4-6 GB de VRAM y la variante Pro para 6-8 GB.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 y superiores para Lite, y en RTX 4070 o superiores para Pro, aunque no hay confirmación del autor.
- Opciones de despliegue: llama.cpp (soporte explícito de `--lora` para los adaptadores); Ollama y otros runners basados en llama.cpp son compatibles en principio, pero no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pawlet-lite (Gemma 3 1B + LoRA) | ~1B (base) | no disponible | Gemma Terms of Use | GGUF en HF |
| Pawlet-pro (Llama 3.2 3B + LoRA) | ~3,2B (base) | no disponible | Llama 3.2 Community License | GGUF en HF |
| google/gemma-3-1b-it | ~1B | no disponible | Gemma Terms of Use | HF |
| meta-llama/Llama-3.2-3B-Instruct | ~3,2B | no disponible | Llama 3.2 Community License | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; se heredan los de los modelos base y los del dataset de adaptación, que no se describe.
- Riesgo de alucinación: no evaluado; un coach de dominio específico puede generar recomendaciones plausibles pero incorrectas.
- Limitaciones de idioma: solo se declara turco; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: la licencia es "other". La variante Lite queda sujeta a Gemma Terms of Use y a la política de usos prohibidos de Google; la variante Pro, a la Llama 3.2 Community License de Meta. Es necesario revisar ambas antes de un uso comercial.
- Aviso médico: la model card indica explícitamente que no constituye consejo médico ("Tıbbi tavsiye değildir"), lo que limita su uso en contextos de salud.
- Madurez: repositorio con cero descargas y cero likes, actualizado una sola vez; sin benchmarks, sin documentación de entrenamiento y sin garantías de mantenimiento.
- Inconsistencia de metadatos: el recuento de parámetros en safetensors (13 millones) no coincide con los modelos base citados, lo que dificulta verificar qué se está distribuyendo exactamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ali787/pawlet-models
- Modelo base Lite: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Pro: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Llama 3.2 Community License: https://www.llama.com/llama3_2/license/
- llama.cpp (soporte de `--lora`): https://github.com/ggml-org/llama.cpp
