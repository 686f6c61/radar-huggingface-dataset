# enscanipek/ANKA-Qwen2.5-0.5B-Guard-M10

## Resumen

ANKA-Qwen2.5-0.5B-Guard-M10 es un modelo de lenguaje de 494.032.768 parámetros derivado de Qwen2.5-0.5B, publicado por el usuario enscanipek dentro de una línea de investigación sobre colapso de modelos (*model collapse*) en entrenamiento recursivo con datos sintéticos. El modelo es el punto final (generación 10) de la rama "Guard" de un experimento que compara dos protocolos de entrenamiento recursivo sobre texto turco de Wiki-40B: uno con profesor congelado y tasa de aprendizaje reducida (Guard) frente a un control de entropía cruzada (Collapse).

El modelo está especializado en continuación de texto en turco y no es un modelo conversacional ni está alineado para instrucciones, pese a incluir una plantilla de chat en el paquete. Su relevancia es metodológica: documenta de forma reproducible cómo el ajuste fino recursivo sobre continuaciones sintéticas degrada la perplejidad de validación (de 8,39 en la referencia M0 a 12,50 en Guard M10 y 92,41 en Collapse M10) y aumenta las tasas de repetición severa, y evalúa si una combinación de destilación de conocimiento con profesor congelado mitiga parcialmente ese deterioro.

La ficha se basa únicamente en los metadatos del Hub y en la model card publicada; no hay resultados de benchmarks estándar ni información de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), según el tag `qwen2` y la librería `transformers` |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene pesos en safetensors (2,0 GB) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | enscanipek/ANKA-Qwen2.5-0.5B-M0 (finetune) |
| Pipeline | text-generation |
| Tamaño del repo | 2,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B y se ajusta de forma recursiva a lo largo de diez generaciones sobre continuaciones de texto turco de Wiki-40B. En la rama Guard, cada generación se entrena combinando un profesor congelado (la referencia M0) con una tasa de aprendizaje más baja; a partir de la primera generación, las dos ramas aprenden además de continuaciones sintéticas distintas. El autor advierte explícitamente de que el experimento compara protocolos completos y no permite aislar un efecto causal de la divergencia KL ni establecer retención de conocimiento factual.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. Tampoco se describe ninguna innovación arquitectónica propia: el interés técnico reside en el protocolo de entrenamiento recursivo y en las métricas de evaluación (NLL, perplejidad, Repeat-3, Distinct-3 y tasa de repetición severa) sobre 1.000 prompts emparejados de Wiki-40B turco en validación.

## Capacidades

- Continuación de texto en turco a partir de un prefijo, tarea para la que fue entrenado y evaluado.
- Generación de texto autoregresiva con el tokenizador y la arquitectura Qwen2 estándar de la familia Qwen2.5.
- No es un modelo de chat: la plantilla de chat incluida en el paquete no implica ajuste por instrucciones ni alineación de seguridad.
- No se documentan capacidades de razonamiento guiado, matemáticas, generación de código, visión, audio, tool calling ni uso como agente.
- Capacidad multilingüe limitada al turco según los metadatos (`language: tr`); no hay evidencia de rendimiento en otros idiomas.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación reproducible sobre colapso de modelos: el checkpoint sirve como punto final de la rama Guard para replicar las curvas de perplejidad de validación (8,39 en M0, 11,29 en Guard M3, 12,50 en Guard M10) y compararlas con la rama Collapse.
- Estudio de métricas de degeneración: con 1.000 prompts emparejados y métricas Repeat-3, Distinct-3 y repetición severa, se puede analizar cómo evoluciona la diversidad léxica a lo largo de diez generaciones de entrenamiento sintético.
- Análisis de intervalos de confianza por remuestreo: el autor publica intervalos emparejados (12.000 remuestreos) que permiten reproducir el cálculo de diferencias entre ramas, como la diferencia de −2,60 puntos porcentuales en repetición severa.
- Docencia y divulgación sobre destilación recursiva: el modelo ilustra de forma concreta el compromiso entre perplejidad y repetición, con ejemplos cualitativos de prompts reales en turco.
- Evaluación de protocolos de mitigación: sirve como línea base para probar variantes de congelación de profesor, tasas de aprendizaje o mezclas de datos reales frente a sintéticos.
- Comparación de checkpoints intermedios: junto con M0, Collapse M3, Guard M3 y Collapse M10, permite estudiar la divergencia entre ramas generación a generación, incluido el análisis de M3 y M4 seleccionados a posteriori.
- No se recomienda su uso en producción para generación de texto en turco: las tasas de repetición severa (64,5 % en Guard M10) lo desaconsejan fuera de contextos de investigación.

## Benchmarks y rendimiento

