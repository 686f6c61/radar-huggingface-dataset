# mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF

## Resumen

Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF es una cuantización GGUF del modelo Srida-v1-Qwen4-35B-TH-Uncensored, un ajuste fino mediante LoRA del modelo base Qwen4-35B-A3B. El trabajo de cuantización lo firma mradermacher, un mantenedor habitual de cuantizaciones GGUF en Hugging Face, mientras que el modelo original y el ajuste fino proceden del usuario botnick. La ficha corresponde al repositorio de cuantizaciones con imatrix (prefijo i1), no al modelo en precisión completa.

El modelo está orientado a conversación en tailandés e inglés, con etiqueta "uncensored" que indica la ausencia de las capas de rechazo habituales del modelo base. La arquitectura es un transformer con mezcla de expertos (MoE), tal como reflejan las etiquetas "qwen4" y "moe", aunque el repositorio no documenta el número de expertos ni los parámetros activos por token. Los pesos en safetensors suman 56.376.690.560 parámetros totales, un dato que no coincide con el nombre "35B" del modelo, probablemente porque incluye los pesos completos del MoE sin poda.

La relevancia de esta ficha es práctica: ofrece una vía para ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantizaciones que van desde ~20,8 GB (i1-IQ1_S) hasta ~41,9 GB (i1-Q5_K_M), con licencia Apache 2.0 y compatibilidad con llama.cpp. No obstante, la información pública sobre el ajuste fino original, los datos de entrenamiento y los benchmarks es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors); el nombre del modelo indica 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M (y superiores segun el listado truncado) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo original. Las etiquetas indican que se trata de un transformer MoE de la familia Qwen4, con un ajuste fino LoRA sobre el modelo base botnick/Srida-v1-Qwen4-35B-TH-Uncensored, que a su vez deriva de Qwen4-35B-A3B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

La contribución específica de este repositorio es la cuantización: mradermacher genera cuantizaciones ponderadas con imatrix (i1) a partir del modelo en precisión completa, además de ofrecer cuantizaciones estáticas en un repositorio separado. La model card menciona que se trata de un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático; sin embargo, no se aportan detalles sobre el codificador visual ni sobre cómo se integró en el ajuste fino.

## Capacidades

- Generación de texto conversacional en tailandés e inglés, según los idiomas declarados.
- Ajuste fino "uncensored": el modelo no aplica los filtros de rechazo del modelo base, lo que permite respuestas sin restricciones temáticas.
- Posible soporte de visión, según la mención de la model card a ficheros mmproj; no confirmado con documentación adicional.
- Compatibilidad con llama.cpp y con el ecosistema GGUF, lo que facilita su uso en entornos locales.
- No hay información sobre tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades de agente.

## Casos de uso

- Asistencia conversacional en tailandés: el modelo puede mantener diálogos multi-turno en tailandés, un idioma con menos cobertura en modelos abiertos, lo que lo hace útil para prototipos de atención al cliente en ese mercado.
- Traducción tailandés-inglés: con ambos idiomas declarados, puede emplearse en pipelines de traducción o en la generación de contenido bilingüe para documentación técnica.
- Investigación sobre alineación y censura: al ser un modelo "uncensored", sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar respuestas frente a versiones alineadas.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (~37 GB) o i1-IQ3_M (~28,2 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 24-48 GB o en configuraciones con offloading a CPU mediante llama.cpp.
- Generación de texto creativo sin restricciones: útil para escritura de ficción o guiones donde los filtros de seguridad del modelo base resultan limitantes.
- Experimentación con modelos MoE en llama.cpp: el repositorio permite comparar el rendimiento de distintas cuantizaciones i1 sobre una arquitectura MoE de gran tamaño, lo que resulta útil para evaluar el impacto de la cuantización en la calidad.
- Base para ajustes finos posteriores: al estar en GGUF no es el formato ideal para entrenamiento, pero el modelo original en safetensors puede servir como punto de partida para LoRAs adicionales en tailandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~20,8 GB (i1-IQ1_S) y ~41,9 GB (i1-Q5_K_M) solo para los pesos; hay que añadir el espacio para el contexto KV, que depende de la longitud de contexto no documentada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores; RTX 4090 (24 GB) solo permite las cuantizaciones más pequeñas (i1-IQ1_S a i1-IQ2_M) con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones IQ1/IQ2, y en configuraciones multi-GPU o con offloading a CPU para cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama (si se importa el GGUF), y servidores compatibles con GGUF; no se documenta soporte para vLLM o TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (modelo base) | 35B (MoE) | no disponible | Apache 2.0 | safetensors en HF |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE) | no disponible | no disponible | GGUF en HF |

La comparativa se limita a modelos de la misma familia o del mismo mantenedor, ya que no se dispone de datos de rendimiento para establecer comparaciones cuantitativas. El modelo base Qwen4-35B-A3B es la referencia directa, y la versión abliterated de Qwen3-30B-A3B es la alternativa más cercana en cuanto a tamaño y enfoque "uncensored".

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, benchmarks y arquitectura interna; cualquier evaluación de calidad requiere pruebas propias.
- El ajuste fino "uncensored" elimina las capas de rechazo, lo que implica riesgos de generar contenido dañino, sesgado o ilegal; no es adecuado para aplicaciones de producción sin moderación externa.
- La cobertura lingüística se limita a tailandés e inglés; el rendimiento en castellano no está garantizado.
- El número de parámetros en safetensors (56,4B) no coincide con el nombre "35B", lo que puede generar confusión sobre el tamaño real y los requisitos de memoria.
- La mención a visión no está respaldada por documentación ni por ficheros mmproj confirmados en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste fino pueden arrastrar obligaciones adicionales no documentadas; conviene revisar la licencia del modelo original.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluación publicada.
- El repositorio ocupa 697,8 GB, lo que dificulta su descarga completa; conviene descargar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF
- Modelo base del ajuste fino: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Srida-v1-Qwen4-35B-TH-Uncensored-GGUF
- Página de resumen del mantenedor: https://hf.tst.eu/model#Srida-v1-Qwen4-35B-TH-Uncensored-i1-GGUF
- Licencia del modelo Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
