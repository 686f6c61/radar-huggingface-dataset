# mistok/leleka-1

## Resumen

Leleka (`leleka-1`) es un modelo de reconocimiento de escritura manuscrita (HTR) y búsqueda de palabras (*word spotting*) desarrollado por Mistok para localizar personas concretas en libros de registro civil (RACS) soviéticos de las décadas de 1920 a 1940. El problema que resuelve es muy específico: dado un escaneo de 300 a 600 páginas manuscritas, el modelo identifica las 5 páginas donde es más probable encontrar un apellido y nombre determinados, reduciendo la lectura manual de cientos de páginas a unas pocas.

No es un modelo generativo de texto libre ni un transcriptor completo: el autor indica explícitamente que en caligrafías desconocidas comete aproximadamente un error cada diez letras, lo que basta para localizar una página pero no para transcribir el documento. Se construye sobre `Hukyl/parseq-b-rukopys`, un modelo PARSeq-B de reconocimiento de texto en imagen, afinado con unos 15.000 palabras manuscritas procedentes de 94 libros del fondo R-5634 del Archivo Estatal de la Región de Kiev (DAKO).

El paquete incluye tres componentes: `reader.pt` (lector de palabras basado en PARSeq-B), `frames.pt` (detector de palabras manuscritas basado en Faster R-CNN de torchvision) y `search.py` (script que encadena detección, lectura e indexación para devolver páginas candidatas). Es relevante para investigadores de genealogía y archivistas que trabajan con fondos ucranianos y rusos de ese período.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq-B (lector de palabras, transformer encoder-decoder con decodificación permutada) + Faster R-CNN (detector de palabras, torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk), ruso (ru) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | checkpoints PyTorch (`reader.pt`, `frames.pt`) |

## Arquitectura y entrenamiento

El sistema combina dos etapas. Primero, un detector Faster R-CNN (implementación de torchvision) localiza las regiones de palabra manuscrita en cada página escaneada (`frames.pt`). Después, un lector PARSeq-B (`reader.pt`) convierte cada recorte en texto; PARSeq es un transformer encoder-decoder que decodifica la secuencia en orden permutado, lo que lo hace robusto a la variabilidad de la escritura manuscrita. El lector se inicializa desde `Hukyl/parseq-b-rukopys` y se afina con aproximadamente 15.000 palabras extraídas de 94 libros del fondo R-5634 del DAKO.

El autor no detalla el número de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO (no aplica en un modelo de reconocimiento). La procedencia de datos declarada incluye los conjuntos Rukopys (CC BY 4.0), UkrHandwritten (CC BY-SA 4.0), Cyrillic Handwriting Dataset (CC0), school_notebooks_RU (MIT) y dos conjuntos sintéticos (Apache-2.0 y MIT), además de los escaneos propios del DAKO, que no se publican. El código PARSeq es Apache-2.0 y torchvision BSD-3-Clause. La innovación principal no es arquitectónica sino de aplicación: el índice de palabras permite pasar de leer 500 páginas a leer 5.

## Capacidades

- Detección de regiones de palabra manuscrita en páginas escaneadas de libros de registro civil.
- Reconocimiento de palabras manuscritas en cirílico (ucraniano y ruso) con un error por carácter del 9,1 % en palabras no vistas.
- Búsqueda de personas por apellido y nombre sobre un libro completo, devolviendo páginas ordenadas por puntuación de confianza.
- Procesamiento de PDF, carpetas de escaneos o referencias directas al archivo DAKO (por ejemplo `dako:R-5634/1/629`), con descarga automática de los escaneos desde el sitio del archivo.
- Indexación reutilizable: la primera pasada sobre un libro es lenta, pero las búsquedas posteriores en el mismo libro son rápidas.
- Manejo de formularios a doble cara: si una página solo contiene la firma con el apellido, el acto está en la página anterior.
- No soporta tool calling, agentes, visión general, audio ni modo de razonamiento; es un pipeline especializado de imagen a texto.

## Casos de uso

- Búsqueda genealógica en libros RACS: un investigador introduce "Kovalenko María" y el modelo devuelve las 5 páginas candidatas de un libro de 450 páginas, reduciendo drásticamente el tiempo de revisión manual.
- Digitalización asistida de fondos de archivo: los archivos pueden indexar por apellido libros completos sin transcribirlos, generando un buscador interno sobre las colecciones escaneadas.
- Priorización de revisiones en proyectos de crowdsourcing: los voluntarios reciben solo las páginas candidatas en lugar del libro completo, lo que multiplica el rendimiento por persona.
- Verificación de hipótesis de parentesco: dado un apellido poco frecuente, el modelo permite confirmar en minutos si aparece en un libro concreto y en qué páginas.
- Integración con la herramienta Nyshporka: el checkpoint `reader.pt` mantiene el formato de PARSeq, por lo que puede sustituir al motor Pysar v32 dentro de ese ecosistema.
- Procesamiento por lotes de varias personas sobre el mismo libro: el script acepta varias consultas "Apellido Nombre" y reutiliza el índice, útil para reconstruir una familia completa en un solo libro.
- Análisis de series documentales: comparar la frecuencia de un apellido entre libros de nacimiento, matrimonio y defunción de un mismo fondo para estudiar dinámicas demográficas.

