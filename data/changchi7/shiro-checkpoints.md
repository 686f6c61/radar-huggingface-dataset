# ChangChi7/shiro-checkpoints

## Resumen

Shiro es un proyecto de investigación personal de modelos de lenguaje de pequeño tamaño (100M y 500M parámetros) desarrollado por ChangChi7, cuyo repositorio de checkpoints se publica en Hugging Face bajo el identificador `ChangChi7/shiro-checkpoints`. El modelo activo destacado es `longer500-step6000.safetensors`, descrito por el autor como su mejor modelo de 500M hasta la fecha, con un 55 % de exact match en respuestas, un 54 % de caminos exactos y un 67 % de caminos correctos en contenido sobre un conjunto de evaluación de 100 ejemplos ("100er-Heldout").

El repositorio no es una release de inferencia convencional, sino un archivo de trabajo que reúne pesos en formato safetensors, estados de optimizador (`.state`) para reanudar el entrenamiento, modelos exportados con `config.json`, y un espejo de un volumen anterior de RunPod (`unpod-volume/`) con 728 archivos listados en un manifiesto. El interés actual radica en que documenta tanto resultados positivos como experimentos negativos registrados (los `fokus500-*`, `rechne100k-*` y `kombi-add500-*`, con 0–4 % de exact match), lo que lo convierte en un caso poco habitual de trazabilidad de investigación abierta en modelos pequeños.

La información pública disponible es muy limitada: no se declaran licencia, idiomas, pipeline ni arquitectura, y el repo ocupa 143,6 GB, un tamaño desproporcionado para un modelo de 500M que se explica por la acumulación de checkpoints, estados de optimizador y copias de volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor menciona modelos de 100M y 500M; no se especifica transformer, MoE ni SSM) |
| Parametros totales | 500M (modelo activo `longer500-step6000`); existen también variantes de 100M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card está redactada en alemán) |
| Licencia | no disponible |
| Formato de pesos | safetensors (inferencia) y `.state` (pesos + estado del optimizador para reanudar entrenamiento); modelos exportados con `config.json` y `model.safetensors` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. La model card únicamente describe el ciclo de vida de los checkpoints: un punto de partida `lauf2-step2000.state` del que derivan los ajustes finos de 500M, y una serie de experimentos posteriores. El autor indica que `longer500-step6000.safetensors` es el resultado de un "Länger-Lauf" (ejecución más larga) con pasos intermedios en 4000 y 5000, y que los experimentos `fokus500-*`, `rechne100k-*` y `kombi-add500-*` fueron refutados con resultados de 0–4 % de exact match, mientras que `mittel-mix-*` y `mix500-korpus-*` corresponden a ejecuciones tempranas de 100M/500M insuficientemente entrenadas.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento, ni innovaciones técnicas destacables. El proyecto se asocia a un repositorio de entrenamiento en GitHub (`LangLi7/shiro-train`), público desde el 17 de diciembre de 2026, que sería la fuente principal para conocer detalles de arquitectura y datos.

## Capacidades

- Generación de texto y resolución de tareas con "caminos" (el autor reporta métricas de "Weg exakt" y "Weg inhaltlich", lo que sugiere evaluación de razonamiento paso a paso o de trayectorias de solución).
- Razonamiento de tipo matemático o lógico, a juzgar por los nombres de experimentos (`rechne100k-*`, `kombi-add500-*`).
- Capacidad multilingüe: no disponible; la documentación está en alemán pero no se declara cobertura de idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque las métricas de "camino" sugieren evaluación de cadenas de pasos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Reanudación de entrenamiento: los archivos `.state` incluyen pesos y estado del optimizador, lo que permite continuar el entrenamiento.

## Casos de uso

