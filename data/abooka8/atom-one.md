# abooka8/ATOM-ONE

## Resumen

ATOM-ONE es un asistente local compuesto por una aplicación de software y un modelo de lenguaje de 4,5 mil millones de parámetros (ATOM-5B-Instruct-v1.1, descargado por separado). Lo desarrolla el usuario de Hugging Face abooka8 y está publicado con licencia Apache 2.0. La versión actual del repositorio de la aplicación es la 0.4, aunque la evaluación principal publicada corresponde a la versión 0.3 del programa combinada con el modelo ATOM-5B v1.1.

El sistema resuelve un problema concreto: reducir los errores de los modelos pequeños en tareas que requieren exactitud (cálculos, búsqueda de hechos y consulta de documentos) mediante un orquestador que expone herramientas deterministas al modelo: calculadora, sandbox de Python con bubblewrap, búsqueda en Wikipedia (en línea o con una copia local offline de unos 24 GB) y recuperación sobre PDF, .docx y texto plano con referencias a la página o sección de origen. La interfaz web está en ruso y el modelo responde en ruso e inglés.

Es relevante para desarrolladores que quieren un asistente que funcione íntegramente en local, con pesos en formato GGUF y ejecución mediante llama.cpp, sin depender de APIs externas. El modelo base es un fine-tuning de ATOM-5B-Instruct-v1.1, cuyos detalles de arquitectura y entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: abooka8/ATOM-5B-Instruct-v1.1; inferencia con llama.cpp) |
| Parametros totales | 4,5 mil millones (según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (límite de evaluación: 1.536 tokens escritos como máximo) |
| Tipos de cuantizacion | Q8_0 (GGUF); el resto no disponible |
| Idiomas soportados | ruso (ru) e inglés (en); interfaz web en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo descargado por separado desde abooka8/ATOM-5B-Instruct-v1.1) |

Nota: este repositorio (abooka8/ATOM-ONE) contiene el programa orquestador, no los pesos. El modelo debe descargarse del repositorio base.

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura interna del modelo (tipo de transformer, número de capas, cabezas de atención, datos de entrenamiento, tokens de preentrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO). Lo único que se indica es que se trata de un modelo de 4,5 mil millones de parámetros, fine-tuning de ATOM-5B-Instruct-v1.1, y que se ejecuta con llama.cpp en formato GGUF Q8_0.

La innovación destacable no está en el modelo sino en el programa que lo controla: el orquestador intercepta las peticiones del modelo y las redirige a herramientas deterministas (calculadora, sandbox de Python sin red mediante bubblewrap, búsqueda en Wikipedia y recuperación sobre documentos). Incluye además un módulo de reintento (`atom_retry.py`) que ejecuta el código generado contra los ejemplos de la propia pregunta y solicita una nueva tentativa si falla, y un sistema de avisos que marca números que no aparecen en los pasajes recuperados.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Cálculo exacto mediante llamada a calculadora o a un sandbox de Python, en lugar de estimar aritmética.
- Búsqueda de hechos en Wikipedia: copia local offline del dump de ruwiki o consulta a wikipedia.org (desactivable con `--offline`).
- Respuesta sobre documentos propios en PDF, DOCX y texto plano, con enlace a la página o sección fuente.
- Detección de preguntas cuya respuesta no está en el documento, devolviendo la indicación explícita de que no se encuentra.
- Verificación de código generado contra los ejemplos de la pregunta, con reintento automático en caso de fallo.
- Llamada a herramientas (tool calling) orquestada por el programa, no de forma autónoma por el modelo.
- Recuperación semántica opcional en archivos largos usando Qwen3-Embedding-0.6B en GGUF Q8_0 (unos 3 GB adicionales).
- Interfaz web local en `http://127.0.0.1:8765` y modo consola (`atom_one.py`).
- Modo servidor con socket UNIX y reenvío SSH para despliegues multiusuario.

## Casos de uso

- Atención al cliente interna sobre documentación corporativa: el sistema responde consultas sobre manuales PDF y DOCX citando la página o la sección exacta, con aviso cuando la cifra no aparece en el extracto recuperado, lo que permite auditar la respuesta.
- Cálculos auditables en procesos financieros o administrativos: el modelo delega en la calculadora o en Python sandbox en lugar de estimar, reduciendo errores aritméticos en informes o presupuestos.
- Asistencia en programación con verificación: para preguntas con ejemplos de entrada y salida, `atom_retry.py` ejecuta el código generado y reitera la petición si no pasa, lo que es útil en tareas de nivel junior o en tests documentados.
- Consulta off-line de la Wikipedia rusa: con la copia local de 24 GB el asistente funciona sin salida a Internet, adecuado para entornos de red aislada o administraciones públicas.
- Redacción de cartas y escritos a partir de un documento base: el sistema extrae el contenido del DOCX o PDF de referencia y genera el borrador citando la sección, con la advertencia de revisar números de expediente o acuerdos antes de firmar.
- Resumen de informes extensos: con búsqueda semántica activada por Qwen3-Embedding-0.6B, procesa un PDF de 392 páginas con precisión de 36/40 en respuestas localizadas y advierte cuando el resumen solo cubre parte de las páginas.
- Despliegue en servidores compartidos con acceso restringido: el modo socket UNIX con túnel SSH permite servir el asistente a un solo usuario sin exponer el puerto HTTP a otros usuarios del mismo equipo.

## Benchmarks y rendimiento

Evaluación de la versión 0.3 del programa con 234 preguntas nuevas en ruso sobre 11 temas. Todos los sistemas usaron pesos F16, temperatura 0 y un máximo de 1.536 tokens escritos. El autor advierte que las preguntas las generó otro modelo de IA, las revisó un segundo modelo y no se publican.

