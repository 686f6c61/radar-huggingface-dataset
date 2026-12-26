# cstr/rabbinic-hebrew-points-GGUF

## Resumen

`cstr/rabbinic-hebrew-points-GGUF` es un modelo de etiquetado por token (token classification) que anade puntos vocálicos (niqqud) a hebreo rabínico y arameo talmúdico. Lo publica el usuario `cstr` bajo licencia CC BY 4.0 y se distribuye en formato GGUF para ejecutarse con CrispEmbed, una librería basada en ggml. El problema que resuelve es la diacritización automática de textos rabínicos que en la practica circulan sin puntos vocálicos, un proceso que tradicionalmente exige trabajo filológico manual.

El modelo parte de `older-hebrew-points` y se ajusta durante cuatro épocas sobre textos rabínicos y talmúdicos. Tiene 4,9 millones de pesos y una arquitectura de dos capas LSTM bidireccionales sobre caracteres, en el mismo diseno que Nakdimon 2. El repositorio contiene una única cuantización Q8_0 de 12,2 MB.

Su relevancia es acotada pero muy concreta: llena un hueco en la diacritización de hebreo rabínico (Talmud de Jerusalén, Rashi, Mishnah) con una precisión medida del 76,8 % de palabras completamente correctas en el Talmud de Jerusalén, muy por encima de las reglas de Crisp Diacritics (68,5 %) y de `older-hebrew-points` (56,9 %) en ese mismo tipo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos capas LSTM bidireccionales sobre caracteres (layout de Nakdimon 2) |
| Parametros totales | 4.896.019 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 |
| Idiomas soportados | hbo, he, arc (hebreo, hebreo rabínico, arameo) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo es una red de dos capas LSTM bidireccionales que operan a nivel de carácter, con 4.896.019 pesos, siguiendo la disposición de Nakdimon 2. Realiza etiquetado por token (token-classification) para asignar los signos de niqqud a cada letra. Se obtiene continuando el entrenamiento desde `older-hebrew-points` durante cuatro épocas mediante el script `tools/diacritics/train/hebrew.py` del repositorio CrispEmbed. No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación; es un ajuste supervisado de etiquetado.

Los datos de entrenamiento (excluyendo las particiones de validación y test) provienen de: el Westminster Leningrad Codex (dominio público); la Mishnah según el manuscrito Kaufmann editado por Dan Be'eri (dominio público en 61 de 63 tratados según Sefaria, sin declaración para Ta'anit y Avot); el comentario de Rashi sobre Éxodo, Números y Deuteronomio en la edición Rosenbaum-Silbermann (Londres, 1929-1934, dominio público); y 37 tratados del Talmud de Jerusalén en la edición de Heinrich W. Guggenheimer (De Gruyter, 1999-2015, CC BY). Todo procede de Sefaria salvo el códex. De la edición de Guggenheimer solo se usaron las palabras puntiadas, sin notas al pie, notas entre corchetes ni la Mishnah en negrita.

## Capacidades

- Diacritización (adición de niqqud) de hebreo rabínico y arameo talmúdico a nivel de carácter.
- Restricción fuerte de edición: las letras no pueden cambiar y los puntos ya presentes se conservan; solo se anaden los ausentes.
- Etiquetado por token sobre secuencias de caracteres.
- Ejecución local con CrispEmbed 0.17.22 o superior sobre ggml (interfaz `crispembed --diacritize`).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de visión o audio.
- Compatible con la combinación de sus salidas con reglas de Crisp Diacritics, que según las mediciones del repositorio supera a cualquiera de los dos por separado.

## Casos de uso

