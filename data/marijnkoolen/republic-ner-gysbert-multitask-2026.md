# marijnkoolen/republic-ner-gysbert-multitask-2026

## Resumen

REPUBLIC NER GysBERT multitask 2026 es un etiquetador de entidades nombradas (NER) para las resoluciones de los Estados Generales de la Republica neerlandesa (1576-1796), tanto manuscritas como impresas, procedentes del Nationaal Archief (NL-HaNA 1.01.02 y 1.10.94). Lo desarrollan Marijn Koolen, Rik Hoekstra, Esger Renkema, Ronald Sluijter y Joris Oddens, del Huygens Institute y del DHLab del KNAW Humanities Cluster, dentro del proyecto REPUBLIC.

Se trata de un fine-tuning del encoder historico GysBERT (`emanjavacas/GysBERT`) realizado con MaChAmp. El modelo resuelve un problema habitual en humanidades digitales: detectar de forma simultanea varias categorias de entidades que se solapan dentro del mismo texto (por ejemplo, un cargo dentro de un nombre de persona). Para ello se entrena como un unico modelo multitarea con ocho tareas BIO y decodificadores CRF.

Es relevante ahora porque ofrece una alternativa open source y de bajo coste de despliegue (entrenado en una sola GPU A10 durante 6,6 horas) a los modelos NER generalistas, con etiquetas adaptadas a la lengua neerlandesa moderna temprana y con un conjunto de datos de referencia publicado en Zenodo. La longitud de contexto util esta limitada a 128 subwords del encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GysBERT) con cabecera multitarea MaChAmp: 8 tareas BIO con decodificadores CRF |
| Parametros totales | No disponible (no se indica en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 subwords (posiciones de entrenamiento de GysBERT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Neerlandes (`nl`), centrado en neerlandes historico (moderno temprano, siglos XVI-XVIII) |
| Licencia | CC BY 4.0 (modelo base GysBERT: MIT) |
| Formato de pesos | Checkpoint MaChAmp (`model.pt`, PyTorch serializado); no es un modelo `transformers` |

## Arquitectura y entrenamiento

El modelo parte de GysBERT, un encoder basado en BERT entrenado sobre neerlandes historico, y anade una cabecera multitarea de MaChAmp con ocho tareas de etiquetado secuencial BIO y decodificadores CRF independientes: PER (personas), HOE (cargos, oficios, titulos y grupos de personas por calidad), ORG (organizaciones y organismos), LOC (lugares), DAT (fechas), COM (comisiones de los Estados Generales), RES (referencias a resoluciones) y NAM (otros nombres: tratados, impuestos y similares). Las etiquetas pueden anidarse, por ejemplo un HOE dentro de un PER.

El ground truth es REPUBLIC NER v6_agent_v6: 2.923 resoluciones etiquetadas con las ocho categorias del proyecto voluntario "Tag de Besluiten", reetiquetadas por agentes de etiquetado LLM (Claude de Anthropic, ejecutado como subagentes de Claude Code) bajo reglas de decision escritas: Claude Sonnet 5.5 para 376 resoluciones y Claude Opus 5.5 para las otras 2.547. Las reglas se consensuaron con un miembro del equipo REPUBLIC cuyos veredictos se reincorporaron a las etiquetas. La particion es de 2.324 resoluciones de entrenamiento y 302 de test. El entrenamiento consta de 10 epocas, entrada de 128 subwords, batch size de 32, commit `33f9b97` de MaChAmp y una unica NVIDIA A10 durante 6,6 horas.

## Capacidades

- Reconocimiento de entidades nombradas en neerlandes historico (1576-1796) en ocho categorias: PER, HOE, ORG, LOC, DAT, COM, RES y NAM.
- Etiquetado multitarea con etiquetas anidadas (por ejemplo, un cargo dentro de una persona) mediante decodificadores CRF por tarea.
- Procesamiento de texto manuscrito e impreso una vez transcrito a texto plano; el modelo no realiza reconocimiento de escritura.
- Salida en formato BIO por token, alineada con la tokenizacion del dataset de entrenamiento.
- Cobertura linguistica restringida al neerlandes (en especial el registro administrativo moderno temprano); no se documentan capacidades multilingues ni generativas.
- No dispone de tool calling, function calling, modo de razonamiento ni otras capacidades de agentes: es un modelo discriminativo de etiquetado.

## Casos de uso

- Extraccion de redes de personas y cargos en las resoluciones: el modelo etiqueta simultaneamente PER y HOE, lo que permite reconstruir quien ocupaba que oficio en cada sesion y fechar la evolucion de los cargos en el periodo 1576-1796.
- Indexacion y busqueda semantica del archivo del Nationaal Archief: al etiquetar LOC, ORG, DAT y RES se pueden construir indices facetados que permitan localizar resoluciones por lugar, organismo o fecha.
- Historia de las instituciones: la etiqueta COM identifica comisiones de los Estados Generales, util para estudiar la formacion y disolucion de organos de gobierno a lo largo de dos siglos.
- Analisis diplomatico de tratados y fiscalidad: NAM captura tratados e impuestos, y RES enlaza unas resoluciones con otras, lo que facilita construir grafos de referencias internas del archivo.
- Curaduria y control de calidad de transcripciones (HITL): el modelo propone etiquetas sobre texto nuevo y los revisores humanos corrigen las discrepancias, reduciendo el coste del etiquetado manual frente al proyecto volunteer original.
- Enriquecimiento de corpus para investigacion en humanidades digitales: la salida BIO puede volcarse a bases de datos relacionales o RDF para estudios cuantitativos de la administracion neerlandesa.
- Pre-etiquetado de lotes para entrenar o validar otros modelos NER historicos: el micro-F1 exacto de 0,852 sobre el conjunto de test permite usar el modelo como anotador inicial en un flujo activo de aprendizaje.

## Benchmarks y rendimiento

Resultados sobre las 302 resoluciones de test. Exact = coincidencia exacta de span y etiqueta; lenient = solapamiento parcial con la misma etiqueta.

| Etiqueta | F1 exacto | F1 lenient | 1576-1702 (manuscrito) | 1705-1753 (impreso) | 1754-1796 (impreso) |
|---|---:|---:|---:|---:|---:|
| HOE | 0,793 | 0,929 | 0,709 | 0,846 | 0,840 |
| LOC | 0,896 | 0,961 | 0,874 | 0,925 | 0,896 |
| PER | 0,903 | 0,985 | 0,871 | 0,912 | 0,930 |
| ORG | 0,828 | 0,905 | 0,822 | 0,880 | 0,797 |
| DAT | 0,864 | 0,968 | 0,815 | 0,866 | 0,915 |
| RES | 0,847 | 0,911 | 0,727 | 0,868 | 0,894 |
| COM | 0,836 | 0,927 | 0,839 | 0,980 | 0,692 |
| NAM | 0,630 | 0,783 | 0,512 | 0,733 | 0,645 |
| micro | **0,852** | 0,944 | 0,813 | 0,886 | 0,869 |

Los registros manuscritos del siglo XVII (0,813) son los peores y NAM es la etiqueta mas debil. El archivo `test_scores_machamp.json` del repositorio guarda el span F1 propio de MaChAmp sobre el mismo fichero de test. No se han publicado comparativas con otros modelos sistematicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica en la model card; por el tamano del repositorio (0,4 GB) y tratarse de un encoder pequeno, cabe con holgura en cualquier GPU de consumo actual, aunque no se dan cifras oficiales.
- GPU de entrenamiento: una NVIDIA A10 durante 6,6 horas, lo que indica un modelo apto para entrenamiento y fine-tuning en una sola tarjeta.
- GPU recomendadas para produccion: no se documentan; al ser un encoder BERT con ventana de 128 subwords y un checkpoint PyTorch serializado, cualquier A100, H100, RTX 4090 o incluso CPU puede ejecutarlo, pero el rendimiento real no esta medido.
- Despliegue: el autor requiere usar MaChAmp (predict.py) con el commit 33f9b97; el fichero `model.pt` no es directamente cargable en vLLM, llama.cpp, Ollama ni TGI con el pipeline estandar de `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Base | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| REPUBLIC NER GysBERT multitask 2026 (`marijnkoolen/republic-ner-gysbert-multitask-2026`) | NER historico, 8 etiquetas | GysBERT + MaChAmp | 128 subwords | micro F1 exacto 0,852; lenient 0,944 | CC BY 4.0 |
| Modelos REPUBLIC 2023 (`marijnkoolen/republic-ner-*-2023`) | NER historico | GysBERT | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| GysBERT (`emanjavacas/GysBERT`) | Masked language model / encoder | BERT historico | No disponible en la informacion proporcionada | No disponible como NER | MIT |

La principal diferencia frente a los REPUBLIC 2023 es que estos usan las etiquetas originales de "Tag de Besluiten", mientras que el modelo 2026 sigue las etiquetas reetiquetadas por agentes LLM; los autores advierten que las convenciones difieren sobre todo para HOE y NAM, por lo que las comparativas directas con modelos 2023 no son homogeneas. No hay mas modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- La salida es prediccion del modelo, no oro: deben revisarse muestras antes de contar entidades, en especial en los registros manuscritos anteriores a 1703, donde el F1 exacto baja a 0,813.
- LAS etiquetas siguen convenciones reetiquetadas por LLM que difieren de las originales de "Tag de Besluiten" y de los modelos REPUBLIC 2023, mayoritariamente para HOE y NAM; no es directamente intercambiable con esas etiquetas.
- El modelo se entreno en resoluciones completas de los Estados Generales; no se ha probado con otros generos ni archivos historicos.
- NAM obtiene el F1 exacto mas bajo (0,630), con 0,512 en manuscritos, por lo que su uso para detectar tratados o impuestos exige verificacion manual.
- COM cae a 0,692 en el periodo impreso tardio (1754-1796), lo que limita su uso fiable en esa franja.
- Ventana de contexto pequena (128 subwords), que obliga a segmentar documentos largos y puede perder referencias entre segmentos.
- La licencia del modelo es CC BY 4.0 (atribucion obligatoria); el modelo base GysBERT es MIT, por lo que conviene conservar los avisos de ambas.
- El checkpoint es un `model.pt` serializado de MaChAmp; la carga requiere clonar el repositorio de MaChAmp en el commit 33f9b97 y no funciona con cargadores estandar de `transformers`, lo que puede complicar el despliegue en infraestructura existente.
- No se proporcionan datos sobre sesgos, alucinacion (inexistente en un modelo discriminativo) ni rendimiento fuera del dominio neerlandes.

## Enlaces

- Hugging Face: https://huggingface.co/marijnkoolen/republic-ner-gysbert-multitask-2026
- Modelo base GysBERT: https://huggingface.co/emanjavacas/GysBERT
- MaChAmp (repositorio): https://github.com/machamp-nlp/machamp
- Ground truth en Zenodo: https://doi.org/10.5281/zenodo.25228738
- ORCID Marijn Koolen: https://orcid.org/0000-0002-0301-2029
- ORCID Rik Hoekstra: https://orcid.org/0000-0002-6951-8014
- ORCID Esger Renkema: https://orcid.org/0009-0001-2193-9207
- ORCID Ronald Sluijter: https://orcid.org/0000-0002-2896-9986
- ORCID Joris Oddens: https://orcid.org/0000-0002-0518-2136
