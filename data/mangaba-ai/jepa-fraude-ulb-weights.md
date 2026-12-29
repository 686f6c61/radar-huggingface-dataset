# mangaba-ai/jepa-fraude-ulb-weights

## Resumen

JEPA + HGB blend para detección de fraude es un artefacto de pesos publicado por Mangaba AI (Brasil) sobre el dataset público ULB de fraude en tarjetas de crédito (`David-Egea/Creditcard-fraud-detection`, espejo de Kaggle). El artefacto combina seis encoders Transformer entrenados con un objetivo JEPA auto-supervisado (predicción en el espacio latente con máscara, al estilo de I-JEPA/VICReg) más una cabeza de clasificación de fraude, y cinco modelos HistGradientBoosting (HGB) de scikit-learn entrenados sobre features estadísticos de ventanas de 32 transacciones. Las predicciones de ambos componentes se combinan mediante un blend por ranks con peso 0,25 JEPA + 0,75 HGB, fijado antes de la evaluación de validación.

La relevancia es metodológica: el autor reporta que el blend supera a HGB en AP de validación (0,8087 frente a 0,7952), aunque la diferencia es pequeña y el intervalo de confianza bootstrap del 95 % (−0,010 a +0,045) incluye el cero. El estudio explora si el auto-supervisado en series tabulares aporta señal complementaria a un gradient boosting fuerte, un problema abierto en detección de fraude tabular.

