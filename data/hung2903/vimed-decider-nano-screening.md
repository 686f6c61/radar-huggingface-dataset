# hung2903/vimed-decider-nano-screening

## Resumen

ViMed-Decider-Nano-Screening es un adaptador LoRA con una pequeña cabeza de decisión (unos 89 MB en total) sobre el modelo base Qwen/Qwen3.5-0.8B, orientado al cribado de títulos y resúmenes en revisiones sistemáticas. Lo desarrolla el usuario de Hugging Face hung2903 y su propósito es ordenar los registros de una revisión según su adecuación a los criterios de elegibilidad, de modo que los candidatos a inclusión se lean primero. No requiere registros etiquetados de la revisión del usuario y se ejecuta en local.

La relevancia del modelo reside en que aplica control de riesgo conforme (conformal risk control) sobre un modelo de decisión tipado para ofrecer una garantía estadística sobre la proporción de inclusiones que se dejan sin leer al aplicar un umbral de corte. El repositorio contiene el adaptador LoRA de rango 32, una cabeza de decisión coseno, los datos de calibración y un script de inferencia (`screen.py`). El modelo base se descarga por separado.

El entrenamiento se realizó sobre 5.223 registros de 65 revisiones del conjunto SYNERGY+ 4.0, con particiones separadas por revisión completa (65 de entrenamiento, 6 de desarrollo, 16 de calibración y 23 de test). Los idiomas declarados son inglés y vietnamita, aunque prácticamente todo el material de entrenamiento y evaluación está en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32 sobre todas las capas lineales) + cabeza de decisión coseno sobre Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador y cabeza suman 89 MB; el modelo base Qwen3.5-0.8B no se detalla en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens (longitud máxima durante el entrenamiento) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en float32 |
| Idiomas soportados | Inglés y vietnamita (declarados); en la práctica, casi todo el entrenamiento y la evaluación son en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA y cabeza de decisión) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo base Qwen/Qwen3.5-0.8B, acompañado de una cabeza de decisión coseno que sigue la sección 3.3 del artículo arXiv:2611.15592. El entrenamiento se realizó durante dos épocas con pérdida de entropía cruzada y una longitud máxima de 768 tokens. La cabeza de decisión produce una puntuación por registro que se compara con un umbral calibrado mediante control de riesgo conforme.

Los datos provienen de SYNERGY+ 4.0 (licencia CC0 1.0), con 5.223 registros de 65 revisiones para entrenamiento. La partición se hizo por revisión completa, de modo que un artículo presente en varias revisiones permanece en una sola partición. Se reservaron 6 revisiones para desarrollo, 16 para calibración y 23 para test. No se usaron datos de pacientes y los resúmenes no se redistribuyen en el repositorio. Los criterios de elegibilidad se truncan a 900 caracteres y los resúmenes a 1.300 caracteres, igual que durante el entrenamiento.

## Capacidades

- Puntuación de relevancia de títulos y resúmenes frente a una pregunta de investigación y unos criterios de elegibilidad dados.
- Ordenación de registros con una puntuación y un consejo por registro: `read` o `below cutoff`.
- Aplicación de un umbral de corte calibrado con control de riesgo conforme para limitar la proporción esperada de inclusiones no leídas.
- Ejecución local en CPU sin necesidad de registros etiquetados de la revisión del usuario.
- Marca automática como `read` de cualquier registro sin título o sin resumen, ya que el modelo no fue entrenado ni evaluado con ese tipo de registros.
- Capacidades multilingües: inglés y vietnamita declarados, aunque el rendimiento en vietnamita no está evaluado.
- No dispone de tool calling, modo de razonamiento explícito, visión ni audio según la información disponible.

## Casos de uso

- Cribado inicial en revisiones sistemáticas: el modelo ordena los registros de una búsqueda bibliográfica según su adecuación a los criterios, de modo que el revisor lee primero los candidatos a inclusión y reduce el número de registros que debe examinar antes de alcanzar el umbral de corte.
- Priorización de lecturas en revisiones con miles de referencias: con un umbral calibrado para dejar sin leer como máximo un 10 % esperado de inclusiones, el revisor puede concentrar el esfuerzo en los registros marcados como `read` y revisar manualmente el resto solo si es necesario.
- Flujos de trabajo reproducibles en local: al ejecutarse en CPU con unos 4,5 GB de memoria y aproximadamente 3 segundos por registro, es adecuado para equipos que no pueden enviar datos bibliográficos a servicios en la nube.
- Validación de criterios de elegibilidad: al puntuar los registros frente a unos criterios concretos, permite detectar criterios demasiado restrictivos o ambiguos observando la distribución de puntuaciones.
- Investigación metodológica sobre control de riesgo conforme: el repositorio incluye calibración y script, lo que facilita reproducir el experimento y comparar con líneas base como la similitud TF-IDF.
- Evaluación comparativa de modelos de cribado: sirve como referencia para comparar con herramientas de aprendizaje activo como ASReview o con modelos de lenguaje de mayor tamaño, aunque el autor no ha realizado esas comparaciones.
- Filtrado previo en pipelines de revisión de literatura: puede integrarse como primera etapa antes de un revisor humano, siempre que ninguna exclusión se aplique sin verificación humana.

