# cstr/CrispNLP-GGUF

## Resumen
CrispNLP-GGUF es un repositorio experimental de la organizacion cstr que agrupa una familia de modelos compactos de procesamiento del lenguaje natural en formato GGUF, disenados para el runtime offline CrispEmbed. No es un modelo generativo: son cabezales de etiquetado de tokens (POS, sintaxis de dependencias y entidades nombradas) para cinco lenguas: arabe, griego antiguo, hebreo, persa y latin. Cada archivo combina una LSTM de caracteres, dos capas bidireccionales de frase, un clasificador POS y cabezales de sintaxis y entidades.

La relevancia reciente viene de las actualizaciones de finales de diciembre de 2026: un checkpoint de arabe continuado que sube el POS en PADT del 93,97% al 94,79% y mejora el F1 de tokens de entidad en IAHLT del 80,03% al 81,61%, variantes especializadas (tafsir arabe, hebreo biblico, griego ponderado, ediciones latinas) y un decodificador C++ que recupera 11.695 cabezas correctas netas sobre 99.980 posiciones. Los pesos completos suman unos 6,27 millones de parametros y el repositorio ocupa 0,3 GB.

Su importancia practica esta en el analisis documental completamente offline para lenguas historicas y semiticas, un nicho mal cubierto por modelos generativos grandes. Todos los pesos se distribuyen bajo licencia MIT y con cuantizacion Q8_0 o mixta F16, pero requieren el runtime CrispEmbed: los motores de generacion de texto habituales no pueden ejecutar esta arquitectura.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de caracteres y bidireccional (BiLSTM), dos capas de frase, con cabezales POS, de sintaxis (dependencias) y de entidades |
| Parametros totales | 6.268.310 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y GGUF "mixed" (tensores de caracteres en F16) |
| Idiomas soportados | Arabe (ar), griego antiguo (grc), hebreo (he), persa (fa), latin (la) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Cada GGUF es un pipeline compacto de etiquetado: una LSTM a nivel de caracter alimenta dos capas bidireccionales a nivel de frase y, sobre ellas, se montan un clasificador POS y cabezales de sintaxis v2 de tamano medio y de entidades. En arabe, hebreo y persa se anaden predicciones de expansiones de cliticos. Los cabezales de dependencias estan validados con un decodificador C++ que elige un arbol de dependencias completo a partir de la raiz predicha y que ha recuperado 11.695 cabezas correctas netas en 99.980 posiciones con los mismos pesos. La decodificacion de entidades usa umbrales calibrados sobre validacion y puede revertirse a las decisiones previas con la variable CRISPEMBED_NLP_LEGACY_DECODE=1.

No se publican el numero total de tokens de entrenamiento ni la composicion completa del corpus. Las continuaciones y destilaciones disponibles indican el uso de conjuntos especificos: PADT (arabe), Perseus y PROIEL (griego antiguo), IAHLT Knesset e IAHLT NER (hebreo, con datos de IAHLT bajo CC BY 4.0), PerDT (persa), ITTB y LLCT (latin), 237.846 tokens etiquetados automaticamente de cuatro volumenes de openMGH para las ediciones latinas (CC BY 4.0) y 22 suras reservadas para el checkpoint de tafsir. No se documenta RLHF, DPO ni entrenamiento por preferencia; el ajuste se hace con objetivos supervisados de etiquetado y perdida ponderada en el caso del griego.

## Capacidades
- Etiquetado POS (part-of-speech) para arabe, griego antiguo, hebreo, persa y latin sobre tokens de superficie.
- Analisis sintactico de dependencias con prediccion de arbol completo mediante el decodificador C++ de CrispEmbed.
- Reconocimiento de entidades nombradas con umbrales calibrados (token F1 de entidad en IAHLT: 81,61% en la version ajustada).
- Prediccion de expansiones de cliticos en arabe, hebreo y persa.
- Analisis de texto historico y con normalizacion: tafsir coranico con punto diacritico, hebreo biblico con punto diacritico y ediciones de cartas y cronicas latinas de Monumenta Germaniae Historica.
- Ejecucion offline completa y en navegador (WASM) sin GPU ni API externa.
- No genera texto, no tiene modo "thinking" ni capacidades multimodales; no es un modelo conversacional.

