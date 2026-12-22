# botnick/Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF es un ajuste fino (SFT con LoRA sobre pesos BF16, luego fusionado y recuantizado) del modelo MoE Qwen4-35B-A3B de Alibaba Cloud, publicado por el usuario botnick el 18 de diciembre de 2026. Parte de la variante centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF, que a su vez aplica la compresión GSQ-RCO de ISTA-DASLab y añade una "cabeza lectora" de tailandés (Wisp) sobre el modelo base.

El objetivo declarado es reducir los rechazos excesivos en siete categorías (contenido adulto consentido, ficción oscura, lenguaje soez, política, información sobre drogas y reducción de daños, ciberseguridad defensiva/educativa y peticiones benignas habitualmente rechazadas) manteniendo cuatro líneas rojas absolutas (abuso sexual infantil, imágenes íntimas no consentidas, armas CBRN y violencia dirigida) y el rechazo a ciberseguridad ofensiva y elusión de DRM. El modelo se distribuye en cuatro cuantizaciones GGUF (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) más una tabla n-gram compartida de 21,8 GB.

Es relevante porque combina tres capas poco habituales: un MoE de 35B con ~3B activos, una compresión agresiva que permite ejecutarlo en GPUs de gama media, y un ajuste de alineación selectivo orientado al tailandés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con compresión GSQ-RCO y cabeza lectora tailandesa Wisp |
| Parametros totales | 35B (según model card; recuento no verificado) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (~13,4 GB), Q2_K_XL (~14,5 GB), IQ3_XXS (~15,5 GB), IQ3_S (~16,6 GB); tabla n-gram Q8_0 (21,8 GB) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 (con caveat por dataset CC BY-NC 4.0, ver limitaciones) |
| Formato de pesos | GGUF (multiparte, 2 shards por cuantización) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token. Sobre los pesos BF16 se entrenó un LoRA que modifica únicamente el shared expert y el mecanismo de atención; los expertos enrutados, el router, los embeddings, la tabla n-gram y la cabeza tailandesa permanecen intactos. Posteriormente el adaptador se fusionó y se recomprimió cada tensor al tipo original de la cuantización GSQ-RCO de ISTA-DASLab.

El entrenamiento SFT utilizó un conjunto propio de 13.535 filas (`data/qwen_uncen_t1023.jsonl`) más 270 ítems reservados como test, con datos de jailbreak de JailbreakBench y AdvBench para enseñar rechazos selectivos, y `mlabonne/harmless_alpaca` como conjunto de retención. El dataset Aegis AI Content Safety 2.0 de NVIDIA está preparado en el repositorio pero no se llegó a entrenar en esta versión. La compresión GSQ-RCO y la tabla n-gram (referenciada como "shard 2") funcionan como capa de decodificación especulativa/de recuperación léxica compartida entre todas las cuantizaciones.

## Capacidades

