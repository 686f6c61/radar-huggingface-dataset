# cstr/nakdimon-GGUF

## Resumen

Nakdimon 2.0.0 para CrispEmbed (GGUF) es una conversion a formato ggml del modelo Nakdimon 2.0.0 de Elazar Gershuni y Yuval Pinter, publicada por el usuario cstr. La tarea del modelo es la diacritizacion del hebreo moderno: anade puntos vocales (niqqud), dagesh y el punto de shin/sin a un texto hebreo sin marcas. Se enmarca en la tarea de token-classification por caracter y su libreria de ejecucion es crispembed.

La relevancia practica de esta publicacion es que permite ejecutar el diacritizador sin Python ni ONNX Runtime: los pesos se han convertido a GGUF y se ejecutan sobre ggml mediante crispembed, con interfaces en Rust, Dart y C, lo que facilita su integracion en aplicaciones nativas y en entornos con requisitos estrictos de dependencias.

El modelo es muy pequeno (5,31 millones de parametros, unos 21,3 MB en f32 y 15,8 MB en f16), lo que lo hace desplegable en practicamente cualquier dispositivo. Su ambito declarado es exclusivamente el hebreo moderno; el propio autor advierte de que no debe usarse para texto biblico, donde rinde por debajo de una simple lista de palabras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM bidireccional sobre caracteres (2 capas) |
| Parametros totales | 5.312.822 (5,3 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa la secuencia de caracteres completa en una pasada; no se especifica limite) |
| Tipos de cuantizacion | f32 y f16 (GGUF); no se documentan otros |
| Idiomas soportados | hebreo (he), unicamente hebreo moderno |
| Licencia | MIT |
| Formato de pesos | GGUF (conversion de `Nakdimon.onnx` en el commit 66ec5b6) |

## Arquitectura y entrenamiento

La arquitectura son dos capas LSTM bidireccionales que procesan el texto a nivel de caracter. Para cada letra, el modelo produce tres salidas: la vocal (niqqud), el dagesh y el punto que distingue shin de sin. Los pesos totales son 5,3 millones, lo que corresponde a un modelo de token-classification ligero disenado para inferencia local y de baja latencia.