## Casos de uso
- Analisis filologico de manuscritos arabes clasicos: usar el checkpoint de tafsir (`nlp-ar-v3-tafsir`) para etiquetar sura por sura con POS y dependencias; la concordancia en palabras con puntos diacriticos sube del 20,30% al 77,10% con la exportacion mixta.
- Procesamiento de hebreo biblico: `nlp-he-v3-biblical` eleva la concordancia de etiquetas de raiz en Jonas con puntos diacriticos del 32,01% al 64,38% en la primera semilla y hasta el 64,20% en la segunda, util para corpus teologicos y ediciones criticas.
- Edicion digital de cartas y cronicas latinas: el checkpoint de ediciones usa 237.846 tokens de cuatro volumenes MGH para mejorar POS (ITTB 96,07% a 96,18%) y dependencias (LLCT 79,16% a 79,96%) sobre texto medieval normalizado.
- Gestion de conocimiento en arabe moderno: el checkpoint general (`ar_v3_continued-q8_0.gguf`) detecta entidades con F1 de tokens 81,61% en texto IAHLT, adecuado para indexar noticias o documentos administrativos en dispositivos sin red.
- Extraccion offline en aplicaciones de escritorio: CrispFolio y CrispOffice integran los checkpoints con selectores CLI (`ar-tafsir`, `he-biblical`), pensados para flujos donde no se puede enviar texto sensible a servidores externos.
- Investigacion linguistica comparada: los cabezales de dependencias permiten comparar estructuras sintacticas en griego antiguo (Perseus, 87,50% POS) y persa (PerDT, 93,10% POS) dentro del mismo runtime, con resultados reproducibles mediante los checksums SHA256SUMS publicados.

## Benchmarks y rendimiento
Resultados reportados por el autor en la model card (exactitud POS sobre tokens de superficie, cabezal correcto y cabezal con relacion correcta):

| Modelo | Benchmark | POS | Cabezal correcto | Cabezal y relacion |
|---|---|---:|---:|---:|
| Arabe continuado | PADT | 94,79% | 55,73% | 39,25% |
| Griego antiguo expandido | Perseus | 87,50% | 58,43% | 48,92% |
| Griego antiguo ponderado | Perseus / PROIEL | +1,16 pp en Perseus | no disponible | no disponible |
| Hebreo destilado | IAHLT Knesset | 91,81% | 65,75% | 55,79% |
| Persa destilado | PerDT | 93,10% | 71,18% | 63,50% |
| Latin destilado | ITTB | 96,07% | 63,84% | 56,28% |
| Arabe v3 original | PADT | 85,58% | no disponible | F1 bruto span+POS 85,55% |

Otros datos de rendimiento documentados:
- Arabe entidades: F1 de tokens 80,03% a 81,61% en IAHLT, con precision de 86,91% a 83,66%.
- Hebreo entidades: F1 de tokens 46,55% a 54,05%, con precision de 84,38% a 62,50%.
- Ediciones latinas: F1 de nombre propio ITTB de 65,91% a 60,67% sobre 49 nombres propios de oro.
- Decodificador C++ de arboles: 11.695 cabezas correctas netas sobre 99.980 posiciones.
- GGUF mixto latino: 34 a 18 discrepancias sobre 32.505 tokens de desarrollo al mantener tensores de caracteres en F16.

