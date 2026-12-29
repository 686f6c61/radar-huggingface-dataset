# cstr/rabbinic-hebrew-points-GGUF

## Resumen

cstr/rabbinic-hebrew-points-GGUF es un modelo de etiquetado de tokens (diacritización) que anade puntos vocálicos (niqqud) a hebreo rabínico y al arameo del Talmud. Lo publica el usuario cstr en Hugging Face dentro del ecosistema CrispEmbed y se distribuye en formato GGUF para ejecutarse con ggml. El problema que resuelve es concreto: los textos rabínicos y talmúdicos suelen transmitirse sin vocalización, lo que dificulta su lectura, su ensenanza y su procesamiento automático.

El modelo tiene 4.896.019 parámetros (unos 4,9 millones) y una arquitectura ligera de dos capas LSTM bidireccionales sobre caracteres, en el mismo diseno que Nakdimon 2. Su ventana de contexto no depende de tokens sino de la secuencia de caracteres que procesa la red; la model card no especifica un límite numérico. Es relevante ahora porque la version publicada (tercera) mejora de forma medible a las anteriores y a older-hebrew-points en Jerusalén Talmud, Rashi, Mishnah y Biblia, y porque su huella de 12,2 MB en cuantización q8_0 permite ejecutarlo en cualquier máquina, incluso sin GPU.

La licencia es CC BY 4.0, con la obligación de citar la edición de Guggenheimer, Metsudah Publications y Sefaria al redistribuir. La model card advierte de que aproximadamente una de cada cinco palabras sale mal y más en la Biblia, por lo que el resultado debe revisarse antes de publicarlo o imprimirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos capas LSTM bidireccionales sobre caracteres (layout de Nakdimon 2) |
| Parametros totales | 4.896.019 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo a nivel de caracter; la model card no fija un máximo) |
| Tipos de cuantizacion | q8_0 (GGUF); el autor indica que mantiene el acierto a menos de 0,05 puntos respecto a los pesos sin reducir |
| Idiomas soportados | hbo (hebreo bíblico), he (hebreo), arc (arameo) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (`rabbinic-hebrew-points-q8_0.gguf`, 12,2 MB) |
| Tarea (pipeline) | token-classification |
| Libreria | crispembed (requiere CrispEmbed 0.17.22 o posterior) |
| SHA-256 del archivo | `924752967bc2a6f9c59b31f0be97e69aa650cd10e89ee8aeea67a2005e7f9ec5` |
| Descargas / likes | 214 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-26 / 2026-12-27 |

## Arquitectura y entrenamiento

La red son dos capas LSTM bidireccionales que operan sobre caracteres, con 4,9 millones de pesos, siguiendo el layout de Nakdimon 2. El modelo parte de older-hebrew-points y se afina durante ocho epocas; en las últimas cuatro se usan todos los textos de entrenamiento. El script de entrenamiento es `tools/diacritics/train/hebrew.py` del repositorio CrispEmbed. La salida respeta dos restricciones duras: las letras no pueden cambiar y los puntos que ya estaban presentes se conservan.

Los datos de entrenamiento (sin las particiones de ajuste y test) incluyen: el Westminster Leningrad Codex (dominio público); la Mishnah según el manuscrito Kaufmann editado por Dan Be'eri (Sefaria declara dominio público para 61 de 63 tratados, y "unknown" para Ta'anit y Avot); Rashi sobre Éxodo, Números y Deuteronomio en la edición Rosenbaum-Silbermann (Londres, 1929-1934, dominio público); 37 tratados del Talmud de Jerusalén en la edición de Heinrich W. Guggenheimer (De Gruyter, 1999-2015, CC BY), usando solo las palabras vocalizadas; Sefer HaAggadah de Bialik y Ravnitzky (314.819 palabras) y leyendas de Levner, Yavetz, Ben-Zion, Meyuhas y Rabinovitz (313.299 palabras) desde Project Ben-Yehuda vía el dataset NHLOCAL/project-ben-yehuda (CC0), excluyendo pasajes que comparten cinco palabras seguidas con textos de ajuste o test; ediciones de Metsudah Publications (199.171 palabras, CC BY según Sefaria); y prosa, fábulas y obras de referencia de Project Ben-Yehuda (183.603 palabras). No se menciona RLHF ni DPO: es un modelo supervisado de etiquetado por carácter.

## Capacidades

- Restitución de niqqud (puntos vocálicos) en hebreo rabínico, Mishnah, Rashi y arameo del Talmud, así como en hebreo bíblico.
- Etiquetado a nivel de carácter con la restricción de no alterar las letras y de conservar los puntos ya existentes.
- Soporte multilingue limitado a tres códigos: hbo, he y arc.
- Ejecución local en formato GGUF mediante ggml a través de la herramienta de línea de órdenes `crispembed --diacritize`.
- No se documentan tool calling, capacidades de agente, vision ni modo de razonamiento.

## Casos de uso

