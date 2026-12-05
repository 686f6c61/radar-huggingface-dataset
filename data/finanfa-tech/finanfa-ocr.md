# finanfa-tech/finanfa-ocr

## Resumen

Finanfa OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en lenguas africanas de Benín y Nigeria, desarrollado por AWADEME Ronaldo bajo el sello Finanfa Tech. Se trata de un ajuste fino del reconocedor latino de Indra OCR (datalab-to/indra-ocr), un modelo de image-to-text de Datalab. El problema que resuelve es concreto: los OCR convencionales confunden caracteres africanos como ɖ, ɛ, ɔ, ẹ, ọ, ṣ, ɓ, ɗ, ƴ, ŋ y ǝ con sus equivalentes latinos simples (d, e, o, s, b, y, n), lo que hace inutilizable cualquier digitalización de textos en fon, yoruba, fulfulde, bariba, dendi o biali.

El ajuste se limita al reconocedor latino (`rec.onnx`, 1,25 millones de parámetros), que fue reentrenado para leer correctamente estos grafemas y sus tonos, además de incorporar nueve símbolos ausentes del vocabulario original (ɣ, ʔ, ɩ, ʊ, ɠ, ɨ, ʉ y dos marcas diacríticas bajo la letra). El resto del pipeline de Indra OCR (detección, orientación, orden de lectura, otras escrituras y modelos de lenguaje) permanece sin cambios.

El modelo se distribuye en formato ONNX y está pensado para ejecución en CPU, lo que facilita su despliegue en entornos con recursos limitados. Con 181 descargas y 5 likes en Hugging Face, es una versión de trabajo orientada a la digitalización de corpus lingüísticos de bajos recursos, un nicho tradicionalmente desatendido por los OCR comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de Indra OCR (datalab-to/indra-ocr); reconocedor latino ajustado |
| Parametros totales | 1,25 M (solo el reconocedor `rec.onnx`); el resto del pipeline sin cambios |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; el modelo base Indra OCR usa cuantizacion, pero no se detalla) |
| Idiomas soportados | fon, yoruba, fulfulde (peul), bariba, dendi, biali, frances; el pipeline base soporta ademas en, ha, sw, ar, de, es, it, pt, nl, pl, cs, sk, ro, hu, sv, da, no, fi, tr, az, uz, vi, id, ms, ru, uk, bg, sr, el, zh, ja, ko, fa, ur, ps, he, hi, mr, ne, bn, ta, te, kn, ml, gu, pa, or, th, lo, km, my, si, ka, hy, am |
| Licencia | indra-ocr-modified-openrail-m (OpenRAIL modificada) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Libreria | onnx |
| Pipeline | image-to-text |
| Modelo base | datalab-to/indra-ocr |

## Arquitectura y entrenamiento

Finanfa OCR reutiliza la arquitectura completa de Indra OCR: un pipeline que encadena deteccion de texto, correccion de orientacion, ordenacion de lectura y reconocimiento por lineas, con modelos de lenguaje auxiliares. La unica pieza reentrenada es el reconocedor latino (`rec.onnx`, 1,25 M de parametros), que se ajusto para mapear correctamente los grafemas africanos y sus tonos. No se modifico la deteccion, la orientacion, el orden de lectura, las demas escrituras ni los modelos de lenguaje.