No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no son aplicables a un modelo de etiquetado sin generacion.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 6,27 millones de parametros y Q8_0, la huella de pesos es del orden de decenas de MB por archivo.
- GPU recomendadas: no aplica; los modelos estan pensados para CPU, inclusive en navegador mediante WASM.
- Cabe en cualquier equipos de consumo e incluso en movil; no se requieren GPU de consumo como RTX 4090, A100 ni H100.
- Despliegue: exclusivamente mediante el runtime CrispEmbed (bundle WASM offline y aplicaciones de escritorio CrispFolio y CrispOffice). No es compatible con vLLM, llama.cpp, Ollama ni TGI, segun advierte el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Los modelos de etiquetado POS/NER de referencia para arabe, griego antiguo, hebreo, persa y latin (como los basados en transformers de la familia XLM-R o UDify) no aparecen citados en la model card ni con resultados medidos en los mismos conjuntos.

| Criterio | CrispNLP-GGUF | Alternativa tipo transformer multilingue |
|---|---|---|
| Parametros | 6,27 M | no disponible en la informacion |
| Contexto | no disponible | no disponible en la informacion |
| POS arabe (PADT) | 94,79% | no disponible |
| Licencia | MIT | no disponible en la informacion |
| Disponibilidad | GGUF + runtime CrispEmbed | no disponible en la informacion |

## Limitaciones y advertencias
- Experimentales: el autor los etiqueta como "experimental" y sus resultados en libros historicos siguen siendo inciertos.
- Segun el autor, la exactitud se midio repetidamente sobre los mismos splits, lo que puede inflar las cifras.
- La compatibilidad es muy restringida: los runtimes genericos de GGUF no pueden ejecutar esta arquitectura; hace falta CrispEmbed.
- Los cabezales de entidades usan umbrales ajustados sobre validacion; variaciones de datos pueden degradar precision (en hebreo cae del 84,38% al 62,50%).
- Las continuaciones pueden empeorar metricas concretas: el griego ponderado pierde 0,52 puntos en Perseus en la segunda semilla y el latin pierde 5,24 puntos de F1 en nombres propios.
- Las mediciones POS usan tokens de superficie ya proporcionados; el modelo no realiza segmentacion ni tokenizacion completa por si mismo.
- El rendimiento esta documentado solo para cinco lenguas concretas; no hay cobertura de otras.
- La licencia MIT permite uso comercial, pero los datasets de terceros (IAHLT, MGH, BSB) estan bajo CC BY 4.0 y exigen atribucion.
- Al ser un modelo discriminativo de etiquetado, no es susceptible de alucinacion generativa, pero sus predicciones de entidades pueden incluir falsos positivos detectables solo por validacion manual.

## Enlaces
- Hugging Face: https://huggingface.co/cstr/CrispNLP-GGUF
- Runtime CrispEmbed: https://github.com/CrispStrobe/CrispEmbed/tree/main
- Demo en navegador: https://crispstrobe.github.io/CrispEmbed/nlp/
- Bundle offline WASM: https://github.com/CrispStrobe/CrispEmbed/releases/tag/crispnlp-wasm-v3
- CrispFolio (preview Linux): https://github.com/CrispStrobe/CrispFolio/releases/tag/nlp-linux-preview-4
- CrispOffice (preview Linux): https://github.com/CrispStrobe/CrispOffice/releases/tag/nlp-linux-preview-4
- Decodificador C++ de arboles: https://github.com/CrispStrobe/CrispEmbed/blob/f27e00e5d/docs/validation/nlp/trees/README.md
- Mediciones POS y contexto: https://github.com/CrispStrobe/CrispEmbed/blob/f27e00e5d/docs/validation/nlp/context/README.md
- Decodificador de entidades arabe: https://github.com/CrispStrobe/CrispEmbed/tree/crispnlp-wasm-v3/docs/validation/nlp/arabic-registers
- Dataset IAHLT NER: https://huggingface.co/datasets/HebArabNlpProject/arabic-iahlt-NER/tree/f3b43f40dcef6ea30c46aee455ede12f8333601a
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