## Benchmarks y rendimiento

Resultados sobre 23 revisiones de la partición de test oficial de SYNERGY+, con 6.997 registros muestreados y ponderados al tamaño completo de cada revisión. Los valores son medias sobre revisiones; entre paréntesis, intervalos de confianza bootstrap del 95 %.

| Medida | Similitud TF-IDF | Este archivo (semilla 0) | Media de tres semillas |
|---|---|---|---|
| Precisión media (average precision) | 0,126 | 0,319 (0,232 a 0,417) | 0,242 (0,171 a 0,321) |
| WSS@95 | 0,228 | 0,517 (0,419 a 0,616) | 0,450 (0,360 a 0,550) |
| Proporción de inclusiones encontradas en el corte | 0,913 | 0,946 (0,904 a 0,980) | 0,929 (0,887 a 0,964) |
| Proporción de registros a leer en el corte | 0,823 | 0,564 (0,471 a 0,644) | 0,620 (0,535 a 0,698) |

La familia de tres semillas supera a la similitud TF-IDF en 0,116 de precisión media (intervalo de 0,070 a 0,171). El entrenamiento no es estable entre semillas: la precisión media fue de 0,319, 0,136 y 0,270 para las tres semillas. La semilla 0 se eligió sobre 22 revisiones distintas (6 de desarrollo y 16 de calibración), no sobre test. WSS@95 se define como la proporción de registros no leídos al detener la lectura en el 95 % de las inclusiones, menos el 5 % que daría un orden aleatorio.

## Requisitos de hardware

- Memoria: aproximadamente 4,5 GB de pico en CPU según la prueba del autor; los pesos se almacenan en float32.
- GPU: el script no se probó con `--device cuda`. Una tarjeta de 4 GB es insuficiente según la ficha.
- CPU: opción por defecto y validada; 40 de 40 registros dieron el mismo consejo que en la máquina de entrenamiento, con una diferencia máxima de puntuación de 0,000001.
- Latencia: aproximadamente 3 segundos por registro en CPU de portátil.
- Despliegue: script propio `screen.py` con `torch==2.16.0`, `transformers==5.27.1` y `safetensors==0.8.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en cribado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViMed-Decider-Nano-Screening | Adaptador de 89 MB sobre Qwen3.5-0.8B | 768 tokens | Precisión media 0,319 (semilla 0); WSS@95 0,517 | Apache 2.0 | Hugging Face |
| Similitud TF-IDF (línea base) | No aplica | No aplica | Precisión media 0,126; WSS@95 0,228 | No aplica | Implementación propia |
| ASReview (aprendizaje activo) | No disponible | No disponible | No comparado en la ficha | No disponible | Herramienta externa |
| Modelos de lenguaje grandes | No disponible | No disponible | No comparado en la ficha | No disponible | No disponible |

El autor indica explícitamente que solo se comparó con similitud TF-IDF y que no se comparó con herramientas de aprendizaje activo como ASReview ni con modelos de lenguaje grandes.

## Limitaciones y advertencias

- Puede omitir inclusiones: el objetivo del corte es una proporción esperada de inclusiones no leídas de como máximo el 10 % en una revisión nueva, promediada sobre revisiones. En la peor revisión de test, el corte encontró solo el 56 % de las inclusiones. No debe usarse el corte para excluir registros sin revisión humana.
- La calibración se hizo sobre 16 revisiones, insuficiente para garantizar un objetivo del 5 %. Además, esas 16 revisiones forman parte de las 22 usadas para elegir la ronda de entrenamiento y la semilla, lo que debilita la garantía formal. El 0,946 obtenido en test es la evidencia sobre revisiones no vistas.
- Inestabilidad entre semillas: la precisión media varió entre 0,136 y 0,319 según la semilla. Si se reentrena, conviene entrenar varias semillas.
- Casi todos los títulos y resúmenes de entrenamiento y test están en inglés (menos del 1 % en otros idiomas según un recuento de palabras). El rendimiento en registros en vietnamita es desconocido.
- El modelo base podría haber visto algunas de las revisiones publicadas durante su propio entrenamiento; esto no se comprobó.
- Los criterios de elegibilidad se truncan a 900 caracteres y los resúmenes a 1.300 caracteres.
- Un valor de exactitud de la semilla 0 en test (0,8872, primera ronda de entrenamiento) se observó antes de fijar las decisiones metodológicas, aunque ninguna decisión lo utilizó.
- No se redistribuyen los resúmenes y no se usaron datos de pacientes.
- El script no se probó en GPU y los pesos en float32 no caben en tarjetas de 4 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hung2903/vimed-decider-nano-screening
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Artículo de referencia sobre modelos de decisión tipados: arXiv:2611.15592
- Conjunto de datos SYNERGY+ 4.0: doi:10.34894/DDCVCV
