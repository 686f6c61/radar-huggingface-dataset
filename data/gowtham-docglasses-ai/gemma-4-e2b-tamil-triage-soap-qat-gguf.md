# Gowtham-Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf

## Resumen

Gemma-4-E2B Tamil Triage SOAP es un checkpoint de investigación construido sobre Google Gemma-4-E2B-it, la variante de 2.000 millones de parámetros efectivos de la familia Gemma 4 entrenada con quantización consciente (QAT). El autor, Gowtham-Docglasses-AI, lo ha ajustado con LoRA y DPO para cuatro tareas concretas de triaje clínico en tamil y tanglish (tamil romanizado): formular la siguiente pregunta de triaje con su intención etiquetada, mantener el estado del diálogo en JSON, elegir una disposición clínica y redactar una nota SOAP fundamentada en hechos declarados.

El modelo no es un modelo médico: es un adaptador de bajo rango (rank 32) distribuido en tres formatos (LoRA f16 para llama.cpp, adaptador PEFT y el GGUF base Q4_0 con el que se entrenó). Su relevancia está en el nicho: cubre una lengua con muy poca cobertura clínica y lo hace con latencias bajas en hardware modesto (unos 0,5 s por pregunta de triaje y 1,6 s por nota SOAP en una NVIDIA L4).

Con 4.628.569.635 parámetros totales en safetensors (la cifra incluye embeddings y cabezas del modelo base), el checkpoint se apoya en la ventana de contexto de Gemma 4 y en el modo de pensamiento desactivable del modelo base. La licencia es Gemma, con las restricciones de uso que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B), ajuste mediante LoRA + DPO sobre el modelo base QAT |
| Parametros totales | 4.628.569.635 (safetensors del repo); el modelo base es Gemma-4-E2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q4_0 con embeddings Q6_K (GGUF base); adaptador LoRA en f16; adaptador PEFT para bfloat16 |
| Idiomas soportados | tamil (ta), tanglish (tamil romanizado), ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp), safetensors (PEFT), LoRA GGUF f16 |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, la versión de Gemma 4 con quantización consciente durante el entrenamiento, pensada para ser cuantizada a 4 bits sin pérdida apreciable. Sobre esa base se aplica un adaptador LoRA de rango 32 en precisión f16, entrenado en tres etapas que la model card documenta: SFT, DPO y GRPO. El checkpoint publicado es el de DPO, elegido no por su puntuación media (prácticamente idéntica a GRPO, 0,79/0,75 frente a 0,79/0,74 en visto/no visto) sino porque GRPO derivaba más casos de bandera roja e información insuficiente hacia disposiciones de menor urgencia, un fallo crítico en triaje. DPO fue el que menos casos de este tipo perdió.

Los datos de entrenamiento son sintéticos o evaluados por un modelo (Gemini), sin revisión clínica humana. La evaluación se hizo sobre dos conjuntos retenidos: 123 diálogos con motivos de consulta vistos en entrenamiento y 131 con motivos nunca vistos, unos 1.600 registros puntuados por tarea y decodificación voraz. Las tareas cubiertas son cuatro: siguiente pregunta de triaje con intención (`onset`, `severity`, `red_flag_screen`, etc.), estado acumulado del diálogo en JSON, disposición clínica (`clarify_redirect`, `home_care`, `schedule_visit`, `same_day_visit`, `emergency_now`) y nota SOAP con secciones S/O/A/P. El prompt de sistema exige una pregunta corta por turno, sin diagnosticar ni prescribir, con cribado de banderas rojas y escalado ante la duda.

## Capacidades

- Generación de texto conversacional multi-turno en tamil, tanglish e inglés.
- Formulación de la siguiente pregunta de triaje clínico con etiqueta de intención en JSON.
- Seguimiento del estado del diálogo: síntomas presentes y ausentes, banderas rojas acumuladas.
- Clasificación de disposición clínica en cinco categorías con lista de banderas rojas confirmadas y mensaje al paciente.
- Redacción de notas SOAP (S:/O:/A:/P:) fundamentadas, marcando "not stated" cuando el dato no se ha declarado.
- Modo de pensamiento desactivable mediante `enable_thinking` en la plantilla de chat.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de agente multi-paso: no documentadas; el flujo es de una tarea por llamada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.
- Despliegue compatible con endpoints (tag `endpoints_compatible`) y con la API de chat de llama.cpp.

## Casos de uso

