# marijnkoolen/republic-ner-gysbert-multitask-2026

## Resumen

REPUBLIC NER es un etiquetador de entidades nombradas (NER) especializado en las resoluciones de los Estados Generales de la Republica de las Provincias Unidas (1576-1796), conservadas en el Nationaal Archief (NL-HaNA 1.01.02 y 1.10.94). Lo desarrollan investigadores del Huygens Institute y del DHLab del KNAW Humanities Cluster (Marijn Koolen, Rik Hoekstra, Esger Renkema, Ronald Sluijter y Joris Oddens) y parte de GysBERT, un modelo de lenguaje en neerlandes historico, afinado con MaChAmp como un unico modelo multitarea.

El modelo resuelve ocho tareas de etiquetado secuencial BIO con decodificadores CRF, una por etiqueta: PER (personas), HOE (cargos, oficios, titulos y grupos de personas por calidad), ORG (organizaciones), LOC (lugares), DAT (fechas), COM (comisiones de los Estados Generales), RES (referencias a resoluciones) y NAM (otros nombres como tratados o impuestos). Las etiquetas pueden anidarse, por ejemplo una etiqueta HOE dentro de una PER.

Es relevante porque cubre un corpus historico manuscrito e impreso de gran valor para la investigacion en humanidades digitales, con un rendimiento micro-F1 exacto de 0,852 sobre 302 resoluciones de test, y porque su entrenamiento se basa en un ground truth relabelado mediante reglas de decision consensuadas con el equipo REPUBLIC, lo que lo diferencia de los modelos REPUBLIC de 2023.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (GysBERT, basado en RoBERTa) con cabeceras multitarea y decodificadores CRF para 8 tareas BIO |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 subwords (posiciones de entrenamiento de GysBERT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl), en particular neerlandes historico de la Edad Moderna temprana |
| Licencia | CC BY 4.0 (modelo base GysBERT con licencia MIT) |
| Formato de pesos | checkpoint de MaChAmp (`model.pt`, modelo PyTorch serializado con pickle); no es un modelo `transformers` |

## Arquitectura y entrenamiento

El modelo parte de GysBERT, un encoder transformer de tipo RoBERTa entrenado para neerlandes historico, y lo afina con MaChAmp (commit `33f9b97`) como un modelo multitarea con ocho cabeceras de etiquetado secuencial BIO, cada una con decodificador CRF. La entrada se limita a 128 subwords, el maximo de posiciones entrenadas de GysBERT. El entrenamiento se realizo durante 10 epocas con tamano de lote 32 en una unica NVIDIA A10 durante 6,6 horas.

Los datos de entrenamiento proceden de REPUBLIC NER ground truth v6_agent_v6: 2.923 resoluciones etiquetadas con las ocho etiquetas del proyecto voluntario "Tag de Besluiten", relabeladas por agentes de etiquetado bajo reglas de decision escritas y consensuadas con un miembro del equipo REPUBLIC. El split de entrenamiento tiene 2.324 resoluciones y el de test 302. El ground truth se publicara en Zenodo dentro de la comunidad REPUBLIC - Goetgevonden.

## Capacidades

- Reconocimiento de entidades nombradas en neerlandes historico (1576-1796) con ocho etiquetas: PER, HOE, ORG, LOC, DAT, COM, RES y NAM.
- Etiquetado multietiqueta con anidamiento de etiquetas (por ejemplo, HOE dentro de PER).
- Procesamiento de texto manuscrito e impreso de los registros de los Estados Generales.
- Resolucion de menciones de cargos, oficios, titulos y grupos de personas por calidad (etiqueta HOE).
- Deteccion de referencias a resoluciones (RES) y comisiones (COM), especificas del dominio archivistico de los Estados Generales.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente un modelo de token classification.

## Casos de uso

- Enriquecimiento de archivos historicos: procesar transcripciones de las resoluciones de los Estados Generales para extraer automaticamente personas, lugares, fechas y organizaciones, facilitando la busqueda y el analisis en plataformas de humanidades digitales.
- Investigacion prosopografica: identificar y agrupar menciones de personas (PER) y de cargos u oficios (HOE) a lo largo de 220 anos de resoluciones para reconstruir trayectorias institucionales.
- Analisis de redes institucionales: extraer organizaciones (ORG) y comisiones (COM) para construir grafos de relaciones entre organismos de la Republica.
- Catalogacion y recuperacion documental: usar las referencias a resoluciones (RES) para vincular documentos citados dentro del propio corpus y mejorar la navegacion archivistica.
- Estudios diplomaticos y de tratados: detectar nombres de tratados, impuestos y otros objetos nombrados (NAM) en el corpus para analisis cuantitativos.
- Normalizacion de fechas historicas: extraer fechas (DAT) de los registros para construir lineas temporales y alinear documentos con cronologias.
- Punto de partida para anotacion asistida: generar etiquetas preliminares que revisores humanos validan, acelerando la creacion de nuevos conjuntos de datos en archivos con generos similares.

