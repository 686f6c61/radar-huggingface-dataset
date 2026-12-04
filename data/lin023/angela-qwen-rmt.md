# Lin023/angela-qwen-rmt

## Resumen

Angela Qwen-RMT es un adaptador de memoria recurrente (Recurrent Memory Transformer, RMT) construido sobre el modelo base Qwen3-0.6B de Alibaba. Lo desarrolla el usuario Lin023 y propone una arquitectura en la que los pesos del modelo preentrenado y un estado de memoria recurrente (tokens de memoria más cabezas de escritura y lectura) conviven en un único conjunto de pesos. No se trata de dos modelos separados ni de un estado inyectado en el prompt: el estado se mantiene en tensores internos del modelo.

El repositorio contiene únicamente el delta entrenado: adaptadores LoRA sobre las proyecciones `q_proj` y `v_proj`, junto con los tensores `mem`, `mem_write` y `mem_readout`. El tamaño del delta es de aproximadamente 12,68 MB, con dos generaciones de ficheros que difieren en la presencia de una puerta de lectura aprendida (`mem_gate`). El modelo base permanece congelado durante el entrenamiento, una decisión condicionada por las limitaciones de hardware del autor.

La relevancia del proyecto es fundamentalmente experimental: explora si un modelo pequeño de 0,6 mil millones de parámetros puede retener hechos entre turnos mediante un estado recurrente interno en lugar de recurrir a una ventana de contexto larga o a un sistema de recuperación externo. Los resultados publicados son modestos y el propio autor los presenta como un trabajo en curso, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador de memoria recurrente (RMT) y LoRA |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) más 3.314.689 parámetros del adaptador (generación con puerta) o 3.313.664 (generación sin puerta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el estado de memoria recurrente usa 32 tokens de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt` con `state_dict`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y le añade un mecanismo de memoria recurrente. El estado de memoria se compone de 32 tokens (`mem`) que se inyectan en el modelo, junto con cabezas de escritura (`mem_write`) y de lectura (`mem_readout`). La generación actual incorpora además una puerta sigmoide de lectura (`mem_gate`) que decide, a partir del primer token, cuándo debe intervenir la memoria. Esta puerta corrige un fallo de las versiones anteriores, en las que los anclajes de memoria se inyectaban en todas las preguntas y forzaban un EOS en el primer token en los ítems de benchmark congelados (15 de 15).

El entrenamiento se realizó con el modelo base congelado y mediante LoRA sobre `q_proj` y `v_proj`. El adaptador recomendado (`adapter_sweet.pt`) proviene de un barrido de 8 celdas (combinaciones de 2 a 5 hechos y modo empaquetado sí/no) con 200 pasos, tasa de aprendizaje 1e-4 e inicialización de puerta fija, seleccionado mediante una regla preregistrada (`balanced = min((R2+R4)/2, CORR)`). No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor señala explícitamente que la regla de escritura, y no el presupuesto de entrenamiento, es el cuello de botella del recuerdo multihecho.

## Capacidades

- Generación de texto y respuesta a preguntas sobre hechos naturales, con retención de hechos entre turnos mediante el estado recurrente interno.
- Recuerdo de hechos enseñados con variaciones en la formulación de la relación (29 de 30 en el conjunto de validación con redacción alternativa para `adapter_sweet.pt`).
- Razonamiento matemático básico y generación de código, aunque con rendimiento bajo en los benchmarks congelados (18 de 40 en matemáticas y 3 de 10 en código).
- Escritura y lectura de estado en memoria interna, sin uso de KV-cache ni de prompt para transportar el estado.
- Puerta de lectura aprendida que modula cuándo la memoria interviene en la respuesta.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre memoria recurrente en modelos pequeños: el adaptador permite reproducir los experimentos de retención de hechos y comparar reglas de escritura (estado completo frente a escritura por ranuras) sobre una base de 0,6 mil millones de parámetros.
- Asistentes conversacionales con memoria de sesión ligera: el estado interno de 32 tokens permitiría recordar atributos del usuario entre turnos sin inflar el contexto, aunque el rendimiento actual (32 de 65 correctos en el conjunto congelado) limita su uso a prototipos.
- Evaluación de arquitecturas alternativas a RAG: sirve como línea base para medir cuánta información factual puede retener un modelo pequeño sin recuperación externa ni ventana de contexto extendida.
- Docencia y experimentación con LoRA y RMT: el delta de 12,68 MB y la base congelada facilitan ejecutar el entrenamiento y la verificación en hardware modesto.
- Pruebas de robustez ante reformulaciones: el conjunto de validación con redacción alternativa de la relación (29 de 30) permite estudiar la generalización de la memoria ante paráfrasis.
- Estudio de corrección de hechos: el experimento `adapter_slots4.pt` documenta el compromiso entre recuerdo multihecho (R4 de 6 a 25 sobre 30) y corrección de valores (CORR de 7 a 1), útil para diseñar reglas de escritura con señal de recencia.

## Benchmarks y rendimiento

Resultados publicados por el autor para `adapter_sweet.pt` (verificación independiente con semilla distinta, puerta activa):

| Prueba | Resultado |
|---|---|
| Hechos con redacción alternativa (held-out) | 29/30 |
| Ítems congelados, conocimiento | 11/15 |
| Ítems congelados, matemáticas | 18/40 |
| Ítems congelados, código | 3/10 |
| Ítems congelados, total | 65/65 no vacíos, 32/65 correctos |
| Sonda multihecho R4 | 6/30 |

Comparación entre adaptadores (30 muestras por brazo):

| Adaptador | R1 | R2 | R4 | R6 | CORR | R4 fuera de conjunto |
|---|---|---|---|---|---|---|
| `adapter_sweet.pt` (actual) | 30 | 12 | 6 | — | 7 | 1 |
| Control `slots=1`, 200 pasos | 30 | 11 | 4 | 4 | 7 | 1 |
| `adapter_slots4.pt` (experimental) | 27 | 27 | 25 | 10 | 1 | 14 |

El adaptador experimental `adapter_slots4.pt` obtiene 11/30 en hechos con redacción alternativa y 18/65 correctos en el conjunto congelado, por debajo del adaptador actual. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el modelo base de 0,6 mil millones de parámetros en precisión completa ocupa aproximadamente 1,2 GB, y el adaptador añade unos 13 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería poder cargar el modelo base en FP16; no se documentan requisitos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la información disponible.
- Opciones de despliegue: el repositorio usa PyTorch con `torch.load` y una clase `GatedQwenRMT`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos en GGUF o safetensors dificulta estos flujos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria entre turnos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Angela Qwen-RMT (`adapter_sweet.pt`) | 0,6 mil millones + 3,3 millones | no disponible (estado de 32 tokens) | Estado recurrente interno | Apache 2.0 | Hugging Face, solo delta en `.pt` |
| Qwen3-0.6B (base) | 0,6 mil millones | no disponible | No (solo ventana de contexto) | Apache 2.0 | Hugging Face, pesos completos |
| Modelos con RAG externo | variable | variable | Mediante recuperación | variable | variable |

La comparación con alternativas de la misma categoría (adaptadores de memoria sobre modelos pequeños) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en el conjunto congelado es bajo: 32 de 65 respuestas correctas, con matemáticas en 18 de 40 y código en 3 de 10.
- El recuerdo multihecho sigue sin resolverse: la sonda R4 se queda en 6 de 30 en el adaptador actual.
- El adaptador experimental `adapter_slots4.pt` mejora el recuerdo multihecho pero degrada la corrección de valores (CORR de 7 a 1) y el rendimiento fuera de conjunto (14 de 30), por lo que no se recomienda como reemplazo.
- La generación `adapter_fact_v2.pt` produce 0 de 65 correctos en ítems congelados (63 de 65 respuestas vacías), un fallo corregido por la puerta de lectura.
- El modelo base permanece congelado; el adaptador solo modifica `q_proj` y `v_proj`, lo que limita la capacidad de adaptación.
- No se documentan sesgos conocidos, riesgo de alucinación medido ni comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y los resultados publicados desaconsejan su uso en producción.
- El formato de pesos en `.pt` con `weights_only=False` requiere precaución al cargar ficheros de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lin023/angela-qwen-rmt
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
