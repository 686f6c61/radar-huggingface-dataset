# apple/simplefold2_850m

## Resumen

SimpleFold2-850M es un modelo generativo de flow matching para co-folding biomolecular desarrollado por Apple Machine Learning Research, publicado bajo el identificador `apple/simplefold2_850m` en Hugging Face. Genera la estructura atomica completa (all-atom) de proteinas, ADN, ARN, ligandos, residuos modificados y glicanos, y es la variante intermedia de la familia SimpleFold2, que incluye modelos de 155M, 410M, 856M, 3.3B y un modelo de confianza de 3.5B.

Su relevancia radica en la arquitectura: a diferencia de los modelos estilo AlphaFold, SimpleFold2 esta construido exclusivamente con bloques transformer de proposito general, sin representaciones de pares, actualizaciones triangulares, codificaciones MSA profundas ni modulos equivariantes. Esto reduce la complejidad computacional y permite ejecutar inferencia tanto en GPU con PyTorch como de forma nativa en Apple silicon mediante MLX. El modelo de 856M parametros se entrena con los mismos datos que la variante de 3B (PDB + destilacion de monomeros de OpenFold3) y ocupa un repositorio de 3.4 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de proposito general con flow matching (sin representaciones de pares, actualizaciones triangulares, MSA profundas ni modulos equivariantes) |
| Parametros totales | 856.432.523 (856M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de estructura biomolecular, no de texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License); codigo bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SimpleFold2 emplea flow matching sobre bloques transformer estandar para predecir la estructura all-atom de complejos biomoleculares. La innovacion principal es la eliminacion de los componentes especializados de los modelos AlphaFold-style: no usa representaciones de pares, ni triangle updates, ni codificaciones MSA profundas, ni modulos equivariantes. En su lugar, el modelo se apoya en transformers genericos, lo que simplifica la implementacion y el despliegue.

El entrenamiento utiliza el Protein Data Bank (PDB) combinado con destilacion de monomeros de OpenFold3, los mismos datos que la variante SimpleFold2-3B. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). Como dependencias en tiempo de inferencia, el pipeline descarga los modelos de lenguaje de proteinas ESMC-6B y E1-600M, cuyas licencias se documentan por separado en el repositorio GitHub.

## Capacidades

- Prediccion de estructura all-atom de proteinas, ADN, ARN, ligandos, residuos modificados y glicanos.
- Co-folding biomolecular: genera la estructura conjunta de complejos con multiples tipos de moleculas.
- Generacion de multiples muestras por entrada (`--num-samples`), util para explorar el espacio conformacional.
- Inferencia en GPU con PyTorch y de forma nativa en Apple silicon mediante el backend MLX.
- Integracion con modelos de lenguaje de proteinas (ESMC-6B, E1-600M) para el procesamiento de secuencias y MSAs.
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de estructuras proteicas individuales: el modelo genera la estructura all-atom de una proteina a partir de su secuencia, util en pipelines de biologia estructural donde no se dispone de estructura experimental.
- Modelado de complejos proteina-ligando: permite predecir la pose de union de moleculas pequenas, relevante para cribado virtual y diseno de farmacos.
- Prediccion de complejos proteina-ADN y proteina-ARN: aplicable al estudio de factores de transcripcion y complejos ribonucleoproteicos.
- Modelado de residuos modificados y glicosilaciones: cubre estructuras que los predictores clasicos de proteinas suelen omitir.
- Destilacion y generacion de datos sinteticos: al ser un modelo pequeno (856M) entrenado con los mismos datos que el 3B, sirve para generar estructuras etiquetadas en pipelines de aumento de datos.
- Despliegue en estaciones de trabajo Apple silicon: gracias al backend MLX, puede ejecutarse localmente en Macs con chip Apple para prototipado y analisis sin acceso a GPU dedicada.
- Exploracion conformacional: la opcion de generar multiples muestras por entrada permite caracterizar la variabilidad estructural de un complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 3.4 GB en safetensors, por lo que la inferencia en precision nativa requiere al menos ese orden de memoria, mas el overhead de los modelos auxiliares ESMC-6B y E1-600M que se descargan en tiempo de ejecucion.
- GPU recomendadas: no especificadas en la model card; el modelo soporta PyTorch en GPU y MLX en Apple silicon.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano de pesos (856M) sugiere que puede caber en GPU de consumo, pero los modelos auxiliares de lenguaje de proteinas incrementan los requisitos.
- Opciones de despliegue: CLI `simplefold2 predict` del repositorio `apple-aiml-research/ml-simplefold`; backend PyTorch (GPU) y backend MLX (Apple silicon con `--backend mlx`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleFold2-850M | 856M | no disponible | Flow matching + transformers genericos | apple-amlr | Hugging Face (`apple/simplefold2_850m`) |
| SimpleFold2-3B | 3.3B | no disponible | Flow matching + transformers genericos | apple-amlr | Hugging Face (`apple/simplefold2_3b`) |
| SimpleFold2-410M | 411M | no disponible | Flow matching + transformers genericos | apple-amlr | Hugging Face (`apple/simplefold2_410m`) |
| SimpleFold2-155M | 155M | no disponible | Flow matching + transformers genericos | apple-amlr | Hugging Face (`apple/simplefold2_155m`) |

No se dispone de datos comparativos frente a modelos de co-folding de otros autores (por ejemplo, AlphaFold3 u OpenFold3) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia apple-amlr: es una licencia especifica de Apple Machine Learning Research con posibles restricciones para uso comercial; debe revisarse el texto completo en `LICENSE_MODEL` antes de desplegar en produccion.
- Dependencias externas con licencias propias: el pipeline descarga ESMC-6B y E1-600M, cuyas licencias se documentan en `ACKNOWLEDGEMENTS` y pueden imponer condiciones adicionales.
- El modelo esta entrenado con PDB + destilacion de OpenFold3; su cobertura depende de la composicion de esos datos y puede degradarse en familias de proteinas poco representadas.
- No es un modelo de texto ni de proposito general: no debe evaluarse con benchmarks de lenguaje (MMLU, HumanEval, GSM8K) ni usarse para tareas de NLP.
- Riesgo de alucinacion estructural: como todo modelo generativo, puede producir conformaciones plausibles pero incorrectas; se recomienda validacion experimental o con metricas de confianza (existe un modelo separado `apple/simplefold2_confidence` para estimar confianza).
- No se han publicado datos de sesgo, robustez ni evaluacion en dominios fuera del PDB en la informacion disponible.
- El modelo se publico en diciembre de 2026 con 2 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios y validacion independiente es todavia muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/apple/simplefold2_850m
- Paper (arXiv): https://arxiv.org/abs/2612.08478
- Repositorio GitHub: https://github.com/apple-aiml-research/ml-simplefold
- Licencia del modelo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE_MODEL
- Licencia del codigo (MIT): https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE
- Agradecimientos y licencias de dependencias: https://github.com/apple-aiml-research/ml-simplefold/blob/main/ACKNOWLEDGEMENTS
- Modelo hermano SimpleFold2-3B: https://huggingface.co/apple/simplefold2_3b
- Modelo hermano SimpleFold2-3B-PDB-only: https://huggingface.co/apple/simplefold2_3b_pdbonly
- Modelo hermano SimpleFold2-410M: https://huggingface.co/apple/simplefold2_410m
- Modelo hermano SimpleFold2-155M: https://huggingface.co/apple/simplefold2_155m
- Modelo de confianza SimpleFold2-Confidence: https://huggingface.co/apple/simplefold2_confidence