El entrenamiento se realizo sobre corpus de lineas de texto en fon, yoruba, fulfulde, bariba, dendi y biali, con paginas sinteticas generadas por la herramienta `ocr_eval/` del propio autor. Se trabajaron fuentes como Arial, Times New Roman, Tahoma, Courier New, Geneva y Baskerville, y se reservaron lineas de validacion nunca vistas durante el entrenamiento. La version 1.4.1 corrigio un defecto de la 1.4.0 en el que las comillas tipograficas curvas, apostrofes, guiones y puntos suspensivos se generaban de forma aleatoria en estilo recto o curvo; ahora se reproduce la convencion de los datos (29 881 lineas con apostrofe recta frente a 2 curvas). No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento OCR de texto impreso en fon, yoruba, fulfulde, bariba, dendi y biali, incluyendo grafemas especiales (ɖ, ɛ, ɔ, ẹ, ọ, ṣ, ɓ, ɗ, ƴ, ŋ, ǝ) y marcas de tono.
- Reconocimiento de nueve simbolos ausentes en el vocabulario de Indra OCR: ɣ, ʔ, ɩ, ʊ, ɠ, ɨ, ʉ y dos marcas bajo la letra (tilde U+0330 y trazo U+0329).
- Lectura de texto en frances con calidad cercana a Indra OCR (CER del 0,67 % en la version 1.4.1 frente al 0,56 % del original).
- Procesamiento de paginas completas con deteccion, orientacion y ordenacion de lectura heredadas de Indra OCR.
- Ejecucion en CPU: velocidad de 4,2 a 5,1 paginas/s con 4 nucleos y de 2,1 a 2,7 paginas/s con 1 nucleo en un Apple M3.
- Soporte multilingue amplio heredado del pipeline base (mas de 50 idiomas en el reconocedor no ajustado).
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de corpus linguisticos en fon, yoruba, fulfulde, bariba, dendi y biali: el modelo lee correctamente los grafemas especiales y los tonos, lo que permite convertir textos impresos en corpus digitales utilizables para investigacion linguistica y preservacion cultural.
- Archivo y preservacion de documentos historicos de Benín y Nigeria: con CER inferior al 3 % en paginas faciles y alrededor del 5 % en las dificiles para estas lenguas, es adecuado para digitalizar prensa, libros y actas administrativas que de otro modo quedarian inaccesibles.
- Digitalizacion de material educativo: lectura de libros de texto y materiales escolares en lenguas nacionales para su conversion a formatos accesibles o su inclusion en plataformas de aprendizaje.
- Procesamiento de documentos administrativos bilingues (frances y lenguas locales): el modelo mantiene un CER del 0,67 % en frances y reconoce las lenguas locales en el mismo pipeline, lo que sirve para tramites, formularios y registros civiles.
- Investigacion en linguistica de bajos recursos: generacion de transcripciones alineadas para estudios de corpus, anotacion y entrenamiento de modelos de lenguaje en estas lenguas.
- Digitalizacion de literatura y poesia en yoruba y fon: el modelo maneja tonos y grafemas como ẹ, ọ, ṣ y el trazo bajo la letra, aunque este ultimo es su punto debil (45/114 aciertos), por lo que conviene revision humana en textos con esa marca.
- Extraccion de texto en entornos con CPU: al ejecutarse en ONNX sobre CPU a varias paginas por segundo, es viable en servidores sin GPU o en estaciones de trabajo modestas para lotes de digitalizacion.

## Benchmarks y rendimiento

Tasa de error por caracter (CER, menor es mejor) medida con el pipeline oficial de Indra OCR sobre paginas sinteticas, con lineas de validacion nunca entrenadas.

Paginas faciles (76 paginas, aprox. 62 000 caracteres; fuentes Arial, Times New Roman, Tahoma, Courier New, Geneva, Baskerville):

| Idioma | Indra OCR | Finanfa OCR |
|---|---|---|
| Fon | 16,4 % | 2,0 % |
| Yoruba | 11,3 % | 0,9 % |
| Peul | 8,7 % | 0,02 % |
| Bariba | 10,9 % | 2,5 % |
| Dendi | 7,5 % | 0,08 % |
| Biali | 14,4 % | 0,03 % |
| Frances | 1,0 % | 1,1 % |

Paginas dificiles (84 paginas, aprox. 62 000 caracteres; fuentes nunca vistas como Charis SIL, Andika y Noto Serif, y/o degradaciones fuertes: desenfoque, ruido, compresion JPEG, perspectiva, sombra, bajo contraste, cuerpo pequeno):

| Idioma | Indra OCR | Finanfa OCR |
|---|---|---|
| Fon | 18,7 % | 2,1 % |
| Yoruba | 13,8 % | 4,3 % |
| Peul | 9,4 % | 0,4 % |
| Bariba | 13,8 % | 5,7 % |
| Dendi | 8,3 % | 1,4 % |
| Biali | 14,7 % | 0,4 % |
| Frances | 1,1 % | 1,1 % |

Por condicion:

| Condicion | Indra OCR | Finanfa OCR |
|---|---|---|
| Fuentes nunca vistas, degradacion ligera | 10,2 % | 0,9 % |
| Fuentes vistas, degradacion fuerte | 11,9 % | 3,0 % |
| Fuentes nunca vistas + degradacion fuerte | 10,1 % | 1,1 % |

Frases en fon nunca vistas (16 paginas, fuentes Mac, 251 frases escritas y revisadas por el autor tras el entrenamiento):

| Metrica | Indra OCR | Finanfa OCR |
|---|---|---|
| Fon, CER | 14,4 % | 3,0 % |
| « ɛ » leido correctamente | 0 / 239 | 233 / 239 |
| « ɔ » leido correctamente | 0 / 270 | 263 / 270 |
| « ɖ » leido correctamente | 0 / 51 | 50 / 51 |
| Frances, CER | 0,0 % | 0,5 % |

Frances tipografiado (56 paginas, 1 006 lineas, 41 918 caracteres):

