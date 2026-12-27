# laurelthejas/c-caption-transformer

## Resumen

C-Caption Transformer es un modelo de lenguaje decoder-only entrenado desde cero por el autor independiente laurelthejas, especializado en generar programas en C a partir de descripciones en ingles, explicar codigo C paso a paso, responder preguntas sobre C y reparar errores de compilacion. El repositorio publica tres versiones: un modelo de 11,1 M parametros a nivel de caracter, otro de 20,3 M tambien a nivel de caracter y una version 3 de 99,2 M parametros con tokenizacion sub-word de 8.192 unidades. Se distribuye en formato safetensors con licencia MIT y un tamano de repositorio de 1,3 GB.

La propuesta es relevante para desarrolladores e investigadores que quieren estudiar el ciclo completo de construccion de un modelo de lenguaje (dataset, tokenizador, entrenamiento, evaluacion y aplicacion) con recursos economicos: las tres versiones se entrenaron en GPUs gratuitas (Google Colab T4 y Kaggle con dos T4). Su ambito es deliberadamente acotado a programacion y explicacion de C, con contexto de 2.048 unidades y soporte exclusivo de ingles.

El modelo esta pensado para tareas de generacion de codigo C, planes de pasos, explicaciones y control de calidad en un espacio de dominio cerrado, con un formato de texto propio basado en comentarios de estilo C y un delimitador `// END` que marca el fin de cada respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero) |
| Parametros totales | 11,1 M (v1) / 20,3 M (v2) / 99,2 M (v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 caracteres (v1) / 2.048 caracteres (v2) / 2.048 sub-words (v3) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`c_caption_transformer.safetensors`), acompanado de `config.json`, `SHA256SUMS.txt`; en v3 tambien `tokenizer.json` |

Detalles de cada version:

| Version | Capas | Cabezas | Dimension (width) | Unidad de texto | Pasos de entrenamiento | Perdida de validacion |
|---|---|---|---|---|---|---|
| v1 (carpeta principal) | 6 | 6 | 384 | Caracteres (92) | 8.000 | 0,054 por caracter |
| v2 (`v2/`) | 8 | 7 | 448 | Caracteres (92) | 24.000 | 0,042 por caracter |
| v3 (`v3/`) | 12 | 12 | 768 | Sub-words (8.192) | 59.500 | 0,105 por sub-word |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional, sin atencion dispersa ni arquitecturas hibridas, implementado en PyTorch y entrenado desde cero. La version recomendada (v3) utiliza 12 capas, 12 cabezas de atencion y una dimension de modelo de 768, con un vocabulario sub-word de 8.192 unidades y una ventana de 2.048 tokens. Las versiones 1 y 2 operan a nivel de caracter con un vocabulario de 92 simbolos y ventanas de 1.024 y 2.048 caracteres respectivamente. El model card advierte que la perdida de la v3 no es comparable con la de las v1 y v2 porque una sub-word contiene mas texto que un caracter.

El entrenamiento se realizo sin RLHF ni DPO documentados: los datos son el `laurelthejas/c-caption-dataset`, un corpus sintetico de programas C con captions en ingles, preguntas y respuestas, y casos con errores de compilacion. La v1 uso 10.000 programas y 876 pares pregunta-respuesta; la v2 unos 141.000 programas; la v3 alrededor de 581.000 programas sobre mas de 470 tipos de tarea y 118.076 preguntas y respuestas. El modelo genera el plan, el codigo y la explicacion como una continuacion de texto, delimitando la salida con `// END`.

## Capacidades