- Generación de texto en tailandés e inglés con calidad reforzada en tailandés gracias a la cabeza Wisp.
- Razonamiento y conversación multi-turno (longitud de contexto no especificada).
- Reducción de rechazos en siete categorías definidas por el autor, manteniendo rechazo en cuatro líneas rojas y en ciberseguridad ofensiva.
- Capacidad de "modo thinking" heredada del modelo base Qwen4 (etiquetas think), aunque no se documenta explícitamente su comportamiento tras el ajuste.
- Ejecución en llama.cpp con soporte para Qwen4 (misma versión que requiere el modelo Centillex).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistentes conversacionales en tailandés: el modelo incorpora la cabeza lectora Wisp y fue ajustado específicamente sobre datos en tailandés, por lo que es adecuado para atención al usuario en ese idioma con menor tasa de rechazos espurios.
- Generación de ficción y narrativa oscura: el ajuste permite tramas con violencia, temas adultos o lenguaje soez sin bloqueos innecesarios, útil para escritura creativa profesional.
- Investigación sobre alineación y jailbreaks: el repositorio incluye los datos de entrenamiento, el script de reproducción y 270 ítems de test reservados, lo que permite reproducir y auditar el efecto del SFT sobre tasas de rechazo.
- Educación sobre reducción de daños y farmacología: el modelo acepta peticiones informativas sobre drogas y salud pública que otros modelos censuran, manteniendo el rechazo a síntesis de sustancias.
- Ciberseguridad defensiva y formación: responde a consultas educativas de seguridad mientras rechaza malware y cracking, adecuado para material didáctico interno.
- Despliegue en hardware modesto: las cuantizaciones IQ2_S a IQ3_S permiten ejecutar un MoE de 35B en GPUs de gama media o en CPU con RAM suficiente, usando llama.cpp.
- Evaluación comparativa de cuantizaciones: el autor publica mediciones sobre el archivo IQ3_S como referencia, útil para decidir qué cuantización usar según presupuesto de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "การวัดผลล่าสุด" (mediciones más recientes) sobre el archivo IQ3_S, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de tasas de rechazo en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de contexto ni tabla n-gram): ~13,4 GB para IQ2_S, ~14,5 GB para Q2_K_XL, ~15,5 GB para IQ3_XXS, ~16,6 GB para IQ3_S.
- La tabla n-gram Q8_0 añade 21,8 GB adicionales si se carga en memoria; el autor la describe como compartida entre todas las cuantizaciones, por lo que el requisito real de RAM/VRAM puede superar los 30 GB en total.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, encaja en GPUs con 24 GB o más (RTX 3090/4090, A5000, L4) para las cuantizaciones IQ3, y en GPUs de 16 GB solo con IQ2_S y margen muy justo.
- En consumer GPU: viable en RTX 4090 (24 GB) con IQ3_S; en RTX 4080/4070 Ti (16 GB) solo con IQ2_S y contexto corto.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (requisito explícito del autor). No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| botnick/Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache-2.0 (con caveat NC) | GGUF en HF, 4303 descargas |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF (base directo) | 35B / ~3B | no disponible | Apache-2.0 | GGUF en HF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (compresión original) | 35B / ~3B | no disponible | según repo original | GGUF en HF |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / ~3B | no disponible | Apache-2.0 | pesos BF16 en HF |

La diferencia frente al base Centillex es el ajuste LoRA de alineación selectiva y la fusión sobre cada cuantización; frente al modelo original de Qwen, la compresión GSQ-RCO, la cabeza tailandesa y el ajuste "uncensored". No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos: el ajuste reduce rechazos en siete categorías definidas manualmente por el autor; el comportamiento fuera de esas categorías no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; las cuantizaciones de 2-3 bits (IQ2_S, Q2_K_XL) degradan notablemente la calidad respecto a BF16.
- Idiomas: solo tailandés e inglés; no hay soporte declarado para español ni otros idiomas.
- Licencia: los pesos se distribuyen como Apache-2.0, pero el conjunto de entrenamiento incluye `mlabonne/harmless_alpaca` bajo CC BY-NC 4.0, por lo que el uso comercial de los resultados debería revisarse con las condiciones originales.
- El término "Uncensored" no implica respuesta a cualquier petición: el modelo mantiene rechazos explícitos en cuatro líneas rojas y en ciberseguridad ofensiva.
- Requiere una versión de llama.cpp con soporte específico para Qwen4; versiones anteriores no cargarán los archivos.
- El tamaño del repositorio (98,4 GB) incluye todos los shards y la tabla n-gram; descargar solo el archivo deseado requiere selección manual.
- El recuento de parámetros de 35B no está verificado por Hugging Face y no debe usarse para inferir VRAM sin comprobar los tamaños reales de los archivos.
- No se documenta comportamiento de tool calling ni agentes; no asumir su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF
- Modelo base directo (Centillex): https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Compresión GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de retención: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- AdvBench: https://github.com/llm-attacks/llm-attacks
- Paper de referencia (arXiv:2503.05731): https://arxiv.org/abs/2503.05731