- Diacritización de ediciones digitales del Talmud de Jerusalén: aplicando el modelo sobre los 37 tratados de la edición Guggenheimer y revisando manualmente las aproximadamente dos palabras de cada cuatro que puede fallar, se acelera la publicación de textos puntiados.
- Preparación de material didáctico de hebreo rabínico: permite generar propuestas de vocalización para pasajes de Rashi antes de la revisión del experto, lo que ahorra la mayor parte del trabajo mecánico.
- Normalización de corpus de investigación: para proyectos que necesitan un corpus de hebreo rabínico consistente en niqqud y comparable con ediciones criticas.
- Integración en pipelines de lectura asistida: combinar la salida del modelo con las reglas de Crisp Diacritics para obtener una tasa de acierto superior a ambos por separado.
- Aplicaciones de búsqueda dentro de textos talmúdicos: la diacritización previa mejora la coincidencia en búsquedas por vocalización exacta sobre corpus que originalmente no la tienen.
- Uso en dispositivos de recursos reducidos: con 12,2 MB en Q8_0 y ejecución sobre ggml, se puede desplegar en una CPU sin GPU como paso de preprocesado en un servidor modesto.
- Audición y control de calidad de ediciones existentes: marcando las palabras que el modelo puntúa de forma distinta a la edición impresa como candidatas a revisión filológica.

## Benchmarks y rendimiento

Porcentaje de palabras con todos los puntos correctos, sobre textos no vistos en entrenamiento (Berakhot y Peah del Talmud de Jerusalén y Rashi sobre Génesis y Levítico, unos 6.000 palabras cada uno):

| Modelo | Talmud de Jerusalén | Rashi | Mishnah | Biblia |
|---|---:|---:|---:|---:|
| Este modelo | 76,8 % | 76,5 % | 79,9 % | 68,4 % |
| older-hebrew-points | 56,9 % | 69,7 % | 80,7 % | 70,5 % |
| Reglas de Crisp Diacritics | 68,5 % | 83,4 % | 79,2 % | no disponible |

En pasajes del Talmud sin secuencias de tres palabras presentes en el texto de entrenamiento (que el Talmud repite mucho), el modelo alcanza el 70,6 %. El Talmud de Babilonia no se midió.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB, al tratarse de una única cuantización Q8_0 de 12,2 MB en disco y 4,9 millones de parámetros.
- GPU recomendadas: no aplica; funciona en CPU mediante ggml.
- Cabe en cualquier GPU consumer y en equipos sin GPU.
- Opciones de despliegue: CrispEmbed 0.17.22 o superior (interfaz `crispembed --diacritize`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El procesamiento es carácter a carácter con dos capas LSTM bidireccionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Talmud Jer. | Rashi | Mishnah | Biblia | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| rabbinic-hebrew-points-GGUF | 4,9 M | no disponible | 76,8 % | 76,5 % | 79,9 % | 68,4 % | CC BY 4.0 |
| older-hebrew-points-GGUF | no disponible | no disponible | 56,9 % | 69,7 % | 80,7 % | 70,5 % | no disponible |
| Nakdimon (hebreo moderno) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Reglas de Crisp Diacritics | n/a | n/a | 68,5 % | 83,4 % | 79,2 % | no disponible | software |

`older-hebrew-points` es mejor para la Biblia y la Mishnah; Nakdimon, para hebreo moderno. El modelo de esta ficha gana específicamente en hebreo rabínico.

## Limitaciones y advertencias

- Alrededor de una palabra de cada cuatro es incorrecta según las propias mediciones del autor: es imprescindible revision manual antes de usar o imprimir los textos.
- El rendimiento baja al 70,6 % en pasajes talmúdicos sin secuencias de tres palabras repetidas del entrenamiento por la naturaleza formulaica del Talmud.
- El Talmud de Babilonia no se midió y su precisión es desconocida.
- No cambia las letras ni sobrescribe puntos existentes, lo que limita su utilidad para corregir vocalizaciones erroneas ya presentes.
- Licencia CC BY 4.0: para compartir el modelo o sus derivados hay que atribuir y nombrar la edición de Guggenheimer y a Sefaria. El texto de la Mishnah procede de 61 de 63 tratados de dominio público según Sefaria sin declaración para Ta'anit y Avot; conviene revisar el estatus de esos dos tratados si se reutilizan.
- Riesgo de alucinación de vocales en palabras raras o no vistas, al ser un modelo de carácter sin contexto semántico amplio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/rabbinic-hebrew-points-GGUF
- Modelo base: https://huggingface.co/cstr/older-hebrew-points-GGUF
- Alternativa para hebreo moderno: https://huggingface.co/cstr/nakdimon-GGUF
- Repositorio CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Mediciones de diacritización: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Corpus fuente: https://www.sefaria.org
