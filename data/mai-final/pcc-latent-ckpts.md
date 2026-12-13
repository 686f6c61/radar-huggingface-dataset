# MAI-final/pcc-latent-ckpts

## Resumen

`pcc-latent-ckpts` es un repositorio de checkpoints de investigación publicado por el grupo MAI-final, asociado al proyecto PCC (latent-reasoning). No se trata de un modelo entrenado para uso general, sino de una colección de pesos intermedios y finales que acompañan a un estudio comparativo sobre razonamiento latente en modelos de lenguaje de pequeño tamaño (Llama 1B y Qwen 0.6B) bajo distintas metodologías de entrenamiento (CODI frente a no-CoT) y distintas representaciones de la respuesta (uno o dos tokens).

El repositorio contiene un directorio por cada combinación de modelo, método, conjunto de datos y número de "hops" (pasos latentes de razonamiento), y dentro de cada uno una carpeta por semilla. Cada carpeta de semilla incluye el checkpoint con mejor precisión en validación (`best.pt`, o `best/` en el caso de CODI), los checkpoints al final de cada etapa del currículo (`stage_<k>.pt`), el `config.yaml` resuelto y el log de entrenamiento `train.log`.

Es relevante ahora porque documenta empíricamente una diferencia muy marcada entre métodos de razonamiento latente: en la celda `llama1b_codi_onetok_8h` la precisión de validación alcanza 1.000, mientras que las celdas con `nocot` (sin cadena de pensamiento) se quedan en torno a 0,14-0,15. El tamaño del repositorio (132,5 GB) refleja que acumula múltiples checkpoints completos, no un único modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los checkpoints corresponden a Llama 1B y Qwen 0.6B según la model card) |
| Parametros totales | no disponible (modelos base de ~1B y ~0,6B) |
| Parametros activos | no aplica (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en formato PyTorch, presumiblemente `best.pt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` (`best.pt`, `stage_<k>.pt`); CODI usa un directorio `best/` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos base, pero los identificadores de las celdas permiten reconstruir el diseño experimental: se comparan dos familias de modelos pequeños (Llama 1B y Qwen 0.6B) bajo dos métodos (CODI y no-CoT), dos representaciones de la respuesta (un token, `onetok`, o dos tokens, `twotok`) y un número fijo de "hops" latentes (8h). El entrenamiento se organiza en etapas de currículo, ya que cada carpeta de semilla conserva un `stage_<k>.pt` por etapa además del mejor checkpoint en validación.

El método CODI parece ser la innovación central: introduce razonamiento latente (sin tokens de cadena de pensamiento explícitos) mediante pasos u "hops" internos. La comparación con `nocot` aísla el efecto de ese razonamiento latente frente a la generación directa. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de respuestas con razonamiento latente (método CODI) sobre tareas de razonamiento evaluadas en validación.
- Variante sin cadena de pensamiento (`nocot`) como línea base de comparación.
- Representación de la respuesta en uno o dos tokens (`onetok` / `twotok`).
- Entrenamiento por etapas de currículo con checkpoints intermedios recuperables.
- Reproducibilidad por semilla (carpetas `s0` en las celdas publicadas).
- No se documentan tool calling, capacidades de agente, multilingüismo, visión ni audio.

## Casos de uso

- Reproducción de experimentos de razonamiento latente: descargar la carpeta de semilla y cargarla con `methods.runners.load(method, run_dir, ckpt)` usando `MAI-final/pcc-latent-code` para replicar las cifras de validación publicadas.
- Estudio del efecto del currículo: cargar los `stage_<k>.pt` sucesivos para analizar cómo evoluciona la precisión a lo largo del entrenamiento por etapas.
- Comparación de métodos (CODI frente a no-CoT): usar las celdas emparejadas sobre el mismo modelo base y dataset para aislar la contribución del razonamiento latente.
- Análisis de la representación de respuesta: contrastar `onetok` y `twotok` en Qwen 0.6B para estudiar el impacto del número de tokens de respuesta.
- Investigación sobre eficiencia en modelos pequeños: los tamaños de 0,6B y 1B permiten experimentar en hardware modesto frente a modelos de mayor escala.
- Docencia y formación: servir como material de partida para prácticas sobre razonamiento latente, currículos de entrenamiento y evaluación en validación.

## Benchmarks y rendimiento

Los únicos datos publicados son las precisiones máximas en validación por celda (máximo sobre semillas):

| Celda | Semillas | Mejor precisión en validación (máx. sobre semillas) |
|---|---|---|
| llama1b_codi_onetok_8h | s0 | 1.000 |
| llama1b_nocot_onetok_8h | s0 | 0.152 |
| qwen06b_codi_onetok_8h | s0 | 0.150 |
| qwen06b_nocot_onetok_8h | s0 | 0.148 |
| qwen06b_nocot_twotok_8h | s0 | 0.140 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 132,5 GB, pero para cargar una única celda basta con descargar la carpeta de una semilla concreta.
- VRAM estimada para inferencia: no disponible con precisión; para modelos de ~0,6B y ~1B en precisión completa se sitúa en el orden de pocos GB, y menos aún con cuantización, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño de los modelos base, cabrían previsiblemente en GPU de consumo (RTX 3090, RTX 4090), aunque no se confirma en la información.
- Opciones de despliegue: el código de referencia es `MAI-final/pcc-latent-code`, con la función `methods.runners.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pcc-latent-ckpts (este repo) | ~0,6B / ~1B (base) | no disponible | Precisión de validación 0,140-1,000 según celda | no disponible | Hugging Face (MAI-final) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para producción: son checkpoints de investigación ligados a un código concreto (`MAI-final/pcc-latent-code`) y a una función de carga específica.
- La licencia no está especificada, por lo que no puede asumirse uso comercial.
- Solo se publica una semilla (`s0`) por celda, lo que limita el análisis de varianza entre ejecuciones.
- Las precisiones de validación no equivalen a rendimiento en benchmarks estándar ni a generalización fuera del conjunto de evaluación del estudio.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación; al ser modelos pequeños y de propósito experimental, cabe esperar fiabilidad limitada fuera de la tarea de entrenamiento.
- El repositorio es muy grande (132,5 GB); conviene descargar únicamente la carpeta de la semilla necesaria.
- No se aportan datos de contexto máximo, cuantización ni formato distinto de PyTorch.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/MAI-final/pcc-latent-ckpts
- Código asociado: `MAI-final/pcc-latent-code` (referenciado en la model card; URL exacta no disponible en la información proporcionada)