## Benchmarks y rendimiento

Resultados declarados por el autor, verificados a ojo sobre tres libros del DAKO nunca usados en entrenamiento (131 personas):

| Libro DAKO | Años, actos | Personas | En la 1.ª página | Entre las 5 primeras |
|---|---|---|---|---|
| R-5634/1/628 | 1930, nacimientos | 65 | 53 | 64 (98 %) |
| R-5634/1/599 | 1926, nacimientos | 36 | 28 | 36 (100 %) |
| R-5634/1/634 | 1931, matrimonios | 30 | 25 | 28 (93 %), 30 con regla de reverso |
| Total | | 131 | 81 % | 98 % |

Comparación con Nyshporka 0.53.0 en el mismo libro R-5634/1/628 (64 personas):

| Sistema | En la 1.ª página | Entre las 5 primeras |
|---|---|---|
| Leleka | 53 (83 %) | 64 (100 %) |
| Nyshporka 0.53.0, solo apellido | 21 (33 %) | 40 (63 %) |
| Nyshporka 0.53.0, apellido + nombre (`--with`) | 17 (27 %) | 33 (52 %) |

Lectura de palabras aisladas (219 palabras de dos libros no vistos, transcritas por una persona):

| Modelo | Error por carácter | Palabra completa correcta |
|---|---|---|
| Leleka | 9,1 % | 72,6 % |
| Pysar v32 (Nyshporka 0.53.0) | 25,1 % | 41,6 % |
| Hukyl/parseq-b-rukopys (base sin afinar) | 21,9 % | 47,5 % |

El autor indica que no se generaron nombres inventados en esa muestra de palabras. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB y el pipeline incluye Faster R-CNN más PARSeq-B, por lo que se estima un consumo moderado, apto para GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: el autor menciona que en tarjeta gráfica un libro de 450 páginas tarda 2-3 minutos; no especifica modelo de GPU.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo y la naturaleza de los modelos, pero no confirmado por el autor.
- Despliegue: script Python propio (`search.py`) con dependencias en `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia: 2-3 minutos por libro de 450 páginas en GPU; la primera pasada en CPU es más lenta, pero las búsquedas repetidas sobre el mismo libro son rápidas gracias al índice.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Error por carácter | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leleka (`leleka-1`) | HTR + word spotting sobre PARSeq-B | uk, ru | 9,1 % | CC BY-SA 4.0 | Hugging Face |
| Hukyl/parseq-b-rukopys | HTR (modelo base) | uk, ru | 21,9 % | CC BY-SA 4.0 | Hugging Face |
| Pysar v32 (Nyshporka 0.53.0) | HTR dentro de suite de archivo | uk, ru | 25,1 % | no disponible | Distribuido con Nyshporka |
| Nyshporka (suite completa) | Pipeline de búsqueda en libros métricos | uk, ru | no comparable directamente | no disponible | Software propio |

La comparación directa con Nyshporka en búsqueda de personas sobre formularios RACS favorece claramente a Leleka (83 % frente a 33 % en la primera página), si bien el autor advierte que no se compararon los libros métricos de los siglos XVIII-XIX, terreno principal de Nyshporka.

## Limitaciones y advertencias

- Solo se ha validado en libros RACS de 1924-1940 del Archivo Estatal de la Región de Kiev; otros archivos y libros métricos de los siglos XVIII-XIX no se han probado.
- En revistas de los años 1920 con escritura cursiva rusa y varios actos por página, la persona aparece entre las 5 primeras páginas en el 81 % de los casos, por debajo del rendimiento general.
- No es un transcriptor fiable: el error por carácter del 9,1 % implica que no debe usarse para generar transcripciones completas ni para citas textuales.
- Los apellidos frecuentes (Bondarenko, Savchenko) aparecen en muchas páginas; es necesario proporcionar también el nombre para desambiguar.
- Riesgo de alucinación bajo en la muestra evaluada (el autor no observó nombres inventados), pero no se ha medido a gran escala.
- Sesgos geográficos y temporales: el entrenamiento se limita a un fondo y una región concretos; el rendimiento en otras caligrafías puede degradarse.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar las obligaciones de compartir-al-igual en productos propietarios.
- Los escaneos de entrenamiento no se publican, solo los pesos, lo que limita la reproducibilidad completa.
- El modelo no incluye capacidades de razonamiento, tool calling ni generación libre; cualquier uso fuera de búsqueda de palabras en imágenes requiere adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mistok/leleka-1
- Modelo base: https://huggingface.co/Hukyl/parseq-b-rukopys
- Modelo relacionado del mismo autor base: https://huggingface.co/Hukyl/parseq-b-cyrillic-handwritten
- Sitio del proyecto Mistok: https://mistok.wiki
- Ejemplo de escaneo del DAKO (fondo R-5634/1/629): https://opisi.dako.gov.ua/scans/Fond_R-5634/opys_1/R5634_1_629/image00001.jpg
- Repositorio PARSeq (código, Apache-2.0): https://github.com/baudm/parseq
- Torchvision (Faster R-CNN, BSD-3-Clause): https://github.com/pytorch/vision
