# Manish2kh4/indictrans

## Resumen

`Manish2kh4/indictrans` es un paquete de recursos en tiempo de ejecución para la capa de transliteración de code-mixing del sistema Finesse TTS (módulo `utils/codemix_xlit`). No es un modelo generativo de texto al uso, sino un conjunto de artefactos que permiten reescribir palabras inglesas incrustadas en texto en lenguas índicas a la grafía propia de cada lengua, con la ortografía con la que un hablante de inglés indio las pronuncia, de forma que una voz sintética índica las lea correctamente. También cubre el caso inverso: texto escrito íntegramente en latín se lee palabra a palabra, devolviendo las palabras propias de la lengua a su grafía nativa.

El núcleo del paquete es el modelo IndicXlit en→indic v1.0 de AI4Bharat, convertido a CTranslate2, acompañado de léxicos revisados y generados, diccionarios de frecuencias podados para el rescoring, pronunciaciones inglesas derivadas del CMU Pronouncing Dictionary, listas de nombres propios y topónimos, datos de género para marathi y ficheros de contexto para desambiguar grafías latinas ambiguas. El paquete cubre 22 lenguas índicas (Dogri y Santali se resuelven a través del modelo de hindi) y, desde la versión 1.5, incorpora listas para lenguas no índicas (japonés, árabe en varias variantes y español) bajo `intl/`.

La versión documentada es la 1.5.32+879a72f22e86, generada por `tools/codemix_xlit/build_assets.py`, con un `manifest.json` que lista cada fichero con su tamaño y SHA-256. El repositorio ocupa 0,6 GB y no registra descargas, lo que sugiere un uso interno o experimental dentro de un pipeline TTS mayor. Su relevancia práctica está en resolver un problema muy concreto de los sistemas TTS para mercados multilingües: la pronunciación correcta de anglicismos y code-mixing en contextos índicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer IndicXlit en→indic v1.0 convertido a CTranslate2, más capas de léxico, rescoring y contexto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operación a nivel de palabra y de frase corta) |
| Tipos de cuantizacion | no disponible (pesos CTranslate2; no se documentan variantes) |
| Idiomas soportados | hi, mr, ne, mai, sa, brx, kok, doi, gu, pa, or, ta, te, kn, ml, mni, bn, as, ur, sd, ks, sat (22 lenguas índicas); además listas intl para japonés, árabe (estándar, egipcio, del Golfo, najdí, hijazí) y español |
| Licencia | other (licencias mixtas: MIT para el modelo IndicXlit y diccionarios de frecuencias de AI4Bharat; BSD-style para CMUdict; el resto según NOTICE) |
| Formato de pesos | CTranslate2 (`model/`), JSON y TSV para léxicos, frecuencias y contexto |

## Arquitectura y entrenamiento

El componente neuronal es el modelo IndicXlit en→indic v1.0 de AI4Bharat, un transformer de transliteración entrenado para convertir palabras en alfabeto latino a las grafías de lenguas índicas. En este paquete se distribuye ya convertido a CTranslate2, lo que permite inferencia eficiente en CPU sin depender de PyTorch. Sobre esa base se superponen varias capas deterministas y estadísticas: léxicos revisados y generados por lengua, diccionarios de frecuencias podados para rescoring de candidatos, un ranker de candidatos y ficheros de contexto (`roman_ctx/`) que resuelven grafías latinas que corresponden a dos palabras distintas según las palabras vecinas.

El entrenamiento original de IndicXlit corresponde a AI4Bharat y no se detalla en esta model card; el paquete aquí publicado no reporta tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, porque no es un modelo instruido sino un transliterador. Las innovaciones destacables son de ingeniería de recursos: el uso de CMUdict para pronunciaciones inglesas, la incorporación de género gramatical para marathi (`gender/mr.json`, que hace que una forma tecleada como zala/karaycha/tumcha adopte el género de su sustantivo), la detección de nombres propios por capitalización (`names/<code>.json`) y la desambiguación por contexto de frase. La versión 1.5 añade listas para lenguas no índicas y, para peticiones en inglés, tablas que devuelven a latín palabras escritas en otros alfabetos.

## Capacidades

- Transliteración de palabras inglesas embebidas en texto índico a la grafía de la lengua destino, con ortografía basada en la pronunciación del inglés indio.
- Transliteración inversa: texto escrito íntegramente en latín se procesa palabra a palabra y las palabras propias de la lengua vuelven a su grafía nativa.
- Cobertura de 22 lenguas índicas, con Dogri y Santali resueltas mediante el modelo de hindi.
- Rescoring de candidatos de transliteración mediante diccionarios de frecuencias podados.
- Desambiguación contextual de grafías latinas ambiguas (`roman_ctx/`).
- Concordanza de género gramatical en marathi para formas verbales y posesivas tecleadas en latín.
- Reconocimiento de nombres propios y topónimos índicos por capitalización.
- Listas de pronunciación inglesa (CMUdict) y correcciones revisadas.
- Soporte de code-mixing para lenguas no índicas: japonés (katakana), árabe en cinco variantes y español, con la fuente de cada fila registrada.
- Integración pensada para TTS: el objetivo es que una voz índica lea correctamente anglicismos y texto code-mixed.

