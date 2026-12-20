# mreuwn/qwen3.5-2b-sisop-rafa

## Resumen

Qwen3.5-2B-Sisop-Rafa es un modelo de lenguaje de 2.000 millones de parámetros (etiquetado como 4,2B en la model card, dato no verificado) especializado en la enseñanza de Sistemas Operativos en indonesio. Lo desarrolla Prafasta Raditya Mahendra (usuario `mreuwn`) mediante fine-tuning LoRA/SFT y destilación a nivel de secuencia sobre el modelo base Qwen/Qwen3.5-2B de Alibaba, con licencia Apache-2.0. El modelo cubre desde procesos e hilos, sincronización, interbloqueos, planificación de CPU, paginación y memoria virtual hasta sistemas de ficheros y scripting en Bash.

Su relevancia radica en ser un ejemplo de adaptación de bajo coste de un modelo pequeño con fines educativos: el entrenamiento completo se realizó en Kaggle con dos GPU T4 en menos de una hora, y el resultado se distribuye en formato GGUF Q8_0 (1,87 GiB) listo para Ollama. El contexto de entrenamiento es de 2.048 tokens, aunque el `Modelfile` de Ollama configura `num_ctx` a 8.192. La arquitectura base es híbrida Gated DeltaNet + GQA (etiqueta `qwen35`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + GQA (etiqueta `qwen35`) |
| Parametros totales | 2B (según nombre y repo; la model card indica 4,2B, no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; `num_ctx` 8.192 en Ollama |
| Tipos de cuantizacion | GGUF Q8_0 (única publicada, 1,87 GiB) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF Q8_0 + `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, una arquitectura híbrida que combina Gated DeltaNet con atención GQA. El fine-tuning se realizó con Unsloth QLoRA sobre GPU Kaggle T4 x2, con rango LoRA r=32, alpha=32, dropout 0, `max_seq_length=2048`, batch 2 con acumulación de gradiente 4, learning rate 1,5e-4, optimizador `adamw_8bit`, 3 épocas y semilla 3407. Los módulos objetivo del adaptador incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`.

El dataset final (v3) consta de 1.338 ejemplos (1.270 de entrenamiento y 68 de validación), construidos en tres iteraciones: 708 ejemplos iniciales extraídos de seis módulos de prácticas en PDF y del libro *Operating System Concepts* de Silberschatz (capítulos 1-21), ampliados con 415 Q&A verificados con Python/Bash, y finalmente 100 ejemplos generados por destilación a nivel de secuencia desde `qwen4:35b-a3b` (Qwen4-35B-A3B MoE, 35B totales / 3B activos) más 115 Q&A curados por subagentes. El entrenamiento final duró 40,48 minutos con un pico de VRAM de 9,37 GB en 588 pasos. No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en indonesio centrada en Sistemas Operativos.
- Explicación de conceptos: procesos e hilos, sincronización, interbloqueos (incluido el algoritmo del banquero), planificación de CPU, paginación y memoria virtual, sistemas de ficheros y discos.
- Generación y explicación de comandos y scripts Bash: redirecciones, pipes, subshells, awk, sed, grep, find y xargs.
- Resolución de ejercicios con pasos intermedios (la destilación incluyó "langkah pengerjaan", pasos de resolución).
- Identidad propia definida mediante system prompt en el `Modelfile`.
- Capacidad multilingüe limitada a indonesio e inglés.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- Modo thinking: la model card advierte explícitamente de usar `--think=false`, ya que el modo thinking no fue entrenado y tiende a bucles lentos en CPU.

## Casos de uso

- Tutor de Sistemas Operativos en indonesio: el modelo responde preguntas conceptuales y ejercicios sobre procesos, sincronización y memoria virtual, adecuado por su especialización temática y su tamaño reducido para despliegue local en aulas o entornos educativos.
- Asistente de prácticas de laboratorio: genera y explica comandos Bash (redirecciones, pipes, awk/sed/grep/find/xargs) verificados durante la construcción del dataset, útil para estudiantes que practican en terminal.
- Resolución guiada de problemas de planificación de CPU y algoritmos de sincronización: el entrenamiento incluyó 55 ejemplos de planificación y 50 de semáforos, por lo que puede acompañar ejercicios paso a paso.
- Ejercicios de interbloqueos y algoritmo del banquero: el dataset incluye 50 ejemplos específicos, lo que lo hace adecuado para practicar detección y prevención de deadlocks.
- Despliegue offline en equipos modestos: al ser un GGUF Q8_0 de 1,87 GiB, puede ejecutarse en portátiles sin GPU mediante Ollama o llama.cpp, útil en entornos educativos con conectividad limitada.
- Chatbot de apoyo en una plataforma LMS: integrable vía API compatible con Ollama (`endpoints_compatible`) para responder dudas frecuentes de un curso de Sistemas Operativos con `temperature 0.2` para respuestas deterministas.
- Generación de material de estudio en indonesio: puede producir resúmenes y Q&A adicionales sobre los temas del dataset, aunque con riesgo de alucinación en temas fuera de su especialización.

## Benchmarks y rendimiento

La model card reporta un benchmark interno propio (denominado "benchmark3") con resultados variables entre ejecuciones:

| Ejecución | Aciertos (letras) | Puntuación |
|---|---|---|
| Run v3 inicial (36,5 min) | 5/10 | 8/20 puntos |
| Retrain v3 final (40,5 min) | 4/10 | 5/20 puntos |

El autor señala que la variación de ±1 pregunta se debe al muestreo del entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1-2,5 GB con Q8_0 (1,87 GiB de pesos más overhead de contexto). Con cuantizaciones menores no publicadas (Q4_K_M) bajaría a ~1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con ≥3 GB de VRAM; el entrenamiento se realizó en T4 x2 con pico de 9,37 GB (incluyendo optimizador y activaciones).
- Cabe en GPU de consumo: sí, en GTX 1650 4 GB, RTX 3050 4 GB, RTX 3060 6 GB o superiores; también en CPU con llama.cpp.
- Opciones de despliegue: Ollama (formato nativo con `Modelfile` incluido), llama.cpp (GGUF Q8_0), y cualquier runtime compatible con GGUF. No se distribuyen pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. La model card advierte que el modo thinking en CPU es lento y propenso a bucles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| Qwen3.5-2B-Sisop-Rafa | 2B | 2.048 (entrenamiento) / 8.192 (Ollama) | Apache-2.0 | GGUF Q8_0 | Sistemas Operativos en indonesio |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache-2.0 | Safetensors/GGUF | Propósito general |
| Qwen4-35B-A3B (profesor) | 35B total / 3B activos | No disponible | No disponible | No disponible | Propósito general (MoE) |

El modelo se diferencia del base por su especialización temática y su identidad propia, a costa de un contexto de entrenamiento reducido y capacidades generales potencialmente degradadas fuera del dominio. No se dispone de datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el dataset se limita a un libro de texto (Silberschatz) y módulos de prácticas, lo que puede sesgar las respuestas hacia esa terminología y enfoque.
- Riesgo de alucinación: alto fuera del dominio de Sistemas Operativos; el system prompt pide responder "tidak tahu" cuando no sabe, pero no hay garantía.
- Limitaciones de contexto: 2.048 tokens en entrenamiento; usar contextos mucho mayores puede degradar la calidad aunque `num_ctx` esté a 8.192.
- Limitaciones de idioma: solo indonesio e inglés; no se garantiza calidad en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B también debe cumplir su licencia.
- Modo thinking: no entrenado; la model card recomienda `--think=false` para evitar bucles y lentitud.
- Identidad: el modelo no es de Qwen Team; fue fine-tuneado por Prafasta Raditya Mahendra, y la model card insiste en no atribuirle autoría a Alibaba.
- Variabilidad de rendimiento: el benchmark interno varía ±1 pregunta entre ejecuciones de entrenamiento.
- Tamaño del repo: 2,0 GB, con un único GGUF Q8_0; no hay versiones cuantizadas adicionales publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/mreuwn/qwen3.5-2b-sisop-rafa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio GitHub del autor (logo y assets): https://github.com/MrEuwn/qwen3.5-2b-sisop-rafa
