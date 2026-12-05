# CSC2626/cvc

## Resumen

CSC2626/cvc es un repositorio de checkpoints de investigación para modelos CVC (CountVonCount) de la "recipe-v2", un experimento de arquitectura que combina un núcleo de predicción de siguiente token (NTP) con una memoria de evolución de estado de 33 ranuras. El autor es el usuario CSC2626, que lo publica como material reproducible de un proyecto de investigación sobre memoria en modelos de lenguaje aplicados a tareas de conteo y manipulación de objetos. No es un modelo conversacional de propósito general, sino un conjunto de pesos entrenados para tareas específicas de razonamiento sobre estados.

El repositorio contiene 12 checkpoints de mejor validación (dos semillas por cada una de seis tareas: button, bowl, pepper, stack, sort y cleanup), además de un archivo de checkpoints de la primera ola (pre-recipe-v2) y 12 modelos de ablación de componentes de memoria. Las tareas de conteo usan datos `cvc_v3` con lag 25, mientras que las de apilamiento, ordenación y limpieza usan datos `cvc_v2` con lag 15. Cada checkpoint almacena en su campo `extra` el lag, la memoria, el dropout y la mejor época, y `ntp.rollout` los lee automáticamente.

El interés del repositorio es fundamentalmente de investigación: documenta una receta de entrenamiento con dropout de contexto e historial de 0,15, recorte de gradiente y checkpointing por mejor validación, y ofrece ablaciones de los tres grupos de ranuras de memoria (states, deltas, history). No se publican especificaciones de tamaño, contexto, licencia ni idiomas, por lo que su uso en producción queda fuera de alcance sin información adicional del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Núcleo NTP (predicción de siguiente token) con memoria de evolución de estado de 33 ranuras |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona "lag" de 25 y 15 según tarea, no una ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`.pt`) |
| Tamano del repositorio | 0,1 GB |
| Tareas entrenadas | button, bowl, pepper, stack, sort, cleanup (2 semillas cada una) |
| Memoria | 33 ranuras en tres grupos: states, deltas, history |
| Dropout de contexto/historial | 0,15 / 0,15 |

## Arquitectura y entrenamiento

La arquitectura combina un núcleo de predicción de siguiente token con un mecanismo de memoria de 33 ranuras organizado en tres grupos (states, deltas e history). Los modelos de ablación publicados en `latest/memory_component_ablation/` mantienen activo un único grupo de ranuras y anulan los otros dos, lo que permite medir la contribución de cada componente. Los checkpoints de la recipe-v2 se entrenaron con dropout de contexto e historial de 0,15, recorte de gradiente y selección del checkpoint con mejor validación; se generaron dos semillas por tarea para evaluar la varianza.

Los datos de entrenamiento provienen del repositorio de dataset `CSC2626/cvc`: para las tareas de conteo (button, bowl, pepper) se usa el conjunto `cvc_v3` con lag 25, y para apilamiento, ordenación y limpieza se usa `cvc_v2` con lag 15. No se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Los checkpoints de la primera ola (pre-recipe-v2) se conservan archivados por commit en `checkpoints/history/401c484/`, y los baselines NTP se publican por separado en el repositorio `CSC2626/ntp`.

## Capacidades

- Predicción de siguiente token sobre secuencias con historial de estados, con soporte de lag configurable (25 para conteo, 15 para manipulación).
- Memoria de evolución de estado de 33 ranuras con tres grupos diferenciados (states, deltas, history).
- Tareas de conteo sobre episodios de 200 unidades (button, bowl, pepper).
- Tareas de apilamiento, ordenación y limpieza de objetos (stack, sort, cleanup).
- Checkpointing por mejor validación y reproducibilidad con dos semillas por tarea.
- Ablación controlada de componentes de memoria para análisis experimental.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo thinking ni multilingüismo.

## Casos de uso

- Investigación sobre memoria en modelos de lenguaje: el repositorio permite reproducir experimentos de memoria de estado comparando los tres grupos de ranuras mediante los modelos de ablación publicados.
- Evaluación de recetas de entrenamiento: los checkpoints con dropout de contexto/historial de 0,15 y recorte de gradiente sirven para estudiar estabilidad del entrenamiento y varianza entre semillas.
- Estudio de tareas de conteo: los modelos de button, bowl y pepper con lag 25 permiten analizar cómo la memoria de estado afecta al seguimiento de cantidades a lo largo de episodios de 200 pasos.
- Análisis de manipulación de objetos: los modelos de stack, sort y cleanup con lag 15 son útiles para investigar razonamiento sobre secuencias de acciones y estados del entorno.
- Reproducción de baselines: al publicarse los baselines NTP en `CSC2626/ntp`, se puede comparar el efecto de añadir memoria frente al núcleo NTP puro.
- Docencia y experimentación académica: el tamaño reducido del repositorio (0,1 GB) y la estructura por checkpoints facilitan su uso en cursos o laboratorios de aprendizaje automático.
- Auditoría de componentes: los 12 modelos de ablación permiten aislar qué grupo de ranuras (states, deltas o history) sostiene el rendimiento en cada tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `results/latest_results.md` en el repositorio de GitHub del equipo y a `results/latest/memory_component_ablation/` en el repositorio de dataset, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere modelos pequeños, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: los pesos son checkpoints PyTorch (`.pt`) y se cargan mediante `ntp.rollout`, que lee lag y memoria del campo `extra`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (memoria de estado con núcleo NTP para tareas de conteo y manipulación), ni se aportan parámetros, contexto o resultados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de propósito general: está entrenado para tareas específicas de conteo y manipulación, no para conversación ni generación abierta.
- No se especifica la licencia, por lo que no se puede confirmar el uso comercial ni la redistribución.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación no evaluado en la información disponible.
- Los datos de entrenamiento son episodios sintéticos de los conjuntos `cvc_v2` y `cvc_v3`; la generalización fuera de esas distribuciones no está documentada.
- El lag (25 o 15) es un parámetro de la tarea y no una ventana de contexto general; no debe interpretarse como longitud de contexto del modelo.
- Los checkpoints dependen de código externo (`ntp.rollout` y el campo `extra`) para cargarse correctamente; sin ese código, la reproducibilidad no está garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CSC2626/cvc
- Repositorio de dataset: https://huggingface.co/datasets/CSC2626/cvc
- Repositorio de baselines NTP: https://huggingface.co/CSC2626/ntp
- Resultados: `results/latest_results.md` en el repositorio de GitHub del equipo (URL no disponible en la información proporcionada)
- Resultados de ablación: `results/latest/memory_component_ablation/` en el repositorio de dataset (URL no disponible en la información proporcionada)
