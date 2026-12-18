# comfortxyz/lm70m-stepcredit-s1

## Resumen

`comfortxyz/lm70m-stepcredit-s1` es un modelo de lenguaje de 70 millones de parámetros con la forma de Pythia-70M (6 capas, anchura 512, 8 cabezas de atención, arquitectura GPT-NeoX) entrenado desde cero durante 30.000 pasos sobre el dataset no sujeto a derechos de autor "the Pile" (revisión 3be90335b66f24456a5d6659d9c8d208c0357119) con el tokenizador de Pythia. Es la semilla 1 de un conjunto de tres ejecuciones (semillas 0, 1 y 2) cuyo propósito no es competir en rendimiento, sino servir como banco de pruebas reproducible de dinámica de entrenamiento y atribución exacta de crédito por paso.

Lo relevante de este repositorio no es el modelo en sí (un LM pequeño de 70M), sino el paquete de artefactos que lo acompaña: snapshots de parámetros en fp32 cada 431 pasos (cada 10 pasos hasta 1.000, cada 50 hasta 5.000 y cada 100 después), los ids de token de cada lote de entrenamiento, el estado completo de AdamW al final, y registros de atribución por integración de gradientes que descomponen el cambio real en la pérdida de evaluación sobre 8 grupos de parámetros (emb_in, L0-L5, emb_out). También incluye valores de Shapley por ventanas de 100 pasos y el conjunto de evaluación (64 documentos reservados, idéntico para las tres semillas).

