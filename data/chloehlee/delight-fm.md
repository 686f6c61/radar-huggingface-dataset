# chloehlee/delight-fm

## Resumen

DELIGHT-FM es un modelo fundacional preentrenado para datos de expresión génica de célula única (single-cell RNA-seq), desarrollado por chloehlee como parte de la familia DELIGHT-FM. Con 33,98 millones de parámetros, emplea una arquitectura Mamba (modelo de espacio de estados, `geneformer_mamba`) en lugar del transformer clásico, lo que le permite procesar secuencias de hasta 2048 tokens génicos con coste lineal. Su propósito es servir como extractor de características y base para tareas downstream de clasificación y regresión celular, así como para generar embeddings de células.

El modelo se preentrenó sobre 531.101 células con 18.253 genes de referencia, combinando modelado de genes enmascarados (masked gene modeling) con supervisión auxiliar de clústeres celulares, tipo celular amplio y escala de edad aprendida, además de cabezas adversarias de lote y dominio. El checkpoint exportado conserva las cabezas de preentrenamiento y una cabeza de clasificación de 17 clases de tipo celular amplio (BroadCellType), aunque no incluye la cabeza final de regresión log2-PCW, que debe reajustarse.

Es relevante ahora porque ofrece un punto de partida abierto (Apache 2.0) para quien trabaje con transcriptómica de célula única y quiera evitar entrenar desde cero. La familia incluye variantes por tejido (íleon epitelial, colon epitelial, estromal e inmune) con modelos complementarios de edad, y el paquete incorpora código de inferencia, recursos de preprocesamiento y cuadernos de perturbación verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados), identificador `geneformer_mamba`, con código personalizado |
| Parametros totales | 33.979.081 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens génicos |
| Tipos de cuantizacion | no disponible (la model card indica inferencia en float32 con autocast/TF32 desactivado) |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mamba adaptada a secuencias de genes, identificada en los tags como `geneformer_mamba`. Cada célula se representa como una secuencia de hasta 2048 tokens génicos, donde cada token combina un identificador de gen con su valor de expresión log-normalizado y estandarizado por gen (z-score, recortado a ±5), junto con una máscara alineada de genes altamente variables (HVG). El uso de Mamba en lugar de atención cuadrática permite manejar secuencias génicas largas con coste lineal en la longitud.

El preentrenamiento combina modelado de genes enmascarados con supervisión auxiliar: clasificación de clústeres celulares, clasificación de tipo celular amplio, una escala de edad aprendida y cabezas adversarias de lote y dominio. Se entrenó sobre 531.101 células y se validó sobre 140.257, con 18.253 genes de referencia. La época fundacional seleccionada es la 4.5. La selección del checkpoint maximizó la media de la F1 macro de clúster, la F1 macro de localización y la correlación de Pearson de edad, excluyendo tareas de clase única; los valores por componente están en `metadata/selection.json`. Cabe señalar que el subconjunto de test original participó en la selección del modelo.

## Capacidades

- Extracción de características y generación de embeddings de células a partir de expresión génica de célula única.
- Clasificación de tipo celular amplio mediante la cabeza de 17 clases BroadCellType incluida en el checkpoint.
- Clasificación de clústeres celulares a través de las cabezas auxiliares de preentrenamiento.
- Regresión de edad celular mediante modelos complementarios de la familia (cabezas de edad ajustadas por separado).
- Perturbaciones in silico: eliminación de genes marcadores y de dianas de factores de transcripción de la red CollecTRI, midiendo el cambio en probabilidades de clase y en distancia L2 del embedding.
- Ajuste fino para nuevas tareas downstream de clasificación o regresión, transfiriendo todos los tensores del backbone preentrenado.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües; es un modelo específico de dominio biológico.

## Casos de uso

