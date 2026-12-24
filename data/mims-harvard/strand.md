# mims-harvard/STRAND

## Resumen
STRAND (Sequence-Conditioned Transport for Single-Cell Perturbations) es un modelo de predicción de respuesta transcripcional de células individuales a perturbaciones CRISPRi que utiliza la secuencia de ADN del locus objetivo. Desarrollado por investigadores del MIMS de Harvard, combina un encoder de ADN congelado (Flashzoi) con un módulo de perturbación entrenable, transporte latente sobre embeddings SCimilarity y un decoder residual que produce perfiles de expresión génica.

El modelo resuelve un problema clásico de biología computacional: predecir, de forma "zero-shot" o con pocos datos de cada línea celular, cómo responde la transcripción de una célula a un silenciamiento génico dirigido, sin necesidad de experimentos en laboratorio para cada objetivo. Se distribuye con checkpoints para K562, Jurkat y RPE1, y un modelo combinado entrenado con las tres líneas. Es relevante para el diseño de cribados CRISPRi y el modelado de eficacia de perturbaciones a partir únicamente de la secuencia genómica.

El repo pesa 0,3 GB y se publica bajo licencia MIT, con pesos en `safetensors` y librería PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de ADN congelado (Flashzoi) + módulo de perturbación entrenable + transporte latente sobre embeddings SCimilarity + decoder residual |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponibles (se distribuyen pesos en `safetensors`) |
| Idiomas soportados | no disponible (modelo genómico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | other (single-cell / CRISPRi / genomics) |
| Librería | PyTorch |
| Tamaño del repo | 0,3 GB |
| Checkpoints | `zero_shot/{k562, jurkat, rpe1, combined}` y `few_shot/{k562, jurkat, rpe1, combined}` |
| Genes de salida | K562: 4.136; Jurkat: 6.842; RPE1: 4.760; combined: 2.000 |
| Líneas celulares | K562, Jurkat, RPE1 (combined entrena con las tres: 0=jurkat, 1=k562, 2=rpe1) |
| Datos de entrenamiento | K562 y RPE1: Replogle et al. 2022; Jurkat: Nadig et al. 2025 |

## Arquitectura y entrenamiento
STRAND es un pipeline híbrido en el que un encoder de ADN congelado (`johahi/flashzoi-replicate-0`, revisión `72040fb525d4b9abab21ead1c53b76b6bd8b6d67`) procesa la secuencia del locus objetivo y alimenta un módulo de perturbación entrenable. Sobre el espacio latente de embeddings SCimilarity se aplica transporte óptimo (transporte latente), y un decoder residual reconstruye la expresión génica del panel de genes de salida. El módulo de perturbación y el decoder se entrenan de forma separada para cada línea celular (`k562`, `jurkat`, `rpe1`) y en un modo `combined` que entrena sobre las tres líneas con 2.000 genes comunes.

El entrenamiento usa datos públicos de cribados CRISPRi de Replogle et al. (2022) para K562 y RPE1 y de Nadig et al. (2025) para Jurkat. La variante `zero_shot` no requiere datos de la perturbación a predecir; la `few_shot` se adapta con pocas muestras. No se documenta el número exacto de tokens de entrenamiento ni el uso de RLHF/DPO (irrelevante en este dominio). La predicción empareja células perturbadas con células control mediante transporte óptimo en el paper, mientras que la inferencia de la librería utiliza muestras aleatorias de células no targeting; además la máscara del locus en la implementación pública es de 401 bp frente a 400 bp en el paper, y el muestreo es estocástico (`seed`).

## Capacidades
- Predicción de respuesta transcripcional (perfiles de expresión génica) a perturbaciones CRISPRi a partir de la secuencia de ADN del locus.
- Modo `zero_shot` y `few_shot` para adaptarse a nuevas líneas celulares o paneles de genes.
- Modelo combinado multi-línea (`combined`) que comparte representación entre K562, Jurkat y RPE1.
- Salida tabular (`response_table()`) con genes del panel en el orden indicado por `genes.txt`.
- Integración con el ecosistema SCimilarity para embeddings de células individuales.
- Uso con loci especificados por cromosoma y coordenadas (`Locus.centered("chrX", 48_786_590, half_width=200)`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni multi-turno conversacional.

## Casos de uso
- Priorización de objetivos CRISPRi: predecir el efecto transcripcional de silenciar un gen candidato antes de ejecutar el cribado, reduciendo el número de guías a validar en laboratorio.
- Diseño de librerías CRISPRi guiadas por secuencia: evaluar múltiples loci (promotores, enhancers; regiones cCRE de ENCODE) y ordenar candidatos por magnitud o especificidad de respuesta prevista.
- Modelado de eficacia de perturbaciones en nuevas líneas celulares: usar el modo `few_shot` para adaptar STRAND a una línea con pocas células control y embeddings SCimilarity propios.
- Análisis de especificidad de línea celular: con el checkpoint `combined` (parámetro `cell_line` 0/1/2), comparar la misma perturbación en Jurkat, K562 y RPE1 de forma sistemática.
- Sustitución o complemento de cribados experimentales en fases de exploración: usar predicciones `zero_shot` para descartar loci con respuesta baja antes de invertir en ensayos húmedos.
- Integración en pipelines de análisis genómico: el repo incluye scripts (`scripts/01_curate`, `scripts/02_embed_and_match`) para preparar AnnData crudo, embeddings SCimilarity y emparejar controles, lo que permite automatizar la inferencia sobre lotes de perturbaciones.
- Interpretación mecanística: perturbar regiones no codificantes (cCREs, enhancers) y observar el efecto previsto sobre el panel de genes para generar hipótesis de regulación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las predicciones de la implementación pública coinciden con la evaluación del paper a nivel estadístico (no exacto), pero no se proporcionan métricas concretas (por ejemplo, correlación por gen, RMSE o recuperación de genes diferenciales) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el repo completo pesa 0,3 GB, por lo que los pesos caben en cualquier GPU consumer. El coste principal será el encoder Flashzoi congelado y los embeddings de control.
- El encoder Flashzoi requiere FlashAttention (`flash-attn==2.8.3`) compilado con CUDA toolkit y GCC 12 o superior, lo que implica disponer de GPU NVIDIA compatible.
- GPU recomendadas: no disponibles; se puede asumir que una GPU consumer (RTX 3090, RTX 4090) es suficiente para inferencia dado el tamaño del repo, aunque no se documentan requisitos formales.
- Opciones de despliegue: librería Python del repositorio (`pip install -r requirements.txt`, más dependencias de FlashAttention). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI (no aplica, no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles.
- Dependencias de datos: FASTA de GRCh38 por cromosoma, GTF de GENCODE v48, `ENCFF234XEZ.bed.gz` de ENCODE y células control con AnnData crudo y embeddings SCimilarity de la línea correspondiente.

## Comparativa con modelos similares
No disponible. En la información proporcionada no se citan modelos comparables de predicción de respuesta a perturbaciones CRISPRi a partir de secuencia de ADN. El único componente relacionado mencionado es el encoder Flashzoi (`johahi/flashzoi-replicate-0`), que es una dependencia congelada y no un modelo de la misma tarea.

## Limitaciones y advertencias
- Sesgos conocidos: los checkpoints específicos se entrenan con datos de una sola línea celular y de un cribado concreto (Replogle et al. 2022; Nadig et al. 2025), por lo que la generalización a otros contextos o perturbaciones (CRISPRa, knockouts con nucleasas) no está documentada.
- Riesgo de alucinación: como cualquier modelo predictivo, puede generar perfiles de expresión plausibles pero incorrectos; no se proporcionan intervalos de confianza ni métricas de calibración en la información disponible.
- Limitaciones de contexto/entrada: la máscara del locus en la implementación es de 401 bp frente a 400 bp en el paper; la evaluación pública usa emparejamiento aleatorio de controles en lugar de transporte óptimo, por lo que los resultados pueden diferir de los del artículo.
- Estocasticidad: la inferencia depende del `seed`; hay que fijarlo o promediar varias ejecuciones para reproducibilidad.
- Restricciones de licencia: MIT permite uso comercial, con atribución; no se documentan restricciones adicionales.
- Caveats de producción: requiere preparar datos genómicos y embeddings de referencia (GRCh38, GENCODE v48, ENCODE cCRE, AnnData control), compilar FlashAttention con CUDA y GCC ≥ 12, y fijar la revisión concreta del encoder Flashzoi (`72040fb525d4b9abab21ead1c53b76b6bd8b6d67`).
- Los checkpoints `zero_shot`/`few_shot` no comparten el mismo panel de genes entre líneas (`k562`: 4.136; `jurkat`: 6.842; `rpe1`: 4.760); sólo `combined` usa un panel común de 2.000 genes, lo que afecta a la comparabilidad directa de predicciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mims-harvard/STRAND
- Repositorio de código: https://github.com/mims-harvard/STRAND
- Paper: https://arxiv.org/abs/2602.10156
- Encoder congelado Flashzoi: https://huggingface.co/johahi/flashzoi-replicate-0 (revisión `72040fb525d4b9abab21ead1c53b76b6bd8b6d67`)