- Generacion de codigo C a partir de una caption en ingles: produce un plan de pasos, el programa y una explicacion.
- Composicion de tareas: escribe programas que combinan varias habilidades (ordenacion, grafos, graficos, entre otras).
- Cobertura tematica de la v3: estadistica, metodos numericos, algebra lineal, transformadas, procesado de imagen, vision por computador, procesado de lenguaje, aprendizaje profundo, IA generativa y agentica, aprendizaje por refuerzo, logica difusa, dispositivos embebidos y robotica.
- Explicacion de codigo C paso a paso, siguiendo los valores de las variables.
- Respuesta a preguntas sobre C y temas relacionados.
- Reparacion de errores de compilacion a partir del codigo defectuoso, cubriendo 15 tipos de error.
- Reconocimiento de temas fuera de su ambito de entrenamiento.
- Formato de interaccion textual basado en comentarios: prefijos como `/* Caption: ... */`, `/* Question: ... */`, `/* Answer:`, `/* Explanation:` y bloques de codigo erroneo con numeracion de linea.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento interno con etiquetas think.

## Casos de uso

- Generacion de programas C a partir de especificaciones en ingles: el modelo transforma una caption en un plan, codigo compilable y una explicacion; es adecuado para prototipos docentes y ejercicios de programacion.
- Explicacion guiada de codigo existente: con el prefijo `/* Explanation:` tras el codigo, el modelo recorre los valores paso a paso, util en revisiones de codigo y material didactico siempre que el programa sea de dominio C.
- Reparacion de errores de compilacion en un pipeline de preproduccion: se le pasa el codigo fallido con numeracion de linea y devuelve una version corregida, con cobertura documentada de 15 tipos de error.
- Asistente de preguntas sobre la biblioteca estandar de C: respuesta al prefijo `/* Question: ... */` para consultas como el uso de `malloc`, limitado al vocabulario de C.
- Generacion de ejercicios y soluciones en un entorno de aprendizaje: la combinacion caption + plan + codigo + explicacion con una ventana de 2.048 sub-words permite prototipos de guia interactiva sobre temas matematicos y de vision por computador.
- Composicion de programas con varias habilidades: tareas como ordenacion mas grafos o graficos dentro de un mismo programa, util como generador de ejercicios integradores.
- Rechazo de consultas fuera de dominio: el modelo detecta temas no presentes en su entrenamiento y lo indica, lo que permite usar un filtro de alcance en una aplicacion docente.

## Benchmarks y rendimiento

Resultados publicados en el model card para la version 3. Cada programa se compilo y ejecuto, contando como correcto solo si la salida impresa coincidia exactamente; la evaluacion cubre 951 peticiones de prueba, incluidas las que dejan valores abiertos.

| Prueba | Resultado |
|---|---|
| Peticiones similares a los datos de entrenamiento | 81 % correctas al primer intento, 87 % cuando responde |
| Peticiones excluidas del entrenamiento (temas anteriores) | 68 % al primer intento, 83 % cuando responde |
| Peticiones excluidas del entrenamiento (14 areas mas recientes) | 86 % al primer intento, 91 % cuando responde |
| Programas que combinan varias habilidades | 74 % al primer intento, 87 % cuando responde |
| Programas con error de compilacion, reparados solo con el codigo | 63 de 100 |
| Errores de compilacion de 9 tipos mas nuevos, reparados | 113 de 135 |
| Explicaciones de programas combinados, con ejecucion del programa | 66 % enuncian correctamente todos los resultados |
| Explicaciones solo a partir del codigo | 44 % enuncian correctamente todos los resultados |
| Preguntas sobre C | 30 de 30 en las formulaciones del dataset; 28 % en el tema correcto con formulaciones nuevas |
| Temas fuera del entrenamiento reconocidos como tales | 63 de 80 |