- Anotación de tipos celulares en nuevos experimentos de scRNA-seq: se carga el checkpoint y se usa la cabeza BroadCellType guardada para asignar probabilidades a 17 clases, útil como primera pasada antes de la revisión manual.
- Generación de embeddings para análisis exploratorio: las representaciones de célula permiten clustering, UMAP o búsqueda de vecinos en estudios con miles de células.
- Ajuste fino para clasificación específica de tejido: se parte del backbone y se entrena una nueva cabeza con particiones train/validation/test disjuntas por donante, aprovechando los 33,98 M de parámetros preentrenados.
- Predicción de edad celular: con los modelos complementarios de edad de cada tejido (íleon, colon, estromal, inmune) se ajusta una regresión sobre el embedding para estudios de envejecimiento.
- Análisis de perturbación in silico: eliminando genes marcadores o dianas de un factor de transcripción de CollecTRI se observa cómo cambia la probabilidad de clase, lo que ayuda a priorizar hipótesis antes de validación experimental.
- Detección de señales de lote o dominio: las cabezas adversarias del preentrenamiento permiten estudiar la separación entre lotes y evaluar la robustez del embedding frente a efectos técnicos.
- Investigación en biología computacional: como baseline abierto y reproducible para comparar arquitecturas Mamba frente a transformers en tareas de célula única.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de selección (media de F1 macro de clúster, F1 macro de localización y Pearson de edad) cuyos valores concretos remite a `metadata/selection.json`, sin cifras en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,98 M de parámetros en float32, los pesos ocupan aproximadamente 136 MB; sumando activaciones y extensiones Mamba compiladas, el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes de células conviene una RTX 3090/4090 o una A100/H100, aunque no es necesario para inferencia individual.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: la vía documentada es `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, Python 3.10, PyTorch con CUDA 11.8 y extensiones Mamba compiladas. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La inferencia se realiza en float32 con autocast y TF32 desactivados por motivos de reproducibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM | 33,98 M | 2048 genes | Mamba | Apache 2.0 | Hugging Face |
| Geneformer | no disponible en la informacion | no disponible | Transformer | no disponible | Hugging Face |
| scGPT | no disponible en la informacion | no disponible | Transformer | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento comparables entre estos modelos; la comparación se limita a la categoría de modelo fundacional de célula única.

## Limitaciones y advertencias

- Requiere datos de expresión scRNA-seq humano emparejados por tejido; las células originales del estudio no se distribuyen.
- El checkpoint no incluye la cabeza final de regresión log2-PCW; para esa tarea hay que reajustar una nueva cabeza.
- Los resultados de selección son de validación y el subconjunto de test original participó en la selección del modelo, por lo que las métricas reportadas pueden estar optimistas; se recomienda evaluar con particiones disjuntas por donante.
- Las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente; los signos de las aristas regulatorias de CollecTRI no deben interpretarse como cambios de expresión medidos.
- La clasificación de localización requiere ajustar una nueva cabeza; la cabeza incluida solo cubre las 17 clases BroadCellType.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero al ser un modelo entrenado sobre un subconjunto concreto de 531.101 células, puede no generalizar a tejidos, plataformas o poblaciones no representadas.
- Requiere `trust_remote_code=True`, con código Python personalizado que conviene revisar antes de ejecutar.
- Depende de extensiones Mamba compiladas y de una pila concreta de PyTorch/CUDA 11.8, lo que complica el despliegue en entornos no alineados.
- Licencia Apache 2.0 para código y pesos, pero los recursos de referencia y dependencias conservan sus términos originales (ver `docs/THIRD_PARTY_NOTICES.md`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm
- Repositorio de código y flujos de trabajo: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Variante Epi-ileum: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- Variante Epi-ileum (edad): https://huggingface.co/chloehlee/delight-fm-epi-ileum-age
- Variante Epi-colon: https://huggingface.co/chloehlee/delight-fm-epi-colon
- Variante Epi-colon (edad): https://huggingface.co/chloehlee/delight-fm-epi-colon-age
- Variante Stromal: https://huggingface.co/chloehlee/delight-fm-stromal
- Variante Stromal (edad): https://huggingface.co/chloehlee/delight-fm-stromal-age
- Variante Immune: https://huggingface.co/chloehlee/delight-fm-immune
- Variante Immune (edad): https://huggingface.co/chloehlee/delight-fm-immune-age
- Perfil del autor: https://huggingface.co/chloehlee
