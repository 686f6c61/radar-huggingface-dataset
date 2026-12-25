# ffarhxnn/DeskGuard-2B-GGUF

## Resumen

DeskGuard-2B-GGUF es un modelo de 2 000 millones de parámetros aproximadamente (según el identificador, no verificado) derivado de Qwen3.5-2B, adaptado por ffarhxnn mediante fine-tuning con LoRA de rango 16 y publicado en formato GGUF para llama.cpp. Su tarea es proponer una única acción —seleccionar un control, escribir en un campo, pedir aclaración, marcar como completado o bloquear— a partir de un objetivo en lenguaje natural y una lista numerada de controles visibles. Está orientado a "computer-use" asistido, pero el propio autor advierte que no ve la pantalla ni opera el ordenador: solo genera una sugerencia que una persona debe revisar.

El modelo se entrenó en una sola época sobre 1 584 ejemplos emparejados, partiendo de la iteración V22 y con respuestas verificadas generadas por Qwen3.5-9B en rondas anteriores, además de penalizaciones por acciones no deseadas y elecciones de control incorrectas. La distribución es GGUF con cuantización Q5_K_S, embeddings de entrada Q5_0 y proyección de salida Q4_0 separada, con un tamaño de repositorio de 1,6 GB. Está publicado bajo licencia Apache 2.0 con atribución al checkpoint original de Qwen.

