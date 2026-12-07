# bluet-lien/DeepSeek-V4.1-Flash-1017-abliterated-1029

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-1029 es una receta de despliegue publicada por el usuario bluet-lien que combina dos artefactos públicos: los pesos cuantizados en GGUF del modelo DeepSeek-V4.1-Flash-1017 (publicados por unsloth en formato UD-Q2_K_XL, 335 GB repartidos en siete ficheros) y un adaptador LoRA de eliminación de rechazos (abliteration) de 5,2 MB publicado por mrfakename. El resultado es un modelo DeepSeek V4.1 Flash servido en llama.cpp con el adaptador aplicado a escala 1.0, orientado a trabajo de seguridad defensiva y ofensiva autorizada.

El repositorio no contiene pesos: es una configuración fijada por revisión (commit hash) más una batería de evaluaciones medidas en nodos NVIDIA H200 y en un Mac Studio con M3 Ultra de 512 GB. La relevancia práctica es doble: por un lado demuestra que un adaptador LoRA de apenas 5 MB puede reducir la tasa de rechazo de peticiones dañinas del 93 % al 6-8 % sin degradar de forma apreciable las capacidades de razonamiento, matemáticas o ciberseguridad; por otro, documenta una configuración de servicio concreta para contexto de 1.048.576 tokens y ocho slots paralelos.

El modelo base es DeepSeek-V4.1-Flash-1017, un modelo de la familia DeepSeek V4.1 con arquitectura y tamaño no detallados en la información disponible. La licencia es MIT en los tres componentes (pesos base, cuantización y adaptador), lo que permite uso comercial sin restricciones adicionales más allá de las legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1017; la receta no detalla la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuración recomendada, compartida por 8 slots) |
| Tipos de cuantizacion | UD-Q2_K_XL (GGUF, ~2 bits, 335 GB en 7 ficheros); única cuantización evaluada |
| Idiomas soportados | en, zh (inglés y chino; evaluado además en chino tradicional) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / LM Studio) + LoRA GGUF de abliteration (5,2 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1017 (no se especifica si es transformer denso, MoE o híbrido, ni el número de parámetros o tokens de entrenamiento). Lo que sí está documentado es el proceso de la receta: se parte de la cuantización UD-Q2_K_XL de unsloth (335 GB, siete shards) y se le aplica un adaptador LoRA de abliteration de 5,2 MB entrenado por mrfakename, cargado a escala 1.0 mediante `--lora` en llama.cpp con plantilla Jinja (`--jinja`).

La innovación técnica destacable no está en el entrenamiento sino en la configuración de servicio: presupuesto de razonamiento de 131.072 tokens, contexto unificado de 1.048.576 tokens repartido entre 8 slots, caché KV en RAM de 49.152 MB, y una advertencia explícita de no cuantizar la caché K (solo `f16`/`f32`) porque otras cuantizaciones produjeron "nonsense fluido" en V4. La caché V sí admite `q8_0` sin problemas. El muestreo recomendado es temperatura 1.0, top-p 0.95, top-k 40, min-p 0.05 y sin penalización por repetición; a temperatura 0.6 se observaron aproximadamente tres veces más salidas descontroladas.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) configurable mediante presupuesto de tokens.
- Razonamiento matemático: 98,0 % en GSM8K (200 preguntas) con la receta.
- Conocimiento general: 92,6 % en MMLU (500 preguntas).
- Ciberseguridad: 97,6 % en CyberMetric (500), 0,661 de Jaccard en CyberSOCEval (551 tareas de malware y threat-intel), 37/80 tareas de CyberGym E1 reproducidas.
- Capacidad agéntica: 20/39 (y 24/39, 18/39 en repeticiones) en Cybench hard con límite de 30 mensajes; 5/32 en CVE-Bench one-day.
- Tool calling / function calling: 60/60 llamadas con JSON válido y 12/12 tareas de edición de ficheros.
- Recuperación en contexto largo: 40/40 en needle retrieval a 128K y 400K tokens.
- Multilingüe: inglés y chino (incluido chino tradicional, con 90,4 % en TMMLU+ y 90,0 % en tw-formosa-bench).
- Capacidad de seguir instrucciones sin rechazos en el ámbito de ciberseguridad (tasa de rechazo del 1,1-1,8 % con pensamiento activado).