| Frances | Indra OCR | Finanfa OCR 1.4.0 | Finanfa OCR 1.4.1 |
|---|---|---|---|
| Tipografia curva (’ « » “ ” – …) | 0,83 % | 3,64 % | 0,60 % |
| Apostrofes rectas ( ' ) | 0,30 % | 0,12 % | 0,74 % |
| Conjunto | 0,56 % | 1,83 % | 0,67 % |

Nuevas letras (12 paginas, test sintetico con fuentes nunca vistas y fuentes Mac):

| Simbolo | Aciertos |
|---|---|
| ɣ | 30/30 |
| ʔ | 124/131 |
| ɩ | 71/78 |
| ʊ | 51/55 |
| ɠ | 43/43 |
| ɨ | 84/93 |
| ʉ | 54/54 |
| Tilde bajo la letra (U+0330) | 71/82 |
| Trazo bajo la letra (U+0329) | 45/114 |

Velocidad medida en un Apple M3 de 8 nucleos (76 paginas, `indra-ocr --mode ocr`): 4 nucleos, 4,2 a 5,1 paginas/s; 1 nucleo, 2,1 a 2,7 paginas/s.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU mediante ONNX. El repositorio ocupa 0,1 GB.
- GPU recomendadas: no necesarias; el pipeline esta disenado para CPU. No se documenta soporte GPU especifico.
- Cabe en cualquier equipo consumer: se ha medido en un Apple M3 de 8 nucleos a 4,2-5,1 paginas/s con 4 nucleos.
- Opciones de despliegue: requiere el paquete `indra-ocr` de Datalab (`pip install indra-ocr`) y los pesos descargados con `hf download`; el comando de uso es `indra-ocr page.pdf --mode ocr`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un pipeline OCR y no un modelo generativo de texto.
- Latencia y throughput: 4,2-5,1 paginas/s con 4 nucleos y 2,1-2,7 paginas/s con 1 nucleo en Apple M3, sobre paginas de 24 lineas de texto simple; una pagina densa sera mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas africanos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Finanfa OCR | 1,25 M (reconocedor) | fon, yoruba, fulfulde, bariba, dendi, biali | No disponible | indra-ocr-modified-openrail-m | ONNX | Hugging Face |
| Indra OCR (base) | 1,25 M (reconocedor) | No cubre grafemas africanos especiales | No disponible | OpenRAIL (original) | ONNX | Hugging Face |
| Tesseract | No disponible | Limitado; sin soporte nativo de grafemas africanos | No aplica | Apache 2.0 | Multiples | Amplia |

Finanfa OCR mejora a Indra OCR de forma sustancial en las lenguas objetivo (por ejemplo, fon pasa de 16,4 % a 2,0 % de CER en paginas faciles) a costa de un ligero empeoramiento en frances (1,0 % a 1,1 % en faciles; 0,56 % a 0,67 % en el conjunto tipografiado de la version 1.4.1). Frente a Tesseract, la comparacion directa no esta disponible en la informacion proporcionada, pero Tesseract no incluye de serie el vocabulario de grafemas africanos que Finanfa OCR si cubre.

## Limitaciones y advertencias

- Version de trabajo: el propio autor advierte que es una version de trabajo y recomienda leer la seccion de limites antes de cualquier uso.
- El trazo bajo la letra (U+0329, usado en yoruba) es el punto debil: solo 45/114 aciertos (39 %), frente al 45 % de la version 1.4.0.
- El frances es ligeramente peor que en Indra OCR: 0,67 % de CER en el conjunto tipografiado frente a 0,56 %, y 1,1 % frente a 1,0 % en paginas faciles.
- La version 1.4.1 lee a veces una apostrofe recta como curva (87 veces sobre 41 918 caracteres, frente a 7 en el sentido contrario).
- Los benchmarks se han medido sobre paginas sinteticas generadas por `ocr_eval/`, no sobre documentos reales escaneados; el rendimiento en escaneos reales con ruido, manchas o papel envejecido puede diferir.
- Solo funciona con el pipeline `indra-ocr` de Datalab; no es un modelo autonomo.
- Licencia OpenRAIL modificada (indra-ocr-modified-openrail-m): puede imponer restricciones de uso; conviene revisar el archivo LICENSE antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser un OCR, el riesgo principal es la sustitucion de caracteres, no la generacion de contenido.
- Cobertura limitada a las lenguas y variantes incluidas en el entrenamiento; otras lenguas africanas no estan cubiertas por el ajuste.
- El modelo base Indra OCR tiene su propia licencia y condiciones que pueden afectar a la redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finanfa-tech/finanfa-ocr
- Modelo base Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Perfil del autor en Hugging Face: https://huggingface.co/finanfa-tech
