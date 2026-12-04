# BurnyCoder/ntrd-cups-symbols-17

## Resumen

ntrd-cups-symbols-17 es un checkpoint de investigación publicado por BurnyCoder dentro de un estudio sobre *novel tokens reasoning* en modelos de difusión de lenguaje. No se trata de un modelo base entrenado desde cero, sino de un conjunto de adaptadores (filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho) aplicados sobre el modelo dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión enmascarada de Qwen3 de 0,6 mil millones de parámetros.

El objetivo del experimento es medir si la inyección de estos adaptadores mejora la capacidad de razonamiento simbólico del modelo en una tarea concreta: seguir una secuencia de intercambios entre cuatro vasos que contienen bolas de colores y responder qué vaso contiene una bola determinada. El checkpoint se acompaña de un protocolo de evaluación preregistrado con grupos de validación e intervalos de confianza.

La relevancia es metodológica más que de producto: los resultados publicados muestran que el modelo rinde exactamente al nivel del azar (25 % en tareas de cuatro opciones) y que la diferencia frente al modelo donante es de 0,00 puntos porcentuales con un intervalo de confianza de 0,00 a 0,00. Es, por tanto, un artefacto útil para reproducir un experimento de investigación, no un modelo para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión enmascarada (masked diffusion language model) sobre base Qwen3, con adaptadores de atención de rango 8 y filas de tokens selectivas |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el autor indica que requiere un cargador específico de *row-overlay*) |

## Arquitectura y entrenamiento

El modelo base es una variante de difusión enmascarada de Qwen3-0.6B, es decir, un transformer de 0,6 mil millones de parámetros adaptado para generar texto mediante un proceso iterativo de eliminación de máscaras en lugar de decodificación autorregresiva. Sobre esta base, el checkpoint añade dos componentes: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho. El archivo de adaptadores necesita el cargador *row-overlay* propio del estudio, lo que implica que no es directamente compatible con los pipelines estándar de transformers, vLLM o llama.cpp.

El entrenamiento se enmarca en el pipeline de *reinforcement learning* declarado en la model card, aunque no se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La evaluación se realizó sobre conjuntos de test y validación preregistrados (test-cups, test-delayed, test-long, test-open-vocabulary, transfer-gsm y varias particiones de validación), con comparación frente a un modelo donante, una línea base aleatoria y una línea base directa.

## Capacidades

- Generación de texto mediante difusión enmascarada sobre la base Qwen3-0.6B.
- Razonamiento simbólico limitado a la tarea de seguimiento de intercambios entre vasos (cups-symbols), sin evidencia de mejora sobre el azar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del protocolo experimental.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales como *thinking mode*, visión o audio.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar el estudio de *novel tokens reasoning* con el código fijado en el commit 801f3a2 del repositorio del autor, usando el cargador *row-overlay*.
- Estudio de adaptadores de atención de bajo rango: sirve para analizar cómo afectan los adaptadores de rango 8 al comportamiento de un modelo de difusión enmascarada en tareas de razonamiento simbólico.
- Análisis de líneas base en tareas de razonamiento: los resultados al nivel del azar (25 %) son útiles como referencia negativa en comparaciones con otros métodos de inyección de conocimiento.
- Docencia sobre modelos de difusión de lenguaje: el checkpoint ilustra el funcionamiento de la difusión enmascarada y de los protocolos de evaluación preregistrados con intervalos de confianza.
- Auditoría de metodología de evaluación: la model card incluye predicciones crudas y análisis preregistrado, lo que facilita revisar la validez estadística del experimento.
- Investigación sobre transferencia entre tareas: la partición transfer-gsm (6,82 % propio frente a 6,44 % del donante) permite estudiar la transferencia desde tareas simbólicas hacia problemas tipo GSM.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto; "propio" = checkpoint evaluado, "donante" = modelo base de referencia):

| Evaluación | Problemas | Propio % | Donante % | Aleatorio % | Directo % | Diferencia pp | IC 95 % pp |
|---|---:|---:|---:|---:|---:|---:|---|
| test-cups | 4096 | 25,00 | 25,00 | 25,07 | 25,02 | 0,00 | 0,00 a 0,00 |
| test-delayed | 1024 | 25,00 | 25,00 | 25,20 | 25,20 | 0,00 | 0,00 a 0,00 |
| test-long | 1024 | 25,00 | 25,00 | 24,90 | 24,90 | 0,00 | 0,00 a 0,00 |
| test-open-vocabulary | 4096 | 25,00 | 25,00 | 25,00 | 25,02 | 0,00 | 0,00 a 0,00 |
| transfer-gsm | 1319 | 6,82 | 6,44 | 6,22 | 8,34 | 0,38 | -0,23 a 1,06 |
| valid-00000 | 128 | 24,22 | 23,44 | — | — | 0,78 | -3,91 a 6,25 |
| valid-00512 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| valid-01024 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| valid-delayed | 128 | 25,00 | 25,00 | 25,00 | 25,00 | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del modelo base (0,6 mil millones de parámetros), una estimación orientativa en FP16 sería de aproximadamente 1,2 GB de pesos, y en cuantización de 4 bits alrededor de 0,4 GB, aunque el cargador *row-overlay* puede añadir sobrecarga.
- GPU recomendadas: no disponibles; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o superiores, así como en A100 o H100 para experimentos a mayor escala.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base, aunque no está verificado con el cargador específico.
- Opciones de despliegue: el autor indica que debe ejecutarse con el código de investigación fijado (`uv run novel-tokens solve --checkpoint ...`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-symbols-17 | 0,6 B (base) | No disponible | Difusión enmascarada + adaptadores | Apache 2.0 | Hugging Face, requiere cargador propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6 B | No disponible | Difusión enmascarada | No disponible en la información | Hugging Face |
| Qwen3-0.6B (autorregresivo) | 0,6 B | No disponible en la información | Transformer autorregresivo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento al nivel del azar en todas las evaluaciones principales (25 % en tareas de cuatro opciones), lo que indica que el checkpoint no resuelve la tarea propuesta.
- Diferencia de 0,00 puntos porcentuales frente al modelo donante con intervalo de confianza de 0,00 a 0,00 en las evaluaciones principales: no hay evidencia de mejora.
- El modelo requiere un cargador específico (*row-overlay*) y el código de investigación fijado en un commit concreto; no es plug-and-play.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-0.6B hereda los sesgos potenciales de su corpus de entrenamiento, no especificado.
- Riesgo de alucinación: alto en tareas abiertas, dado el tamaño reducido del modelo base y la ausencia de datos de alineación.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su utilidad práctica es de investigación; no se recomienda su despliegue en producción.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos o son de tamaño mínimo; conviene verificar la integridad de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-symbols-17
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/801f3a2884a3ddf3a1f980ac11c8ac691e8d0c89
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-symbols-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
