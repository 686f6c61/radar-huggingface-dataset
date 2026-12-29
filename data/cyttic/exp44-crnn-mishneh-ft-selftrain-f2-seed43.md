# cyttic/exp44-crnn-mishneh-ft-selftrain-f2-seed43

## Resumen

El modelo `cyttic/exp44-crnn-mishneh-ft-selftrain-f2-seed43` es un lector de reconocimiento de texto manuscrito (HTR) basado en una red recurrente convolucional (CRNN) con decodificacion CTC. Lo ha publicado el usuario `cyttic` en Hugging Face como parte de una serie experimental (exp44) centrada en el metodo de "paginas sin etiquetar" (unlabelled-pages) aplicado a manuscritos hebreos. En concreto, es el resultado del ajuste fino (`b_f2_ft_s43`) del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43`, con semilla 43 y fold 2.

El objetivo del modelo es transcribir lineas manuscritas del *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi) a partir de imagenes de linea. La relevancia practica radica en que combina 153 lineas transcritas a mano con 258 lineas pseudo-etiquetadas por un modelo entrenado con solo 2 paginas, una estrategia de autoentrenamiento (self-training) orientada a reducir la dependencia de transcripciones humanas en proyectos de HTR con recursos escasos.

Aunque el modelo es de tamano pequeno (~5,33 millones de parametros), su alcance esta restringido al dominio concreto del manuscrito y a la tarea de transcripcion de lineas; no es un modelo de lenguaje general. Se publican con el checkpoint las imagenes de desarrollo (2 paginas, 152 lineas, decodificacion greedy: CER 0,0333 y WER 0,1411).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision a secuencia; procesa imagenes de linea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el manuscrito fuente esta en hebreo, segun la model card, pero los metadatos no listan idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una arquitectura CRNN (red convolucional para extraccion de rasgos de imagen seguida de red recurrente) con cabecera y decodificacion CTC para alinear la secuencia de predicciones con la transcripcion de la linea. El checkpoint es un fine-tuning del modelo `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43` (semilla 43, fold 2), reentrenado con una mezcla de 153 lineas transcritas de dos paginas y 258 lineas de otras paginas cuyas etiquetas proceden de las predicciones de un modelo entrenado con dos paginas (autoentrenamiento o self-training).

El entrenamiento se enmarca en la metodologia "unlabelled-pages" de la serie exp44, orientada a aprovechar paginas cuyas transcripciones no estan disponibles a mano. Los datos de transcripcion proceden del HTR Winter School 2025 (grupo de hebreo, liderado por Bianca Plattner) bajo licencia CC BY-SA 4.0, y las imagenes del proyecto "Ktiv" (British Library / National Library of Israel). La model card indica explicitamente que las imagenes de linea y los conjuntos sinteticos no se publican en el repositorio. No se documenta uso de RLHF ni DPO, ni innovaciones tecnicas adicionales mas alla del propio esquema de autoentrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en imagenes de linea del manuscrito *Mishneh Torah* (Or. 10037, escritura sefardi del siglo XV).
- Generacion de transcripciones secuenciales mediante alineamiento CTC.
- Ajuste especifico a un conjunto de 2 paginas etiquetadas (fold 2, semilla 43) y a 258 lineas pseudo-etiquetadas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni vision general fuera de la tarea de transcripcion.
- No se documenta capacidad multilingue generica ni modo thinking.
- Capacidad reportada en desarrollo (152 lineas, decodificacion greedy): CER 0,0333 y WER 0,1411.

## Casos de uso

- Transcripcion asistida de manuscritos medievales en proyectos de humanidades digitales: el modelo procesa lineas del Or. 10037 y devuelve texto alineado por CTC, util como primera capa de transcripcion que luego revisa un filologo.
- Generacion de pseudo-etiquetas para paginas no transcritas: el checkpoint se uso exactamente para producir 258 lineas etiquetadas a partir de un modelo entrenado con 2 paginas, reduciendo el coste de anotacion humana en nuevos manuscritos.
- Validacion de la metodologia "unlabelled-pages": al fijar semilla (43) y fold (2) y comparar CER/WER (0,0333 / 0,1411 en 152 lineas), sirve como punto de referencia reproducible frente al modelo base de 2 paginas.
- Integracion en pipelines de HTR: al exportarse en safetensors y tener 5,3 M de parametros, puede cargarse en un script de inferencia local y combinarse con segmentacion de linea existente en un flujo de digitalizacion bibliotecaria.
- Investigacion comparativa de estrategias de autoentrenamiento: sirve para contrastar el efecto de sustituir etiquetas humanas por predicciones del modelo en un corpus historico concreto.
- Experimentos de transferencia en escritura sefardi: el modelo puede tomarse como checkpoint inicial para fine-tuning sobre otras paginas del mismo manuscrito o de manuscritos con tipologia similar, dado su bajo coste de computo.

## Benchmarks y rendimiento

| Metrica | Valor (desarrollo, 2 paginas / 152 lineas, greedy) |
|---|---|
| CER | 0,0333 |
| WER | 0,1411 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos resultados reportados son los anteriores, medidos sobre las paginas de desarrollo del propio manuscrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5,33 M de parametros en safetensors, el checkpoint en fp32 ocupa aproximadamente 21 MB, por lo que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el tamano del modelo permite su ejecucion en cualquier GPU de consumo, desde una RTX 3060 en adelante, e incluso en CPU.
- Cabe en GPU de consumo: si, con amplio margen, por el reducido numero de parametros.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de vision a secuencia es mas razonable cargarlo con PyTorch y el tokenizer/decodificador CTC correspondiente. Tampoco se proporciona el codigo de inferencia en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los unicos puntos de comparacion internos son el checkpoint padre `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43` (entrenado con 2 paginas) y los checkpoints de otras semillas de la serie exp44, pero no se incluyen sus metricas ni sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo esta entrenado sobre un unico manuscrito y una unica tipologia de escritura (sefardi, siglo XV), por lo que su rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: en HTR el riesgo se manifiesta como sustituciones de caracteres o palabras plausibles sin correspondencia en la imagen; el esquema CTC puede producir transcripciones incorrectas con alta confianza en zonas danadas o ilegibles. El WER de 0,1411 obliga a revision humana.
- Limitaciones de contexto o idioma: los idiomas no estan listados en los metadatos; la unica evidencia es la model card, que describe el manuscrito como hebreo en escritura sefardi. No hay datos para otros idiomas.
- Restricciones de licencia: el checkpoint se publica bajo MIT, pero las transcripciones de origen son CC BY-SA 4.0 y las imagenes pertenecen a British Library / National Library of Israel (proyecto Ktiv); su reutilizacion debe respetar esas condiciones.
- Caveat importante para produccion: la model card indica que las imagenes de linea y los conjuntos sinteticos no se publican en el repositorio, lo que limita reproducir el entrenamiento o evaluar el modelo fuera del entorno del autor. El repo ocupa 0,0 GB y no consta documentacion de inferencia ni pipeline.
- Licencia: MIT para los pesos; no se aclara la compatibilidad con el corpus CC BY-SA para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f2-seed43
- Checkpoint base (fine-tuning): https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f2-seed43
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo, CC BY-SA 4.0): https://github.com/HTR-School-Vienna/2025-hebrew
- Imagenes: British Library / National Library of Israel, proyecto "Ktiv" (sin enlace directo en la informacion disponible)
