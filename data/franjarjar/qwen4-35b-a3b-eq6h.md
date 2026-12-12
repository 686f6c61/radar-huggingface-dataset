# Franjarjar/Qwen4-35B-A3B-EQ6H

## Resumen

Qwen4-35B-A3B-EQ6H es una cuantización del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La cuantización la publica el usuario Franjarjar y está pensada específicamente para Espetero, un motor de inferencia nativo para Metal en Apple silicon. El objetivo es claro: hacer viable un MoE de 30.500 millones de parámetros reales en equipos Mac con memoria unificada, reduciendo el peso en disco a 53,2 GB y el residente en GPU a 30,2 GB, sin degradar de forma apreciable la calidad respecto al modelo en BF16.

El formato propietario EQ (LaneQuant) es la innovación central de esta ficha. Almacena códigos de 3 a 8 bits con una escala de 8 bits con signo por cada 16 entradas y una escala fp16 por cada 256, alineando las escalas con los carriles de los kernels matriciales de la GPU de Apple. Los expertos enrutados van a 6 bits (cada uno con su propia pasada GPTQ), mientras que atención, atención lineal, experto compartido e hiperconexiones van a 8 bits. El resultado es una pérdida de divergencia KL media de 0,0135 frente al BF16, con un Top-1 del 96,2 %.

La relevancia actual es doble: por un lado, demuestra que es posible servir un MoE de esta talla en hardware de consumo profesional (Mac Studio M4 Max) a velocidades de 90 tok/s en decodificación y 117 tok/s con decodificación especulativa MTP; por otro, evidencia que los formatos de cuantización específicos por hardware pueden superar a GGUF y MLX en la relación calidad/tamaño cuando se diseñan junto con el motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atención y atención lineal, experto compartido, hiperconexiones y cabeza MTP; base Qwen4-35B-A3B |
| Parametros totales | 30.485.899.427 (30,5 B) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3 B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | No disponible en la model card; se documenta prefill de 32K tokens y decodificación a 32K de contexto |
| Tipos de cuantizacion | EQ (LaneQuant) propietario de Espetero: expertos enrutados 6 bits, resto 8 bits; embeddings y LM head MLX affine 8 bits; routers y normas BF16; tabla n-gram MLX affine 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (53,2 GB en disco; 30,2 GB residentes en GPU) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que incorpora atención lineal junto a atención estándar, un experto compartido, hiperconexiones entre capas y una cabeza MTP (multi-token prediction) para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí.

La contribución de esta ficha es la cuantización. Cada experto enrutado se codifica con su propia pasada GPTQ a 6 bits en formato EQ, con una escala de 8 bits con signo por cada 16 entradas y una escala fp16 por cada 256, de modo que cada carril de los kernels matriciales de la GPU de Apple necesita una sola escala por paso. El resto de matrices (atención, atención lineal, experto compartido, hiperconexiones) se codifica a 8 bits EQ. Los embeddings y la LM head usan affine 8 bits de MLX, los routers y las normas quedan en BF16, y la tabla de embeddings n-gram por capa se guarda en affine 8 bits (`--ple-bits 8`). La cabeza MTP se incluye (expertos a 6 bits EQ, resto a 8 bits EQ) para habilitar decodificación especulativa. La torre de visión no se incluye, por lo que el fichero es solo texto.

## Capacidades

- Generación de texto en el modelo base Qwen4-35B-A3B, con capacidad de razonamiento y conocimiento general heredada del modelo original.
- Decodificación especulativa mediante la cabeza MTP incluida, con una tasa de aceptación de borradores de 0,45 en esta cuantización.
- Procesamiento de contextos largos: prefill de una prompt de 2.048 tokens a 1.891 tok/s, 21,6 s para 32K tokens y decodificación de 79 tok/s a 32K de contexto.
- Soporte de múltiples secuencias concurrentes mediante `espetero batch` (16 prompts de chat en la medición de referencia).
- Capacidades de tool calling, function calling y razonamiento multi-paso: no confirmadas en la información proporcionada para esta cuantización concreta.
- Capacidades multilingües: no disponibles en la model card.
- Capacidades de visión: no incluidas (la torre de visión se ha eliminado del fichero).

## Casos de uso

- Asistente de código en local sobre Mac: el modelo puede integrarse en un IDE o CLI en un Mac Studio M4 Max, sirviendo 90 tok/s en decodificación y 117 tok/s con MTP, suficiente para autocompletado y generación de funciones con contexto de repositorio.
- Procesamiento de documentos largos: con prefill de 32K tokens en 21,6 s, es adecuado para resumir, extraer entidades o responder preguntas sobre contratos, informes o transcripciones extensas en una sola pasada.
- Chat multi-turno autoalojado: `espetero batch` permite servir 16 prompts de chat concurrentes con los valores por defecto del motor, útil para prototipos de atención al cliente o asistentes internos sin depender de la nube.
- Investigación en cuantización: el formato EQ y las métricas KLD publicadas (media, mediana, p99, Top-1) con bootstrap sobre 64 ventanas lo convierten en una referencia para comparar técnicas de cuantización por capas y por experto.
- Evaluación de motores de inferencia en Apple silicon: sirve como banco de pruebas para medir latencia, throughput y aceptación de borradores MTP en Metal frente a GGUF y MLX.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local con licencia Apache 2.0, permite procesar datos sensibles sin salida a servicios externos.
- Generación aumentada por recuperación (RAG) local: la ventana de contexto documentada hasta 32K y la velocidad de prefill permiten inyectar varios fragmentos recuperados y mantener respuestas interactivas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de cuantización y velocidad, que se reproducen a continuación.

