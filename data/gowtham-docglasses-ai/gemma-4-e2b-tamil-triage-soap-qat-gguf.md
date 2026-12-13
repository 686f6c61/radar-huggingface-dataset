# Gowtham-Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf

## Resumen

Gemma-4-E2B Tamil Triage SOAP es un checkpoint de investigación derivado de Google Gemma-4-E2B-it con entrenamiento consciente de cuantización (QAT), ajustado mediante LoRA y DPO para triaje clínico en tamil y tanglish (tamil romanizado). Lo desarrolla el usuario Gowtham-Docglasses-AI y resuelve un problema muy concreto: estructurar la anamnesis inicial de un paciente que escribe en tamil, identificar banderas rojas y generar notas SOAP fundamentadas exclusivamente en hechos declarados. El modelo base aporta 4.628.569.635 parámetros y el ajuste se distribuye como adaptador LoRA de rango 32 en formato GGUF y PEFT.

La relevancia del checkpoint es doble. Por un lado, demuestra un flujo completo de adaptación de un modelo pequeño a un dominio sanitario de bajos recursos lingüísticos, con cuatro tareas encadenadas (siguiente pregunta de triaje, estado del diálogo en JSON, disposición clínica y nota SOAP). Por otro, cuantifica el compromiso entre SFT, DPO y GRPO sobre datos sintéticos, lo que resulta útil como referencia metodológica para quien aborde proyectos similares.

