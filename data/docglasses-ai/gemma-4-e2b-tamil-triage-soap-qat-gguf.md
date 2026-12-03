# Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf

## Resumen

El modelo `Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf` es un checkpoint de investigación derivado de Google Gemma-4-E2B-it (entrenado con quantización QAT) y ajustado mediante LoRA y DPO para realizar triaje clínico en tamil y tanglish (tamil romanizado). Lo desarrolla Docglasses-AI y resuelve un problema muy concreto: la atención sanitaria en tamil, donde la mayoría de los asistentes clínicos no cubren ni el alfabeto tamil ni las variantes romanizadas que usan los pacientes en mensajería. El modelo pregunta el siguiente dato de triaje, mantiene el estado del diálogo en JSON, elige una disposición clínica y redacta notas SOAP fundamentadas.

Técnicamente es un transformer decoder-only de la familia Gemma 4 con 4.628.569.635 parámetros totales, ajustado sobre la versión cuantizada a 4 bits del modelo base. Se distribuye en dos formatos: un GGUF Q4_0 de 3,35 GB con embeddings Q6_K para llama.cpp y un adaptador LoRA en f16 (rank 32) para `transformers` + `peft`. La ventana de contexto operativa documentada es de 4096 tokens.

Su relevancia ahora es doble: por un lado, demuestra un pipeline completo de ajuste clínico sobre un modelo pequeño QAT con despliegue en llama.cpp a ~0,5 s por pregunta de triaje en una NVIDIA L4; por otro, es explícito sobre sus límites: no es un dispositivo médico, los datos son sintéticos y ninguna persona con formación clínica ha revisado las reglas de triaje ni las salidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), ajuste LoRA sobre base QAT |
| Parámetros totales | 4.628.569.635 |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens (valor usado en el despliegue documentado) |
| Tipos de cuantización | Q4_0 (GGUF, con embeddings Q6_K); adaptador LoRA en f16; base no cuantizada en safetensors para PEFT |
| Idiomas soportados | tamil (ta), inglés (en); incluye tanglish (tamil romanizado) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp), safetensors (adaptador PEFT), LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, la variante del modelo base entrenada con quantización consciente (QAT) para operar de forma nativa a 4 bits. Sobre esa base se aplica un adaptador LoRA de rank 32 en f16, entrenado en tres etapas: SFT, DPO y, como referencia comparativa, GRPO. El checkpoint publicado es el de DPO porque, según el autor, GRPO igualaba la puntuación media pero erraba más en casos con banderas rojas o información insuficiente, enviándolos a disposiciones de menor urgencia; DPO fue el que menos falló en ese aspecto crítico.

Los datos de entrenamiento y evaluación son sintéticos o juzgados por un modelo (Gemini), sin revisión clínica humana. La evaluación se hace sobre dos conjuntos: 123 diálogos de molestias vistas en entrenamiento y 131 de molestias no vistas, con unas 1600 filas de tarea puntuadas por conjunto y decodificación greedy. El ajuste cubre cuatro tareas con prompts específicos: siguiente pregunta de triaje con etiqueta de intención, estado acumulado del diálogo en JSON, elección de disposición con banderas rojas y nota SOAP. El despliegue recomendado es llama.cpp con `--jinja`, `-c 4096`, `-ngl 99` y el adaptador LoRA cargado, con thinking desactivado y temperatura 0.

## Capacidades

- Generación del siguiente turno de triaje: una pregunta corta en escritura tamil o tanglish, etiquetada con su intención (`onset`, `severity`, `red_flag_screen`, etc.).
- Seguimiento del estado del diálogo en JSON: síntomas presentes y ausentes, y banderas rojas acumuladas.
- Elección de disposición clínica entre cinco clases: `clarify_redirect`, `home_care`, `schedule_visit`, `same_day_visit`, `emergency_now`.
- Redacción de notas SOAP (S/O/A/P) fundamentadas, usando solo hechos declarados y marcando "not stated" cuando falta información.
- Comprensión de entradas en tamil, tanglish y inglés dentro de la misma conversación.
- Salida estructurada en JSON para las tareas de estado y disposición.
- Modo thinking disponible en el modelo base, desactivado explícitamente en el uso recomendado.
- No se documenta soporte de tool calling, visión ni audio en esta ficha.

## Casos de uso

