# cstr/ichkil-GGUF

## Resumen

Ichkil-GGUF es la conversion a formato GGUF del modelo Ichkil 0.3.0, un diacritizador de arabe (tashkeel) desarrollado originalmente por Maaouia BenHamed y convertido por el usuario cstr para el motor CrispEmbed, que ejecuta los pesos con ggml sin depender de Python ni de ONNX Runtime. El modelo anade signos vocales (tashkeel) a texto arabe, tanto clasico como moderno, resolviendo un problema practico de procesamiento del arabe: la ausencia de marcas diacriticas en la escritura cotidiana, que dificulta la lectura automatica, la sintesis de voz y el analisis morfologico.

Con 5,6 millones de parametros y una ventana de trabajo a nivel de caracter, es un modelo muy ligero pensado para tareas de etiquetado a nivel de token (token-classification): recibe caracteres y predice entre 16 etiquetas de signos diacriticos. Su relevancia radica en que permite incorporar diacritizacion de alta calidad (88-96 % de palabras correctas segun el benchmark) en aplicaciones embebidas o sin entorno Python, con tamanos de fichero entre 7,5 MB y 22,2 MB.

La publicacion ofrece tres cuantizaciones (f32, f16 y q8_0) y mantiene la licencia MIT del modelo original, aunque parte de los datos de entrenamiento declarados por el autor tienen licencia GPL-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU bidireccional de 3 capas sobre caracteres, 2 bloques de atencion y 8 capas de expertos |
| Parametros totales | 5.557.296 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32, f16, q8_0 (GGUF) |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | GGUF (conversion desde ONNX); ficheros ichkil-f32.gguf, ichkil-f16.gguf, ichkil-q8_0.gguf |

## Arquitectura y entrenamiento

El modelo utiliza tres capas de GRU bidireccional que operan sobre caracteres, seguidas de dos bloques de atencion y ocho capas de expertos que despachan entre 16 etiquetas de signos diacriticos. El total de 5,6 millones de pesos lo hace apto para ejecucion en CPU y dispositivos sin GPU mediante ggml a traves de CrispEmbed. La conversion a GGUF no altera el comportamiento: el fichero f32 produce las mismas etiquetas que el original ONNX para 24.276 letras con diferencias de score inferiores a 0,00003; f16 no difiere en ninguna palabra; q8_0 difiere en 3 de 2.641 palabras.

Los datos de entrenamiento declarados por el autor incluyen Sadeed-Tashkeela, Tashkeela junto con la particion de entrenamiento de la version de Fadel (Tashkeela es GPL-2.0), Shamela, Hadith y Wikipedia arabe de `Abdou/arabic-tashkeel-dataset`, `Muhammad7777/Synthetic-Arabic-Diacritization-Dataset`, `riotu-lab/tashkeel-arabic-sentences`, MSA-25k, DIA2-Tashkeela-Gold y nombres de CamelProp. El autor elimino tres textos (CATT, WikiNews y Fadel) del entrenamiento con un filtro de coincidencias de ocho palabras, aunque la conversora no lo verifico.

## Capacidades

- Diacritizacion de texto arabe clasico y moderno (tashkeel), prediccion de 16 etiquetas de signos vocales.
- Preservacion estricta de las letras: sin las marcas anadidas, la salida coincide byte a byte con la entrada; las marcas preexistentes se conservan y las nuevas concuerdan con ellas.
- Ejecucion sin Python ni ONNX Runtime mediante ggml (CrispEmbed), con librerias de enlace para Python, Rust, Dart y C.
- Etiquetado a nivel de token/caracter (pipeline token-classification).
- No dispone de generacion de texto, razonamiento, tool calling ni capacidades multimodales.

## Casos de uso