## Benchmarks y rendimiento

Resultados sobre las 302 resoluciones de test. Exact = coincidencia exacta de span y etiqueta; lenient = solapamiento parcial con la misma etiqueta.

| Etiqueta | Exact F1 | Lenient F1 | 1576-1702 (manuscrito) | 1705-1753 (impreso) | 1754-1796 (impreso) |
|---|---:|---:|---:|---:|---:|
| HOE | 0,793 | 0,929 | 0,709 | 0,846 | 0,840 |
| LOC | 0,896 | 0,961 | 0,874 | 0,925 | 0,896 |
| PER | 0,903 | 0,985 | 0,871 | 0,912 | 0,930 |
| ORG | 0,828 | 0,905 | 0,822 | 0,880 | 0,797 |
| DAT | 0,864 | 0,968 | 0,815 | 0,866 | 0,915 |
| RES | 0,847 | 0,911 | 0,727 | 0,868 | 0,894 |
| COM | 0,836 | 0,927 | 0,839 | 0,980 | 0,692 |
| NAM | 0,630 | 0,783 | 0,512 | 0,733 | 0,645 |
| micro | 0,852 | 0,944 | 0,813 | 0,886 | 0,869 |

Los registros manuscritos del siglo XVII son los mas debiles (0,813 micro-F1) y NAM es la etiqueta con peor rendimiento (0,630 exact F1). El fichero `test_scores_machamp.json` contiene el span F1 propio de MaChAmp sobre el mismo fichero de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa aproximadamente 0,4 GB en disco, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A10 (6,6 horas); para inferencia basta con una GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: si, dado el tamano reducido del checkpoint (0,4 GB) y la ventana de 128 subwords; no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente via MaChAmp (clonar el repositorio en el commit `33f9b97` y ejecutar `predict.py` con el fichero `model.pt`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo `transformers`. MaChAmp descarga el tokenizador de GysBERT desde Hugging Face Hub durante la prediccion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REPUBLIC NER GysBERT multitask 2026 | GysBERT | NER historico neerlandes | 8 (PER, HOE, ORG, LOC, DAT, COM, RES, NAM) | CC BY 4.0 | Hugging Face (checkpoint MaChAmp) |
| REPUBLIC NER 2023 (`marijnkoolen/republic-ner-*-2023`) | no disponible | NER historico neerlandes | no disponible | no disponible | Hugging Face |
| GysBERT (base) | RoBERTa | Modelo de lenguaje | no aplica | MIT | Hugging Face |

El modelo se distingue de los REPUBLIC NER de 2023 por el relabelado del ground truth con reglas de decision consensuadas, que cambia las convenciones sobre todo en HOE y NAM. No se dispone de datos comparativos de rendimiento frente a esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La salida es prediccion del modelo, no gold standard; conviene revisar muestras antes de cuantificar resultados, especialmente en los registros manuscritos anteriores a 1703.
- Las etiquetas siguen convenciones relabeladas que difieren de las etiquetas originales de "Tag de Besluiten" y de los modelos REPUBLIC de 2023, sobre todo en HOE y NAM.
- El modelo se entreno con resoluciones completas de los Estados Generales; otros generos documentales y otros archivos no han sido probados.
- Ventana de contexto muy limitada (128 subwords), lo que obliga a segmentar documentos largos.
- Rendimiento debil en la etiqueta NAM (0,630 exact F1) y en el periodo manuscrito 1576-1702 (0,813 micro-F1).
- No es un modelo `transformers`: requiere MaChAmp en un commit concreto y un formato de entrada TSV especifico, lo que complica su integracion en pipelines estandar.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el modelo base GysBERT es MIT y deben respetarse ambas condiciones.
- No dispone de cuantizaciones publicadas ni de soporte para despliegue en servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marijnkoolen/republic-ner-gysbert-multitask-2026
- Modelo base GysBERT: https://huggingface.co/emanjavacas/GysBERT
- Repositorio MaChAmp: https://github.com/machamp-nlp/machamp
- ORCID de Marijn Koolen: https://orcid.org/0000-0002-0301-2029
- ORCID de Rik Hoekstra: https://orcid.org/0000-0002-6951-8014
- ORCID de Esger Renkema: https://orcid.org/0009-0001-2193-9207
- ORCID de Ronald Sluijter: https://orcid.org/0000-0002-2896-9986
- ORCID de Joris Oddens: https://orcid.org/0000-0002-0518-2136