- Investigación en modelos de lenguaje de pequeño tamaño: el repositorio permite reproducir y auditar experimentos de ajuste fino sobre una base de 500M, incluyendo los resultados negativos documentados, algo útil para estudiar qué estrategias de entrenamiento no funcionan en este régimen de escala.
- Evaluación de razonamiento paso a paso: las métricas de "camino exacto" y "camino correcto en contenido" sobre un conjunto de 100 ejemplos sugieren que el modelo se ha evaluado en tareas de resolución estructurada; sirve como banco de pruebas para medir exactitud de trayectorias en modelos pequeños.
- Continuación de entrenamiento desde checkpoints intermedios: los archivos `longer500-step4000.state` y `longer500-step5000.state` permiten retomar el entrenamiento en distintos puntos para estudiar dinámicas de convergencia.
- Prototipado de pipelines de entrenamiento: el repositorio incluye un binario de ejecución (`shiro-linux-cuda`) y micro-modelos en `models/`, lo que facilita probar el flujo completo de entrenamiento e inferencia en local.
- Reproducción de experimentos fallidos: los checkpoints archivados (`fokus500-*`, `rechne100k-*`, `kombi-add500-*`) permiten verificar los resultados negativos reportados por el autor y comparar configuraciones.
- Docencia y formación en ingeniería de modelos: el proyecto ilustra el ciclo completo de entrenamiento, evaluación con conjunto held-out y gestión de versiones de checkpoints, con una estructura de directorios documentada.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los del modelo activo `longer500-step6000` sobre un conjunto de evaluación de 100 ejemplos ("sauberer 100er-Heldout"):

| Metrica | Valor |
|---|---|
| Exact match en respuesta (Antwort-EM) | 55 % |
| Camino exacto (Weg exakt) | 54 % |
| Camino correcto en contenido (Weg inhaltlich) | 67 % |

Para los experimentos archivados se reporta un rango de 0–4 % de exact match en respuesta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 500M parámetros en precisión completa (FP32) se requerirían aproximadamente 2 GB de pesos, y en FP16/BF16 alrededor de 1 GB; en cuantización de 8 bits, unos 500 MB. Estas cifras son estimaciones basadas en el tamaño declarado, no datos publicados por el autor.
- GPU recomendadas: no disponible. El repositorio incluye un binario `shiro-linux-cuda`, lo que indica soporte para GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 500M parámetros (estimación, no confirmada por el autor).
- Opciones de despliegue: el proyecto proporciona su propio binario (`shiro-linux-cuda`) y modelos exportados con `config.json` y `model.safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa, ya que no se han publicado arquitectura, contexto, licencia ni benchmarks estándar. Como referencia cualitativa de la categoría (modelos de ~500M parámetros):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shiro (`longer500-step6000`) | 500M | no disponible | no disponible | Hugging Face (repo de checkpoints) |
| Qwen2.5-0.5B | 500M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| SmolLM2-360M | 360M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

Los datos de los modelos de comparación no provienen de la información proporcionada para esta ficha y deben verificarse en sus respectivas model cards antes de usarse.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- No se declaran idiomas soportados ni contexto máximo, lo que impide evaluar su idoneidad para producción multilingüe o de contexto largo.
- El rendimiento reportado (55 % de exact match) proviene de un conjunto de evaluación de solo 100 ejemplos, por lo que la incertidumbre estadística es alta y no equivale a resultados de benchmarks estándar.
- El repositorio es un archivo de trabajo con experimentos fallidos y estados de optimizador; no es un paquete listo para producción y contiene 143,6 GB de datos, en su mayoría innecesarios para inferencia.
- Riesgo de alucinación: no evaluado en la información disponible; en modelos de 500M parámetros el riesgo es habitualmente elevado.
- La model card está en alemán y no documenta sesgos conocidos, restricciones de uso ni caveats de despliegue.
- El binario de ejecución (`shiro-linux-cuda`) no está auditado en la información disponible; su uso en producción requeriría revisión de seguridad.
- Fechas de creación y actualización del repositorio (noviembre y diciembre de 2026) indican un proyecto muy reciente y en evolución activa, con posible inestabilidad de los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChangChi7/shiro-checkpoints
- Repositorio de entrenamiento en GitHub (mencionado en la model card): https://github.com/LangLi7/shiro-train
