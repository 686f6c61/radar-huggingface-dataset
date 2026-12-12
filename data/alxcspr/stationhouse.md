# alxcspr/stationhouse

## Resumen

stationhouse es un repositorio de investigación publicado por el usuario alxcspr en Hugging Face que contiene un conjunto de autoencoders dispersos (SAE, sparse autoencoders) entrenados sobre las activaciones internas de Marin-32B, un modelo de lenguaje de 32.000 millones de parámetros. No es un modelo generativo en sí mismo, sino una infraestructura de interpretabilidad: 64 SAE TopK, uno por cada capa del transformer, con anchura de 65.536 características y k=32, más una familia previa de anchura 32.768 y unos sondeos de anchura 131.072.

El propósito del artefacto es el análisis de características ("neuron-atlas") del modelo base: cada SAE descompone las activaciones de una capa en un diccionario disperso de rasgos interpretables, lo que permite auditar qué representa internamente el modelo. El repositorio documenta exhaustivamente la metodología de entrenamiento, los checkpoints finales por capa, los censos de activación y las métricas de validación (FVU, fracción de varianza no explicada).

La relevancia actual del repositorio es doble: por un lado, ofrece una cobertura completa de capas de un modelo de 32B con un tamaño de diccionario grande; por otro, su model card documenta con notable franqueza un fallo de convención de entrada (normalización por neurona desactivada silenciosamente en el barrido de 64k) que invalida las comparaciones cruzadas de FVU entre anchuras. Es un caso práctico de buenas prácticas de trazabilidad en investigación de interpretabilidad. El repositorio ocupa 761,1 GB y no incluye pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoders dispersos TopK (SAE) sobre activaciones de un transformer (Marin-32B) |
| Parametros totales | No disponible (depende de la anchura y la dimensión de activación del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (artefacto de interpretabilidad, no modelo generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el tag de idioma del repo es "en", referido al modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints propios (safetensors presumiblemente, no confirmado), Parquet (census), JSON/JSONL (stats y logs), PNG (grids), TXT (sha256) |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder TopK con anchura de 65.536 características y k=32, entrenado sobre las activaciones de una capa concreta de Marin-32B. El barrido canónico cubre las 64 capas del modelo, con checkpoints finales por capa (`sae_LNNw64_final_s*`), parada temprana por meseta y selección del mejor checkpoint por validación. El entrenamiento se ejecutó en la línea A100 denominada sbg5 (job 35453930, 6-7 de noviembre de 2026), con un coste de entre 44 y 75 minutos por capa. La validación usa un holdout de las 1,92 millones de filas finales del corpus.

El repositorio incluye además una familia previa de anchura 32.768, entrenada con normalización por neurona, y sondeos de anchura 131.072 en las capas 45, 57 y 63; la anchura de 128k se descartó porque la ganancia mediana de validación (0,0044) quedó por debajo del umbral de 0,02. La innovación metodológica destacable es la documentación explícita de una discrepancia de convención de entrada: en el barrido de 64k, un fallo de parseo de la etiqueta de capa (`LNNw64`) desactivó silenciosamente el vector de escala por neurona, de modo que los SAE de 64k se entrenaron y validaron sobre activaciones crudas, mientras que los de 32k usan activaciones normalizadas. Por ello las comparaciones de FVU entre anchuras son inválidas hasta unificar convenciones; dentro de una misma familia, las comparaciones validación-contra-validación y censo-contra-censo siguen siendo válidas. Los censos de 64k se rehicieron sobre activaciones crudas (v2) y el censo con entrada escalada se conserva como artefacto etiquetado.

## Capacidades

- Extracción de características interpretables de las activaciones de Marin-32B en las 64 capas.
- Análisis de activaciones por capa mediante censos uniformes (Parquet) y estadísticas agregadas (JSON).
- Evaluación de calidad de reconstrucción mediante FVU (fracción de varianza no explicada) sobre holdout.
- Comparación válida de FVU dentro de una misma familia de anchura (32k o 64k).
- Sondeo de anchura para decidir el tamaño de diccionario (64k frente a 128k).
- Trazabilidad de artefactos mediante hashes SHA-256 y logs de entrenamiento y validación.
- Visualización de rejillas de características (PNG) por barrido.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un artefacto de análisis, no un modelo de inferencia.

## Casos de uso

- Auditoría de representaciones internas: inspeccionar qué rasgos activa Marin-32B en cada capa para detectar conceptos, sesgos o circuitos latentes antes de desplegar el modelo en producción.
- Investigación en interpretabilidad mecanicista: usar los 64 SAE como base para estudios de superposición (superposition) y de estructura de características a lo largo de la profundidad del modelo.
- Detección de rasgos problemáticos: localizar características asociadas a contenido tóxico, sesgado o de dominio específico y documentarlas para guiar ajustes posteriores del modelo base.
- Construcción de clasificadores ligeros sobre características: entrenar sondas lineales sobre los códigos dispersos del SAE en lugar de sobre activaciones densas, reduciendo dimensionalidad y mejorando la interpretabilidad del clasificador.
- Reproducibilidad de experimentos: el repositorio incluye logs, hashes y censos que permiten replicar el pipeline de entrenamiento y validación en otra infraestructura A100.
- Metodología de referencia: el caveat de convención de entrada sirve como caso documentado de control de calidad en pipelines de entrenamiento de SAE, útil para equipos que diseñen sus propios barridos.
- Análisis comparativo de anchuras: evaluar el compromiso coste-calidad entre diccionarios de 32k, 64k y 128k dentro de una misma convención de entrada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Ganancia mediana de validacion, 128k frente a 64k | 0,0044 (por debajo del umbral de 0,02; 128k descartado) |
| Coste de entrenamiento por capa (A100, sbg5) | 44-75 minutos |
| Cobertura del barrido canonico | 64 capas, anchura 65.536, k=32 |
| Holdout de validacion | 1,92 millones de filas finales |
| FVU por capa | Publicado en `stats.json` y `val_log.jsonl` por capa; no reproducido en esta ficha |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio completo ocupa 761,1 GB; conviene descargar solo las capas de interés mediante descarga selectiva de ficheros.
- Entrenamiento: se realizó en GPUs A100 (línea sbg5); no se documenta el número exacto de GPUs por job.
- Inferencia de los SAE: cada SAE de anchura 65.536 sobre activaciones de un modelo de 32B requiere cargar el modelo base y ejecutar forward passes; la VRAM depende de la cuantización del modelo base, no del SAE.
- GPU de consumo: no se documenta viabilidad en RTX 4090 u otras GPU de consumo; el cuello de botella es el modelo base de 32B, no los SAE.
- Despliegue: no se especifican frameworks (vLLM, llama.cpp, Ollama, TGI); el artefacto se consume mediante scripts de análisis propios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Anchura | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stationhouse (este repo) | Marin-32B | 32k, 64k, sondeo 128k | 64 capas | Apache 2.0 | Hugging Face |
| Alternativas de SAE publicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros repositorios de SAE comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para texto, código, razonamiento ni ninguna tarea de inferencia lingüística.
- El caveat de convención de entrada invalida las comparaciones de FVU entre las familias de 32k y 64k hasta que se unifiquen las convenciones; usar esos números cruzados induce a error.
- Los censos con entrada escalada de 64k son artefactos (FVU cercano a 1,0 por desajuste de normalización, no por calidad); no deben citarse como métricas del modelo.
- El tag de idioma "en" del repositorio se refiere al modelo base, no a una capacidad multilingüe verificada del artefacto.
- El repositorio no incluye los pesos de Marin-32B; para usar los SAE hay que obtener el modelo base por separado y respetar su licencia.
- El tamaño de 761,1 GB impone requisitos de almacenamiento y ancho de banda considerables; la descarga completa no es práctica para la mayoría de equipos.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero no exime de las obligaciones de la licencia del modelo base sobre el que se calcularon las activaciones.
- Los resultados de FVU son sensibles a la distribución del holdout; el propio autor advierte que FVU de distribuciones distintas no se comparan directamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alxcspr/stationhouse
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
