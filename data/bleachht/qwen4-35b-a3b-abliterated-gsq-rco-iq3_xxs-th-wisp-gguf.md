# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF es una compilación GGUF cuantizada del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos), publicada por el usuario bleachht. Se trata de una variante "abliterated" (sin mecanismos de rechazo) derivada del trabajo de SC117 sobre la cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab, a la que se ha aplicado un parche en espacio de pesos denominado Wisp v3.7 para corregir la salida en tailandés.

El modelo resuelve un problema muy concreto: las cuantizaciones agresivas a 3,25 bits por peso de modelos MoE multilingües tienden a producir artefactos en idiomas no ingleses (caracteres chinos espurios, glitches BPE, razonamiento en bucle tras la etiqueta think). Wisp actúa únicamente sobre el tensor `output.weight`, suprimiendo tokens de escrituras foráneas no deseadas y añadiendo un canal anti-bucle. Es relevante porque demuestra que es posible mantener el 100,2 % del rendimiento medio de la tarea del modelo BF16 con un archivo de 15,54 GB, apto para GPUs de consumo.

El repositorio incluye además el proyector multimodal (mmproj) en BF16, por lo que es autocontenido salvo por la tabla de n-gramas (shard 2), que debe descargarse por separado desde ISTA-DASLab.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal imagen-texto |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_XXS (GSQ-RCO, 3,25 bpw); cabeza `output.weight` en Q6_K; mmproj en BF16 |
| Idiomas soportados | tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards; este repo incluye shard 1 + mmproj) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a su capacidad total. La variante abliterated de SC117 aplica una ablación de rango 2 sobre los 78 tensores de escritura residual en las capas 8 a 33, con el objetivo de eliminar los mecanismos de rechazo; SC117 reporta entre un 5 % y un 10 % de rechazos residuales en su build UD, aunque esta compilación concreta no ha sido re-evaluada en ese aspecto.

La cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab comprime los pesos a 3,25 bits por peso, y según ISTA alcanza el 100,2 % del promedio de tareas del modelo BF16. Sobre esa base, el parche Wisp v3.7 modifica exclusivamente `output.weight`: introduce un guardián de escritura tailandesa (que penaliza tokens Han y de escrituras foráneas) y un canal anti-espiral de rango 1 que eleva la probabilidad de la etiqueta de cierre think en 11 filas de la matriz de salida, combatiendo el razonamiento repetitivo que agota la ventana de contexto. Los 78 tensores abliterated y los 832 tensores restantes son idénticos byte a byte a los del archivo de SC117.

## Capacidades

- Generación de texto y razonamiento multilingüe en tailandés, inglés y chino.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el proyector mmproj incluido.
- Modo de razonamiento con etiquetas think, con mitigación específica del bucle infinito en esa fase.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B; sin benchmarks publicados en esta ficha).
- Salida sin censura (abliterated): menor tasa de rechazos que el modelo base, aunque no eliminada por completo.
- Corrección de artefactos de cuantización agresiva en tailandés: supresión de caracteres chinos, vietnamitas, malayos/indonesios y cirílicos espurios, así como glitches BPE (camelCase, puntuación pegada, subpalabras inglesas a mitad de sílaba).
- Preservación de términos foráneos intencionados cuando aparecen entre paréntesis, comillas, tablas o bloques de código.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible, aunque la arquitectura base Qwen4 lo contempla; no disponible como dato verificado.

## Casos de uso

- Asistente conversacional en tailandés: el parche Wisp evita la contaminación con caracteres chinos o vietnamitas que aparece en cuantizaciones IQ3_XXS sin parchear, lo que lo hace adecuado para atención al cliente o chatbots en producción en ese idioma.
- Análisis de documentos con imágenes en tailandés: el pipeline image-text-to-text con mmproj BF16 permite extraer información de capturas, formularios o diagramas combinados con texto en tailandés.
- Despliegue en GPU de consumo: con 15,54 GB de pesos en IQ3_XXS, cabe en GPUs de 24 GB (RTX 4090, RTX 3090) dejando margen para el contexto y el proyector visual, algo inviable con el modelo BF16.
- Investigación sobre ablación y seguridad: útil para estudiar el comportamiento de modelos sin mecanismos de rechazo en un entorno controlado y con coste reducido.
- Generación de código y razonamiento en inglés: el modelo conserva las capacidades del Qwen4-35B-A3B base con una pérdida mínima de calidad según ISTA (100,2 % del promedio BF16).
- Agentes multi-paso con ventana larga: el canal anti-bucle de Wisp v3.7 reduce el riesgo de que el razonamiento se repita hasta llenar el contexto, un fallo típico en pruebas de estrés con agentes.
- Evaluación comparativa de cuantizaciones: el repositorio documenta el proceso de construcción y los resultados de pruebas de velocidad, lo que lo convierte en referencia para estudiar el impacto de parches en espacio de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que ISTA-DASLab reporta un 100,2 % del promedio de tareas del modelo BF16 para la cuantización GSQ-RCO IQ3_XXS, y que SC117 reporta un 5-10 % de rechazos en su build UD, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni similares en esta ficha. El archivo `eval/v37-basalt.txt` del repositorio contiene resultados de pruebas en una RTX 40, pero su contenido no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,54 GB para los pesos del shard 1 en IQ3_XXS, más ~0,9 GB del proyector mmproj BF16, más la caché KV y la tabla de n-gramas del shard 2 (descarga separada).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100. Cabe en GPUs de consumo de 24 GB con contexto moderado.
- No cabe en GPUs de 16 GB sin reducir contexto o aplicar offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; la model card indica que el archivo re-parcheado solo se ha probado en velocidad, sin cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B abliterated IQ3_XXS TH-Wisp) | 35B totales / 3B activos | no disponible | 100,2 % del promedio BF16 según ISTA (cuantización base) | Apache 2.0 | GGUF, 15,54 GB |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B | no disponible | Base del parche; sin corrección tailandesa | Apache 2.0 | GGUF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | 100,2 % del promedio BF16 (reportado por ISTA) | Apache 2.0 | GGUF |
| bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF | 35B / 3B | no disponible | Variante Q5_K_M de mayor tamaño (43 GB) | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- La ablación elimina parte de los mecanismos de rechazo, pero SC117 reporta un 5-10 % de rechazos residuales; no se ha verificado en esta compilación concreta.
- La cuantización a 3,25 bpw introduce pérdida de calidad frente al BF16, aunque ISTA reporta un promedio del 100,2 %; el rendimiento por tarea individual puede variar.
- El parche Wisp solo corrige la salida en tailandés; no mejora otros idiomas ni la calidad general del modelo.
- El shard 2 (tabla de n-gramas) no está incluido y debe descargarse de ISTA-DASLab; sin él el modelo no funciona correctamente.
- El repositorio ocupa 63,4 GB en total, aunque el archivo principal es de 15,54 GB, debido al historial de commits con versiones anteriores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener términos adicionales que deben revisarse en su model card original.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad en esta compilación.
- La longitud de contexto no está documentada en la información disponible.
- El parche anti-bucle actúa solo sobre `output.weight`; no garantiza la ausencia de bucles en otras fases del razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base abliterated (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Cuantización GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build tailandés de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Variante Q5_K_M de mayor tamaño: https://huggingface.co/bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Discusión #1 del repositorio: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF/discussions/1