| Metrica | EQ6H (este fichero) |
|---|---|
| KLD media vs BF16 | 0,0135 |
| KLD mediana | 0,0020 |
| KLD p99 | 0,170 |
| Top-1 | 96,2 % |
| Decodificación (1 secuencia, contexto 128) | 90 tok/s |
| Servido con MTP (16 prompts) | 117 tok/s |
| Aceptación de borradores MTP | 0,45 |
| Prefill 2.048 tokens | 1.891 tok/s |
| Prefill 32K tokens | 21,6 s |
| Decodificación a 32K de contexto | 79 tok/s |

Comparativa de cuantizaciones del mismo modelo base (KLD media, mediana, p99 y Top-1):

| Fichero | En disco | KLD media | KLD mediana | KLD p99 | Top-1 |
|---|---:|---:|---:|---:|---:|
| unsloth UD-Q3_K_XL (GGUF) | 30,9 GB | 0,0410 | 0,0076 | 0,509 | 93,2 % |
| mlx-community 4bit (MLX) | 31,3 GB | 0,3174 | 0,0729 | 3,329 | 81,8 % |
| EQ3DHB | 42,8 GB | 0,0509 | 0,0078 | 0,693 | 93,0 % |
| mlx-community oQ4e-mtp (MLX) | 34,3 GB | 0,0406 | 0,0067 | 0,532 | 93,4 % |
| EQ4DHB | 46,5 GB | 0,0253 | 0,0039 | 0,332 | 94,9 % |
| unsloth UD-Q4_K_XL (GGUF) | 36,2 GB | 0,0262 | 0,0043 | 0,325 | 94,6 % |
| EQ5DH | 50,5 GB | 0,0161 | 0,0024 | 0,208 | 95,9 % |
| unsloth UD-Q5_K_XL (GGUF) | 43,2 GB | 0,0179 | 0,0027 | 0,226 | 95,7 % |
| mlx-community 6bit (MLX) | 45,1 GB | 0,0289 | 0,0053 | 0,342 | 94,3 % |
| unsloth UD-Q6_K (GGUF) | 50,9 GB | 0,0158 | 0,0024 | 0,197 | 95,9 % |
| mlx-community oQ6e-mtp (MLX) | 47,8 GB | 0,0147 | 0,0022 | 0,186 | 96,1 % |
| EQ6H (este fichero) | 53,2 GB | 0,0135 | 0,0020 | 0,170 | 96,2 % |

El análisis por ventanas con bootstrap (10.000 muestras) indica que UD-Q3_K_XL tiene una KLD 3,0× mayor que este fichero (intervalo 95 %: 3,0× a 3,1×) y que mlx-community 4bit tiene una KLD 23,5× mayor. El resto de comparaciones por pares no se reproduce completo en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 30,2 GB residentes en GPU para el modelo completo (cabeza MTP incluida); 53,2 GB en disco, de los cuales 23,0 GB corresponden a la tabla n-gram, que permanece en disco y se lee por mmap.
- Hardware de referencia: Mac Studio M4 Max con 128 GB de memoria unificada, con Espetero en el commit `f8409b4`.
- Encaje en GPU de consumo: al ser un formato nativo de Metal, requiere Apple silicon; no está pensado para GPUs NVIDIA o AMD. En un Mac con 32 GB de memoria unificada el margen sería muy ajustado (30,2 GB residentes más el sistema operativo), por lo que se recomienda 64 GB o más.
- Opciones de despliegue: exclusivamente Espetero (motor nativo Metal); no es compatible con llama.cpp, Ollama, vLLM ni TGI, que no implementan el formato EQ.
- Latencia y throughput: 90 tok/s en decodificación a contexto corto, 117 tok/s con MTP, 79 tok/s a 32K de contexto y 1.891 tok/s de prefill a 2.048 tokens.

## Comparativa con modelos similares

| Modelo / fichero | Parametros | Contexto | KLD media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EQ6H (este) | 30,5 B (MoE) | No disponible (hasta 32K documentado) | 0,0135 | Apache 2.0 | Hugging Face, solo Espetero |
| unsloth UD-Q6_K (GGUF) | 30,5 B (MoE) | No disponible | 0,0158 | Apache 2.0 | Hugging Face, llama.cpp y derivados |
| mlx-community oQ6e-mtp (MLX) | 30,5 B (MoE) | No disponible | 0,0147 | Apache 2.0 | Hugging Face, MLX |
| MLX affine 8-bit g64 (no publicado) | 30,5 B (MoE) | No disponible | 0,0158 | Apache 2.0 | No publicado |

## Limitaciones y advertencias

- Compatibilidad restringida: el formato EQ solo lo interpreta Espetero; no se puede cargar en llama.cpp, Ollama, vLLM, TGI ni MLX.
- Solo texto: la torre de visión se ha eliminado, por lo que no admite entradas de imagen.
- Idiomas soportados no documentados en la model card; la cobertura multilingüe heredada del modelo base no se ha verificado para esta cuantización.
- Riesgo de alucinación inherente al modelo base; la cuantización introduce una divergencia adicional (KLD media 0,0135, p99 0,170) que puede manifestarse en colas de la distribución.
- Sesgos: no se documentan en la información proporcionada; deben asumirse los del modelo base Qwen4-35B-A3B.
- La tabla n-gram de 23,0 GB permanece en disco y se lee por mmap, lo que exige almacenamiento rápido (SSD) para no penalizar la latencia.
- Con 30,2 GB residentes en GPU, el margen en equipos de 32 GB de memoria unificada es insuficiente en la práctica.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad práctica del despliegue queda ligada al motor Espetero y a hardware Apple silicon.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Cuantización EQ5DH: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Cuantización EQ4DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
- Cuantización EQ3DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX 4bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- MLX 6bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- MLX oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- MLX oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