| Sistema | Correctas de 234 |
|---|---:|
| ATOM-ONE 0.3 + ATOM-5B v1.1 | 210 |
| ATOM-ONE 0.3 + Qwen3.5-4B | 210 |
| ATOM-ONE 0.1 + ATOM-5B v1.1 | 198 |
| ATOM-5B v1.1 solo | 183 |
| Qwen3.5-4B solo | 182 |

Lectura de la tabla según la propia model card: la mejora proviene del programa, no del modelo, porque Qwen3.5-4B dentro del orquestador puntúa igual (210). La versión 0.4 añadió soporte de archivos y correcciones menores, pero no se ha evaluado en un examen nuevo. Las comparaciones modelo solo frente a modelo con herramientas no miden inteligencia del modelo.

Evaluación de archivos con 40 preguntas nuevas sobre cinco documentos inventados. La corrección fue manual porque la verificación automática rechazó respuestas válidas por motivos gramaticales (marcó 36, 35 y 34 correctas):

| Ubicación de la respuesta | Correctas de 40 |
|---|---:|
| Documento Word | 39 |
| PDF | 37 |
| Mismo material en un PDF de 392 páginas | 36 |

Las 6 preguntas cuya respuesta no estaba en el documento recibieron el aviso de "no está en el archivo" en todos los formatos. Las reglas de respuesta se ajustaron ligeramente después de esta prueba.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB con el modelo Q8_0 cargado y la interfaz abierta; el modelo de búsqueda (Qwen3-Embedding-0.6B Q8_0) añade unos 3 GB tras el primer archivo largo. La opción `--slots 1` reduce el consumo.
- GPU probadas: el autor indica haberlo probado en un único servidor con tarjetas NVIDIA. No se especifica el modelo exacto de GPU.
- Cabe en GPU de consumo: por el consumo de 7 GB más ~3 GB opcionales, es viable en GPUs consumer con 12–16 GB de VRAM (por ejemplo, RTX 4090), aunque no se han publicado pruebas concretas para esos modelos.
- Entorno obligatorio: Linux, Python 3.12 o superior, llama.cpp (probado con el commit `64812a72b`) y bubblewrap. No funciona en Windows ni en macOS.
- Opciones de despliegue: llama-server de llama.cpp lanzado desde `chat.py` (interfaz web) o desde `atom_one.py` (consola). No se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco adicional: copia local de Wikipedia rusa de unos 24 GB (construcción con 40 procesos en 44 minutos).
- Apagado automático: el programa se detiene tras 30 minutos sin preguntas; `--idle 0` lo mantiene activo.

## Comparativa con modelos similares

| Aspecto | ATOM-ONE + ATOM-5B v1.1 | Qwen3.5-4B (solo) | ATOM-5B v1.1 (solo) |
|---|---|---|---|
| Parámetros | 4,5B | no disponible en la información | 4,5B |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Resultado en el examen de 234 preguntas en ruso | 210 correctas | 182 correctas | 183 correctas |
| Herramientas integradas | Sí (calculadora, Python sandbox, Wikipedia, RAG documental) | No en la prueba | No en la prueba |
| Licencia | Apache 2.0 (programa y modelo) | no disponible en la información | Apache 2.0 |
| Disponibilidad | Hugging Face, peso GGUF Q8_0 | no disponible en la información | Hugging Face, GGUF Q8_0 |

Advertencia importante del propio autor: dentro del orquestador, Qwen3.5-4B obtiene también 210/234, de modo que el comparativo mide el efecto del programa. Otros modelos de 4–5B comparables no se han incluido en la documentación proporcionada.

## Limitaciones y advertencias

- Comete errores, especialmente en nombres propios y títulos; el autor recomienda verificar en la fuente cualquier dato relevante.
- Los documentos legales o cartas generados a partir de un archivo deben releerse: en una prueba produjo un número de acuerdo erróneo.
- No lee escaneos ni fotografías; los .doc antiguos deben convertirse a .docx previamente.
- Los números de página de archivos Word solo aparecen si Word los guardó; en caso contrario se muestra únicamente la sección.
- Los resúmenes de archivos muy largos utilizan solo parte de las páginas, con una advertencia visible en la interfaz.
- El código generado y los archivos del usuario se abren en un sandbox de bubblewrap sin red: reduce el riesgo pero no lo elimina.
- No funciona en Windows ni en macOS.
- Sin copia offline de Wikipedia, las palabras de la búsqueda se envían a wikipedia.org; la opción `--offline` desactiva esa salida de red.
- La interfaz web escucha por defecto en `127.0.0.1:8765`, pero en equipos compartidos otros usuarios locales pueden acceder al puerto; se recomienda el modo socket UNIX con túnel SSH.
- La evaluación principal (234 preguntas) corresponde a la versión 0.3 del programa combinada con ATOM-5B v1.1 y fue redactada por un modelo de IA, no por humanos; la versión 0.4 no tiene examen nuevo.
- La licencia del programa y del modelo es Apache 2.0, sin restricciones comerciales conocidas, pero la textura de la Wikipedia local está sujeta a CC BY-SA 4.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de redacción, por lo que el nivel de validación externa es bajo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abooka8/ATOM-ONE
- Modelo base: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1
- llama.cpp (commit de referencia `64812a72b`): https://github.com/ggml-org/llama.cpp
- Modelo de embeddings opcional: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF
- Volcados de Wikipedia rusa: https://dumps.wikimedia.org/ruwiki/latest/ruwiki-latest-pages-articles-multistream.xml.bz2 y https://dumps.wikimedia.org/ruwiki/latest/ruwiki-latest-pages-articles-multistream-index.txt.bz2
