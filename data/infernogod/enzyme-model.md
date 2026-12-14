# infernogod/enzyme-model

## Resumen

Enzyme-model es un artefacto de clasificación enzimática presentado por el usuario infernogod como envío a la tarea `leak-curber-enzyme-classification`, un ejercicio tipo leaderboard. No se trata de un modelo de lenguaje neuronal al uso, sino de un sistema basado en búsqueda de homología con DIAMOND y votación por bitscore, complementado con una amplia base de datos de referencia construida a partir de UniProtKB, BRENDA, CatPred-DB, DLKcat, ESP, CataPro y PDB/SIFTS, entre otras fuentes. Su objetivo es asignar números EC (Enzyme Commission) a secuencias proteicas.

El repositorio ocupa 2,3 GB y contiene pesos y bases de datos de referencia, pero la model card no documenta parámetros, arquitectura transformer ni longitud de contexto, lo que confirma que no es un modelo generativo. La relevancia actual es limitada fuera del contexto académico del curso o competición para el que fue creado: se trata de un pipeline de anotación funcional de proteínas, no de un modelo de propósito general.

La información pública es escasa: cero descargas, dos likes, sin licencia declarada, sin idiomas y sin pipeline especificado. Todo lo que sigue se deriva exclusivamente de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; pipeline de búsqueda de homología con DIAMOND y votación por bitscore sobre bases de datos de referencia |
| Parametros totales | No disponible (no aplicable) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplicable) |
| Tipos de cuantizacion | No disponible (no aplicable) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Bases de datos DIAMOND (`.dmnd`), ficheros `.npz` y `.json` de huellas de secuencia; no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema no entrena una red neuronal. Su funcionamiento se basa en una búsqueda de homología con DIAMOND contra una base de referencia masiva y una votación por bitscore para asignar números EC. La base de referencia se construye fusionando múltiples fuentes externas declaradas: UniProtKB/Swiss-Prot (31.985 secuencias únicas añadidas), UniProtKB/TrEMBL con evidencia a nivel de proteína (62.670 secuencias), TrEMBL con evidencia a nivel de transcrito (206.689 secuencias en una base separada `weights/trembl_ev2.dmnd` para una segunda pasada en modo rápido), CatPred-DB (2.354 secuencias nuevas), BRENDA 2023.1 (4.601 secuencias nuevas), DLKcat (3.960), ESP (40.600), UniParc para accesiones citadas por BRENDA (2.509), PDB/SIFTS (1.353), ESP sin EC con EC actual de UniProtKB (36.659) y BRENDA 2026.1 (2.848 accesiones nuevas).

La innovación técnica principal es la tabla de etiquetas por secuencia exacta (`weights/srchash.npz` + `srchash_sets.json`), con 21,05 millones de huellas de secuencia de 64 bits (primeros 16 dígitos hexadecimales del MD5 de la secuencia). Cada huella toma su conjunto de EC de la primera fuente que lo tenga, en un orden priorizado: BRENDA 2026.1, BRENDA 2023.1, CatPred-DB, CataPro, DLKcat, PDB/SIFTS, UniProtKB unreviewed, ESP y ESP con EC actual. El orden se eligió empíricamente sobre las etiquetas de entrenamiento: entre las 14.122 proteínas de entrenamiento que no están en Swiss-Prot, BRENDA y la EC actual de UniProt discrepan en 370 casos, y la EC de BRENDA es correcta en el 94,7 % de ellos. También se descarga UniProtKB unreviewed completo con EC (28,4 millones de entradas) reducido a huellas de 64 bits sin almacenar secuencias.

## Capacidades

- Clasificación enzimática: asignación de números EC a secuencias proteicas mediante búsqueda de homología y votación por bitscore.
- Búsqueda de homología rápida con DIAMOND, con una segunda pasada opcional en modo rápido contra TrEMBL con evidencia a nivel de transcrito.
- Resolución de etiquetas por coincidencia exacta de secuencia mediante huellas MD5 de 64 bits (21,05 millones de entradas).
- Priorización de fuentes de etiquetas según evidencia empírica (BRENDA por delante de UniProt unreviewed en proteínas no revisadas).
- Integración de datos de cinética enzimática (kcat, Km, kcat/Km) de CatPred-DB, DLKcat y CataPro como fuentes de etiquetas EC.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-step ni capacidades multilingües.

## Casos de uso