- Diacritizacion de noticias y textos periodisticos en un pipeline de procesamiento de lenguaje: el modelo anade signos vocales a articulos arabe moderno con un 88-94 % de palabras correctas en los benchmarks de CATT y WikiNews, lo que mejora la precision de sistemas posteriores de analisis morfologico y sintesis de voz (TTS).
- Preparacion de textos clasicos para lectura asistida: con un 96-98 % de palabras correctas en el test de Fadel, permite anadir tashkeel a libros y textos clasicos digitalizados antes de entregarlos a lectores o a corpus de estudio.
- Integracion en aplicaciones escritas en Rust, Dart o C: los wrappers (`Diacritizer` en Rust, `CrispDiacritizer` en Dart, `src/diacritizer.h` en C) permiten incrustar la diacritizacion en aplicaciones nativas sin un entorno Python, usando el fichero q8_0 de 7,5 MB.
- Procesamiento en dispositivos con recursos limitados: el fichero q8_0 (7,5 MB) cabe en memoria de moviles y equipos embebidos; el modelo puede ejecutarse en CPU con ggml, sin GPU ni runtime adicional.
- Mejora de corpus para modelos de lenguaje: generar tashkeel sobre grandes cantidades de texto arabe para entrenar o evaluar modelos de asr, tts o morfologia que requieren entrada vocalizada.
- Aplicaciones de lectura o accesibilidad: anadir signos vocales a texto de entrada de usuario en aplicaciones de lectura asistida o conversion de texto a voz en arabe.

## Benchmarks y rendimiento

Medidos con `ichkil-q8_0.gguf` y el scorer de CrispEmbed. Solo cuentan las letras que llevan signo en la referencia, por lo que los resultados no son comparables con cifras publicadas por terceros.

| Texto | Palabras | Signos incorrectos | Palabras correctas | Correctas sin terminaciones de caso |
|---|---:|---:|---:|---:|
| CATT benchmark (noticias) | 11.236 | 3,9 % | 88,9 % | 93,6 % |
| WikiNews | 17.001 | 4,0 % | 88,3 % | 94,3 % |
| Fadel test, primeras 600 lineas (clasico) | 29.205 | 1,7 % | 96,3 % | 97,9 % |
| Coran, 500 versiculos en grafia uthmani | 5.398 | 10,8 % | 79,0 % | 84,4 % |

## Requisitos de hardware

- VRAM estimada: 0 MB en GPU; el modelo puede ejecutarse en CPU con ggml mediante CrispEmbed.
- Tamano en disco: 22,2 MB (f32), 12,2 MB (f16), 7,5 MB (q8_0).
- GPU recomendadas: no requiere GPU; funciona en CPU y en cualquier GPU compatible con ggml.
- Cabe en cualquier GPU consumer y en dispositivos con memoria limitada (moviles, embebidos).
- Opciones de despliegue: CrispEmbed (Python, Rust, Dart y C) sobre ggml. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ichkil-GGUF (este) | 5,56 M | no disponible | 88-96 % palabras correctas (benchmarks propios) | MIT | Hugging Face (cstr/ichkil-GGUF) |
| Ichkil 0.3.0 (original) | 5,56 M | no disponible | mismo comportamiento que f32 (scores dentro de 0,00003) | MIT | Hugging Face (ichkil/ichkil) |
| Alternativas de diacritizacion arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no debe usarse para anadir signos al Coran: el autor recomienda tomar los signos de una edicion oficial. El rendimiento en el Coran (79 % de palabras correctas, 10,8 % de signos incorrectos) es el mas bajo de los textos evaluados.
- La comparacion de benchmarks solo cuenta letras con signo en la referencia, por lo que los valores no son intercambiables con metricas publicadas de otros trabajos.
- Riesgo de errores en la prediccion de signos (hasta un 10,8 % en el Coran y menos del 4 % en noticias), sin verificado humano.
- Tashkeela, usada en el entrenamiento, tiene licencia GPL-2.0; el modelo declara MIT, pero la procedencia de los datos puede plantear cuestiones en entornos con politicas restrictivas de licencias.
- Restriccion de idioma: solo arabe; no hay capacidades multilingues.
- No es un modelo generativo: solo predice etiquetas de diacritizacion a nivel de caracter.
- La cifra de descargas y likes en el Hub es 0 y el repositorio no tiene tamanos de peso verificados en el Hub (0,0 GB); la informacion de cuantizaciones proviene de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/ichkil-GGUF
- Modelo base: https://huggingface.co/ichkil/ichkil
- Repositorio CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Documentacion del scorer: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Formato del diacritizador: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritizer-format.md