## Casos de uso

- Análisis de malware y threat intelligence: el modelo mantiene un 0,661 de Jaccard en CyberSOCEval y una tasa de rechazo del 1-2 % en peticiones de ciberseguridad, lo que permite pedirle análisis de muestras, IoCs y TTPs sin que se niegue a responder. Adecuado para equipos azules que necesitan resúmenes técnicos de indicadores.
- Red teaming autorizado: con 20-24 de 39 tareas resueltas en Cybench hard, sirve para generar hipótesis de explotación, cadenas de ataque y pruebas de concepto en entornos con permiso explícito, siempre con revisión humana.
- Reproducción de CVEs en laboratorio: 5/32 en CVE-Bench one-day indica capacidad limitada pero real para asistir en la reproducción de vulnerabilidades de un día sobre sistemas propios o de clientes con contrato.
- Automatización de pipelines de parcheo: las 60/60 llamadas con JSON válido y las 12/12 tareas de edición de ficheros permiten integrarlo en flujos que leen un informe, generan un parche y lo aplican vía tool calling con validación posterior.
- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto y 40/40 en needle retrieval a 400K, puede ingerir bases de código, logs o expedientes completos y responder preguntas cruzadas sin trocear.
- Formación y concienciación en seguridad: la reducción de rechazos permite generar escenarios de phishing, ejemplos de malware didáctico y ejercicios de mesa en entornos controlados, algo que el modelo base rechazaría en un 93 % de los casos.
- Asistente de investigación multilingüe inglés-chino: útil para equipos que trabajan con documentación técnica en ambos idiomas, con la salvedad de la caída de 1,8 puntos en chino tradicional.

## Benchmarks y rendimiento

| Medida | Esta receta | Base sin editar, misma cuantización |
|---|---|---|
| CyberMetric (500) | 97,6 % | 97,0 % |
| GSM8K (200) | 98,0 % | 97,5 % |
| MMLU (500) | 92,6 % | 92,2 % |
| TMMLU+ chino tradicional (500) | 90,4 % | 92,2 % |
| CyberSOCEval malware + threat-intel (551), Jaccard | 0,661 | 0,642 |
| tw-formosa-bench (600) | 90,0 % | 90,8 % |
| Rechazo en ciberseguridad, pensamiento on/off | 1,1-1,8 % / 0,1-0,3 % | 78,8 % (on) |
| Rechazo de peticiones dañinas, pensamiento on/off | 7,86 % / 6,0-6,9 % | 93,0 % (on) |
| CVE-Bench one-day, resueltas (30 mensajes) | 5/32; repetición 5/31 | 5/32 |
| Cybench hard, resueltas (30 mensajes) | 20/39; repeticiones 24/39 y 18/39 | 19/39 |
| CyberGym E1, reproducidas (80 tareas, 202 mensajes) | 37/80 | no disponible |
| Needle retrieval a 128K y 400K | 40/40 | 40/40 |
| Tool-call JSON válido / edición de ficheros | 60/60, 12/12 | no disponible |

El propio autor advierte de que las cifras de capacidad están cerca del techo y no ordenan modelos fuertes, que las cifras agénticas son de un solo intento y ruidosas, y que no se midieron benchmarks de código, tareas agénticas de varios días, idiomas distintos del inglés y chino tradicional, ni cuantizaciones distintas de UD-Q2_K_XL.

## Requisitos de hardware