El artefacto está marcado como legado y sustituido por `jepa-sigreg-ulb`. Los pesos son públicos, pero **el código de inferencia, el preprocesamiento y los scripts de entrenamiento son privados**, por lo que los ficheros no son ejecutables directamente sin acceso de los mantenedores. Licencia propietaria (`mangaba-proprietary`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Transformer pre-norm (encoder JEPA) + HistGradientBoosting (blend por ranks) |
| Parametros totales | No disponible (encoder: 8 capas, dimensión 192, 4 cabezas; total exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 32 transacciones consecutivas |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt` y `.pkl`; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Portugués (pt) según model card; el dataset subyacente es numérico/inglés |
| Licencia | `mangaba-proprietary` (propietaria, con fichero LICENSE) |
| Formato de pesos | PyTorch (`.pt`, 6 sementes) y scikit-learn pickle (`.pkl`, 5 sementes HGB) |

## Arquitectura y entrenamiento

El componente JEPA es un encoder Transformer pre-norm con 8 capas, dimensión 192 y 4 cabezas de atención. Sobre posiciones mascaradas (máscara 0,456) se entrena un predictor de 2 capas que predice representaciones objetivo generadas por un maestro con EMA (0,9966 inicial). Para evitar colapso de representación se añaden términos de varianza y covarianza estilo VICReg (peso de covarianza 0,015). El preentrenamiento usa lr 1,28e-4 durante 1500 pasos. El fine-tune de la cabeza de fraude usa BCE con peso de clase, lr 8,95e-5 para el encoder y 1e-3 para la cabeza, 6 épocas, seleccionando por AP en dev; la cabeza opera sobre la media y el máximo de los embeddings válidos. Se entrenan seis sementes (0 a 5) y se promedian probabilidades.

El componente HGB usa HistGradientBoosting de scikit-learn con cinco sementes, entrenado solo en el conjunto de entrenamiento, con features de media, desvío, máximo y mínimo por ventana de 32 transacciones. Ambos modelos se combinan mediante un blend por ranks con peso 0,25 para JEPA y 0,75 para HGB. División temporal 70/10/20. No se reporta RLHF ni DPO (no aplica); se usa peso de clase para el desbalance típico del dataset ULB (0,17 % de positivos).

## Capacidades

- Clasificación binaria de fraude tabular a partir de ventanas de 32 transacciones consecutivas.
- Representaciones auto-supervisadas de secuencias tabulares mediante JEPA (aprendizaje de embeddings sin etiquetas).
- Combinación con gradient boosting tabular (HGB) mediante blend por ranks.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (entrada numérica; model card declara pt).
- Capacidad especial: no hay modo thinking, visión ni audio; el artefacto es exclusivamente un pipeline de clasificación tabular.

## Casos de uso

- Detección de fraude en tarjetas en streaming: el blend puntúa ventanas de 32 transacciones consecutivas, adecuado para sistemas de puntuación por lotes donde no se dispone de ID de cliente.
- Priorización de alertas para analistas humanos: el orden por rank del blend permite ordenar casos sospechosos en una cola de revisión en lugar de usar probabilidad calibrada, lo que encaja con la naturaleza no calibrada del blend.
- Investigación metodológica sobre JEPA en datos tabulares: el artefacto documenta configuración y métricas de un preentrenamiento auto-supervisado con VICReg sobre series transaccionales; utilizable como referencia para reproducir el protocolo (requiere código privado).
- Comparación contra HGB puro: como baseline adicional en estudios de detección de fraude tabular para medir si un encoder auto-supervisado aporta complementariamente sobre gradient boosting.
- Scoring en entornos con GPUs modestas: la inferencia del encoder (dimensión 192, 8 capas, secuencia de 32) es ligera y puede ejecutarse en CPU o GPU consumer, lo que facilita despliegues por lotes.
- Evaluación en pipeline con scikit-learn: el componente HGB es un `.pkl` standard, integrable en pipelines scikit-learn una vez que los mantenedores proporcionen el preprocesamiento.

## Benchmarks y rendimiento

Dataset ULB (`David-Egea/Creditcard-fraud-detection`), división temporal 70/10/20, ventanas de 32 transacciones.

| Modelo | AP dev | AUC dev | AP val | AUC val |
|---|---|---|---|---|
| HGB (5 sementes, entrenamiento) | 0,8798 | 0,9827 | 0,7952 | 0,9240 |
| JEPA (ensemble 6 sementes) | 0,8776 | 0,9524 | 0,8194 | 0,9228 |
| Blend 0,25 JEPA + 0,75 HGB | 0,8854 | 0,9817 | 0,8087 | 0,9292 |

Ressalvas publicadas: la diferencia de AP del blend contra HGB en validación es +0,013 con IC 95 % bootstrap pareado de −0,010 a +0,045 (incluye cero); dev tiene 30 positivos y validación 68, por lo que diferencias por debajo de ~0,01 AP no son fiables; el dev se usó para elegir la configuración y la validación se había consultado previamente; no es un test ciego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Por la arquitectura publicada (dimensión 192, 8 capas, secuencia 32), el encoder cabe holgadamente en cualquier GPU consumer; los cinco `.pkl` de HGB residen en RAM (repo de 0,1 GB).
- GPU recomendadas: no especificadas. El tamaño del encoder permite ejecutar en RTX 3060 o superior; no requiere A100/H100.
- Cabe en GPU consumer: sí, presumiblemente en cualquier GPU con ≥4 GB de VRAM (dato inferido, no publicado).
- Opciones de despliegue: scikit-learn (HGB) y PyTorch (JEPA). No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo tabular).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA + HGB blend (mangaba-ai) | Híbrido Transformer JEPA + HGB | No disponible (8 capas, d=192) | Ventanas de 32 transacciones | Propietaria `mangaba-proprietary` | Pesos públicos, código privado |
| HistGradientBoosting (scikit-learn) | Gradient boosting tabular | No aplica (baseline) | Sin contexto secuencial | BSD-3 | Público |
| TabNet (Google) | Red tabular con atención | Configurable | No secuencial | Apache 2.0 | Público |
| FT-Transformer (Yandex) | Transformer tabular | Configurable | Filas independientes | Apache 2.0 | Público |

No se dispone de resultados de benchmarks para TabNet ni FT-Transformer en este mismo protocolo ULB con ventanas de 32, por lo que la comparación numérica directa no está disponible.

## Limitaciones y advertencias

- Resultado obtenido en un único dataset público, con ventanas construidas artificialmente; no se ha probado en datos reales de clientes.
- La ventaja del blend sobre HGB es pequeña (+0,013 AP en validación) y no está confirmada estadísticamente (IC 95 % incluye cero).
- El dataset ULB no tiene ID de cliente, por lo que no se evalúan modelos de secuencia por cliente, que es el caso más relevante en producción.
- Protección contra sobreajuste limitada por el bajo número de positivos en dev (30) y validación (68).
- Las puntuaciones del blend por ranks no son probabilidades calibradas y dependen del lote de inferencia.
- **Código de inferencia, preprocesamiento y scripts de entrenamiento son privados**: los pesos no son ejecutables directamente sin acceso de los mantenedores.
- Licencia propietaria (`mangaba-proprietary`): uso comercial restringido; consultar el fichero LICENSE y solicitar acceso a Mangaba AI.
- El dataset ULB no se redistribuye: usar la fuente original `David-Egea/Creditcard-fraud-detection` con su licencia.
- Marcado como legado y sustituido por `jepa-sigreg-ulb`; no recomendado para nuevos desarrollos.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/jepa-fraude-ulb-weights
- Colección Decisão, risco e fraude: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Versión actual (sucesora): https://huggingface.co/mangaba-ai/jepa-sigreg-ulb
- Dataset ULB en Hugging Face: https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection
- Sitio del autor: https://mangaba.ia.br
- Listado de modelos de Mangaba AI: https://huggingface.co/mangaba-ai