Los datos disponibles son métricas de validación sobre Wiki-40B turco (1.000 prompts emparejados), no benchmarks estándar como MMLU o HumanEval.

| Checkpoint | NLL | PPL | Repeat-3 | Distinct-3 | Repetición severa |
|---|---:|---:|---:|---:|---:|
| Reference M0 | 2,1270 | 8,3897 | 6,47 % | 96,07 % | 2,8 % |
| Collapse M3 | 3,3247 | 27,7901 | 51,94 % | 63,58 % | 61,3 % |
| Guard M3 | 2,4237 | 11,2880 | 43,54 % | 72,49 % | 48,2 % |
| Collapse M10 | 4,5263 | 92,4139 | 59,57 % | 50,13 % | 67,1 % |
| Guard M10 | 2,5256 | 12,4988 | 55,42 % | 56,57 % | 64,5 % |

Diferencias Guard M10 menos Collapse M10 en puntos porcentuales: Repeat-3 −4,15; Distinct-3 +6,44; repetición severa −2,60 con intervalo emparejado al 95 % de −6,00 a +0,70 (incluye cero). El autor señala que un único seed de entrenamiento no cuantifica la variación entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 494 millones de parámetros, en fp16 los pesos ocupan aproximadamente 1 GB y en cuantización de 8 bits unos 0,5 GB, más la caché KV; estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en cualquier GPU de consumo con al menos 2-4 GB de VRAM en fp16, aunque no hay recomendaciones del autor.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no hay validación publicada.
- Opciones de despliegue: la model card indica `transformers` y el Hub lo marca como compatible con text-generation-inference y endpoints. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.
- Nota operativa: el Atlas de investigación del autor muestra salidas archivadas y funciona sin inferencia en vivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ANKA-Qwen2.5-0.5B-Guard-M10 | 494.032.768 | No disponible | No disponible | Investigación sobre colapso, continuación de texto en turco | Hugging Face (0 descargas) |
| ANKA-Qwen2.5-0.5B-Collapse-M10 | 494.032.768 (según modelo base) | No disponible | No disponible | Rama de control del mismo experimento | Hugging Face |
| ANKA-Qwen2.5-0.5B-M0 | 494.032.768 (según modelo base) | No disponible | No disponible | Referencia sin entrenamiento recursivo | Hugging Face |
| Qwen2.5-0.5B (modelo base de la familia) | 494 millones aprox. | No disponible en esta ficha | No disponible en esta ficha | Modelo generalista multilingüe | Hugging Face |

La comparativa se limita a los checkpoints del mismo experimento; no se dispone de datos de benchmarks para comparar con alternativas externas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de chat ni está ajustado por instrucciones; la plantilla de chat incluida no debe interpretarse como alineación.
- Deterioro claro frente a la referencia: la perplejidad sube de 8,39 (M0) a 12,50 (Guard M10) y la repetición severa pasa de 2,8 % a 64,5 %.
- La ventaja de Guard sobre Collapse en repetición severa no es concluyente: el intervalo del 95 % (−6,00 a +0,70) incluye cero.
- El experimento usa un único seed de entrenamiento; no se puede cuantificar la variación entre ejecuciones.
- El protocolo compara ramas completas y no aísla el efecto causal de la divergencia KL ni demuestra retención de conocimiento factual.
- Sesgos conocidos: no documentados; el entrenamiento se limita a Wiki-40B turco, con los sesgos propios de esa fuente.
- Riesgo de alucinación y de bucles repetitivos: documentado cualitativamente con ejemplos de prompts donde Collapse M10 repite "suyun kirlenmesi" hasta el 100 % de Repeat-3.
- Cobertura lingüística restringida al turco; no hay evaluación en otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Sin benchmarks estándar publicados; no hay evidencia de rendimiento en tareas de razonamiento, código o matemáticas.
- Uso previsto exclusivamente de investigación; no se recomienda en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enscanipek/ANKA-Qwen2.5-0.5B-Guard-M10
- Modelo base (Reference M0): https://huggingface.co/enscanipek/ANKA-Qwen2.5-0.5B-M0
- Rama Collapse M10: https://huggingface.co/enscanipek/ANKA-Qwen2.5-0.5B-Collapse-M10
- Collapse M3: https://huggingface.co/enscanipek/ANKA-Qwen2.5-0.5B-Collapse-M3
- Guard M3: https://huggingface.co/enscanipek/ANKA-Qwen2.5-0.5B-Guard-M3
- Colección ANKA Guard (mitigación de colapso): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Research Atlas (Space): https://huggingface.co/spaces/enscanipek/anka-guard
- Código en GitHub: https://github.com/enscanipek/anka-guard
- Paquete en PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Fichero de intervalos emparejados: `intervals.csv` (enlazado desde la model card del repositorio)