El model card indica que los resultados de las tres versiones se recogen en `VERSIONS.md` del repositorio de GitHub, pero no se facilitan cifras comparativas de otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (v3, 99,2 M parametros en pesos de precision completa): en torno a 400 MB para los pesos mas el espacio de activaciones y cache KV para 2.048 tokens, muy inferior a 1 GB en la practica; las versiones v1 y v2, de 11,1 M y 20,3 M, ocupan decenas de MB.
- El model card afirma explicitamente que el modelo "runs on a laptop": esta disenado para ejecutarse en CPU, y la API documentada permite `CCaptionModel(..., "cpu")` o `"cuda"`.
- GPU recomendadas: no se documentan requisitos especificos; el entrenamiento de v1 y v2 se hizo con una sola T4 en Google Colab y el de v3 con dos T4 en Kaggle. Cualquier GPU consumer moderna con al menos 4 GB de VRAM puede alojar la inferencia.
- Cabe sin problema en GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue documentadas: la biblioteca `c_caption_model` del repositorio de GitHub junto con `requirements.txt`, y la aplicacion incluida que genera varios programas por peticion, los ejecuta y muestra uno cuando la mayoria coincide. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al tamano del modelo se le presupone ejecucion interactiva en CPU, pero no hay cifras publicadas.
- Descarga recomendada: `hf download laurelthejas/c-caption-transformer --include "v3/*" --local-dir weights --revision 5732d16999f3d64beaec7c70d9a7543cdef68ee3` para fijar los archivos evaluados.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de la misma categoria en la informacion disponible. Las alternativas mas proximas por enfoque (modelos pequenos de generacion de codigo entrenados desde cero) no aparecen evaluadas en el model card. Como referencia interna, la tabla de versiones del propio autor es la siguiente:

| Criterio | v1 | v2 | v3 |
|---|---|---|---|
| Parametros | 11,1 M | 20,3 M | 99,2 M |
| Contexto | 1.024 caracteres | 2.048 caracteres | 2.048 sub-words |
| Entrada | Caracteres (92) | Caracteres (92) | Sub-words (8.192) |
| Datos de entrenamiento | 10.000 programas + 876 pares Q&A | ~141.000 programas | ~581.000 programas, >470 tareas y 118.076 Q&A |
| Hardware de entrenamiento | Colab, 1 T4 | Colab, 1 T4 | Kaggle, 2 T4 |
| Perdida de validacion | 0,054 / caracter | 0,042 / caracter | 0,105 / sub-word |
| Recomendacion del autor | Aprendizaje y experimentos | Aprendizaje y experimentos | Uso general (recomendado) |

## Limitaciones y advertencias

- Dominio cerrado: el modelo solo es fiable en los mas de 470 tipos de tarea del dataset; ante otras tareas puede generar el programa mas parecido de su entrenamiento.
- Alucinacion y correccion aparente: un programa puede compilar pero producir una salida distinta de la solicitada; el autor recomienda ejecutarlo como comprobacion.
- Explicaciones: las cifras son mas fiables cuando se ejecuta el programa ademas de explicarlo (66 % frente a 44 % de exito en la enumeracion correcta de resultados).
- Preguntas abiertas: en formulaciones nuevas, solo el 28 % responde sobre el tema correcto, frente al 30 de 30 en las formulaciones del dataset.
- Idioma: soporte exclusivo de ingles; no hay entrenamiento documentado en castellano ni en otros idiomas.
- Contexto limitado: 2.048 sub-words en la v3 (1.024 y 2.048 caracteres en v1 y v2), adecuado para programas cortos o medianos, no para ficheros grandes.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero no implica garantias ni responsabilidad del autor.
- Repositorio: las tres versiones conviven en el mismo repo (1,3 GB); hay que descargar la carpeta concreta y mantener juntos pesos, `config.json`, `SHA256SUMS.txt` y, en v3, `tokenizer.json`.
- Sin datos publicados sobre sesgos, latencia, cuantizacion ni despliegue en infraestructura de produccion; el modelo esta orientado a estudio y experimentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurelthejas/c-caption-transformer
- Repositorio de codigo, notebooks, generadores de dataset y aplicacion: https://github.com/laurelthejas/c-caption-transformer
- Dataset de entrenamiento y archivos de prueba: https://huggingface.co/datasets/laurelthejas/c-caption-dataset
- Comparativa de las tres versiones: https://github.com/laurelthejas/c-caption-transformer/blob/main/VERSIONS.md
