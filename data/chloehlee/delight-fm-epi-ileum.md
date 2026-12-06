# chloehlee/delight-fm-epi-ileum

## Resumen

DELIGHT-FM Epi-ileum es un modelo fundacional (foundation model) especializado en datos de expresión génica de célula única (single-cell RNA-seq), desarrollado por chloehlee como parte de la familia DELIGHT-FM. El modelo está diseñado para extraer representaciones (embeddings) de perfiles transcriptómicos de células epiteliales de íleon humano y para servir como base para tareas posteriores de clasificación y regresión celular. Con 33.909.313 parámetros, una longitud de contexto de 2.048 tokens génicos y una arquitectura basada en Mamba (denominada `geneformer_mamba` en la librería transformers), se posiciona como una alternativa eficiente a los transformers clásicos para modelar secuencias de genes.

El modelo se entrenó sobre un subconjunto de 67.849 células, con un conjunto de validación/test de 14.564 células y 18.253 características génicas de referencia. La selección del checkpoint se realizó maximizando la media de tres métricas: macro F1 de clúster, macro F1 de localización y correlación de Pearson con la edad, lo que refleja un entrenamiento multiobjetivo con supervisión auxiliar. El checkpoint publicado corresponde a la época 7.5 del entrenamiento fundacional.

Su relevancia actual radica en la creciente demanda de modelos fundacionales para biología computacional que puedan transferirse a múltiples tareas downstream (clasificación de tipos celulares, predicción de edad, análisis de perturbaciones) sin reentrenar desde cero. La licencia Apache 2.0 facilita su adopción en entornos académicos e industriales, aunque requiere ejecución de código remoto (`trust_remote_code=True`) y extensiones Mamba compiladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geneformer_mamba (basada en Mamba/SSM, con cabezas auxiliares de clasificación y regresión) |
| Parametros totales | 33.909.313 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens génicos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Caracteristicas génicas de referencia | 18.253 |
| Epoca fundacional seleccionada | 7.5 |
| Células de entrenamiento | 67.849 |
| Células de validación/test | 14.564 |
| Tamaño del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura denominada `geneformer_mamba`, que combina el paradigma Geneformer (representación de perfiles de expresión como secuencias de tokens génicos) con bloques de espacio de estados (SSM) tipo Mamba, lo que permite modelar dependencias de largo alcance sobre las 2.048 posiciones de contexto con un coste computacional lineal en lugar del cuadrático de la atención estándar. La entrada consiste en identificadores de token génicos, valores de expresión log-normalizada y z-scoreada por gen (float32, recortados a ±5) y máscaras alineadas de genes altamente variables (HVG). El modelo conserva las cabezas de preentrenamiento de modelado de genes enmascarados (masked-gene modeling) y las cabezas auxiliares.

El preentrenamiento combina el modelado de genes enmascarados con supervisión auxiliar de clúster celular y tipo celular amplio, supervisión de escala de edad aprendida y cabezas adversarias de lote/dominio. La selección del checkpoint maximizó la media de macro F1 de clúster, macro F1 de localización y Pearson de edad, excluyendo tareas de clase única. Cabe señalar que el subconjunto de test original participó en la selección del modelo, por lo que los resultados son de validación seleccionada y no de generalización independiente. Este checkpoint fundacional no incluye la cabeza final de regresión log2(PCW) ajustada; el ajuste fino crea una nueva cabeza de tarea transfiriendo todos los tensores del backbone preentrenado.

## Capacidades

- Extracción de embeddings de perfiles de expresión génica de célula única (pipeline `feature-extraction`).
- Clasificación de tipos celulares y clústeres mediante cabezas guardadas (broad-cell y cluster para epitelio de íleon).
- Ajuste fino para nuevas tareas de clasificación o regresión celular transfiriendo el backbone.
- Modelado de genes enmascarados (masked-gene modeling) como tarea de preentrenamiento preservada.
- Supervisión auxiliar de escala de edad aprendida (no calibrada como log2(PCW); para predicción de edad calibrada se remite al modelo companion `delight-fm-epi-ileum-age`).
- Análisis de perturbaciones génicas y de regulones reconstruidos (documentado en el repositorio del modelo de edad).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo biológico especializado, no un modelo de lenguaje general.

## Casos de uso

