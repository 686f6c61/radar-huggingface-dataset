# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata es una cuantización GGUF en formato IQ3_S (3,25 bits) del modelo NemoChonk-Nano-95B-A7B-Heretic, un ajuste sin censura (abliterado, con los rechazos eliminados) de Mistral 5 Nano Preview desarrollado por synthetic0x y cuantizado por L3Digital. Se trata de un modelo de mezcla de expertos (MoE) de 95.192.439.439 parámetros totales con 7B activos que procesa texto e imágenes y razona antes de responder. La cuantización procede en su mayor parte del fichero GSQ-RCO IQ3_S de ISTA-DASLab, con los pesos editados por synthetic0x provenientes de sus propios pesos.

Su relevancia práctica reside en que comprime un MoE de ~95B en un único GGUF de 37,4 GiB (40,1 GB) ejecutable en una GPU de 16 GB con 64 GB de RAM del sistema, usando `--moe-cache-fit` en llama.cpp o el motor Strata. El autor reporta 131.072 tokens de contexto (el modelo base soporta hasta 1.048.576), y velocidad de 75,8 tokens/s de escritura con llama.cpp b13728 y 92,7 tokens/s con Strata 0.2.44 sobre una RTX 4080 SUPER, con decodificación especulativa activada. Licencia Mistral 5 Ecosystem Open Weight, con restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal texto-imagen, con razonamiento (`reasoning_effort`) |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | 7B (según el nombre del modelo) |
| Longitud de contexto | 131.072 tokens en la cuantización probada; 1.048.576 en el modelo base |
| Tipos de cuantización | IQ3_S (3,25 bits), GSQ-RCO (quantización basada en imatrix); proyector multimodal Q8_0 (de ISTA-DASLab) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`license: other`, `mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF (llama.cpp y Strata); repo de 40,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) multimodal que lee texto e imágenes y aplica razonamiento antes de contestar. El ajuste `Heretic` de synthetic0x elimina el comportamiento de rechazo (abliteration), lo que se traduce en que la cuantización IQ3_S de L3Digital conserva la mayor parte de sus pesos del fichero GSQ-RCO IQ3_S de ISTA-DASLab, mientras que los pesos modificados por synthetic0x proceden de sus propios pesos.

Los detalles de entrenamiento (número de tokens, composición del dataset, procesos de RLHF/DPO) del modelo base Mistral 5 Nano Preview no están disponibles en la información proporcionada. La cuantización emplea GSQ-RCO con imatrix (IQ3_S) y la etiqueta `strata` indica compatibilidad con el motor Strata, que añade en el primer arranque su modelo borrador, fichero de visión y tokenizador (unos 2,9 GB adicionales). El tamaño de 3,25 bits por parámetro redunda en el requisito de memoria descrito en la ficha del autor.

## Capacidades

- Generación de texto y razonamiento extendido mediante el campo `reasoning_effort`, con niveles `low`, `high` (por defecto) y `max`.
- Comprensión de imágenes (image-text-to-text), con proyector multimodal Q8_0 de ISTA-DASLab para leer imágenes en llama.cpp.
- Llamada a herramientas (tool calling), evaluada con Tool Eval Bench (el autor reporta 96,0/100 en llama.cpp y 95,0/100 en Strata, aunque con 0 de 3 y 0 de 1 ejecuciones sin un resultado inseguro, respectivamente).
- Conversación multi-turno y prompts largos (ventana de 131.072 tokens; prompts de hasta 100.350 tokens en llama.cpp y 100.692 en Strata en las pruebas del autor).
- Ajuste sin censura (uncensored/abliterated) orientado a eliminar respuestas de rechazo.
- Multiplexación con el parámetro `top_p`, `min_p` y temperatura recomendados (1.0, 1.0, 0.005 según Mistral).
- Soporte de `--moe-cache-fit` para mantener los expertos en RAM y cachear los de uso frecuente en la VRAM.

## Casos de uso

- **Razonamiento científico de alto nivel**: la prueba GPQA Diamond del autor (198 preguntas de ciencias duras) obtiene 179 aciertos (90,4%) en Strata; adecuado para desarrollo de pipelines de respuesta a consultas técnicas complejas con razonamiento forzado.
- **Asistencia multimodal sobre documentos**: el proyector Q8_0 permite procesar imágenes junto a texto (OCR verbalizado, descripción de diagramas), útil en entornos locales con restricciones de privacidad.
- **Agentes con tool calling**: el modelo reporta 95-96 puntos en Tool Eval Bench y puede integrarse en flujos de agentes; no obstante, la tasa de ejecuciones sin resultado inseguro (0 de 3 y 0 de 1) exige validación adicional si se ejecutan herramientas en producción.
- **Chat de contexto largo**: con 131.072 tokens, resultados del autor sobre prompts de más de 100.000 tokens, sirve para análisis de bases de código, resúmenes de correo o conversaciones extensas en memoria local.
- **Ejecución en PC de gama alta con GPU de 16 GB**: llama.cpp con `--moe-cache-fit` mantiene los expertos en RAM y cachea en VRAM los de uso frecuente; el autor reporta 75,8 tokens/s de escritura y 1.885 de lectura en un prompt nuevo de ~34.800 tokens.
- **Despliegue local con motor Strata**: para flujos que requieren inferencia más rápida, los resultados del autor son 92,7 tokens/s de escritura y 3.230 de lectura con el divisor especulativo activado, a costa de 2,9 GB adicionales de disco y 15.343 MiB de RAM en el arranque.
- **Comprobación de infracciones o riesgos**: uso de la variante abliterada para red-teaming y evaluación de seguridad, siempre que la licencia y la normativa aplicable lo permitan.

## Benchmarks y rendimiento

| Prueba | Strata 0.2.44 | llama.cpp b13728 |
|---|---:|---:|
| GPQA Diamond (198 preguntas) | 179 aciertos (90,4%) | No ejecutada |
| Tool Eval Bench (0-100) | 95,0 (media de 3 ejecuciones) | 96 (1 ejecución) |
| Tool runs sin resultado inseguro | 0 de 3 | 0 de 1 |

Datos de velocidad del autor (un usuario, prompt nuevo de ~34.800 tokens):

| Motor | Escritura | Lectura |
|---|---:|---:|
| llama.cpp b13728 | 75,8 tok/s | 1.885 tok/s |
| Strata 0.2.44 (con drafter) | 92,7 tok/s | 3.230 tok/s |

Memoria mínima libre registrada por el autor: 12.570 MiB de RAM y 672 MiB de tarjeta en llama.cpp sin drafter; 15.343 MiB de RAM y 1.054 MiB de tarjeta en Strata (688 MiB con drafting off).

## Requisitos de hardware

- **VRAM/RAM**: la ficha del autor indica ejecución en una GPU de 16 GB con 64 GB de RAM; el mínimo libre medido fue 12.570 MiB de RAM y 678 MiB de VRAM en llama.cpp, y 15.343 MiB de RAM y 1.054 MiB de VRAM en Strata con drafter.
- **GPU probadas**: RTX 4080 SUPER (16 GB) en el equipo del autor. No se reportan pruebas con A100, H100 u otras GPU; no disponible.
- **Consumer GPU**: sí, cabe en tarjetas de 16 GB; el autor no indica si funciona en GPUs de menor VRAM.
- **Espacio en disco**: 37,4 GiB (40,1 GB) del GGUF IQ3_S, más 1,8 GB del fichero `mmproj` de ISTA-DASLab para imágenes, más 2,9 GB en el primer arranque de Strata (unos 45 GB en total en ese motor).
- **Opciones de despliegue**: llama.cpp (build b13728 o posterior, con `--moe-cache-fit` imprescindible según el autor), Strata 0.2.44, endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1` para ambos motores.
- **Latencia/throughput**: 75,8 tokens/s de escritura en llama.cpp y 92,7 en Strata (con drafter), ver tabla anterior.
- **Alternativa para tarjetas mayores**: el pack Basalt del mismo autor mantiene los expertos 4-bit de Mistral.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata** (este) | 95,2B totales / 7B activos, MoE | 131.072 en cuantización; 1.048.576 en base | GPQA Diamond 90,4%; Tool Eval Bench 95-96 | Mistral 5 Ecosystem Open Weight (other) | GGUF en HF; llama.cpp / Strata |
| NemoChonk-Nano-95B-A7B-Heretic (base de synthetic0x) | 95,2B totales / 7B activos, MoE | No disponible | No disponible | No disponible | repositorio en HF; pesos originales |
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO (ISTA-DASLab, sin abliterar) | 95,2B totales | No disponible | No disponible | No disponible | GGUF en HF |
| NemoChonk-Nano-95B-A7B-Heretic-Basalt | MoE, expertos 4-bit | No disponible | No disponible | No disponible | pack en HF de L3Digital |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Abliteración y seguridad**: el ajuste elimina los rechazos; el autor registra que ninguna de las ejecuciones de Tool Eval Bench produjo un resultado seguro (0 de 3 en Strata, 0 de 1 en llama.cpp). No es adecuado para entornos no vigilados ni de atención al público.
- **Alucinación**: no se han publicado tasas de alucinación; al tratarse de un MoE cuantizado a 3,25 bits, los recortes de precisión pueden afectar a la fidelidad de razonamientos y hechos. No hay mediciones de fluencia o coherencia del autor.
- **Idiomas**: no disponible; el autor no lista los idiomas soportados.
- **Licencia**: Mistral 5 Ecosystem Open Weight License; aunque está disponible en el repositorio, sus términos deben revisarse antes de uso comercial o redistribución.
- **Cuantización agresiva**: IQ3_S son 3,25 bits por parámetro; la ficha no compara calidad frente a 4-bit (Basalt) o superbaja.
- **Compatibilidad de control tokens**: en llama.cpp, palabras de control en el prompt como `[ARGS]` pueden interpretarse como tokens de control del propio modelo (issue abierto 36007); requiere higiene de prompt.
- **Decodificación especulativa**: el borrador de ISTA-DASLab fue más lento en el equipo del autor y deja menos VRAM libre; el drafter de Strata (2,9 GB) sí mejora la velocidad.
- **`reasoning_effort`**: los niveles `low` y `high` están probados; `max` solo se ejecutó una vez en llama.cpp, por lo que su comportamiento está poco validado.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Pack Basalt (expertos 4-bit): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Tests completos: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata-GGUF/blob/main/TESTS.md
- Repo de resultados comparativos: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release probada de llama.cpp b13728: https://github.com/ggml-org/llama.cpp/releases/tag/b13728
- Issue de control tokens: https://github.com/ggml-org/llama.cpp/issues/36007
- Strata: https://github.com/Niko1221/Strata
- Guía de instalación de Strata: https://github.com/Niko1221/Strata/blob/v0.2.44/docs/INSTALL.md
- Papers referenciados: arxiv:2604.18556 y arxiv:2605.00649