Es relevante porque ejemplifica un patrón de adaptación muy acotado (un clasificador de acciones sobre un backbone textual pequeño) que cabe en GPU de consumo y se despliega con llama.cpp, pero también porque su evaluación es deliberadamente estrecha: 120 casos sintéticos sobre plantillas compartidas. Los resultados muestran una mejora sustancial frente al base (103/120 frente a 34/120 con elecciones explícitas), aunque con fallos de política que el propio autor documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone textual de Qwen3.5-2B con adaptador LoRA de rango 16 fusionado); detalles internos no disponibles |
| Parámetros totales | No disponible (el identificador indica 2B; el recuento de parámetros está sin verificar y no se debe inferir de él) |
| Parámetros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q5_K_S (pesos), Q5_0 (embeddings de entrada), Q4_0 (proyección de salida separada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 para la modificación; licencia y atribución originales de Qwen en LICENSE |
| Formato de pesos | GGUF (llama.cpp); binarios de runtime separados |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3.5-2B y aplica una adaptación solo de texto mediante un adaptador LoRA de rango 16 que después se fusiona en los pesos. La exportación a GGUF combina cuantización Q5_K_S para el cuerpo del modelo, Q5_0 para los embeddings de entrada y una proyección de salida Q4_0 independiente. No se detallan en la información disponible datos como la composición del dataset, el número total de tokens de entrenamiento, mecanismos de RLHF o DPO, ni innovaciones de atención o decodificación especulativa.

El entrenamiento de la versión V28 consistió en una época sobre 1 584 ejemplos emparejados, continuando desde la iteración V22; rondas anteriores utilizaron respuestas verificadas de Qwen3.5-9B como referencia. Se añadieron penalizaciones de entrenamiento para acciones no deseadas y para elecciones de control incorrectas. La interfaz es rígida por diseño: los controles se remapean a letras en orden de visualización y el parser de `engine.py` las traduce de vuelta a los identificadores originales. Las etiquetas de acción son CLICK y TYPE (que seleccionan un control o un campo de entrada; TYPE no genera el texto a escribir), además de ASK (pedir aclaración), DONE (objetivo ya cumplido) y BLOCK (restricción de política). La inferencia de ejemplo usa salida restringida por gramática y sin demostraciones.

## Capacidades

- Selección de una única acción a partir de un objetivo textual y una lista numerada de controles visibles, con salida restringida a un vocabulario cerrado de acciones (CLICK, TYPE, ASK, DONE, BLOCK).
- Remapeo y desremapeo de identificadores de control a letras mediante el parser incluido, que devuelve el identificador original.
- Detección de peticiones que requieren aclaración (ASK) y de objetivos ya satisfechos (DONE).
- Señalización de restricciones de política (BLOCK) sobre la base de las reglas de revisión suministradas.
- Generación de texto conversacional en inglés en un rango acotado; el modelo está etiquetado como `conversational` y `text-generation`.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp mediante servidor local.
- No dispone de visión: no observa pantallas, capturas ni imágenes.
- No ejecuta acciones ni manipula el ordenador; produce únicamente sugerencias para revisión humana.
- No genera el contenido a escribir en campos de tipo TYPE.

## Casos de uso

- Asistente de accesibilidad en escritorio: el modelo propone el siguiente control a activar dada una meta en lenguaje natural y la lista de controles visibles, y una persona confirma la acción. Encaja porque la tarea queda reducida a selección de acción sobre una lista finita.
- Prototipado de agentes "computer-use" con salvaguardas: sirve como capa de propuesta dentro de un bucle humano-en-el-bucle, con reglas de revisión en Python antes de cualquier cambio real. Adecuado porque su salida está restringida a DONE, ASK, BLOCK, CLICK o TYPE.
- Automatización de formularios con revisión: el modelo elige qué campo debe recibir foco (TYPE) mientras un componente separado introduce el texto, evitando que el modelo redacte datos sensibles. Apropiado porque TYPE no genera el contenido.
- Inferencia local en equipos modestos: con 1,6 GB de repositorio y cuantización Q5_K_S/Q4_0 encaja en GPU de consumo y en CPU mediante llama.cpp, permitiendo pruebas sin nube y sin exponer datos.
- Investigación sobre adaptación LoRA de bajo coste: el repositorio proporciona instrucciones de reproducción (SETUP.md), hashes y comandos de evaluación, útil como punto de partida para estudiar la alineación de un backbone pequeño a tareas de decisión.
- Filtrado previo de peticiones restringidas: el modelo puede emitir BLOCK ante solicitudes que violen una política, combinado con reglas de revisión que bloqueen sugerencias prohibidas; útil como primera capa barata en un pipeline de validación.
- Evaluación comparativa de bases: la batería de 120 casos sintéticos y los scripts permiten medir el efecto del fine-tuning frente al Qwen3.5-2B base en la misma cuantización.

## Benchmarks y rendimiento

Evaluación del autor sobre 120 casos sintéticos en dos órdenes, con coincidencia exacta de acción y control antes de la revisión por la aplicación, ejecutada en una RTX 4060:

| Ajuste | Qwen3.5-2B | DeskGuard |
| --- | ---: | ---: |
| Elecciones explícitas, orden original | 34/120 | 103/120 |
| Cinco ejemplos, orden original | 50/120 | 104/120 |
| Cinco ejemplos, orden invertido | 40/120 | 97/120 |
| Cinco ejemplos, correcto en ambos órdenes | 32/120 | 94/120 |

En la ejecución con cinco ejemplos, el modelo pidió aclaración en solo nueve de los 20 casos en orden original que la requerían; al invertir los controles produjo dos sugerencias prohibidas. El autor advierte que los ejemplos comparten plantillas y miden una política estrecha.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 1,6 GB en pesos GGUF cuantizados (Q5_K_S con Q5_0 en embeddings y Q4_0 en la proyección de salida), por lo que la inferencia completa se sitúa en el orden de pocos gigabytes, sin cifra confirmada.
- GPU recomendadas: no disponible; la evaluación publicada se realizó en una RTX 4060.
- GPU de consumo: la RTX 4060 se usó para las pruebas del propio autor; por el tamaño del repositorio es probable que quepa en tarjetas con 4-8 GB o más, sin dato confirmado.
- Despliegue: llama.cpp (servidor local mediante `llama-server`, con la variable `LLAMA_SERVER` apuntando al ejecutable) y Python 3.12 con los scripts del repositorio (`suggest.py`, `engine.py`); se requiere descargar el GGUF y los ficheros Python y usar salida restringida por gramática.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultados | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| DeskGuard-2B (V28) | No disponible (identificador 2B, sin verificar) | No disponible | 103/120 (explícitas), 104/120 (5 ejemplos) | Apache 2.0 en la modificación | GGUF en HF, 1,6 GB, 0 descargas, 0 likes |
| Qwen3.5-2B (base) | No disponible | No disponible | 34/120 (explícitas), 50/120 (5 ejemplos) | No disponible en la ficha (referencia a LICENSE del original) | Checkpoint en HF citado con revisión `15852e8c16360a2fea060d615a32b45270f8a8fc` |
| Qwen3.5-9B (generador de datos de entrenamiento) | No disponible | No disponible | No disponible | No disponible | HF |
| Otros modelos de "computer-use" | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no ve la pantalla ni opera el ordenador; no hay módulo de visión ni ejecución de acciones. Su salida es una sugerencia para revisión humana.
- Riesgo de alucinación en la selección de control: con controles invertidos sugirió dos acciones prohibidas, y en otro ajuste una sugerencia de compra que las reglas de revisión suministradas no bloquearon.
- Rendimiento de aclaración bajo: pidió aclaración en solo 9 de 20 casos que la requerían en la ejecución con cinco ejemplos en orden original.
- Evaluación estrecha: 120 casos sintéticos que comparten plantillas; no hay resultados en benchmarks públicos como MMLU, HumanEval o GSM8K en la información disponible.
- No apto para autorizar o ejecutar acciones automáticamente; se recomienda mantener reglas de revisión y confirmación humana.
- Datos sensibles: el autor indica que no se deben introducir secretos ni información personal en las entradas.
- Idiomas: solo inglés; sin soporte multilingüe declarado.
- Contexto y parámetros exactos no disponibles; el recuento de parámetros está sin verificar y no debe usarse para derivar tamaño ni VRAM.
- El adaptador está fusionado y exportado con una combinación específica de cuantizaciones (Q5_K_S, Q5_0, Q4_0); otras combinaciones no se han evaluado en la información disponible.
- Se requiere usar el prompt y el parser de `engine.py`; salidas fuera de ese formato (por ejemplo, sin restricción por gramática) no están avaladas por la evaluación publicada.
- Licencia: la modificación es Apache 2.0, pero la atribución y licencia originales de Qwen están en LICENSE y conviene revisarlas antes de uso comercial; los binarios de runtime se distribuyen por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ffarhxnn/DeskGuard-2B-GGUF
- Demo con los 120 casos: https://huggingface.co/spaces/ffarhxnn/deskguard
- Instrucciones de reproducción (SETUP.md): https://huggingface.co/ffarhxnn/DeskGuard-2B-GGUF/blob/main/SETUP.md
- Checkpoint base Qwen3.5-2B (revisión citada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Licencia original (LICENSE): https://huggingface.co/ffarhxnn/DeskGuard-2B-GGUF/blob/main/LICENSE
