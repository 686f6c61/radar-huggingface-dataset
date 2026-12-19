# comfortxyz/lm70m-stepcredit-s0-wu1000

## Resumen

`lm70m-stepcredit-s0-wu1000` es un modelo de lenguaje de 70 millones de parámetros con arquitectura GPT-NeoX y la forma exacta de Pythia-70M (6 capas, anchura 512, 8 cabezas de atención), desarrollado por el usuario comfortxyz. No es un modelo pensado para despliegue en producción, sino un artefacto de investigación sobre dinámica de entrenamiento y atribución de crédito por paso: el repositorio publica, junto a los pesos, snapshots cada pocos pasos, los tokens exactos de cada batch, y el desglose exacto del cambio en la pérdida de evaluación entre grupos de parámetros mediante gradientes integrados y valores de Shapley.

Se trata de una ejecución corta complementaria a tres runs principales de 30.000 pasos (`lm70m-stepcredit-s0`, `-s1`, `-s2`). Parte de los pesos iniciales de la semilla 0 y del mismo orden de datos y conjunto de evaluación, cambiando una sola configuración: 1.000 pasos de warm-up en lugar de 300. El run se detiene en el paso 2.000, manteniendo el esquema de learning rate del run largo (warm-up lineal y decaimiento coseno hasta el 10 % a lo largo de 30.000 pasos), de modo que sus pasos son comparables con los mismos pasos de la semilla 0.