- Triaje previo a consulta en atención primaria: el modelo gestiona la conversación de intake en tamil o tanglish, pregunta un dato cada vez y etiqueta la intención, lo que permite enrutar al paciente según urgencia antes de que intervenga personal sanitario.
- Generación automática de notas SOAP tras una consulta: a partir de la transcripción o del diálogo escrito, produce una nota con las cuatro secciones y marca explícitamente los campos no declarados, reduciendo el tiempo de documentación del clínico.
- Investigación en NLP clínico de bajos recursos: sirve como checkpoint de referencia para estudiar ajuste con DPO sobre modelos QAT de 4 bits en idiomas con poca cobertura, con prompts y métricas reproducibles.
- Sistemas de mensajería sanitaria en tamil: el modelo distingue tanglish de tamil formal y responde en el registro del paciente, algo que los asistentes genéricos no hacen de forma fiable.
- Detección y escalado de banderas rojas: la tarea de disposición incluye la lista de banderas rojas confirmadas, lo que permite construir un flujo de fail-safe que derive a `emergency_now` cuando corresponda.
- Evaluación de pipelines de cuantización: al publicar base Q4_0, LoRA f16 y adaptador PEFT por separado, permite medir la degradación entre el adaptador en f16 y su versión cuantizada en un caso clínico realista.
- Prototipado de asistentes multilingües de bajo coste: con ~0,5 s por pregunta en una L4 y despliegue en llama.cpp, encaja en entornos con presupuesto de GPU limitado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre dos conjuntos de test (vistos / no vistos), decodificación greedy. Las puntuaciones son recompensas automáticas de tarea sobre diálogos sintéticos, no precisión clínica.

| Métrica | Base (QAT, sin ajuste) | SFT | DPO (publicado) | GRPO |
|---|---|---|---|---|
| Puntuación global de tarea (media de cuatro tareas) | 0,34 / 0,34 | 0,77 / 0,69 | 0,79 / 0,75 | 0,79 / 0,74 |
| Coincidencia exacta de disposición | 25% / 40% | 76% / 61% | 66% / 48% | 69% / 64% |
| Coincidencia de intención de siguiente pregunta | 0% / 0% | 61% / 61% | 60% / 58% | 63% / 64% |
| Nota SOAP con las cuatro secciones (S/O/A/P) | 0% / 0% | 91% / 96% | 100% / 100% | 100% / 100% |
| Calidad de nota SOAP | 0,26 / 0,24 | 0,84 / 0,77 | 0,86 / 0,80 | 0,86 / 0,79 |
| Calidad de siguiente pregunta | 0,70 / 0,69 | 0,90 / 0,88 | 0,92 / 0,91 | 0,94 / 0,93 |
| Puntuación de estado del diálogo | 0,40 / 0,44 | 0,67 / 0,53 | 0,65 / 0,55 | 0,67 / 0,54 |

Latencia documentada: aproximadamente 0,5 s por pregunta de triaje y 1,6 s por nota SOAP en una NVIDIA L4; en CPU solo, unas 10 veces más lento.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_0 ocupa 3,35 GB en disco; con overhead de contexto y caché KV a 4096 tokens, el consumo real ronda los 4-5 GB.
- GPU recomendadas: NVIDIA L4 (referencia del autor, ~0,5 s por pregunta), A100 y H100 para mayor throughput; RTX 4090 y RTX 3090 son suficientes para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (RTX 3060 6 GB en adelante); en CPU funciona pero unas 10 veces más lento.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` y `--jinja`), y `transformers` + `peft` sobre la base no cuantizada en bfloat16.
- Latencia y throughput: ~0,5 s por pregunta de triaje y ~1,6 s por nota SOAP en L4 con decodificación greedy; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Gemma-4-E2B + LoRA DPO) | 4,63 B | 4096 tokens (despliegue documentado) | Triaje y notas SOAP en tamil/tanglish | gemma | GGUF + PEFT en Hugging Face |
| google/gemma-4-E2B-it-qat-q4_0-unquantized (base) | 4,63 B | no disponible en la información | Asistente general multilingüe | gemma | safetensors en Hugging Face |
| Alternativas de triaje clínico en tamil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación se limita a la base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que no debe usarse para atención a pacientes.
- Todos los datos de entrenamiento y evaluación son sintéticos o juzgados por un modelo (Gemini); ningún clínico ha revisado las reglas de triaje ni las salidas.
- Las puntuaciones publicadas son recompensas automáticas sobre diálogos sintéticos, no precisión clínica; no deben interpretarse como validez diagnóstica.
- La coincidencia exacta de disposición en DPO cae al 48% en molestias no vistas, frente al 66% en vistas: la generalización a cuadros nuevos es limitada.
- Riesgo de alucinación en las notas SOAP: aunque el prompt exige "not stated" para hechos no declarados, no hay garantía de que el modelo no introduzca información.
- Cobertura lingüística restringida a tamil, tanglish e inglés; no se documenta comportamiento en otras lenguas.
- Contexto operativo de 4096 tokens; conversaciones de triaje largas pueden truncarse.
- Licencia Gemma: conviene revisar los términos de uso comercial antes de cualquier despliegue, aunque el modelo sea solo de investigación.
- El checkpoint publicado es DPO, no GRPO, por criterios de seguridad en banderas rojas; usar otras variantes no publicadas cambia el perfil de fallo.
- Descargas y likes en Hugging Face son cero en el momento de la consulta: no hay validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Informe de entrenamiento completo (PDF incluido en el repo): `Tamil_Triage_SOAP_Training_Report.pdf`
- Gráficas de resultados incluidas en el repo: `figures/hero_overall.png`, `figures/tasks_seen.png`, `figures/tasks_unseen.png`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs o demos.
