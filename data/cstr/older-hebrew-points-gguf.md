# cstr/older-hebrew-points-GGUF

## Resumen

`cstr/older-hebrew-points-GGUF` es un modelo de etiquetado de tokens (token-classification) desarrollado por el usuario cstr, especializado en añadir puntos vocálicos (niqqud) al hebreo bíblico y rabínico, siguiendo el estilo de la Biblia y la Mishná. Se publica en formato GGUF como cuantización `q8_0` de aproximadamente 12,2 MB, y se ejecuta mediante CrispEmbed con el backend ggml.

El modelo resuelve una tarea concreta de diacritización: reconstruir las vocales del hebreo antiguo, que convencionalmente se escribe sin puntos. Cuenta con 4.896.019 parámetros y una arquitectura de dos capas LSTM bidireccionales sobre caracteres, en el mismo diseño que Nakdimon 2, pero entrenada desde cero con texto bíblico de dominio público (Códice Westminster de Leningrado) y la Mishná según el manuscrito de Kaufmann desde Sefaria.

Es relevante para proyectos de edición digital, filología bíblica o pipelines de datos rabínicos que necesiten diacritizar corpus históricos con licencia permisiva (MIT) y un binario muy ligero. Según el autor, acierta aproximadamente el 70,5 % de las palabras completas en la Biblia y el 80,7 % en la Mishná en textos no vistos durante el entrenamiento, y mejora cuando se combina con textos ya puntuados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos capas LSTM bidireccionales sobre caracteres |
| Parametros totales | 4.896.019 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (archivo `older-hebrew-points-q8_0.gguf`, 12,2 MB) |
| Idiomas soportados | hbo (hebreo bíblico), he (hebreo) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura son dos capas LSTM bidireccionales operando a nivel de carácter, con 4,9 millones de pesos, siguiendo el layout de Nakdimon 2. El entrenamiento se realizó desde cero con el script `tools/diacritics/train/hebrew.py` de la herramienta de CriSPEmbed durante 16 épocas.

Los datos de entrenamiento son el Códice Westminster de Leningrado (dominio público), excluyendo nueve libros para ajuste fino y test, y la Mishná según el manuscrito de Kaufmann, editada por Dan Be'eri, procedente de Sefaria, excluyendo los tratados reservados para ajuste y test. Sefaria declara dominio público 61 de los 63 tratados y "desconocido" para Ta'anit y Avot, que pertenecen a la misma edición. No se indica el uso de RLHF ni DPO.

## Capacidades

- Diacritización de hebreo bíblico y rabínico con puntos vocálicos (niqqud) al estilo de la Biblia y la Mishná.
- Etiquetado de tokens a nivel de carácter (pipeline `token-classification`).
- No modifica las letras del texto de entrada: solo añade puntos.
- Preserva los puntos ya presentes en la entrada, sin sobrescribirlos.
- No añade acentos (cantilación) ni meteg.
- Ejecución local mediante CrispEmbed (requiere versión 0.17.22 o posterior) con ggml.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni multilínea de conversación; el modelo es un diacritizador especializado, no un modelo conversacional.

## Casos de uso

- Edición digital de manuscritos bíblicos: reconstruir niqqud en transcripciones sin puntos del Códice de Leningrado para publicaciones de estudio, usando el modelo sobre corpus con licencia permisiva MIT.
- Preparación de datos para investigación filológica: diacritizar corpus de la Mishná recuperados de Sefaria para validar hipótesis sobre vocalización o comparar ediciones, con la ventaja de que el modelo respeta los puntos ya presentes.
- Integración en CrispFolio y otros pipelines de CrispStrobe: el autor indica que el modelo se combina con textos ya puntuados para elevar el porcentaje de acierto en palabras completas bíblicas hasta el 76,0 %, lo que resulta adecuado en flujos donde ya existe una fuente de puntos parcialmente fiable.
- Sistemas de búsqueda y consulta sobre textos rabínicos: añadir niqqud de forma consistente para normalizar consultas y mejorar la coincidencia entre transcripciones sin puntos y textos vocalizados.
- Aplicaciones educativas de hebreo bíblico: generar versiones vocalizadas de pasajes de estudio (por ejemplo, de Ruth, Jonás o Malaquías) como ayuda visual, verificando manualmente las palabras marcadas como inciertas.
- Herramientas de bajo consumo para servidores y dispositivos modestos: con 12,2 MB en q8_0 y una LSTM de 4,9 millones de parámetros, cabe en cualquier CPU y no requiere GPU, lo que facilita despliegues en entornos sin aceleración.
- Curaduría de levantamientos de ediciones críticas: detectar palabras potencialmente mal puntuadas comparando las predicciones del modelo con ediciones existentes para priorizar revisiones humanas en proyectos de digitalización.