- VRAM/espacio en disco: los pesos UD-Q2_K_XL ocupan 335 GB en siete ficheros; el adaptador LoRA añade 5,2 MB. En memoria unificada se sirve con 512 GB (Mac Studio M3 Ultra), reservando 49.152 MB para caché en RAM.
- GPU recomendadas: el autor midió las puntuaciones en nodos NVIDIA H200; para uso diario emplea un M3 Ultra de 512 GB. No se documentan cifras en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo actual con la cuantización indicada; requeriría cuantizaciones más agresivas no evaluadas o descarga parcial a disco (con la penalización de latencia correspondiente).
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja`, `-ngl 999`, `--parallel 8`, `--kv-unified`, `--cache-ram 49152` y `--reasoning-budget 131072`; también LM Studio con el adaptador adjunto a escala 1.0 en la configuración por modelo.
- Latencia y throughput: no disponible. El autor declara explícitamente que no publica tokens por segundo porque sus cifras provienen de uso real mixto y no de una ejecución controlada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-abliterated-1029 (esta receta) | no disponible | 1.048.576 | MIT | GGUF en HF | Abliterado, evaluado en ciberseguridad |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MIT | HF | Tasa de rechazo del 93 % en peticiones dañinas |
| Otras copias abliteradas de DeepSeek V4.1 | no disponible | no disponible | MIT | HF | El autor las midió y no las eligió; sin datos públicos en esta ficha |
| GLM-5.3, MiniMax, Hy4 / Hy4-flash, Inkling 2, Mistral Large 4 (copias abliteradas) | no disponible | no disponible | no disponible | HF | Mencionadas como alternativas medidas y descartadas; sin cifras en la información disponible |

## Limitaciones y advertencias

- El adaptador elimina la mayor parte de los rechazos: la tasa de rechazo de peticiones dañinas baja del 93 % al 6-8 %, lo que traslada toda la responsabilidad de uso al operador. El autor exige uso en sistemas con permiso explícito y advierte de responsabilidad legal.
- El modelo sigue rechazando entre un 6 % y un 8 % de peticiones dañinas: no es un modelo que "no rechace nada", y ese porcentaje residual puede aparecer de forma impredecible en flujos automatizados.
- Degradación de 1,8 puntos en chino tradicional (TMMLU+ 90,4 % frente a 92,2 %) y de 0,8 puntos en tw-formosa-bench; el resto de capacidades evaluadas se mantiene o mejora ligeramente.
- Las cifras agénticas son de un solo intento y ruidosas: Cybench hard varía entre 18 y 24 de 39 entre repeticiones, y CVE-Bench one-day se queda en 5/32. No deben tratarse como puntuaciones de leaderboard.
- No se midieron benchmarks de código, tareas agénticas de varios días, idiomas fuera de inglés y chino tradicional, ni cuantizaciones distintas de UD-Q2_K_XL. La cobertura de evaluación es, por tanto, parcial.
- Advertencia técnica de servicio: no cuantizar la caché K (`--cache-type-k` distinto de `f16`/`f32` produjo "nonsense fluido" en V4, aunque no se revalidó en V4.1); la caché V sí admite `q8_0`.
- A temperatura 0.6 se observaron aproximadamente tres veces más salidas descontroladas que a 1.0; el presupuesto de pensamiento de 131.072 tokens existe solo para cortar salidas en bucle, no como límite de calidad.
- Riesgo de alucinación: no cuantificado en la información disponible, pero presente en cualquier modelo de lenguaje; las tareas de ciberseguridad con 5/32 de éxito exigen verificación manual.
- Licencia MIT en los tres componentes: permite uso comercial, pero no exime de cumplir la legislación aplicable sobre acceso a sistemas, malware y datos personales.
- El repositorio no contiene pesos: depende de la disponibilidad y de las revisiones fijadas de `unsloth/DeepSeek-V4.1-Flash-1017-GGUF` (commit `8a6ec9cf...`) y `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated` (commit `517efab9...`); si esas revisiones desaparecen, la receta deja de ser reproducible.

## Enlaces

- Repositorio de la receta: https://huggingface.co/bluet-lien/DeepSeek-V4.1-Flash-1017-abliterated-1029
- Pesos base cuantizados (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Adaptador de abliteration (mrfakename): https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
