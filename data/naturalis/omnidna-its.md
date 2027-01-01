# naturalis/OMNIDNA-ITS

## Resumen
OMNIDNA-ITS es un modelo de clasificación taxonómica de hongos basado en ADN, desarrollado por el Naturalis Biodiversity Center (Países Bajos) mediante ajuste fino del modelo genómico Omni-DNA-20M (zehui127). Clasifica secuencias del marcador molecular Internal Transcribed Spacer 2 (ITS2) de forma jerárquica en cinco rangos taxonómicos: filo, clase, orden, familia y género.

El modelo resuelve un problema clásico de metabarcoding y biodiversidad: asignar taxonomía fiable a secuencias fúngicas obtenidas de muestras ambientales. Frente a clasificadores basados en comparación contra bases de datos (BLAST, asignación por similitud), emplea un transformer preentrenado sobre genomas que captura patrones de secuencia sin necesidad de alinear contra referencias, lo que resulta útil cuando las especies presentes no están bien representadas en las bases de datos.

Es relevante porque demuestra que un modelo genómico de escala reducida (20 millones de parámetros) puede alcanzar precisión cercana al 99 % en rangos altos (99,86 % en filo, 97,05 % en familia) y del 92,29 % en género sobre un conjunto de test de 11.208 secuencias, con licencia MIT y pesos publicados en formato PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder Omni-DNA-20M) con cabeza multicapa personalizada (`MultiHeadTaxonomyModel`) y una cabeza de clasificación por rango |
| Parametros totales | 20 millones (modelo base Omni-DNA-20M); el número exacto tras añadir las cabezas de clasificación no está disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens (`max_seq_length=1024` durante el ajuste fino) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint PyTorch en precisión de entrenamiento) |
| Idiomas soportados | inglés (metadatos); la entrada son secuencias de ADN en bases ACGT |
| Licencia | MIT |
| Formato de pesos | PyTorch (`omnidna_ITS.pt`, v1) + `labelencoders.json` con los mapeos de etiquetas |

## Arquitectura y entrenamiento
El clasificador envuelve el encoder `zehui127/Omni-DNA-20M` en una arquitectura de múltiples cabezas (`MultiHeadTaxonomyModel`), con una salida independiente para cada uno de los cinco rangos taxonómicos. Requiere `trust_remote_code=True` para cargar el tokenizador del encoder y debe instanciarse desde la clase incluida en el repositorio `naturalis-taxonomy-classifier-mlops`. El checkpoint guarda `model_state_dict`, `encoder_name`, `num_classes_per_level` y `encoder_revision`.

El conjunto de entrenamiento deriva de la release pública de UNITE (`UNITE_public_all_19.02.2025.fasta`, 19 de febrero de 2025). De 1.500.000 registros brutos se eliminaron 27.694 entradas no fúngicas; se extrajo la región ITS2 con los cebadores fITS7 (`GTGARTCATCGAATCTTTG`) e ITS4 (`TCCTCCGCTTATTGATATGC`) permitiendo hasta 2 desapareamientos; se estandarizaron las bases a ACGT en mayúsculas con un máximo de 5 % de bases ambiguas y se limpió la taxonomía con el formato `default_v1`, obteniendo 199.126 secuencias fúngicas curadas (18 filos, 74 clases, 255 órdenes, 731 familias, 3.373 géneros y 15.146 especies). Tras deduplicación exacta (76.841 hashes únicos) y descarte de 7.632 hashes con anotaciones taxonómicas conflictivas (`conflict_policy: drop`), el conjunto final quedó en 102.075 secuencias: 81.123 de entrenamiento (79,47 %), 9.744 de validación (9,55 %) y 11.208 de test (10,98 %), particionadas de forma estratificada por familia sin colapsar géneros o especies raras. El ajuste fino se realizó durante 10 épocas con longitud máxima de 1.024 tokens, alcanzando una pérdida final de entrenamiento de 3,6719 y de validación de 4,1241. No se menciona uso de RLHF ni DPO (no aplica a una tarea de clasificación).

## Capacidades
- Clasificación jerárquica de secuencias ITS2 fúngicas en cinco rangos simultáneos: filo, clase, orden, familia y género.
- Decodificación determinista de etiquetas mediante `labelencoders.json`, que mapea nombres taxonómicos estandarizados a índices enteros por rango.
- Procesamiento de secuencias de hasta 1.024 tokens con tokenización específica del encoder Omni-DNA-20M.
- Inferencia en CPU o GPU con PyTorch (`torch>=2.2,<2.5`, `transformers>=4.46`, `accelerate>=1.1`, `einops`).
- No es un modelo generativo: no produce texto libre, no soporta tool calling, ni agentes, ni modo de razonamiento, ni capacidades multimodales de visión o audio.

