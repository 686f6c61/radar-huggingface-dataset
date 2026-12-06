# chloehlee/delight-fm-immune

## Resumen

DELIGHT-FM Immune es un modelo fundacional de extracción de características para datos de expresión génica de célula única (single-cell RNA-seq), publicado por la autora chloehlee dentro de la familia DELIGHT-FM. Está especializado en el compartimento inmunitario y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de obtener representaciones densas y transferibles de células inmunitarias a partir de perfiles de expresión, que luego pueden reutilizarse para tareas posteriores de clasificación o regresión mediante fine-tuning de una nueva cabeza de tarea.

Arquitectura basada en Mamba (modelo de espacio de estados, tag `geneformer_mamba`), con 15.327.340 parámetros totales y una longitud de contexto de 2048 tokens génicos sobre 18253 genes de referencia. Se entrenó sobre 175031 células con un subconjunto de validación/test de 36586 células, combinando modelado de genes enmascarados con supervisión auxiliar de clúster, tipo celular amplio y escala de edad aprendida, más cabezas adversarias de lote y dominio.

Es relevante porque ofrece un checkpoint fundacional reutilizable con pesos safetensors, código de inferencia propio y recursos de preprocesado empaquetados, lo que permite a grupos de biología computacional partir de un backbone preentrenado en lugar de entrenar desde cero. El checkpoint no incluye la cabeza final de regresión log2(PCW): esa funcionalidad se delega al modelo compañero `chloehlee/delight-fm-immune-age`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados), tag `geneformer_mamba` |
| Parametros totales | 15.327.340 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens génicos (18253 genes de referencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Libreria | transformers (requiere `trust_remote_code=True`) |
| Tamano del repo | 0.1 GB |
| Epoca fundacional seleccionada | 3.5 |
| Células de entrenamiento | 175031 |
| Células de validación/test | 36586 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mamba (SSM selectivo) adaptada al dominio génico, con tokens correspondientes a genes y entradas numéricas por gen: IDs de token génico, expresión log-normalizada z-scored en float32 recortada a ±5 y máscaras HVG alineadas. El contexto es de 2048 tokens sobre un vocabulario de referencia de 18253 genes. La inferencia requiere extensiones Mamba compiladas y un stack PyTorch/CUDA 11.8 probado, según los notebooks del repositorio.

El preentrenamiento combina modelado de genes enmascarados (masked gene modeling) con supervisión auxiliar de clúster celular, tipo celular amplio y escala de edad aprendida, además de cabezas adversarias de lote y dominio. La selección del checkpoint maximizó la media de macro F1 de clúster, macro F1 de localización y Pearson de edad, excluyendo tareas de clase única explícitas. Los pesos son idénticos al checkpoint fuente final y el export fundacional conserva todas las cabezas guardadas.

## Capacidades

- Extracción de embeddings de células individuales a partir de perfiles de expresión génica.
- Clasificación de tipo celular amplio y de clúster mediante cabezas guardadas para células inmunitarias.
- Fine-tuning del backbone para nuevas tareas de clasificación o regresión celular.
- Clasificación de localización mediante el ajuste de una nueva cabeza de tarea.
- Supervisión auxiliar de escala de edad aprendida (no calibrada como log2(PCW)).
- Cabezas adversarias de lote y dominio para mitigar efectos técnicos.
- Integración con `transformers` vía `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Soporte de flujos de perturbación génica y de regulones SCENIC+ documentados en el repositorio compañero de edad.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo de dominio biológico.

## Casos de uso

- Anotación de tipos celulares inmunitarios: cargar el modelo fundacional y usar las cabezas guardadas de tipo celular amplio y clúster para etiquetar poblaciones en nuevos datasets de scRNA-seq, aprovechando el preentrenamiento sobre 175031 células.
- Fine-tuning para clasificación específica de estudio: transferir el backbone a una nueva cabeza y entrenar con particiones train/validación/test disjuntas por donante, tal como recomienda la model card, para evaluar generalización de forma independiente.
- Generación de embeddings para análisis exploratorio: extraer representaciones de célula única y emplearlas en clustering, UMAP o búsqueda de vecinos en pipelines de análisis de expresión.
- Clasificación de localización tisular: ajustar una nueva cabeza sobre el backbone para predecir la localización de células inmunitarias en cohortes con anotación de tejido.
- Modelado de edad celular: usar el modelo compañero `delight-fm-immune-age` para predicción de log2(PCW) y perturbaciones de edad, ya que este checkpoint no incluye la cabeza de regresión calibrada.
- Análisis de regulones inmunitarios: emplear la tabla `resources/regulons.tsv` (SCENIC+ reconstruido para el compartimento inmunitario) como referencia en flujos de perturbación génica del repositorio de edad.
- Integración en pipelines de investigación reproducibles: usar los notebooks incluidos con IDs de repositorio publicados y rutas de datos configurables para estandarizar el preprocesado y la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la selección del checkpoint maximizó la media de macro F1 de clúster, macro F1 de localización y Pearson de edad, y remite a `metadata/selection.json` para los valores por componente, pero no se proporcionan cifras numéricas en la información disponible. Además, advierte que los resultados son seleccionados en validación y que el subconjunto de test original participó en la selección del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 15,3 millones de parámetros y pesos en safetensors de 0,1 GB, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con suficiente memoria para el stack CUDA 11.8 y las extensiones Mamba compiladas es viable.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4090 o superiores, dado el reducido número de parámetros.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Requisitos de entorno: Python 3.10, stack PyTorch/CUDA 11.8 probado y extensiones Mamba compiladas, según la sección Environment de los notebooks y `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Immune | 15.327.340 | 2048 tokens génicos | scRNA-seq inmunitario | Apache 2.0 | Hugging Face |
| DELIGHT-FM (fundacional general) | no disponible en la informacion | no disponible en la informacion | scRNA-seq amplio | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-ileum | no disponible en la informacion | no disponible en la informacion | Epitelio de íleon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Stromal | no disponible en la informacion | no disponible en la informacion | Compartimento estromal | Apache 2.0 | Hugging Face |

Las alternativas de la misma familia comparten licencia y formato, pero la información disponible no detalla sus recuentos de parámetros ni métricas comparables. No se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- El checkpoint fundacional no contiene la cabeza final de regresión log2(PCW); la puntuación auxiliar de PCW es una escala de meseta aprendida, no calibrada.
- Requiere expresión de scRNA-seq humana emparejada por tejido; las células originales del estudio no se distribuyen.
- Es necesario usar las estadísticas de referencia y los ficheros de tokenización coincidentes en `resources/`; `resources/preprocessor_config.json` registra el backend histórico de ranking inicial.
- Los resultados son seleccionados en validación y el subconjunto de test original participó en la selección del modelo; las nuevas tareas posteriores deben usar particiones disjuntas por donante y evaluar la generalización de forma independiente.
- Las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente.
- Requiere `trust_remote_code=True` y revisión del código Python personalizado antes de habilitarlo.
- Depende de extensiones Mamba compiladas y de un stack PyTorch/CUDA 11.8 concreto, lo que puede complicar el despliegue en entornos no alineados.
- Sesgos conocidos: no documentados en la información disponible; las cabezas adversarias de lote y dominio sugieren un esfuerzo por mitigar efectos técnicos, sin garantías.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones biológicas pueden ser inexactas fuera de la distribución de entrenamiento.
- Restricciones de licencia: los pesos y el código de publicación son Apache 2.0, pero los activos de referencia y dependencias conservan sus términos originales (ver `docs/THIRD_PARTY_NOTICES.md`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm-immune
- Modelo compañero de edad: https://huggingface.co/chloehlee/delight-fm-immune-age
- Modelo fundacional general: https://huggingface.co/chloehlee/delight-fm
- Modelo Epi-ileum: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- Modelo Epi-colon: https://huggingface.co/chloehlee/delight-fm-epi-colon
- Modelo Stromal: https://huggingface.co/chloehlee/delight-fm-stromal
- Repositorio de código y flujos: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Perfil del autor: https://huggingface.co/chloehlee