- Cribado inicial en tamil para telemedicina rural: el modelo recibe una conversación en tanglish y devuelve la siguiente pregunta con su intención, permitiendo construir un árbol de triaje guiado sin personal clínico en cada turno.
- Generación de notas SOAP a partir de transcripciones de consulta: con 1,6 s por nota en una L4, se puede procesar un volumen alto de consultas y dejar la nota lista para revisión médica, marcando como "not stated" todo lo no declarado.
- Clasificación de urgencia en un bot de admisión: la salida de disposición con banderas rojas permite enrutar casos a `emergency_now` frente a `home_care`, con la cautela de que es un prototipo de investigación.
- Investigación en NLP clínico de bajos recursos: sirve como línea base reproducible para tamil y tanglish con métricas por tarea y conjuntos vistos/no vistos publicados.
- Evaluación de estrategias de alineación: el informe compara SFT, DPO y GRPO sobre las mismas tareas, útil para estudiar cómo afecta cada método a la seguridad en dominios de riesgo.
- Despliegue en hardware de gama baja: el GGUF Q4_0 de 3,35 GB más el LoRA de 97 MB cabe en GPUs de consumo y en CPU, lo que facilita pruebas en entornos con presupuesto limitado.
- Prototipado de asistentes bilingües tamil-inglés: el modelo alterna script tamil y romanización según el registro del paciente.

## Benchmarks y rendimiento

Resultados de la model card sobre conjuntos retenidos, formato visto / no visto. La puntuación global es la media de las cuatro tareas.

| Metrica | Base (QAT) | SFT | DPO (publicado) | GRPO |
|---|---|---|---|---|
| Puntuación global de tarea | 0,34 / 0,34 | 0,77 / 0,69 | 0,79 / 0,75 | 0,79 / 0,74 |
| Disposición, coincidencia exacta | 25% / 40% | 76% / 61% | 66% / 48% | 69% / 64% |
| Intención de siguiente pregunta | 0% / 0% | 61% / 61% | 60% / 58% | 63% / 64% |
| SOAP con las cuatro secciones | 0% / 0% | 91% / 96% | 100% / 100% | 100% / 100% |
| Calidad de nota SOAP | 0,26 / 0,24 | 0,84 / 0,77 | 0,86 / 0,80 | 0,86 / 0,79 |
| Calidad de siguiente pregunta | 0,70 / 0,69 | 0,90 / 0,88 | 0,92 / 0,91 | 0,94 / 0,93 |
| Estado del diálogo | 0,40 / 0,44 | 0,67 / 0,53 | 0,65 / 0,55 | 0,67 / 0,54 |

Latencia declarada: aproximadamente 0,5 s por pregunta de triaje y 1,6 s por nota SOAP en una NVIDIA L4; en CPU sola, unas 10 veces más lento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_0 pesa 3,35 GB y el LoRA 97 MB; con overhead de contexto, unos 4-5 GB en GPU.
- GPU recomendadas: NVIDIA L4 (referencia de latencia del autor), A100 y H100 para mayor throughput; RTX 4090 y RTX 3090 sobradas para el modelo cuantizado.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (RTX 3060, RTX 4060, etc.); también funciona en CPU con latencia aproximada 10 veces mayor.
- Despliegue: llama.cpp (`llama-server` con `--lora` y `--jinja`) es la vía recomendada; alternativamente transformers + PEFT con el adaptador en bfloat16 sobre el modelo base sin cuantizar.
- Throughput: no disponible; solo se publican latencias por tarea en una L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B Tamil Triage SOAP (este) | 4.628.569.635 en safetensors | no disponible | Triaje clínico tamil/tanglish con LoRA + DPO | gemma | Hugging Face, GGUF + PEFT |
| Gemma-4-E2B-it QAT (base) | familia E2B | no disponible | Asistente general | gemma | Hugging Face |
| Alternativas de triaje clínico en lenguas indias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de triaje en tamil en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico y no debe usarse para atención a pacientes; el propio autor lo restringe a investigación.
- Todos los datos de entrenamiento y evaluación son sintéticos o juzgados por un modelo (Gemini); ningún clínico ha revisado las reglas de triaje ni las salidas.
- Las puntuaciones publicadas son recompensas automáticas de tarea sobre diálogos sintéticos, no precisión clínica.
- La coincidencia exacta de disposición cae del 76%/61% (SFT) al 66%/48% (DPO) en visto/no visto: el checkpoint publicado prioriza seguridad frente a acierto de categoría, pero el rendimiento en motivos no vistos es bajo.
- Riesgo de alucinación en las notas SOAP: aunque el prompt exige "not stated", no hay garantía de que no se introduzcan hechos no declarados.
- Cobertura lingüística limitada a tamil, tanglish e inglés; el rendimiento fuera de estos registros no está evaluado.
- Licencia Gemma: revisar las restricciones de uso comercial y las cláusulas de uso aceptable antes de cualquier despliegue.
- El ejemplo de despliegue fija el contexto en 4096 tokens; no se documenta la ventana máxima real del modelo base.
- El adaptador PEFT requiere el modelo base sin cuantizar en bfloat16, lo que eleva mucho los requisitos de memoria frente al GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gowtham-Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Informe de entrenamiento completo (PDF en el repo): Tamil_Triage_SOAP_Training_Report.pdf
- Figuras de evaluación: figures/hero_overall.png, figures/tasks_seen.png, figures/tasks_unseen.png
