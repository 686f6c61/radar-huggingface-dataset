# L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata es una cuantización GGUF en formato IQ3_S de un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros base, de los cuales unos 6.000 millones están activos, más una tabla n-gram de 51.000 millones. El modelo original es Qwen3.8-Flash-Next, desarrollado por el equipo Qwen, editado por AEON-7 para reducir los rechazos (modelo abliterated) y cuantizado por ISTA-DASLab con las técnicas GSQ y RCO. Esta conversión concreta la publica L3Digital, un tercero independiente, el 27 de diciembre de 2026.

Resuelve un problema muy específico: ejecutar un MoE de 125B con contexto de 262.144 tokens en un PC con una tarjeta NVIDIA de 16 GB de VRAM y 64 GB de RAM, usando el motor Strata 0.2.38. Los pesos pesan 78,9 GiB (84,8 GB) repartidos en dos ficheros GGUF, más un modelo draft (MTP) de 889 MB para decodificación especulativa. Es relevante porque demuestra que un modelo de ese tamaño puede correr en hardware de consumo doméstico sin perder fidelidad excesiva frente al checkpoint BF16 original (divergencia KL media de 0,157).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas (12 de atención estándar y 36 de atención lineal), 512 expertos por capa y una tabla n-gram de embeddings por capa |
| Parámetros totales | 176.943.899.520 (metadatos del Hub); la model card indica 125B (6B activos) más una tabla n-gram de 51B |
| Parámetros activos | 6.000 millones (aproximadamente) |
| Longitud de contexto | 262.144 tokens (probado con éxito hasta 179.980 tokens) |
| Tipos de cuantización | IQ3_S compuesto: IQ4_NL, Q2_0, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q6_K, Q8_0, BF16, FP16 y FP32 según tensor |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | GGUF dividido en dos ficheros más un MTP.gguf para decodificación especulativa |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 48 capas que combinan atención estándar (12 capas) y atención lineal (36 capas), 512 expertos por capa, conexiones hiper (hyper-connections) e indexadores de atención dispersa. Incluye además una tabla n-gram de 51.000 millones de parámetros almacenada como embeddings por capa, y un modelo draft MTP (multi-token prediction) para decodificación especulativa. El modelo base es Qwen3.8-Flash-Next del equipo Qwen; no se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

AEON-7 aplicó una edición abliterated sobre el checkpoint BF16 original que modificó 144 de los 1.223 tensores del fichero principal (el resto de los 1.658 tensores del checkpoint quedaron idénticos). ISTA-DASLab aplicó después GSQ (aprendizaje del redondeo) y RCO (selección de formato por tensor) para producir la cuantización IQ3_S base. L3Digital mantuvo los bytes de ISTA-DASLab en los 1.079 tensores no editados y volvió a cuantizar los 144 tensores editados por AEON-7 desde sus pesos BF16. No se indica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas del conjunto multilingüe.
- Llamada a herramientas (tool calling): se comprobó una llamada en las verificaciones de configuración.
- Razonamiento multi-paso con modo thinking (las etiquetas think están presentes en el formato, aunque en esta conversión solo se probó con thinking desactivado).
- Decodificación especulativa mediante el modelo draft MTP incluido (MTP.gguf).
- Comportamiento uncensored o abliterated: la model card reporta 0 de 100 rechazos con dos modelos juez distintos, medidos con los mismos pesos en otro motor.
- Capacidad de visión: etiquetada como no probada en esta conversión, no se incluye fichero de visión.
- Capacidad multimodal: no disponible en este paquete.

## Casos de uso

- Atención al cliente con conversaciones largas: con 262.144 tokens de contexto y atención lineal en 36 de las 48 capas, el modelo gestiona diálogos multi-turno de hasta 179.980 tokens con histórico completo en una sola pasada.
- Análisis de documentos extensos: contratos, expedientes o código fuente completos caben en una ventana de contexto sin fragmentación, lo que reduce errores de recuperación.
- Asistentes de programación locales en un PC de 16 GB: el modelo puede atender tool calling en pipelines de CI/CD o en un IDE autohospedado sin depender de una API externa.
- Investigación con contenido sensible: al ser un modelo abliterated, evita negativas sistemáticas en tareas de red teaming, generación de prompts adversarios o análisis de textos controvertidos, dentro de las obligaciones legales de cada usuario.
- Experimentación con un MoE de 125B en hardware doméstico: útil como banco de pruebas para investigar decodificación especulativa con MTP, cuantización mixta GSQ/RCO o atención lineal en un entorno reproducible.
- Generación y resumen multilingüe inglés-chino: para contenidos que cruzan ambos idiomas, sin necesidad de modelos separados.
- Procesamiento por lotes en un equipo con una RTX 4080 SUPER: al mantener al menos 700 MiB de VRAM y 5 GiB de RAM libres en las pruebas, permite colocar el modelo junto a servicios auxiliares en la misma máquina.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K, GPQA Diamond ni benchmark de velocidad en la información disponible. La model card indica explícitamente que esos benchmarks "not run yet". Los únicos datos cuantitativos reportados son de fidelidad y rechazos:

| Métrica | Valor | Condiciones |
|---|---|---|
| Divergencia KL media frente a AEON-7 BF16 | 0,157 (intervalo 95 %: 0,145 a 0,169) | Medido con los mismos pesos en otro motor |
| Tasa de rechazo | 0 de 100 | Dos modelos juez distintos, configuración de Heretic |
| Verificaciones de configuración | 8 de 8 respuestas correctas | Thinking desactivado, una llamada a herramienta |
| Memoria libre mínima | 700 MiB VRAM + 5.057 MiB RAM | RTX 4080 SUPER 16 GB, 64 GB RAM, prompts hasta 179.980 tokens |

## Requisitos de hardware

- VRAM estimada: el paquete cabe en una GPU NVIDIA de 16 GB según las mediciones del autor; la model card indica al menos 700 MiB libre en el caso probado, lo que implica un uso máximo efectivo de unos 15,3 GB de VRAM.
- RAM estimada: 64 GB de RAM son el requisito declarado; se observaron 5.057 MiB libres con prompts de hasta 179.980 tokens y 3.934 MiB de conversaciones previas en RAM.
- Almacenamiento: 78,9 GiB (84,8 GB) en disco rápido (SSD), sin contar ficheros auxiliares.
- GPU recomendadas: RTX 4080 SUPER 16 GB probada por el autor; cualquier NVIDIA con 16 GB y soporte de Strata 0.2.38; la model card menciona una versión Q8_0 para GPUs NVIDIA Blackwell como alternativa de mayor fidelidad, y un build NVFP4-XS de AEON-7 que corre en Strata y vLLM.
- Consumer GPU: sí, el caso validado es una tarjeta de consumo de 16 GB.
- Motor de despliegue: Strata 0.2.38, versión mínima requerida por el autor; no se documenta soporte de vLLM, llama.cpp u Ollama para este paquete concreto.
- Latencia y throughput: no disponibles. La decodificación especulativa con el MTP.gguf está activada por diseño, pero sin medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad | Fidelidad o rendimiento |
|---|---|---|---|---|---|---|
| Este modelo (L3Digital IQ3_S) | 125B totales / 6B activos + 51B n-gram | 262.144 | GGUF IQ3_S, 84,8 GB | qwen-community-1.0 | Hugging Face, motor Strata | KL 0,157 frente al BF16 |
| L3Digital Q8_0-Basalt, mismo modelo | Mismo modelo base | 262.144 | GGUF Q8_0, más del doble de tamaño | qwen-community-1.0 | Hugging Face (mencionado) | Más fiel al original, requiere GPU Blackwell |
| AEON-7 NVFP4-XS, mismo modelo | Mismo modelo base | 262.144 | NVFP4 | qwen-community-1.0 | Hugging Face, Strata y vLLM | No disponible en la información |
| ISTA-DASLab Qwen3.8-Flash-Next GSQ-RCO GGUF | Mismo modelo, sin abliterar | 262.144 | GGUF IQ3_S | Licencia del modelo original | Hugging Face | Mismo IQ3_S base, sin la edición AEON-7 |

## Limitaciones y advertencias

- La edición abliterated elimina la mayoría de los rechazos, lo que previsiblemente aumenta el riesgo de contenido dañino; su uso en producción requiere filtros adicionales y responsabilidad legal del desplegador.
- Los sesgos conocidos del modelo original Qwen3.8-Flash-Next no se detallan en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de factibilidad o verdad (MMLU, GSM8K, GPQA Diamond), por lo que no hay evidencia pública de fiabilidad en tareas de razonamiento.
- El modo thinking no se ha verificado en esta conversión; solo las pruebas con thinking desactivado obtuvieron 8 de 8 correctas.
- No incluye capacidad de visión pese a que el modelo base la soporte; habría que añadir un fichero de visión no presente aquí.
- La licencia qwen-community-1.0 impone condiciones específicas de uso comercial; conviene revisar el fichero LICENSE del repositorio antes de desplegar.
- Requiere un motor poco común (Strata 0.2.38) sin soporte documentado en vLLM o llama.cpp para estos pesos; esto limita la portabilidad.
- La cuantización Q2_0 aplicada a 9 capas y a los expertos enrutados del MTP introduce pérdida no medida más allá de la KL global; la distribución de errores por capa no está publicada.
- El modelo base y la edición AEON-7 no son oficiales del equipo Qwen; el autor advierte que esta conversión no está avalada por Qwen, AEON-7, ISTA-DASLab, unsloth ni los autores de Strata.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata
- Modelo base BF16 de AEON-7: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- GGUF IQ3_S de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Release Strata 0.2.38: https://github.com/Niko1221/Strata/releases/tag/v0.2.38
- Colección de builds para GPU de 16 GB de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-16-gb-gpu-builds
- Build Q8_0-Basalt de L3Digital: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt
- Build NVFP4-XS de AEON-7: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Artículos citados por los metadatos (arXiv): arXiv:2604.18556 y arXiv:2605.00649
