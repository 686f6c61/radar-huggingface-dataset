# JanSchachtschabel/fmt-stundenleser-gbert-large

## Resumen

FMT-Stundenleser (gbert-large) es un modelo de clasificación de texto multietiqueta en alemán desarrollado por Jan Schachtschabel. Toma como entrada una breve descripción en alemán de una sesión lectiva y predice diez características simultáneamente: siete propiedades de la sesión (punto de partida, objeto de trabajo, forma principal de trabajo, producto de la sesión, función de la sesión, forma social y fase previa), el tipo de objetivo, la primera acción de aprendizaje y una cadena de secuencia didáctica asociada. El objetivo es seleccionar el desarrollo de una sesión dentro de la Taxonomía de Métodos Facetada sin necesidad de invocar un modelo de lenguaje grande ni una API externa.

El modelo se construye sobre el encoder `deepset/gbert-large`, con diez cabezas lineales compartiendo el mismo encoder, y se distribuye en formato ONNX (fp32 e int8). Está pensado para un uso muy específico y de bajo coste: clasificación de textos alemanes de hasta 384 tokens en un dominio educativo acotado, con inferencia en CPU de portátil en torno a 213 ms (fp32) o 108 ms (int8) por texto.

Es relevante ahora porque demuestra un patrón de destilación de decisiones de un LLM (Claude Haiku) hacia un clasificador pequeño y desplegable localmente, con licencia MIT y sin dependencia de servicios externos, lo que facilita su integración en herramientas de planificación docente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (GBERT-large) con 10 cabezas lineales de clasificación y mean-pooling en el grafo |
| Parametros totales | No disponible (modelo base `deepset/gbert-large`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (máximo de entrada) |
| Tipos de cuantizacion | fp32 (`model.onnx`) e int8 (`model.int8.onnx`) |
| Idiomas soportados | Alemán (`de`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `model.int8.onnx`), tokenizer en `tokenizer.json`, metadatos de clases en `koepfe.json` |

## Arquitectura y entrenamiento

El modelo parte de `deepset/gbert-large`, un encoder transformer preentrenado en alemán, al que se añaden diez cabezas lineales independientes que comparten el encoder. Cada cabeza produce una distribución softmax sobre su propio conjunto de clases, definido en `koepfe.json`. El mean-pooling está incluido en el grafo exportado a ONNX, de modo que la sesión de inferencia recibe directamente `input_ids` y `attention_mask` y devuelve las probabilidades de cada característica.

El entrenamiento se realizó durante 6 épocas con learning rate 3e-5 para el encoder y 2e-3 para las cabezas, batch 16 y semilla 42. El conjunto de datos consta de 1200 escenarios en alemán: 300 de texto libre procedentes de una prueba de API, 470 extraídos de planes de clase de WirLernenOnline y 430 escenarios sintéticos adicionales para cubrir valores raros. Las etiquetas objetivo provienen mayoritariamente de lecturas del modelo Claude Haiku, sin juicio humano, salvo la cadena de secuencia (`kette`), que procede de las asignaciones gold del proyecto. No se documentan técnicas de RLHF ni DPO; es un ajuste supervisado multi-tarea clásico.

## Capacidades

- Clasificación multietiqueta de textos alemanes en diez características simultáneas mediante diez cabezas softmax.
- Predicción de siete propiedades de la sesión: punto de partida, objeto de trabajo, forma principal de trabajo, producto de la sesión, función de la sesión, forma social y fase previa.
- Predicción del tipo de objetivo (`zielart`), la primera acción de aprendizaje (`handlung`) y una cadena de secuencia didáctica (`kette`).
- Entrada limitada a 384 tokens, sin prefijos especiales.
- Inferencia local en CPU mediante ONNX Runtime, sin necesidad de GPU ni de API externa.
- Umbral de aceptación recomendado de 0,5 en la aplicación que consume el modelo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Asistente de planificación docente: dada una descripción breve de una sesión en alemán, el modelo devuelve las diez características y la cadena de secuencia, que la aplicación usa para proponer un desarrollo didáctico coherente con la Taxonomía de Métodos Facetada.
- Herramienta de autoría integrada en un editor de planes de clase: al escribir el resumen de una sesión, el sistema completa automáticamente los campos de forma social, producto y función de la sesión con probabilidades asociadas.
- Clasificación por lotes de planes de clase existentes: el modelo procesa cientos de descripciones en CPU en pocos minutos (108-213 ms por texto) para etiquetar y organizar un repositorio docente.
- Enrutado dentro de un sistema mayor: la cadena de secuencia predicha actúa como sugerencia para seleccionar plantillas de sesión antes de invocar, si acaso, un LLM para redactar el detalle.
- Filtrado y búsqueda semántica de recursos educativos: las etiquetas predichas permiten indexar descripciones de sesiones por forma social, objeto de trabajo o tipo de objetivo.
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ejecutarse en ONNX Runtime sobre CPU, no requiere enviar descripciones de aulas a servicios externos.
- Evaluación interna de coherencia curricular: comparar las etiquetas predichas con las asignadas manualmente para detectar sesiones con descripciones ambiguas o incompletas.

## Benchmarks y rendimiento

El autor advierte de que el modelo publicado está entrenado sobre los 1200 casos y no tiene casos no vistos; las cifras provienen de modelos con la misma configuración entrenados sin los casos evaluados y con una lista de clases ligeramente anterior. Se reportan exactitud / macro-F1.

| Merkmal | Clases | Testsatz (292), fp32 | Clase mayoritaria | Falte 3 (222), fp32 | Falte 3 (222), int8 |
|---|---|---|---|---|---|
| Ausgangspunkt (`ausgangspunkt`) | 8 | 0,70 / 0,62 | 0,52 | 0,73 / 0,65 | 0,72 / 0,62 |
| Arbeitsgegenstand (`arbeitsgegenstand`) | 14 | 0,73 / 0,69 | 0,48 | 0,66 / 0,61 | 0,64 / 0,56 |
| Hauptarbeitsform (`hauptarbeitsform`) | 13 | 0,54 / 0,46 | 0,26 | 0,68 / 0,65 | 0,64 / 0,60 |
| Stundenprodukt (`stundenprodukt`) | 6 | 0,58 / 0,53 | 0,44 | 0,64 / 0,59 | 0,58 / 0,50 |
| Stundenfunktion (`stundenfunktion`) | 7 | 0,88 / 0,35 | 0,89 | 0,84 / 0,44 | 0,83 / 0,34 |
| Sozialform (`sozialform`) | 6 | 0,55 / 0,37 | 0,45 | 0,59 / 0,43 | 0,59 / 0,41 |
| Vorlauf (`vorlauf`) | 2 | 0,98 / 0,64 | 0,98 | 0,98 / 0,80 | 0,96 / 0,49 |
| Zielart (`zielart`) | 12 | 0,67 / 0,53 | 0,46 | 0,60 / 0,58 | 0,61 / 0,62 |
| Lernhandlung (`handlung`) | 24 | 0,42 / 0,32 | 0,22 | 0,49 / 0,39 | 0,44 / 0,31 |
| Ablaufkette (`kette`) | 33 | 0,48 / 0,34 | 0,32 | 0,58 / 0,52 | 0,53 / 0,45 |
| **Media** |  | 0,65 / 0,49 | – | 0,68 / 0,57 | 0,65 / 0,49 |

Selección de cadena sin modelo de lenguaje, proporción de cadenas aceptables (modelo sin conocimiento de los casos de prueba):

| | Sin Stundenleser | Con Stundenleser |
|---|---|---|
| Conjunto de verificación y nuevo (291) | 68 % | 74 % (p = 0,08, no significativo) |
| Situaciones raras (234, sintéticas) | 29 % | 59 % |

Tiempo de lectura por texto en CPU de portátil con 4 hilos (mediana): fp32 213 ms, int8 108 ms. Memoria del servidor: aproximadamente 1,9 GB (fp32) y 0,9 GB (int8).

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia está pensada para CPU mediante ONNX Runtime.
- Memoria RAM estimada: alrededor de 1,9 GB con `model.onnx` (fp32) y 0,9 GB con `model.int8.onnx`.
- GPU recomendadas: no disponibles ni necesarias; el modelo está optimizado para ejecución en CPU.
- Cabe en cualquier portátil moderno con 4 GB de RAM libre; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, etc.), integrable en aplicaciones de escritorio o servidores ligeros. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: mediana de 213 ms (fp32) y 108 ms (int8) por texto en CPU de portátil con 4 hilos.
- Tamaño del repositorio: 1,7 GB (incluye ambas variantes ONNX, tokenizer y metadatos).

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes en la información disponible. Como referencia estructural, el modelo se apoya en `deepset/gbert-large` (encoder alemán de deepset), pero no se dispone de datos de rendimiento de ese modelo base en esta tarea concreta ni de otros clasificadores multietiqueta de planificación docente con los que comparar parámetros, contexto y licencia.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FMT-Stundenleser (gbert-large) | No disponible (base `deepset/gbert-large`) | 384 tokens | Clasificación multietiqueta de sesiones lectivas en alemán | MIT | Hugging Face, ONNX |
| `deepset/gbert-large` | No disponible | No disponible | Encoder alemán de propósito general | MIT | Hugging Face |
| Alternativas específicas de clasificación didáctica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La precisión de lectura varía mucho entre características: en el conjunto de prueba va de 0,42 (acción de aprendizaje) a 0,98 (fase previa). En función de la sesión y fase previa la métrica es poco informativa porque una clase domina casi siempre.
- `model.int8.onnx` es más pequeño y rápido, pero lee peor; el autor recomienda `model.onnx`.
- Solo admite textos en alemán y únicamente las clases definidas en `koepfe.json`; no generaliza a otros dominios ni idiomas.
- El modelo publicado está entrenado sobre los 1200 casos disponibles y no tiene casos no vistos; las cifras reportadas provienen de modelos entrenados sin los casos evaluados y con una lista de clases ligeramente anterior, por lo que deben interpretarse como estimaciones.
- Las etiquetas objetivo provienen mayoritariamente de lecturas de Claude Haiku, no de juicio humano, lo que introduce sesgos del modelo generador en el etiquetado.
- Los resultados son propuestas para la planificación; el modelo no está pensado para evaluar personas ni sesiones docentes.
- La mejora en la selección de cadena sobre el conjunto de verificación (68 % a 74 %) no es estadísticamente significativa (p = 0,08); solo la mejora en situaciones raras sintéticas (29 % a 59 %) es clara.
- Restricciones de licencia: MIT, igual que el modelo base; debe conservarse el aviso de copyright de deepset incluido en `LICENSE`.
- La aplicación que consume el modelo debe aplicar un umbral de probabilidad (el autor sugiere 0,5) antes de aceptar una etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JanSchachtschabel/fmt-stundenleser-gbert-large
- Repositorio del proyecto (Taxonomía de Métodos Facetada): https://github.com/janschachtschabel/Facettierte-Methodentaxonomie
- Informe de mediciones, sección 3.13: https://github.com/janschachtschabel/Facettierte-Methodentaxonomie/blob/main/docs/qualitaet/2026-12-17-kettenfix-messungen.md
- Modelo base: https://huggingface.co/deepset/gbert-large