El modelo está liberado "for review" bajo licencia Apache-2.0. El repositorio ocupa 126,2 GB, lo que refleja el volumen de snapshots y tokens almacenados, no el tamaño del modelo (un LM de 70M en fp32 ronda los 280 MB). No se publican datos de pipeline, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), forma de Pythia-70M: 6 capas, anchura 512, 8 cabezas |
| Parametros totales | ~70 millones (forma Pythia-70M; el dato exacto no se indica en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; los lotes de entrenamiento son de 512 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en fp32 y entrenamiento en fp16 mixed precision) |
| Idiomas soportados | No disponible (entrenado sobre the Pile, mayoritariamente inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (snapshots en fp32 y `final_state.pt` con estado de AdamW y loss scaler); tokens en `.npy` uint16; logs en `.csv` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-NeoX con la configuración de Pythia-70M: 6 capas transformer, dimensión de modelo 512 y 8 cabezas de atención. Se entrenó desde cero durante 30.000 pasos sobre the Pile (revisión 3be90335b66f24456a5d6659d9c8d208c0357119) con el tokenizador de Pythia, en lotes de 128 × 512 tokens. El optimizador es AdamW con betas (0,9, 0,95), weight decay 0,01, clipping de gradiente 1,0, learning rate máximo de 1e-3 con 300 pasos de warm-up y decaimiento coseno hasta el 10 %, en fp16 mixed precision. La semilla controla la inicialización y el orden de los datos.

La innovación técnica del repositorio no está en el modelo sino en la instrumentación del entrenamiento. Para cada paso se registra el cambio real en la pérdida de evaluación y su descomposición exacta sobre 8 grupos de parámetros (emb_in, L0-L5, emb_out) mediante integración de gradientes a lo largo del paso (Simpson adaptativo, con el error residual y el número de subintervalos anotados). Además, cada ventana de 100 pasos se analiza como un juego de 8 jugadores con valores de Shapley exactos y todos los valores individuales y por pares. Los archivos `logs/docs.csv` y `logs/settings.json` permiten reconstruir el flujo de documentos consumido, y `logs/order_check.txt` verifica que el orden de datos se reproduce y coincide con la pérdida registrada. El conjunto de evaluación son 64 documentos reservados, comunes a las tres semillas.

## Capacidades

- Generación de texto autoregresiva básica como LM decoder-only de 70M parámetros.
- Razonamiento y código: no se documentan capacidades específicas; a esta escala y con este presupuesto de entrenamiento (30.000 pasos × 128 × 512 ≈ 1.966 millones de tokens) el modelo es de juguete y no se espera rendimiento útil en tareas complejas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el entrenamiento sobre the Pile es mayoritariamente en inglés.
- Capacidades especiales: no es un modelo de producto, sino un artefacto de investigación para estudiar dinámica de entrenamiento, atribución de crédito por paso y reproducibilidad entre semillas.

## Casos de uso

- Estudio de dinámica de entrenamiento: analizar cómo evoluciona la pérdida de evaluación paso a paso a partir de `logs/lca.csv`, identificando fases de aprendizaje y cambios de régimen en ventanas concretas.
- Atribución de crédito por grupo de parámetros: usar los registros de integración de gradientes para determinar qué bloques (embeddings, capas L0-L5, cabeza de salida) contribuyen más al cambio en la pérdida en cada paso, útil para investigar técnicas de asignación de crédito en entrenamiento.
- Análisis de Shapley en ventanas de 100 pasos: emplear `logs/split_100.csv` para estudiar interacciones entre grupos de parámetros (valores individuales y por pares) como método de atribución más robusto que la suma de contribuciones marginales.
- Reproducibilidad de flujos de datos: reconstruir el orden exacto de documentos y lotes consumidos con `logs/docs.csv`, `logs/settings.json` y los archivos `tokens/tokens_*.npy`, y verificar la coincidencia con la pérdida registrada mediante `logs/order_check.txt`.
- Comparación entre semillas: contrastar las tres ejecuciones (semillas 0, 1 y 2) sobre el mismo conjunto de evaluación de 64 documentos para cuantificar la variabilidad debida a inicialización y orden de datos.
- Punto de partida para fine-tuning o experimentos de interpretabilidad: los snapshots intermedios en fp32 (cada 10/50/100 pasos según el tramo) permiten estudiar la formación de representaciones a lo largo del entrenamiento o reanudar desde cualquier checkpoint.
- Docencia y prototipado de pipelines de registro: el repositorio sirve como ejemplo reproducible de cómo instrumentar un entrenamiento para registrar atribución exacta sin depender de aproximaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la pérdida de entrenamiento y de evaluación por paso en `logs/lca.csv`, sin comparaciones con otros modelos ni métricas estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: un LM de ~70M parámetros en fp32 ocupa aproximadamente 280 MB de pesos; en fp16 unos 140 MB. Con overhead de activaciones para contexto de 512 tokens, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; para experimentos de entrenamiento o carga de snapshots y logs, se recomienda al menos 8-16 GB de VRAM y almacenamiento suficiente para el repositorio completo (126,2 GB).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: los pesos están en `.pt` de PyTorch, por lo que la carga directa con `torch.load` (como indica la model card) es la vía natural. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos en GGUF ni safetensors, sería necesaria una conversión previa para usar esos motores.
- Latencia y throughput estimados: no disponible. Al ser un modelo de 70M, la latencia sería muy baja en cualquier GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comfortxyz/lm70m-stepcredit-s1 | ~70M | No disponible (lotes de 512 tokens) | Investigación de dinámica de entrenamiento y atribución por paso | Apache-2.0 | Hugging Face (repo de 126,2 GB con snapshots y logs) |
| Pythia-70M (EleutherAI) | 70M | 2048 tokens | LM base de referencia, misma forma arquitectónica | Apache-2.0 | Hugging Face, ampliamente usado |
| GPT-Neo-125M (EleutherAI) | 125M | 2048 tokens | LM base de referencia | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 tokens | LM pequeño para prototipado | Apache-2.0 | Hugging Face |

La comparación relevante es con Pythia-70M, del que este modelo hereda la forma arquitectónica y el tokenizador, pero del que se diferencia por el propósito: Pythia-70M es un modelo base para uso general, mientras que `lm70m-stepcredit-s1` es un artefacto de investigación con snapshots intermedios, tokens de entrenamiento y registros de atribución. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Modelo de investigación a pequeña escala: 70M parámetros y ~1.966 millones de tokens de entrenamiento implican capacidades muy limitadas; no es adecuado para tareas de producción que requieran razonamiento, código o conocimiento factual fiable.
- Riesgo de alucinación alto: a esta escala y con este presupuesto de entrenamiento, el modelo generará texto plausible pero sin garantía de corrección factual.
- Idiomas: no se documentan idiomas soportados; el entrenamiento sobre the Pile es mayoritariamente en inglés, por lo que el rendimiento en castellano será previsiblemente pobre.
- Contexto: la model card no especifica la longitud de contexto de inferencia; los lotes de entrenamiento son de 512 tokens, por lo que no se debe asumir un contexto mayor sin verificación.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo está liberado "for review" y su valor práctico es de investigación, no de producto.
- Estado del repositorio: descargas 0 y 1 like en el momento de la consulta; el repositorio está en revisión y puede cambiar. El tamaño de 126,2 GB exige planificar el almacenamiento antes de clonar.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estándar, por lo que cualquier uso que dependa de calidad debe evaluarse empíricamente.
- Los archivos de tokens están en uint16 y los snapshots en fp32; la carga requiere seguir el formato documentado en la model card (índices de paso zero-padded a 6 dígitos, cálculo del archivo de tokens a partir del paso).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/comfortxyz/lm70m-stepcredit-s1
- Dataset the Pile (revisión citada en la model card): revisión 3be90335b66f24456a5d6659d9c8d208c0357119
- Pythia-70M (referencia arquitectónica y de tokenizador): https://huggingface.co/EleutherAI/pythia-70m
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