- Anotación automática de tipos celulares en epitelio de íleon: el modelo carga cabezas guardadas de clasificación broad-cell y cluster, permitiendo etiquetar células epiteliales de nuevos experimentos scRNA-seq con el mismo esquema de anotación.
- Extracción de embeddings para análisis downstream: los vectores generados por el backbone pueden alimentar clustering, UMAP, trayectorias de diferenciación o modelos predictivos externos, aprovechando las representaciones aprendidas sobre 18.253 genes de referencia.
- Ajuste fino para clasificación específica de cohorte: mediante el notebook `02_finetune.ipynb`, se puede reentrenar una nueva cabeza clasificadora sobre el backbone congelado o ajustado, útil para estudiar subtipos epiteliales en nuevos donantes.
- Predicción de edad biológica celular: aunque este checkpoint no incluye la cabeza calibrada, sirve de base para el modelo companion de edad; el flujo de perturbación de edad permite estudiar respuestas del modelo a cambios de edad simulados.
- Análisis de perturbaciones génicas in silico: el modelo responde a perturbaciones de expresión, permitiendo explorar efectos de genes o regulones sobre el estado celular (midiendo respuesta del modelo, no causalidad experimental).
- Investigación en envejecimiento intestinal: la supervisión auxiliar de edad y las cabezas adversarias de lote permiten estudiar variación relacionada con edad en epitelio ileal, con particiones donor-disjoint recomendadas para evaluar generalización.
- Referencia para modelos fundacionales en biología: sirve como baseline reproducible (época 7.5, pesos sin cambios) para comparar arquitecturas Mamba frente a transformers en single-cell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la selección maximizó la media de macro F1 de clúster, macro F1 de localización y Pearson de edad, y remite a `metadata/selection.json` para los valores por componente, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,9 M de parámetros en float32, el peso del modelo ocupa aproximadamente 136 MB; en float16 unos 68 MB. La VRAM total depende de los recursos de preprocesamiento (estadísticas génicas, tokenizador) y del tamaño de lote, pero en cualquier caso es muy reducida.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se ha probado con el stack PyTorch/CUDA 11.8 y extensiones Mamba compiladas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños, aunque las extensiones Mamba compiladas pueden requerir compilación específica.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; requiere Python 3.10, PyTorch con CUDA 11.8 y extensiones Mamba compiladas según el entorno descrito en los notebooks y `requirements.txt`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Epi-ileum | 33,9 M | 2.048 | geneformer_mamba (SSM) | Apache 2.0 | Hugging Face |
| DELIGHT-FM (broad-cell) | no disponible | no disponible | geneformer_mamba | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-colon | no disponible | no disponible | geneformer_mamba | Apache 2.0 | Hugging Face |
| DELIGHT-FM Stromal | no disponible | no disponible | geneformer_mamba | Apache 2.0 | Hugging Face |
| DELIGHT-FM Immune | no disponible | no disponible | geneformer_mamba | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada; la comparativa se limita a la familia DELIGHT-FM, que comparte arquitectura y licencia pero se especializa en distintos compartimentos tisulares.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente sobre epitelio de íleon humano; su generalización a otros tejidos, especies o condiciones experimentales no está validada. La cohorte de íleon tiene una única localización, por lo que no se incluye clasificación de localización.
- Riesgo de alucinación: en el contexto biológico, las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente; no deben interpretarse como evidencia causal.
- Limitaciones de contexto e idioma: contexto máximo de 2.048 tokens génicos y 18.253 genes de referencia; no es un modelo lingüístico y no soporta idiomas naturales.
- Restricciones de licencia: los pesos y el código de release son Apache 2.0, pero los recursos de referencia y dependencias conservan sus términos originales (ver `docs/THIRD_PARTY_NOTICES.md`); es necesario revisar el código personalizado antes de habilitar `trust_remote_code=True`.
- Caveat de producción: el subconjunto de test original participó en la selección del modelo, por lo que las métricas reportadas son de validación seleccionada; para nuevas tareas downstream se recomienda usar particiones donor-disjoint de train/validación/test y evaluar la generalización de forma independiente.
- El checkpoint fundacional no contiene la cabeza final de regresión log2(PCW); la puntuación auxiliar de PCW es una escala de meseta aprendida, no calibrada. Para predicción de edad calibrada debe usarse el modelo companion `delight-fm-epi-ileum-age`.
- Requiere datos de expresión scRNA-seq humano emparejados por tejido; las células del estudio original no se distribuyen con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- Modelo companion de edad: https://huggingface.co/chloehlee/delight-fm-epi-ileum-age
- Modelo fundacional general: https://huggingface.co/chloehlee/delight-fm
- Modelo Epi-colon: https://huggingface.co/chloehlee/delight-fm-epi-colon
- Modelo Stromal: https://huggingface.co/chloehlee/delight-fm-stromal
- Modelo Immune: https://huggingface.co/chloehlee/delight-fm-immune
- Repositorio de código y flujos de trabajo: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Perfil del autor: https://huggingface.co/chloehlee