## Benchmarks y rendimiento

| Modelo | Biblia (22.779 palabras) | Mishná (14.085 palabras) |
|---|---:|---:|
| Este modelo solo | 70,5 % | 80,7 % |
| Nakdimon 2.0.0 solo | 58,1 % | 67,9 % |
| Lista de palabras de los otros libros | 65,3 % | 73,9 % |

Los porcentajes miden la proporción de palabras con todos los puntos correctos sobre textos no aprendidos durante el entrenamiento. Los libros bíblicos avaliados son Ruth, Jonás, Malaquías, Eclesiastés e Isaías; los tratados de la Mishná se nombran en la documentación de medidos. El autor también indica que, combinado con CrispFolio con textos ya puntuados, alcanza el 76,0 % en los mismos libros bíblicos, y que otras clases de texto (prosa medieval medieval o poesía) no fueron mediate.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo GGUF q8_0 ocupa 12,2 MB y el modelo tiene 4,9 millones de parámetros.
- GPU recomendadas: no se especifican; con este tamaño cualquier CPU reciente es suficiente, y el backend ggml de CrispEmbed puede ejecutarse también en GPU si está soportada por el runtime.
- ¿Cabe en GPU de consumo? Sí, en cualquier GPU de consumo actual e incluso en CPU sin aceleración.
- Opciones de despliegue: CrispEmbed 0.17.22 o posterior con soporte ggml (`crispembed --diacritize older-hebrew-points-q8_0.gguf 'בראשית ברא אלהים'`). No se documentan otros runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Acierto Biblia | Acierto Mishná | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| cstr/older-hebrew-points-GGUF | LSTM bidireccional, GGUF | 4,9 M | No disponible | 70,5 % | 80,7 % | MIT | Hugging Face y CrispEmbed |
| nakdimon-GGUF (cstr) | Diacritizador hebreo moderno; arquitectura no detallada | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Nakdimon 2.0.0 | Diacritizador hebreo | No disponible | No disponible | 58,1 % | 67,9 % | No disponible | Referenciado por el autor |

Nakdimon está orientado al hebreo moderno, por lo que no es directamente comparable en la tarea bíblica; el modelo catalogado es el que se recomienda para hebreo bíblico y rabínico.

## Limitaciones y advertencias

- Precisión limitada: el autor advierte de que aproximadamente tres palabras de cada diez en la Biblia están mal puntuadas. Debe revisarse antes de usar o imprimir el texto.
- No es una herramienta de vocalización completa: no añade acentos de cantilación ni meteg.
- No modifica las letras de entrada, lo que limita la tarea a insertar puntos en texto correctamente transcrito.
- Enfoque restringido al estilo de la Biblia y la Mishná; no es adecuado para hebreo moderno (el autor recomienda Nakdimon para ese caso).
- Otras clases textuales floral como prosa medieval medieval o poesía no fueron evaluadas, por lo que el rendimiento fuera del dominio es desconocido.
- Los datos de entrenamiento de la Mishná incluyen dos tratados (Ta'anit y Avot) cuyo estado de dominio público es "desconocido" según Sefaria; el modelo se distribuye bajo MIT, pero la procedencia de esos textos puede requerir revisión legal en usos comerciales.
- Riesgo de sesgo hacia las convenciones de puntuación de las ediciones empleadas (Códice de Leningrado y manuscrito de Kaufmann).
- No se ofrecen resultados en benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K); las únicas métricas publicadas son los porcentajes de acierto por palabra del apartado de calidad.
- No hay información sobre la longitud de contexto soportada ni sobre el rendimiento en entradas con caracteres fuera del hebreo estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/older-hebrew-points-GGUF
- Repositorio de CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Documentación de mediciones de diacríticos: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Modelo Nakdimon GGUF (hebreo moderno): https://huggingface.co/cstr/nakdimon-GGUF
