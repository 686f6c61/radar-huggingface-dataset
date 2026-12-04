# GhaythMahadin/tiny-voca-arabic-v2.1

## Resumen

tiny-voca-arabic v2.1 es un modelo de sintesis de voz (text-to-speech) para arabe estandar moderno (fusha) desarrollado por GhaythMahadin, publicado bajo el identificador `GhaythMahadin/tiny-voca-arabic-v2.1`. Se trata de un modelo extremadamente compacto, con solo 4.534.411 parametros (18 MB en PyTorch, 21 MB en ONNX), que genera audio mono a 24 kHz a partir de texto y ofrece ocho voces sinteticas en cuatro estilos de locucion (asistente, noticias, relato y promocion), con una voz femenina y otra masculina por estilo.

El modelo reutiliza la arquitectura tiny-voca de Muhammed Nazeem (@n4ze3m), publicada bajo licencia Apache-2.0, pero ha sido entrenado desde cero sobre datos arabes: 89.569 enunciados y 242 horas tras los controles de alineamiento (entre 24 y 39 horas por voz). El entrenamiento completo requirio 200.000 pasos, aproximadamente 5 horas en una sola GPU. La version 2.1 es una sustitucion directa de la v2: mantiene arquitectura, entradas y orden de voces, y mejora especificamente la voz `sf1` (relato femenino).

Su relevancia practica radica en la eficiencia: segun la model card, alcanza unas 200 veces el tiempo real en cuatro hilos de CPU, lo que permite desplegar sintesis de voz arabe de calidad razonable en hardware modesto, sin GPU y sin un vocoder neuronal separado. El modelo se distribuye en formato ONNX para onnxruntime y en safetensors, con licencia Apache-2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (modelo acustico que predice duraciones, pausas, tono, sonoridad y energia; sintetizador fuente-filtro para la forma de onda, sin vocoder neuronal) |
| Parametros totales | 4.534.411 (18 MB en PyTorch, 21 MB en ONNX) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (arabe estandar moderno, fusha) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

Otros datos tecnicos: audio de salida mono a 24 kHz; entrada de voz mediante el parametro `voice` con valores de 0 a 7; 49 simbolos foneticos en el front end; dataset de entrenamiento `oddadmix/tiny-voca-arabic-v2.1-dataset`; tamano del repositorio de 0,1 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, un diseno compacto en el que una red acustica predice, para la voz seleccionada, la duracion de los fonemas, las pausas, el tono, la sonoridad y la energia; a partir de esas predicciones, un sintetizador fuente-filtro genera la forma de onda. No hay un vocoder neuronal independiente, lo que explica en gran medida el reducido numero de parametros y el bajo coste computacional. El front end linguistico es especifico para arabe y consta de varias etapas: lectura de numeros como palabras en arabe estandar moderno, diacritizacion mediante CATT (encoder-decoder, Apache-2.0) y conversion a fonemas con un conversor basado en reglas que cubre asimilacion de letras solares, elision de hamzat al-wasl y vocales de apoyo, acortamiento de vocales largas ante wasl, shadda como consonante duplicada, tanween, ta marbuta (`t` en interior de frase, omitida en pausa), formas pausales en la puntuacion, refuerzo enfatico de /a/ junto a ص ض ط ظ ق (y tras خ غ ر), lam oscura en الله y asignacion de acento por peso silabico.