## Casos de uso
- Metabarcoding de muestras ambientales: clasificar miles de secuencias ITS2 procedentes de ADN ambiental (suelo, aire, agua) en los cinco rangos taxonómicos para caracterizar comunidades fúngicas en estudios de biodiversidad.
- Monitorización de salud del suelo y de ecosistemas: detectar cambios en la composición de hongos (por ejemplo, presencia de géneros indicadores) en series temporales de muestras de campo, aprovechando la cabeza de género con 92,29 % de precisión.
- Control de calidad en bases de datos taxonómicas: reanotar o verificar entradas de UNITE y otras bases frente a la predicción del modelo, usando el rango de filo (99,86 % de precisión) como filtro de descarte de anotaciones erróneas.
- Diagnóstico fitosanitario preliminar: cribar secuencias obtenidas de tejido vegetal o material sospechoso para orientar la identificación de hongos patógenos antes de confirmar con métodos moleculares específicos.
- Investigación en ecología microbiana: asignar taxonomía a secuencias de estudios de micobioma con presupuestos de cómputo reducidos, dado que el modelo de 20 millones de parámetros se ejecuta en una CPU o en una GPU de consumo.
- Integración en pipelines MLOps de colecciones biológicas: el repositorio `naturalis-taxonomy-classifier-mlops` permite reproducir el preprocesado y el entrenamiento, y el checkpoint serializado facilitaría el despliegue como servicio de clasificación por lotes en infraestructura institucional.
- Docencia y prototipado en bioinformática: ejemplo reproducible de ajuste fino de un modelo genómico para una tarea taxonómica concreta, con particiones estratificadas y métricas por rango publicadas.

## Benchmarks y rendimiento
Resultados de validación publicados en la model card (precisión y macro-F1 por rango):

| Rango taxonomico | Accuracy | Macro-F1 |
|---|---|---|
| Filo (phylum) | 99,86 % | 0,9586 |
| Clase (class) | 99,61 % | 0,9867 |
| Orden (order) | 98,75 % | 0,9171 |
| Familia (family) | 97,05 % | 0,8880 |
| Genero (genus) | 92,29 % | 0,7579 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos externos (MMLU, HumanEval, GSM8K u otros benchmarks estándar no son aplicables a esta tarea).

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para un modelo de 20 millones de parámetros y secuencias de 1.024 tokens; el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna puede ejecutar la inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual; también es viable en CPU para lotes moderados.
- Opciones de despliegue: PyTorch con `transformers` (requiere `trust_remote_code=True` y la clase `MultiHeadTaxonomyModel` del repositorio de Naturalis). No se publican pesos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI (no disponibles para este checkpoint).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | OMNIDNA-ITS | Clasificadores por similitud (BLAST / UNITE) | Omni-DNA-20M (base) |
|---|---|---|---|
| Parametros | ~20 M + cabezas de clasificacion | no aplica (no es un modelo neuronal) | 20 M |
| Contexto | 1.024 tokens | no aplica | no disponible |
| Tarea | Clasificacion taxonomica jerarquica ITS2 en 5 rangos | Asignacion por mejor coincidencia contra base de datos | Representaciones genomicas generales |
| Rendimiento | 99,86 % filo; 92,29 % genero (validacion) | Depende de la cobertura de la base de datos; no disponible | no disponible |
| Licencia | MIT | segun la base de datos (UNITE tiene sus propios terminos) | no disponible |
| Disponibilidad | Hugging Face + GitHub de Naturalis | herramientas de uso extendido | Hugging Face |

No se dispone de datos comparativos directos frente a otros modelos neuronales de clasificación fúngica en la información proporcionada.

## Limitaciones y advertencias
- Clasificación únicamente sobre el marcador ITS2: secuencias fuera de esa región o con cebadores distintos no deben introducirse sin el preprocesado correspondiente.
- La precisión cae de forma marcada al descender de rango: 99,86 % en filo frente a 92,29 % en género, y el macro-F1 de género (0,7579) indica un rendimiento desigual en géneros poco representados.
- El conjunto de entrenamiento está estratificado por familia sin colapsar géneros o especies raras, por lo que la cobertura de taxones con pocas secuencias en UNITE es limitada.
- Dependencia del snapshot de UNITE del 19 de febrero de 2025: taxones descritos con posterioridad no estarán representados.
- Riesgo de asignación errónea en secuencias divergentes o nuevos taxones no presentes en la base: el modelo fuerzan una etiqueta por rango y no indica de forma explícita incertidumbre ni "taxón desconocido".
- Requiere `trust_remote_code=True` y una clase personalizada externa al repositorio de Hugging Face, lo que añade dependencia de código de terceros en producción.
- Vanos de 2 desapareamientos en el recorte con cebadores fITS7/ITS4 pueden introducir ruido en los extremos de secuencia.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright correspondiente.
- El modelo no genera explicaciones ni trazabilidad de las predicciones más allá de los índices de clase y `labelencoders.json`.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/naturalis/OMNIDNA-ITS
- Modelo base: https://huggingface.co/zehui127/Omni-DNA-20M
- Código y pipeline de entrenamiento: https://github.com/naturalis/taxonomy-classifier-mlops
- Release de UNITE citada: `UNITE_public_all_19.02.2025.fasta` (snapshot del 19 de febrero de 2025)
- Cita sugerida (BibTeX) en la model card: `@misc{madhuanand_2026_omnidna_its, ...}`
