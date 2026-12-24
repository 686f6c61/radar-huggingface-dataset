# MattModeCode/eponymbench-adapters

## Resumen

EponymBench adapters es un conjunto de cuatro adaptadores LoRA publicados por MattModeCode para desidentificación de notas clínicas en inglés. El objetivo es eliminar nombres de pacientes y otros identificadores de una nota médica sin destruir términos médicos que parecen nombres propios, como "Graves disease", "Foley catheter" o "Dr. Foley" frente a "Mr. Graves". El repositorio contiene adaptadores entrenados sobre dos bases distintas: Qwen/Qwen3-4B (cargado en 4 bits) y StanfordAIMI/stanford-deidentifier-base, en versiones v1 y v2.

El modelo resuelve un problema clásico de los sistemas de token classification aplicados a texto clínico: los falsos positivos cuando un epónimo médico coincide con un apellido o con un nombre de persona. La tarea se formula como etiquetado de spans token a token, con la tarea `token-classification`, y la inferencia se realiza mediante la librería PEFT y el paquete `eponymbench` del autor.

Es relevante ahora porque la desidentificación de registros clínicos es un cuello de botella para el entrenamiento de modelos médicos y para cumplir normativas de privacidad, y este repositorio publica resultados medidos (con límites fijados antes del entrenamiento) sobre notas generadas, informes de caso reales y notas de urgencias reales. El tamaño del repositorio es de 0,1 GB, por lo que es un adaptador ligero, no un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen/Qwen3-4B (cargado en 4 bits) y sobre StanfordAIMI/stanford-deidentifier-base |
| Parametros totales | No disponible (adaptadores LoRA; el base Qwen/Qwen3-4B tiene 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base Qwen cargado en 4 bits; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (base Qwen3-4B: Apache-2.0; base encoder: MIT) |
| Formato de pesos | safetensors (repositorio de tipo PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA sobre dos arquitecturas base diferentes. Por un lado, `qwen_lora` y `qwen_lora_v2` se montan sobre Qwen/Qwen3-4B cargado en 4 bits. Por otro, `encoder_lora` y `encoder_lora_v2` se montan sobre StanfordAIMI/stanford-deidentifier-base, un encoder especializado en desidentificación clínica. La tarea es `token-classification`: el modelo etiqueta spans de texto (por ejemplo, `[NAME]`), y el flujo de uso reemplaza cada span detectado por su etiqueta.

Un detalle técnico relevante: los adaptadores Qwen requieren pasar la nota dos veces, porque leen la primera copia y etiquetan la segunda, de modo que cada palabra se etiqueta con la nota completa ya leída. El helper `load_tuned` del repositorio de código realiza este procedimiento; cargar el adaptador solo con PEFT no lo hace.

Los datos de entrenamiento son: para la versión 2, 4.318 notas generadas, 1.125 pasajes procedentes de informes de caso abiertos (CC BY, con personas inventadas escritas dentro) y 2.000 registros sintéticos de Nemotron-PII (CC BY 4.0). Para la versión 1, 1.188 notas generadas que marcan solo nombres. Las revisiones de las bases y los ajustes de entrenamiento están en `config.yaml` del repositorio de código. Los pesos publicados son el primero de diez ejecuciones de entrenamiento, no el mejor, y las notas de test nunca se usaron en entrenamiento. Los límites de aceptación se fijaron antes del entrenamiento; en las diez ejecuciones, Qwen3-4B cumplió 15 de 21 límites y el encoder pequeño 12.

## Capacidades

- Detección y eliminación de nombres de pacientes en notas clínicas en inglés, distinguiendo nombres de persona de epónimos médicos.
- En la versión 2, eliminación adicional de fechas, contactos, identificadores, lugares, nombres de hospitales y edades de 90 años o más.
- Etiquetado de spans con etiquetas como `[NAME]` y puntuación de confianza por span.
- Conservación de términos médicos que coinciden con nombres propios ("Graves disease", "Foley catheter").
- Dos familias de modelo base: un LLM de 4B cuantizado a 4 bits y un encoder dedicado de desidentificación.
- Procesamiento de notas de distintos orígenes: notas generadas, informes de caso y notas de urgencias reales.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Anonimización previa al entrenamiento de modelos médicos: se aplica el adaptador sobre un corpus de notas clínicas para sustituir nombres y otros identificadores por etiquetas antes de construir un dataset de investigación, reduciendo el riesgo de filtrar datos personales en los pesos.
- Preprocesado de notas de urgencias en un pipeline de investigación: con `qwen_lora_v2`, las pruebas sobre notas reales de urgencias muestran un 0,0 % de nombres residuales y un 0,0 % de términos médicos eliminados, lo que lo hace adecuado como etapa previa a la revisión manual.
- Limpieza de informes de caso publicados: los informes de caso abiertos contienen datos de pacientes reales; el adaptador permite procesarlos antes de incluirlos en un corpus, con la precaución de que en informes de caso queda un 3,0 % de nombres residuales con `qwen_lora_v2` y un 6,2 % con `encoder_lora_v2`.
- Herramienta auxiliar para equipos de documentación clínica: el adaptador etiqueta spans con puntuación de confianza y el umbral 0,5 sirve para generar borradores de nota desidentificada que un revisor humano confirma.
- Evaluación comparativa de desidentificación: los cuatro adaptadores y los scripts del repositorio permiten reproducir los experimentos de EponymBench y comparar un LLM de 4B con un encoder especializado en la misma tarea.
- Investigación sobre falsos positivos en NER clínico: el conjunto de datos `MattModeCode/eponymbench` y los adaptadores sirven para medir cuántos términos médicos se eliminan por error, un fallo documentado en la versión 1 de `qwen_lora`, que elimina el 45,5 % de los términos médicos en notas generadas.
- Prototipado de flujos de privacidad con `load_tuned`: el helper gestiona la doble lectura de la nota que necesitan los adaptadores Qwen, de modo que un equipo puede insertar el adaptador en un script de Python sin reimplementar el preprocesado.

## Benchmarks y rendimiento

Resultados publicados de la versión 2 (el porcentaje de menciones indica cuántas quedan sin eliminar o se eliminan por error; menor es mejor):

| Metrica | qwen_lora_v2 | encoder_lora_v2 |
|---|---:|---:|
| Nombres residuales, notas generadas | 1,0 % | 10,5 % |
| Nombres residuales, informes de caso | 3,0 % | 6,2 % |
| Nombres residuales, notas reales de urgencias (74 nombres) | 0,0 % | 0,0 % |
| Terminos medicos eliminados, notas generadas | 0,7 % | 1,2 % |
| Terminos medicos eliminados, notas reales de urgencias | 0,0 % | 0,0 % |
| Nombres de hospital residuales, notas generadas | 14,1 % | 48,9 % |
| Nombres de hospital residuales, notas reales de urgencias | 30,0 % | 38,3 % |
| Edades de 90 o mas residuales, notas generadas | 71,0 % | 19,2 % |

En las mismas notas generadas, la versión 1 `qwen_lora` elimina el 45,5 % de los términos médicos, por lo que la versión 2 es la recomendada salvo para el test propio de la versión 1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Adaptadores: el repositorio ocupa 0,1 GB, pero los pesos base deben descargarse aparte.
- Para `qwen_lora_v2` y `qwen_lora` con Qwen/Qwen3-4B en 4 bits: la VRAM estimada para el base en 4 bits ronda los 3-4 GB; no se publican mediciones en la información disponible.
- Para `encoder_lora_v2` y `encoder_lora` con StanfordAIMI/stanford-deidentifier-base: al ser un encoder pequeño, cabe con holgura en GPU consumer; el tamaño exacto no está disponible.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, una RTX 3090 o RTX 4090 admite el base Qwen en 4 bits, y el encoder cabe en GPUs consumer más modestas.
- Opciones de despliegue: PEFT para cargar los adaptadores; el repositorio recomienda el paquete `eponymbench` con `uv run` y el helper `load_tuned`, que gestiona la doble lectura de la nota que requieren los adaptadores Qwen.
- Latencia y throughput: no disponibles.
- Advertencia de despliegue: cargar el adaptador con PEFT directamente, sin `load_tuned`, no aplica el preprocesado de doble lectura.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `qwen_lora_v2` (este repo) | Qwen/Qwen3-4B, 4 bits | Token classification / desidentificacion | Apache-2.0 | Hugging Face, repositorio de 0,1 GB |
| `encoder_lora_v2` (este repo) | StanfordAIMI/stanford-deidentifier-base | Token classification / desidentificacion | MIT en la base | Hugging Face |
| `qwen_lora` / `encoder_lora` (v1, este repo) | Qwen3-4B y stanford-deidentifier-base | Solo nombres | Apache-2.0 / MIT | Hugging Face |
| StanfordAIMI/stanford-deidentifier-base | Modelo base sin adaptador | Desidentificacion clínica | MIT | Hugging Face |

La comparativa directa entre las dos familias del repositorio muestra que `qwen_lora_v2` reduce los nombres residuales en notas generadas (1,0 % frente a 10,5 %) y en informes de caso (3,0 % frente a 6,2 %), mientras que `encoder_lora_v2` es mejor en edades de 90 o más (19,2 % residuales frente a 71,0 %). No se dispone de datos comparativos con otros modelos de desidentificación en la información proporcionada.

## Limitaciones y advertencias

- No son aptos para desidentificar registros reales de pacientes: la model card indica explícitamente que no están certificados para uso hospitalario y que ningún clínico los ha revisado.
- La versión 2 deja escapar muchos nombres de hospital (14,1 % en notas generadas para `qwen_lora_v2`, 30,0 % en notas reales de urgencias; 48,9 % y 38,3 % para `encoder_lora_v2`) y muchas edades de 90 o más (71,0 % en notas generadas con `qwen_lora_v2`).
- Una persona debe revisar la salida siempre; la salida no puede usarse como desidentificación final sin supervisión.
- Solo inglés: no hay soporte multilingüe disponible en la información proporcionada.
- Los pesos publicados son la primera de diez ejecuciones de entrenamiento, no la mejor.
- La versión 1 de `qwen_lora` elimina el 45,5 % de los términos médicos en notas generadas; no debe usarse fuera de su propio test.
- Los adaptadores Qwen requieren el preprocesado de doble lectura de la nota; usarlos con PEFT directamente produce etiquetado incorrecto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado para esta tarea de token classification, pero no hay evaluación de casos límite en la información disponible.
- Licencia Apache-2.0 en los adaptadores; las bases tienen Apache-2.0 (Qwen) y MIT (encoder). Los datasets de entrenamiento tienen licencias CC BY y CC BY 4.0.

## Enlaces

- Hugging Face: https://huggingface.co/MattModeCode/eponymbench-adapters
- Repositorio de código: https://github.com/MattModeCode/eponymbench
- Informe de resultados v2: https://github.com/MattModeCode/eponymbench/blob/main/reports/v2/results.md
- Explicación de fallos v2: https://github.com/MattModeCode/eponymbench/blob/main/docs/writeup_v2.md
- Lista de artículos de entrenamiento: https://github.com/MattModeCode/eponymbench/blob/main/data/v2/sources/articles.csv
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base encoder: https://huggingface.co/StanfordAIMI/stanford-deidentifier-base