- Anotación funcional de proteomas no revisados: usar la búsqueda DIAMOND contra la base de referencia para asignar EC a secuencias de TrEMBL sin anotación manual, aprovechando la segunda pasada contra `trembl_ev2.dmnd`.
- Consolidación de anotaciones EC discrepantes: la tabla de prioridad de fuentes permite resolver conflictos entre BRENDA, UniProt y ESP con un criterio empírico (94,7 % de acierto de BRENDA en el subconjunto de validación).
- Enriquecimiento de pipelines de metagenómica: clasificar secuencias predichas por herramientas de descubrimiento de enzimas antes de priorizar candidatos para ensayos.
- Deduplicación y control de fugas en competiciones: la tabla de huellas de secuencia sirve para detectar solapamientos entre conjuntos de entrenamiento y test en tareas de clasificación enzimática.
- Construcción de conjuntos de referencia curados: fusionar UniProt, BRENDA, CatPred-DB y PDB/SIFTS con pesos diferenciados (1,0 para revisadas, 0,2 para no revisadas) para generar bases de anotación reproducibles.
- Auditoría de etiquetas en bases de datos de cinética: contrastar las EC de CatPred-DB, DLKcat y CataPro con las de BRENDA 2026.1 para detectar anotaciones obsoletas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una métrica interna de validación: sobre las 14.122 proteínas de entrenamiento ausentes de Swiss-Prot, la EC de BRENDA resulta correcta en el 94,7 % de los 370 casos de discrepancia frente a la EC actual de UniProt. No se aportan cifras de precisión, recall ni F1 sobre el conjunto de test de la tarea.

## Requisitos de hardware

- VRAM: no aplicable; no es un modelo neuronal y no requiere GPU para inferencia, aunque DIAMOND se beneficia de CPU con muchas hebras y de memoria RAM abundante.
- Memoria RAM: las bases DIAMOND y la tabla de huellas de 21,05 millones de entradas requieren un volumen de memoria proporcional al tamaño del repositorio (2,3 GB en disco, más en carga).
- GPU recomendadas: no aplicable.
- Cabe en GPU consumer: no aplicable.
- Opciones de despliegue: ejecución directa de DIAMOND más los scripts de construcción de la tabla de huellas (`tools/build_source_hash.py`, `tools/fetch_uniprot_hash.py`); no hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Enfoque | Fuentes de datos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Enzyme-model (infernogod) | DIAMOND + votación por bitscore + tabla de huellas | UniProt, BRENDA, CatPred-DB, DLKcat, ESP, CataPro, PDB/SIFTS | No disponible | Hugging Face, 0 descargas |
| ESP (Kroll et al., 2023) | Modelo de enzyme-substrate con representaciones proteicas | UniProt | No disponible en la información | Repositorio `AlexanderKroll/ESP` |
| CatPred-DB (Boorla & Maranas, 2025) | Conjunto de datos de cinética enzimática | BRENDA, SABIO-RK | No disponible en la información | Hugging Face `RosettaCommons/CatPred-DB` |
| DLKcat (Li et al., 2022) | Predicción de kcat con red neuronal | BRENDA, SABIO-RK | No disponible en la información | Repositorio `SysBioChalmers/DLKcat` |

No se dispone de datos comparativos de rendimiento entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con métricas de LLM.
- La licencia no está declarada, lo que impide determinar si el uso comercial es posible; las fuentes subyacentes tienen licencias propias (UniProt CC BY 4.0, BRENDA CC BY 4.0) que deben respetarse por separado.
- Dependencia crítica de la calidad y vigencia de las bases externas: cambios en UniProt o BRENDA pueden alterar las etiquetas y los resultados.
- La prioridad de fuentes se calibró sobre un subconjunto pequeño (370 discrepancias), por lo que la generalización a otras taxonomías o familias enzimáticas no está validada.
- Riesgo de sesgo hacia enzimas sobrerrepresentadas en BRENDA y UniProt, con cobertura desigual en familias poco estudiadas.
- El repositorio tiene 0 descargas y 2 likes, sin señales de validación por parte de la comunidad ni resultados publicados en el leaderboard.
- No se documentan idiomas, pipeline ni formatos de pesos estándar, lo que complica la integración con herramientas convencionales de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/infernogod/enzyme-model
- UniProt REST API: https://rest.uniprot.org/uniprotkb/stream
- CatPred-DB: https://huggingface.co/datasets/RosettaCommons/CatPred-DB
- Repositorio EnzymeMap (BRENDA redistribuida): https://github.com/hesther/enzymemap
- DLKcat: https://github.com/SysBioChalmers/DLKcat
- ESP: https://github.com/AlexanderKroll/ESP
- CataPro: https://github.com/zchwang/CataPro
- BRENDA: https://www.brenda-enzymes.org/download.php
