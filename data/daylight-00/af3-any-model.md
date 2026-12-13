# daylight-00/af3-any-model

## Resumen

`daylight-00/af3-any-model` es una conversión comunitaria de los pesos de ESM3 Small Open (modelo de proteínas de Biohub) empaquetados para su uso con la herramienta `cf-plm` de la rama ESM3 de ColabFold-CUDA. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de distribución: exporta el codificador de estructura del modelo base y omite las cabezas de predicción y los decodificadores, de modo que solo sirve para extraer embeddings, no para generar secuencias ni estructuras.

El modelo subyacente, ESM3 Small Open, es un modelo de lenguaje de proteínas de tipo transformer (familia ESM3 de EvolutionaryScale/Biohub) que integra secuencias, estructura y función en un único espacio de representación. Esta conversión concreta se limita a la parte de extracción de características, con pesos en FP32 y un tamaño de repositorio de 2,7 GB (unos 8 GiB en disco una vez descomprimido).

Su relevancia es operativa: permite ejecutar la ruta de embeddings ESM3 dentro de ColabFold-CUDA sin depender de los formatos originales de PyTorch, facilitando el despliegue en flujos de plegamiento de proteínas. La ficha se basa únicamente en la información disponible del repositorio y de la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia ESM3); esta conversión incluye solo el codificador de estructura y omite cabezas de predicción y decodificadores |
| Parametros totales | no disponible (variante "small" del modelo base ESM3 Small Open) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (pesos exportados en coma flotante de 32 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | binario comprimido `esm3.bin.zst` (Zstandard), expandido a un fichero `.bin` en tiempo de ejecución |

## Arquitectura y entrenamiento

El modelo base es ESM3 Small Open de Biohub, un modelo de lenguaje de proteínas que combina representaciones de secuencia, estructura tridimensional y función en un mismo espacio latente. La familia ESM3 emplea un transformer con mecanismos de atención sobre tokens de proteína y, en sus variantes completas, decodificadores para generación de secuencias y estructuras. Esta conversión concreta exporta únicamente el codificador de estructura (`esm3_structure_encoder_v0.pth`) junto con los pesos del modelo (`esm3_sm_open_v1.pth`), y descarta explícitamente las cabezas de predicción y los decodificadores, por lo que el artefacto resultante es un extractor de embeddings.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base dentro de la información proporcionada. La conversión se realizó mediante un script de exportación (`export_esm3.py`) que lee los ficheros originales de Biohub ESM3 Small Open en una revisión concreta y verifica su integridad con hashes SHA-256. El diseño del fichero sigue el layout del directorio de modelo de lenguaje de `sokrypton/af3-any-model`, lo que facilita la integración con ColabFold-CUDA.

## Capacidades

- Extracción de embeddings de proteínas a partir de secuencia y estructura, orientada a tareas de plegamiento y análisis estructural.
- Integración con la herramienta `cf-plm` de ColabFold-CUDA mediante la opción `--model=esm3-small`.
- Codificación de estructura tridimensional de proteínas (incluye el codificador de estructura, no solo el de secuencia).
- No incluye generación de secuencias ni de estructuras: las cabezas de predicción y los decodificadores fueron omitidos en la exportación.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de propósito general.
- No tiene capacidades multilingües ni de visión, audio o texto natural.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Plegamiento de proteínas con ColabFold-CUDA: el modelo se usa como extractor de embeddings ESM3 dentro de la ruta `cf-plm --model=esm3-small`, sustituyendo la carga de pesos originales por este artefacto ya empaquetado.
- Análisis estructural de proteínas: al incluir el codificador de estructura, permite obtener representaciones de estructuras 3D para tareas de comparación, clustering o búsqueda de homólogos estructurales.
- Integración en pipelines de bioinformática: el formato `.bin.zst` con verificación SHA-256 facilita la distribución reproducible de los pesos en entornos de cómputo científico y clústeres.
- Extracción de características para modelos posteriores: los embeddings generados pueden alimentar clasificadores de función proteica, predictores de estabilidad o modelos de anotación.
- Reproducibilidad de experimentos: al fijar la revisión de los pesos originales y verificar sus hashes, el artefacto sirve para replicar resultados de ColabFold-CUDA en distintos equipos.
- Despliegue en entornos con espacio de disco limitado: la compresión Zstandard reduce el peso de distribución, aunque la expansión requiere unos 8 GiB en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos se exportan en FP32 y el repositorio ocupa 2,7 GB comprimidos, con una expansión de aproximadamente 8 GiB en disco para el fichero comprimido y el expandido.
- GPU recomendadas: no disponible; al integrarse en ColabFold-CUDA, se asume el uso de GPU compatibles con esa herramienta (CUDA).
- ¿Cabe en GPU de consumo? no disponible; depende de la variante "small" del modelo base y del modo de ejecución de ColabFold-CUDA.
- Opciones de despliegue: ColabFold-CUDA con la rama ESM3 (`cf-plm --model=esm3-small`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daylight-00/af3-any-model (esta ficha) | no disponible (variante small) | no disponible | Extracción de embeddings de proteínas | MIT | Hugging Face |
| biohub/esm3-sm-open-v1 (modelo base) | no disponible | no disponible | Modelo de proteínas completo (secuencia, estructura, función) | MIT | Hugging Face |
| sokrypton/af3-any-model | no disponible | no disponible | Layout de referencia para modelos de plegamiento | no disponible | Hugging Face |

La comparación se limita al ecosistema ESM3 y af3-any-model porque no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada. No se dispone de datos para comparar rendimiento con otras familias de modelos de proteínas.

## Limitaciones y advertencias

- No es un modelo generativo: al omitir cabezas de predicción y decodificadores, no puede generar secuencias ni estructuras, solo embeddings.
- El rendimiento depende del modelo base ESM3 Small Open; no se han publicado métricas propias de esta conversión.
- La licencia MIT del modelo base se mantiene, pero conviene verificar las condiciones de uso comercial de ESM3 Small Open en su repositorio original antes de desplegarlo en producción.
- El proceso de instalación requiere crear un directorio de caché nuevo y verificar el hash SHA-256 del fichero descargado; un fallo en la verificación invalida la instalación.
- La primera ejecución expande los pesos y necesita aproximadamente 8 GiB de espacio en disco para el fichero comprimido y el expandido.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje natural.
- No hay información sobre latencia, throughput ni requisitos mínimos de VRAM, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/daylight-00/af3-any-model
- Modelo base: https://huggingface.co/biohub/esm3-sm-open-v1
- Pesos originales (revisión fijada): https://huggingface.co/biohub/esm3-sm-open-v1/tree/8a058b3477b2e03f5871cad06a8ead1c66077441/data/weights
- Rama ESM3 de ColabFold-CUDA: https://github.com/daylight-00/colabfold-cuda/tree/pr/esm3-embeddings
- Script de exportación: https://github.com/daylight-00/colabfold-cuda/blob/pr/esm3-embeddings/dev/tools/export_esm3.py
- Layout de referencia af3-any-model: https://huggingface.co/sokrypton/af3-any-model