Su relevancia es metodológica: permite estudiar cómo se reparte la mejora de la pérdida entre embeddings, bloques del transformer y cabeza de salida a lo largo del entrenamiento, con datos reproducibles paso a paso. El tamaño del repositorio (35,2 GB) refleja el volumen de snapshots y trazas, no el tamaño del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | ~70 millones (forma Pythia-70M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; entrenamiento en fp16 mixed precision) |
| Idiomas soportados | no disponible (entrenado sobre The Pile, mayoritariamente inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (snapshots por paso y `final_state.pt` con estado de AdamW) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT-NeoX con la configuración de Pythia-70M: 6 capas, dimensión de modelo 512 y 8 cabezas de atención. Se entrenó sobre The Pile en su versión sin material con derechos de autor (revisión `3be90335b66f24456a5d6659d9c8d208c0357119`) con el tokenizador de Pythia, batches de 128 secuencias de 512 tokens, AdamW con betas (0,9, 0,95), clipping de gradiente a 1,0 y precisión mixta fp16. Los hiperparámetros específicos de este run son warm-up de 1.000 pasos, learning rate máximo de 0,001 y weight decay de 0,01.

La innovación no está en la arquitectura sino en la instrumentación del entrenamiento. Para cada paso se registra el cambio real en la pérdida de evaluación y su descomposición exacta en 8 grupos de parámetros (`emb_in`, `L0`-`L5`, `emb_out`) mediante gradientes integrados a lo largo del paso, además de métricas auxiliares: contribución de weight decay, gradiente del batch de entrenamiento antes del clipping, normas de gradiente de evaluación y entrenamiento, normas de actualización y de pesos, coseno entre actualizaciones consecutivas y norma vista por el clipping. También se publica una descomposición más fina por subbloque (`ln1`, `attn`, `ln2`, `mlp`, `ln_f`, `head`) y, para ventanas de 100 pasos, el juego cooperativo de 8 jugadores sobre la pérdida de evaluación con valores de Shapley y dividendos de cada coalición. Los tokens exactos de cada batch se almacenan en uint16 con forma (500, 128, 512).

## Capacidades

- Generación de texto autoregresiva en inglés a nivel de modelo de 70M de parámetros (capacidad limitada por escala).
- Modelado de lenguaje y cálculo de perplejidad sobre documentos de evaluación (64 documentos reservados, los mismos que en los runs principales).
- Reproducción exacta de trayectorias de entrenamiento: carga de snapshots por paso, batches de tokens y crédito por paso mediante `load_run.py`.
- Análisis de atribución: desglose del cambio de pérdida por grupo de parámetros, por subbloque y por ventana de 100 pasos (Shapley).
- No dispone de tool calling, function calling, modo de razonamiento extendido, capacidades de agente, visión ni audio.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó sobre The Pile, con predominio del inglés.

## Casos de uso

- Investigación en dinámica de entrenamiento: comparar el reparto de crédito entre bloques en los primeros 2.000 pasos con warm-up de 1.000 frente a los runs de warm-up de 300, usando `logs/lca.csv` y `logs/lca_parts.csv` alineados por número de paso.
- Estudio de la interacción entre learning rate y atribución: el run mantiene el schedule del entrenamiento de 30.000 pasos, por lo que permite aislar el efecto del warm-up prolongado sobre qué capas contribuyen a la mejora de la pérdida en cada fase.
- Reproducción de experimentos de atribución: `reproduce_onset_figure.ipynb` regenera la figura del crédito acumulado por paso del primer y último bloque a partir de los logs.
- Análisis de valores de Shapley en entrenamiento: `logs/split_100.csv` permite estudiar juegos cooperativos de 8 jugadores sobre ventanas de 100 pasos y comparar dividendos de coaliciones entre runs.
- Auditoría de datos de entrenamiento: `tokens/tokens_AAAAAA_BBBBBB.npy` y `logs/docs.csv` permiten reconstruir exactamente qué documentos vio el modelo en cada paso y correlacionarlo con cambios de pérdida.
- Docencia y validación de metodologías de atribución: el conjunto de logs (gradientes, normas, cosenos de actualización, clipping) sirve como banco de pruebas reproducible para implementar y verificar técnicas de integrated gradients o Shapley en entrenamiento de LLM.
- Línea base de modelos pequeños: el checkpoint final en el paso 2.000 puede usarse como referencia de un modelo de 70M parcialmente entrenado para estudios de escalado o de curricula, no para tareas de usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta métricas de entrenamiento y evaluación interna (pérdida de evaluación por paso, pérdida de texto y "copy gap" en `logs/probes.csv`), sin valores numéricos concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un modelo de ~70M de parámetros (unos 280 MB de pesos más activaciones para secuencias de 512 tokens); en fp16, aproximadamente la mitad.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también CPU. Para reproducir el entrenamiento completo haría falta una GPU con al menos 16-24 GB por el estado de AdamW en fp32 y los batches de 128 x 512.
- Cabe holgadamente en GPU consumer; no requiere A100 ni H100 ni para inferencia ni para cargar snapshots.
- Opciones de despliegue: los pesos están en PyTorch `.pt` (no hay GGUF ni safetensors publicados), por lo que la carga se hace con `torch.load` y `load_run.py`; para inferencia estándar habría que convertir a safetensors o GGUF antes de usar llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (70M), en una RTX 4090 se esperaría un throughput muy alto, pero no hay mediciones publicadas.
- Almacenamiento: el repositorio ocupa 35,2 GB por los snapshots y trazas; para solo inferencia basta con `final_state.pt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lm70m-stepcredit-s0-wu1000 | ~70M | 512 | 2.000 pasos sobre The Pile (sin copyright) | Apache 2.0 | Hugging Face, pesos `.pt` + logs |
| Pythia-70M | ~70M | 512 (original) / 2048 (revisado) | 143.000 pasos sobre The Pile | Apache 2.0 | Hugging Face, safetensors |
| GPT-Neo 125M | ~125M | 2048 | The Pile | MIT | Hugging Face, safetensors |
| OPT-125M | ~125M | 2048 | 180B tokens | Apache 2.0 (con restricciones de uso) | Hugging Face, safetensors |

Frente a Pythia-70M, este run comparte forma y datos pero está entrenado solo 2.000 pasos y su interés es la instrumentación por paso, no el rendimiento. Pythia-70M y GPT-Neo 125M son alternativas si se busca un modelo pequeño utilizable; ninguno de ellos publica el desglose exacto de crédito por paso que ofrece este repositorio.

## Limitaciones y advertencias

- Modelo de investigación con solo 2.000 pasos de entrenamiento: su calidad de generación es muy inferior a la de Pythia-70M completamente entrenado; no debe usarse para tareas de usuario final.
- Sesgos conocidos: hereda los sesgos de The Pile (predominio de inglés, sesgos de género, raza y religión documentados en el dataset); no se han publicado evaluaciones de sesgo específicas para este run.
- Riesgo de alucinación: alto en cualquier uso generativo, agravado por el entrenamiento parcial y el tamaño reducido.
- Limitaciones de contexto e idioma: ventana de 512 tokens y entrenamiento casi exclusivamente en inglés; no hay datos de soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su estado de entrenamiento; además, el dataset The Pile sin copyright tiene sus propias condiciones de uso que conviene revisar.
- Caveats de producción: los pesos están en `.pt` (requieren `torch.load`, con las precauciones de seguridad habituales), no hay tokenizer incluido en el repo (se usa el de Pythia), no hay pipeline declarado en Hugging Face y el repositorio de 35,2 GB es pesado para descargar si solo se quiere el checkpoint final.
- Los logs y snapshots están pensados para revisión por pares ("Released for review"); pueden contener cambios o erratas posteriores.
- El estado de AdamW en `final_state.pt` está en fp32 y ocupa espacio adicional; para inferencia conviene extraer solo los parámetros del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s0-wu1000
- Runs principales citados en la model card: `comfortxyz/lm70m-stepcredit-s0`, `comfortxyz/lm70m-stepcredit-s1`, `comfortxyz/lm70m-stepcredit-s2` (no se proporcionan URLs directas en la información disponible)
- Pythia (referencia de arquitectura y tokenizer): https://huggingface.co/EleutherAI/pythia-70m
- The Pile (dataset, revisión `3be90335b66f24456a5d6659d9c8d208c0357119`): https://pile.eleuther.ai/
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