Conviene subrayar desde el principio que no es un producto sanitario. Todos los datos de entrenamiento y evaluación son sintéticos o juzgados por una IA (Gemini), ningún clínico ha revisado las reglas de triaje ni las salidas, y las métricas publicadas son recompensas automáticas de tarea, no precisión clínica. Su uso previsto es exclusivamente la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-4-E2B-it) con adaptador LoRA de rango 32 |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama.cpp con `-c 4096`) |
| Tipos de cuantizacion | Q4_0 en el modelo base GGUF (con embeddings Q6_K); adaptador LoRA en f16; adaptador PEFT en el repositorio |
| Idiomas soportados | tamil (ta), ingles (en); incluye tanglish (tamil romanizado) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (base cuantizado + LoRA), safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized`, un Gemma-4 de aproximadamente 4.600 millones de parámetros con entrenamiento consciente de cuantización, de modo que los pesos están preparados para funcionar a 4 bits (Q4_0) con pérdida mínima de calidad. Sobre esa base se aplica un ajuste LoRA de rango 32 que se distribuye de dos formas: como adaptador GGUF f16 de 97 MB para llama.cpp y como adaptador PEFT de 193 MB para `transformers` + `peft`. El repositorio incluye además el GGUF base Q4_0 de 3,35 GB con embeddings en Q6_K, que es el formato exacto para el que se entrenaron los pesos QAT.

El entrenamiento sigue tres etapas documentadas en el informe técnico de ocho páginas: SFT, DPO y GRPO. La versión publicada es la de DPO porque, aunque GRPO obtiene puntuaciones medias ligeramente superiores en coincidencia exacta de disposición, falla más en casos con banderas rojas y con poca información, enviándolos a disposiciones de menor urgencia de la necesaria. DPO es el checkpoint con menos fallos de este tipo, criterio crítico en un contexto de triaje. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, más allá de que es sintético y evaluado por IA.

## Capacidades

- Generación de la siguiente pregunta de triaje en tamil o tanglish, etiquetando su intención (`onset`, `severity`, `red_flag_screen`, entre otras).
- Seguimiento del estado del diálogo en JSON: síntomas presentes y ausentes, y banderas rojas confirmadas.
- Selección de disposición clínica entre cinco clases: `clarify_redirect`, `home_care`, `schedule_visit`, `same_day_visit` y `emergency_now`.
- Redacción de notas SOAP (S:/O:/A:/P:) fundamentadas, escribiendo "not stated" cuando un dato no se ha declarado.
- Procesamiento de conversaciones en tamil, tanglish e inglés.
- Modo de razonamiento desactivable mediante `enable_thinking` en la plantilla de chat; se recomienda desactivado con temperatura 0.
- Integración con llama.cpp mediante `llama-server` con soporte de plantilla Jinja y adaptadores LoRA.
- No se documenta soporte de tool calling ni de visión en la información disponible.

## Casos de uso

- **Investigación en triaje clínico multilingüe**: el modelo sirve como banco de pruebas para estudiar cómo un LLM pequeño estructura la anamnesis en tamil y detecta banderas rojas, sin exponer a pacientes reales.
- **Generación automática de notas SOAP en estudios retrospectivos**: a partir de transcripciones sintéticas o anonimizadas, produce notas con las cuatro secciones y marca explícitamente lo no declarado, lo que facilita la evaluación de calidad documental.
- **Prototipado de asistentes de intake para poblaciones tamilófonas**: permite construir una demo de conversación multi-turno con estado JSON y disposición, útil para validar UX antes de invertir en anotación clínica real.
- **Evaluación comparativa de métodos de alineación**: al publicar resultados de SFT, DPO y GRPO sobre las mismas tareas, sirve para reproducir y comparar estrategias de preference optimization en dominios de nicho.
- **Despliegue en hardware modesto para investigación**: con 3,35 GB en Q4_0 más un LoRA de 97 MB, cabe en una GPU de consumo y permite experimentar con latencias de aproximadamente 0,5 s por pregunta en una L4.
- **Generación de datos sintéticos de conversaciones clínicas en tamil**: el modelo puede producir diálogos etiquetados con intención y disposición para aumentar corpus de entrenamiento de otros sistemas.
- **Auditoría de sesgos y fallos de seguridad en LLM sanitarios**: sus métricas de banderas rojas omitidas por etapa permiten estudiar modos de fallo en modelos pequeños antes de un despliegue real.

## Benchmarks y rendimiento

Evaluación sobre dos conjuntos de test retenidos: 123 diálogos con motivos vistos en entrenamiento y 131 con motivos no vistos, unas 1.600 filas puntuadas por conjunto, decodificación greedy. Cada celda muestra visto / no visto.

| Metrica | Base (QAT) | SFT | DPO (publicado) | GRPO |
|---|---|---|---|---|
| Puntuación global de tarea (media de cuatro tareas) | 0,34 / 0,34 | 0,77 / 0,69 | 0,79 / 0,75 | 0,79 / 0,74 |
| Coincidencia exacta de disposición | 25% / 40% | 76% / 61% | 66% / 48% | 69% / 64% |
| Coincidencia de intención de siguiente pregunta | 0% / 0% | 61% / 61% | 60% / 58% | 63% / 64% |
| Nota SOAP con las cuatro secciones (S/O/A/P) | 0% / 0% | 91% / 96% | 100% / 100% | 100% / 100% |
| Calidad de nota SOAP | 0,26 / 0,24 | 0,84 / 0,77 | 0,86 / 0,80 | 0,86 / 0,79 |
| Calidad de siguiente pregunta | 0,70 / 0,69 | 0,90 / 0,88 | 0,92 / 0,91 | 0,94 / 0,93 |
| Puntuación de estado del diálogo | 0,40 / 0,44 | 0,67 / 0,53 | 0,65 / 0,55 | 0,67 / 0,54 |

Latencia declarada por el autor: aproximadamente 0,5 s por pregunta de triaje y 1,6 s por nota SOAP en una NVIDIA L4; en CPU únicamente, unas 10 veces más lento. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 3,5-4 GB para el GGUF Q4_0 con el LoRA f16 cargado; el adaptador PEFT en bfloat16 sobre la base sin cuantizar requiere del orden de 9-10 GB.
- GPU recomendadas: NVIDIA L4 (referencia del autor), A10, A100 o H100 para mayor throughput; RTX 4090 y RTX 3090 sobran para el GGUF cuantizado.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 2060 SUPER y superiores) usando llama.cpp con Q4_0.
- Opciones de despliegue: `llama-server` de llama.cpp con `--lora` y `--jinja` (recomendado por el autor), `transformers` + `peft` sobre la base QAT sin cuantizar. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: aproximadamente 0,5 s por pregunta de triaje y 1,6 s por nota SOAP en L4; unas 10 veces más lento en CPU. No se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B Tamil Triage SOAP (este) | 4.628.569.635 | 4096 (recomendado) | LoRA + DPO sobre Gemma-4-E2B QAT, dominio clínico tamil | Gemma | Hugging Face, GGUF + PEFT |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | no disponible en la información | no disponible | Modelo base generalista con QAT | Gemma | Hugging Face |
| Modelos clínicos en tamil de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **No es un producto sanitario**: el propio autor advierte explícitamente que no debe usarse para atención a pacientes.
- **Datos sintéticos y evaluación por IA**: el entrenamiento y la evaluación emplean datos sintéticos o juzgados por Gemini; ningún clínico ha revisado las reglas de triaje ni las salidas.
- **Métricas no clínicas**: las puntuaciones publicadas son recompensas automáticas de tarea sobre diálogos sintéticos, no precisión diagnóstica.
- **Riesgo de alucinación**: aunque la tarea SOAP exige escribir "not stated" para datos ausentes, el modelo puede introducir hechos no declarados en conversaciones reales.
- **Falsos negativos en banderas rojas**: el propio autor documenta que GRPO omitió más casos de bandera roja y de información pobre; el checkpoint DPO publicado reduce pero no elimina este riesgo.
- **Cobertura limitada**: solo tamil, tanglish e inglés; el rendimiento cae de forma notable en motivos no vistos (coincidencia de disposición del 48% frente al 66% en vistos).
- **Licencia Gemma**: el uso comercial está sujeto a los términos de uso de Google, que imponen restricciones y obligaciones de atribución.
- **Contexto corto**: la configuración recomendada es de 4096 tokens, insuficiente para historiales clínicos extensos.
- **Sin soporte documentado de tool calling ni visión**, lo que limita su integración en pipelines que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gowtham-Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Informe técnico incluido en el repositorio: `Tamil_Triage_SOAP_Training_Report.pdf`
- Gráficas de evaluación incluidas en el repositorio: `figures/hero_overall.png`, `figures/tasks_seen.png`, `figures/tasks_unseen.png`
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- PEFT (librería del adaptador): https://github.com/huggingface/peft