- Digitalización y edición de tratados del Talmud de Jerusalén y de la Mishnah: el modelo anade niqqud a transcripciones sin vocalizar; con un 78,4 % de palabras correctas en el Talmud de Jerusalén y un 81,7 % en la Mishnah en textos no vistos, sirve como primera pasada que un editor revisa después.
- Preparación de textos para ensenanza: los pasajes de Rashi y de la Mishnah pueden vocalizarse automáticamente (80,8 % y 81,7 % de acierto) para generar materiales de estudio que luego se corrigen manualmente.
- Construcción de corpus vocalizados para entrenar otros modelos: usar esta herramienta como anotador débil y filtrar las palabras con baja confianza antes de incorporarlas a un dataset.
- Procesamiento de arameo talmúdico en pipelines de PLN: al restituir los puntos, mejora la tokenización y el análisis morfológico posterior de textos rabínicos.
- Normalización de ediciones de dominio público o CC BY: aplicar el modelo a ediciones sin puntos (por ejemplo, partes del Westminster Leningrad Codex o textos de Project Ben-Yehuda) para homogeneizar su vocalización.
- Verificación asistida de vocalización existente: como los puntos ya presentes se conservan, se puede pasar un texto parcialmente vocalizado para completar solo las palabras sin puntos.
- Integración en herramientas de escritorio o servidores modestos: el archivo GGUF de 12,2 MB se ejecuta con ggml prácticamente en cualquier máquina, sin necesidad de GPU.

## Benchmarks y rendimiento

Porcentaje de palabras con todos los puntos correctos sobre textos no vistos (Berakhot y Peah del Talmud de Jerusalén, Rashi sobre Génesis y Levítico, unos 6.000 palabras cada conjunto; el Talmud de Babilonia no se midió):

| Modelo | Jerusalén Talmud | Rashi | Mishnah | Biblia |
|---|---:|---:|---:|---:|
| Este modelo (v3) | 78,4 % | 80,8 % | 81,7 % | 72,0 % |
| Segunda versión | 77,6 % | 79,6 % | 81,4 % | 70,9 % |
| Primera versión | 76,8 % | 76,5 % | 79,9 % | 68,4 % |
| older-hebrew-points | 56,9 % | 69,7 % | 80,7 % | 70,5 % |
| Reglas de Crisp Diacritics | 68,5 % | 83,4 % | 79,2 % | No disponible |

En pasajes sin secuencias de tres palabras presentes en los textos de entrenamiento, el acierto baja al 72,0 %. La model card enlaza además mediciones combinadas con textos de consulta y reglas en `docs/diacritics.md` del repositorio CrispEmbed.

## Requisitos de hardware

- Inferencia en CPU: el archivo cuantizado q8_0 ocupa 12,2 MB, por lo que cabe en cualquier equipo; el cuello de botella es la secuencia de caracteres, no la memoria.
- VRAM estimada para GPU: no disponible en la model card; con 4,9 millones de parámetros y pesos q8_0, la huella es del orden de decenas de MB.
- GPU recomendadas: no se especifican; cualquier GPU con OpenCL/Vulkan/CUDA compatible con ggml debería servir.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, y también en Raspberry Pi y similares.
- Opciones de despliegue: CrispEmbed 0.17.22 o posterior (comando `crispembed --diacritize`), sobre ggml; no se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Acierto (Jerusalén Talmud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rabbinic-hebrew-points (v3) | 4,9 M | LSTM bidireccional por carácter, GGUF | 78,4 % | CC BY 4.0 | Hugging Face (GGUF) |
| older-hebrew-points | No disponible | Mismo linaje, versión previa | 56,9 % | MIT | Hugging Face (GGUF) |
| Nakdimon (cstr/nakdimon-GGUF) | No disponible | Diacritización de hebreo moderno | No disponible | No disponible | Hugging Face (GGUF) |
| Reglas de Crisp Diacritics | No aplica (reglas) | Reglas lingüísticas | 68,5 % | No disponible | Repositorio CrispEmbed |

El autor recomienda Nakdimon para hebreo moderno y older-hebrew-points para usos donde la licencia MIT sea imprescindible.

## Limitaciones y advertencias

- Alrededor de una palabra de cada cinco sale mal, y más en la Biblia (72,0 % de acierto): hay que revisar los resultados antes de usarlos o imprimirlos.
- En pasajes del Talmud sin coincidencias de tres palabras con el entrenamiento, el acierto cae al 72,0 %.
- El Talmud de Babilonia no se ha medido; no hay garantía de rendimiento en ese corpus.
- El modelo solo anade puntos: no corrige erratas en las letras ni puede cambiar los puntos preexistentes, aunque estén mal.
- Los idiomas cubiertos son exclusivamente hbo, he y arc; para hebreo moderno el autor remite a Nakdimon.
- Obligaciones de licencia CC BY 4.0: al compartir el modelo hay que citar la edición de Guggenheimer, Metsudah Publications y Sefaria.
- Parte de los textos de entrenamiento proceden de Sefaria con licencia "unknown" en dos tratados (Ta'anit y Avot), lo que el propio autor declara.
- Requiere CrispEmbed 0.17.22 o posterior; versiones anteriores no son compatibles con este archivo GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/rabbinic-hebrew-points-GGUF
- Repositorio CrispEmbed: https://github.com/CrispStrobe/CrispEmbed
- Documentación de mediciones de diacríticos: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Modelo comparable (older-hebrew-points): https://huggingface.co/cstr/older-hebrew-points-GGUF
- Modelo para hebreo moderno (Nakdimon): https://huggingface.co/cstr/nakdimon-GGUF
- Segunda versión (árbol en HF): https://huggingface.co/cstr/rabbinic-hebrew-points-GGUF/tree/961937add961b9058ac112dac48b1d6d73b493e6
- Primera versión (árbol en HF): https://huggingface.co/cstr/rabbinic-hebrew-points-GGUF/tree/90a94c30265d2670880199f05a31ba7ac412e69e
- Dataset de Project Ben-Yehuda: https://huggingface.co/datasets/NHLOCAL/project-ben-yehuda
- Project Ben-Yehuda: https://benyehuda.org
- Sefaria: https://www.sefaria.org