## Casos de uso

- Síntesis de voz para mercados índicos con code-mixing: el paquete se inserta antes del front-end del TTS para que frases como las que mezclan hindi e inglés se pronuncien con la fonética esperada por el hablante, en lugar de leer los anglicismos con reglas ortográficas índicas.
- Normalización de texto de entrada en asistentes de voz: convierte palabras latinas a la grafía nativa antes de pasarlas al modelo acústico, reduciendo errores de pronunciación en nombres de marcas, productos y términos técnicos.
- Procesamiento de texto generado por usuarios en redes sociales: los usuarios índicos escriben con frecuencia en latín informal; el paquete devuelve esas palabras a su grafía nativa para tareas posteriores de TTS, búsqueda o indexación.
- Localización de contenidos para 22 lenguas índicas: un mismo pipeline permite adaptar la lectura de anglicismos a hindi, marathi, tamil, bengalí, urdu, etc., reutilizando el mismo modelo base y léxicos por lengua.
- Lectura accesible de documentos con terminología inglesa: en sistemas de lectura en voz alta para personas con discapacidad visual, mejora la inteligibilidad de textos técnicos o administrativos plagados de anglicismos.
- Preprocesado para pipelines ASR/TTS bidireccionales: la transliteración inversa (latín desde otras grafías) facilita normalizar entradas multiescritura antes de alimentar un reconocedor o un sintetizador.
- Generación de pronunciaciones para lexicones personalizados: los ficheros de pronunciación inglesa y las listas de nombres permiten construir lexicones específicos de dominio para voces comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,6 GB, por lo que cabe holgadamente en disco de cualquier máquina de desarrollo.
- El modelo IndicXlit convertido a CTranslate2 está pensado para inferencia en CPU; no se documentan requisitos de VRAM ni de GPU.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el formato CTranslate2 permite ejecución en CPU y, opcionalmente, en GPU, pero la model card no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la documentación; por el tamaño del paquete es plausible, pero no se aporta dato.
- Opciones de despliegue: CTranslate2 como runtime principal; el resto de capas son ficheros JSON/TSV que se cargan en memoria. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manish2kh4/indictrans | Paquete de transliteración code-mix para TTS (IndicXlit + léxicos) | 22 índicas + listas intl | no disponible | other (mixta) | Hugging Face, 0 descargas |
| AI4Bharat IndicXlit | Modelo de transliteración en→indic | Lenguas índicas | no disponible | MIT | GitHub y Hugging Face de AI4Bharat |
| Google Transliteration / Aksharamukha | Herramientas de transliteración entre escrituras | Múltiples | no aplica | Varía | Servicios y librerías |

La comparación con IndicXlit original es la más directa: este paquete lo envuelve y añade rescoring, léxicos, género y contexto, pero no publica métricas propias frente al modelo base. Frente a herramientas de transliteración genéricas, la diferencia está en el enfoque específico a code-mixing y a la pronunciación para TTS, no en cobertura lingüística general.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni razona; solo translitera y normaliza a nivel de palabra y frase corta.
- No se han publicado métricas de calidad (accuracy, WER de pronunciación, etc.) en la información disponible; la evaluación queda a cargo del integrador.
- La licencia es `other` con componentes de distintas procedencias (MIT, BSD-style y otros); es imprescindible revisar `LICENSE` y `NOTICE` antes de uso comercial y conservar las atribuciones al redistribuir.
- Dogri y Santali dependen del modelo de hindi, lo que puede degradar la calidad en esas lenguas.
- La desambiguación contextual se limita a los patrones recogidos en `roman_ctx/`; palabras ambiguas fuera de esos contextos pueden resolverse mal.
- El reconocimiento de nombres propios se basa en capitalización, lo que falla en texto todo en minúsculas o todo en mayúsculas.
- La cobertura de lenguas no índicas (japonés, árabe, español) es parcial y depende de las listas `intl/`, con fuentes heterogéneas.
- Riesgo de sesgo en los léxicos y frecuencias: las listas reflejan los corpus de origen y pueden infrarrepresentar variantes regionales, nombres menos comunes o neologismos.
- Sin descargas registradas ni comunidad activa: la madurez y el mantenimiento del paquete no están contrastados.
- No apto para tareas de traducción: reescribe grafías, no traduce significados.

## Enlaces

- Hugging Face: https://huggingface.co/Manish2kh4/indictrans
- IndicXlit (AI4Bharat): https://github.com/AI4Bharat/IndicXlit
- CMU Pronouncing Dictionary: https://github.com/cmusphinx/cmudict