El entrenamiento se realizo desde cero sobre 89.569 enunciados (242 horas tras los controles de alineamiento, con 24-39 horas por voz) durante 200.000 pasos, unas 5 horas en una GPU. Los datos estan equilibrados por voz para que ninguna domine la red compartida. Un detalle tecnico destacable es el tratamiento de las terminaciones de caso (i'rab): durante el alineamiento se conservo o elimino cada terminacion de caso en interior de frase segun la version que el audio respaldaba, mediante una comparacion de verosimilitud CTC, de modo que el modelo aprende el comportamiento real de los locutores. En la v2.1 se amplio el limite de duracion de sonidos finales de frase (hasta ~1,3 s en lugar de ~0,75 s) para no rechazar clips de narracion con sonidos alargados; esto recupero un 29% de clips de `sf1` que antes se descartaban y anadio 2.341 clips nuevos de relato.

## Capacidades

- Sintesis de voz a partir de texto en arabe estandar moderno (fusha), con salida de audio mono a 24 kHz.
- Ocho voces sinteticas seleccionables mediante el parametro `voice` (0-7): `a000` (asistente, femenina), `am6` (asistente, masculina), `nf2` (noticias, femenina), `nm2` (noticias, masculina), `sf1` (relato, femenina), `sm3` (relato, masculina), `pf4` (promocion, femenina) y `pm2` (promocion, masculina).
- Cuatro estilos de locucion diferenciados: respuestas conversacionales de asistente, lectura estable de noticias, narracion expresiva de relatos y lectura brillante de promociones.
- Normalizacion de numeros: los digitos se leen como palabras en arabe estandar moderno.
- Diacritizacion automatica del texto de entrada mediante CATT.
- Conversion texto-fonema basada en reglas con cobertura de fenomenos fonologicos arabes (asimilacion, elision, tanween, ta marbuta, formas pausales, enfasis, acento).
- Inferencia en CPU: unas 200 veces el tiempo real en cuatro hilos, segun la model card.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo arabe.
- Modo thinking, vision o audio de entrada: no disponible.

## Casos de uso

- Asistentes de voz en arabe: las voces de estilo asistente (`a000` y `am6`) estan pensadas para respuestas conversacionales; el modelo puede integrarse en un pipeline de STT + LLM + TTS para devolver respuestas habladas en fusha con latencia baja, incluso en servidores sin GPU.
- Lectura de noticias y boletines: las voces `nf2` y `nm2` ofrecen una locucion estable y neutra adecuada para convertir articulos o resumenes en audio, con lectura correcta de cifras gracias a la normalizacion de numeros.
- Audiolibros y narracion: las voces `sf1` y `sm3` estan entrenadas con narracion expresiva, incluidos sonidos finales de frase alargados, lo que las hace apropiadas para relatos y contenido literario.
- Anuncios y contenido promocional: las voces `pf4` y `pm2` proporcionan una lectura brillante para cuñas publicitarias, promociones y mensajes de marketing en arabe.
- Accesibilidad y lectura de pantalla: al ejecutarse a unas 200 veces el tiempo real en cuatro hilos de CPU, el modelo puede dar servicio de lectura en voz alta en aplicaciones de escritorio o moviles sin depender de GPU ni de servicios en la nube.
- Sistemas de megafonia y avisos automatizados: anuncios en aeropuertos, estaciones o comercios donde se necesita generar mensajes hablados en arabe estandar de forma dinamica y con coste computacional minimo.
- Prototipado y pruebas de producto: su tamano (21 MB en ONNX) y su licencia Apache-2.0 permiten incorporarlo en entornos de desarrollo y CI para validar flujos de voz antes de invertir en modelos mayores.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de audio sobre 50 frases reservadas de `sf1`, comparando la version 2.1 con la v2 y con las grabaciones originales:

| Metrica (sf1, 50 frases reservadas) | v2 | v2.1 | Grabaciones |
|---|---|---|---|
| Ruido de fondo (DNSMOS BAK) | 3,57 | 3,79 | 4,03 |
| Calidad global (P.808) | 3,25 | 3,32 | 3,46 |
| Tasa de error de caracteres (CER) | 0,3% | 0,3% | 0,3% |

Para las otras siete voces, la model card indica que la calidad (P.808) se mantiene dentro de 0,04 respecto a la v2, sin ninguna voz peor, y la precision (CER) dentro de 0,6 puntos, en todo caso igual o inferior al CER de las grabaciones. No se han publicado resultados de benchmarks estandar de TTS (MOS de otros conjuntos, WER sobre corpus publicos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU; el modelo ONNX ocupa 21 MB y el PyTorch 18 MB, por lo que la memoria necesaria es minima.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y el entrenamiento se realizo en una sola GPU (modelo no indicado).
- Compatibilidad con GPU de consumo: si, cualquier GPU moderna puede ejecutarlo sobradamente dado su tamano; tambien funciona sin GPU.
- Opciones de despliegue: onnxruntime (libreria declarada), con pesos tambien en safetensors para PyTorch; el codigo de arquitectura y entrenamiento esta en github.com/n4ze3m/tiny-voca.
- Latencia y throughput: unas 200 veces el tiempo real en cuatro hilos de CPU, segun la model card; no se detallan latencias absolutas ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Licencia | Notas |
|---|---|---|---|---|---|
| tiny-voca-arabic v2.1 | 4,5 M | arabe (fusha) | 8 (4 estilos) | Apache-2.0 | CPU, 24 kHz, sin vocoder neuronal |
| tiny-voca (n4ze3m) | no disponible | no disponible | no disponible | Apache-2.0 | Arquitectura original en la que se basa |
| tiny-voca-arabic v2 | 4,5 M (misma arquitectura) | arabe (fusha) | 8 | Apache-2.0 | Version anterior; v2.1 mejora `sf1` y es sustitucion directa |
| tiny-voca-arabic v1 | no disponible | arabe (fusha) | 2 | Apache-2.0 | Version inicial con dos voces |

No se dispone de datos de benchmarks comparativos frente a otros sistemas TTS arabes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta arabe estandar moderno (fusha); no cubre dialectos arabes ni otros idiomas.
- Las voces son sinteticas y entrenadas sobre grabaciones; la calidad global (P.808 de 3,32 en `sf1`) queda por debajo de las grabaciones originales (3,46), y el ruido de fondo (DNSMOS BAK de 3,79 frente a 4,03) tambien es peor que el de las grabaciones.
- Riesgo de errores de pronunciacion en textos con diacritizacion ambigua, nombres propios, prestamos linguisticos o terminologia no vista; la diacritizacion depende de CATT y el conversor fonetico es basado en reglas.
- El tratamiento de las terminaciones de caso (i'rab) se aprendio a partir del audio de entrenamiento; puede no coincidir con la convencion esperada en algunos contextos formales.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento; su unica funcion es texto a voz.
- No se han publicado datos sobre sesgos de genero, edad o procedencia de las voces; las ocho voces son sinteticas y no se documenta su origen.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribucion a la arquitectura tiny-voca original de Muhammed Nazeem y cumplir las condiciones de la licencia del codigo base.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/tiny-voca-arabic-v2.1
- Dataset: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-v2.1-dataset
- Demo: https://huggingface.co/spaces/oddadmix/tiny-voca-arabic-v2
- Version 2: https://huggingface.co/oddadmix/tiny-voca-arabic-v2
- Version 1: https://huggingface.co/oddadmix/tiny-voca-arabic-v1
- Arquitectura tiny-voca original: https://huggingface.co/n4ze3m/tiny-voca
- Codigo de tiny-voca: https://github.com/n4ze3m/tiny-voca
- CATT (diacritizacion): https://github.com/abjadai/catt