El modelo original se entreno sobre el corpus [hebrew_diacritized](https://github.com/elazarg/hebrew_diacritized), compuesto por textos modernos y antiguos. La model card indica que ese corpus no declara licencia para sus obras modernas, aunque los autores publican codigo y pesos bajo MIT. No se documenta en la informacion disponible el uso de RLHF, DPO ni otros metodos de alineacion.

La conversion a GGUF se realizo con la herramienta `models/convert-diacritizer-to-gguf.py`. La version f32 conserva las mismas etiquetas que el original para 72.354 letras, con puntuaciones dentro de 0,00003; la f16 no difiere en ninguna palabra sobre los mismos textos.

## Capacidades

- Diacritizacion de hebreo moderno: anade niqqud, dagesh y el punto de shin/sin a letras sin marcas.
- Preservacion de la entrada: las letras no cambian; sin las marcas anadidas, el resultado es identico a la entrada byte a byte.
- Respeto de marcas preexistentes: las marcas ya presentes se conservan y las nuevas son coherentes con ellas.
- Tarea de token-classification por caracter, con salidas por letra.
- Ejecucion sin Python ni ONNX Runtime mediante ggml y crispembed.
- Interfaces de integracion: CLI (`crispembed --diacritize`), Python (`CrispDiacritizer`), Rust (`Diacritizer`), Dart (`CrispDiacritizer`) y C (`src/diacritizer.h`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio; la model card no documenta ninguna de esas capacidades.

## Casos de uso

- Normalizacion de texto para lectores y aplicaciones de aprendizaje de hebreo: el modelo inserta niqqud en texto moderno sin marcas para facilitar la lectura a estudiantes o a personas con dificultad de lectura.
- Procesamiento linguistico en investigacion: la salida por letra (vocal, dagesh, shin/sin) sirve de base para analisis morfologico, transcodificacion o corpus anotados.
- Busqueda y recuperacion en hebreo: al restaurar vocales y el punto de shin/sin se mejora la coincidencia entre consultas y documentos cuando las convenciones de escritura difieren.
- Integracion en aplicaciones nativas con Rust o Dart: el modelo se ejecuta via ggml sin runtime de Python, util en apps de escritorio o moviles con hebreo.
- Pipelines de preprocesamiento en entornos con dependencias limitadas: la interfaz C (`src/diacritizer.h`) permite incrustar la diacritizacion en software ya existente en C/C++.
- Correccion de consistencia diacritica: dado que respeta las marcas preexistentes, se puede usar para completar anotaciones parciales en ediciones digitales de hebreo moderno.
- Procesado en lote de textos hebreos: con 5,3 millones de parametros y ficheros de 16-21 MB, es viable ejecutar la diacritizacion sobre grandes volumenes en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con metricas estandar (MMLU, HumanEval, GSM8K, etc.). La model card incluye unicamente mediciones de la tarea:

| Medicion | Resultado |
|---|---|
| Fidelidad de la conversion f32 | mismas etiquetas en 72.354 letras, puntuaciones dentro de 0,00003 |
| Fidelidad de la conversion f16 | ninguna palabra difiere frente al original |
| Hebreo biblico (Ruth, Jonah, Malachi, Ecclesiastes, Isaiah; 22.779 palabras) | 58,1 % de palabras correctas |
| Linea base por lista de palabras en el mismo conjunto biblico | 65,3 % de palabras correctas |

Los resultados del modelo original frente a otros modelos se remiten al repositorio del autor, que no se aporta detallado en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo es de 5,3 millones de parametros; los ficheros pesan 21,3 MB (f32) y 15,8 MB (f16), por lo que cabe holgadamente en CPU y en cualquier GPU.
- GPU recomendadas: no se requieren; la ejecucion con ggml/crispembed puede hacerse en CPU. Cualquier GPU consumer (por ejemplo, serie RTX 40) excede con mucho sus necesidades.
- GPU consumer: cabe en cualquier GPU, incluida la de portatiles y dispositivos integrados.
- Opciones de despliegue: crispembed (CLI y librerias Python, Rust, Dart y C) sobre ggml; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de diacritizacion de hebreo comparables (parametros, contexto, rendimiento), por lo que no se puede construir una comparativa fiable. Los modelos citados por el autor en su repositorio original no aparecen con sus especificaciones en los datos disponibles.

## Limitaciones y advertencias

- Ambito restringido al hebreo moderno: la model card advierte explicitamente de no usarlo para la Biblia. En 22.779 palabras biblicas consigue un 58,1 % de acierto, por debajo de una lista de palabras (65,3 %).
- Solo hebreo como idioma soportado; no esta previsto para otros idiomas.
- Las letras de la entrada no se modifican; el modelo solo anade marcas, por lo que no corrige errores de escritura ni normaliza la ortografia.
- Riesgo de marcas incorrectas en textos fuera de la distribucion de entrenamiento (como evidencia el caso biblico).
- Aspecto de licencia a revisar para uso comercial: los codigos y pesos son MIT, pero el corpus de entrenamiento (`hebrew_diacritized`) no declara licencia para sus obras modernas, lo que puede plantear dudas sobre la cadena de derechos del modelo entrenado.
- No dispone de contextos conversacionales ni de ventana de contexto documentada; es una herramienta de anotacion puntual, no un modelo generativo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion de terceros sobre esta conversion GGUF.

## Enlaces

- [cstr/nakdimon-GGUF en Hugging Face](https://huggingface.co/cstr/nakdimon-GGUF)
- [Repositorio original Nakdimon (Elazar Gershuni)](https://github.com/elazarg/nakdimon)
- [Commit de los pesos originales (66ec5b6)](https://github.com/elazarg/nakdimon/tree/66ec5b615b448f442565bf8b13320ae8565f9c4b)
- [Corpus hebrew_diacritized](https://github.com/elazarg/hebrew_diacritized)
- [CrispEmbed](https://github.com/CrispStrobe/CrispEmbed)
- [Formato de diacritizador CrispEmbed](https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritizer-format.md)
- [Mediciones de diacriticos en CrispEmbed](https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md)
- [Paper: Restoring Hebrew Diacritics Without a Dictionary (Findings of NAACL 2022)](https://aclanthology.org/2022.findings-naacl.75/)
