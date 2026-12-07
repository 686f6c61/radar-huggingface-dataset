# akashmaurya1221/rapport-v3-decision

## Resumen

RAPPORT v3 es un modelo de decisión no autoregresivo de 49,6 millones de parámetros desarrollado por el usuario akashmaurya1221 y publicado en Hugging Face bajo licencia CC-BY-SA-4.0. A diferencia de los modelos generativos, no produce texto: recibe un estado (pasaje, afirmación, conversación o documento) junto con un conjunto de opciones candidatas y devuelve, en un único paso hacia delante, probabilidades listwise, puntuaciones por opción, indicadores binarios de riesgo, una confianza calibrada y una decisión explícita de abstención.

El modelo está entrenado íntegramente desde cero, sin pesos preentrenados ni profesor externo, sobre 1.000 millones de tokens de texto en inglés, y posteriormente ajustado con 158.713 filas etiquetadas de decisión. La arquitectura es un transformer de 12 capas con dimensión 512, 8 cabezas, SwiGLU de 1408, RoPE, QK-norm y atención de opciones aislada por bloques, con una ventana de contexto de 2048 tokens. Incluye seis cabezas de tarea: probabilidad, abstención, preferencia, elección, puntuación y riesgo (8 categorías).

Su relevancia radica en el enfoque: separa la toma de decisiones estructurada de la generación de lenguaje, con calibración explícita (ECE entre 0,009 y 0,020 tras calibración) y una política de fiabilidad por cabeza incluida en el repositorio. Es un modelo pequeño, desplegable en CPU, orientado a la clasificación y selección entre opciones con control de abstención, no a la conversación ni a la generación libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer no autoregresivo, 12 capas, d=512, 8 cabezas, SwiGLU 1408, RoPE, QK-norm, atención de opciones aislada por bloques, fusión listwise con inicialización a cero |
| Parámetros totales | 49.637.382 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (las seis cabezas) |
| Tipos de cuantización | No disponible (pesos publicados en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (fp32, 189 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 12 capas con dimensión oculta 512 y 8 cabezas de atención, equipado con SwiGLU de dimensión 1408, embeddings rotatorios (RoPE) y normalización sobre query y key (QK-norm). La innovación principal es la atención de opciones aislada por bloques, que impide que las representaciones de opciones candidatas se contaminen entre sí, combinada con una fusión listwise inicializada a cero que agrega las señales por opción en una distribución de probabilidad conjunta. El tokenizador es un BPE a nivel de byte de 16.384 tokens entrenado desde cero sobre el corpus. El modelo incorpora seis cabezas: probabilidad, abstención, preferencia, elección, puntuación y riesgo (8 categorías).

El preentrenamiento se realizó con modelado de lenguaje enmascarado (MLM) sobre 1.000.000.785 tokens (9.561 pasos), a partir de 872.650 documentos distribuidos en 21 shards inmutables, alcanzando una pérdida de validación de 1,9760 (desde 2,1129), todavía en mejora al agotar el presupuesto. El ajuste fino usó 158.713 filas durante un máximo de 3 épocas, con un 10,00% de filas sintéticas verificadas programáticamente (15.871) y 0% en el preentrenamiento. No se empleó RLHF; la cabeza de preferencia se supervisa con pares elegidos/rechazados humanos. Todo el entrenamiento se ejecutó en la capa gratuita de Kaggle con 2× NVIDIA T4 (16 GB cada una) en DDP. La calibración se ajustó en un split `calib` separado, sin tocar el conjunto de test.

## Capacidades

- Clasificación de decisión listwise: devuelve probabilidades sobre un conjunto de opciones candidatas en un solo paso hacia delante.
- Puntuación por opción: asigna una puntuación individual a cada alternativa presentada.
- Abstención explícita: emite una decisión de abstención calibrada para indicar cuándo no debe decidirse automáticamente.
- Indicadores binarios de riesgo en 8 categorías (cabeza experimental, sin calibración).
- Cabeza de preferencia: selecciona entre pares elegidos/rechazados (estado de solo revisión).
- Cabeza de elección: selección entre 4 opciones (experimental).
- Cabeza de puntuación: comparación por pares entre opciones (experimental).
- Confianza calibrada por cabeza (ECE de 0,009 a 0,020 tras calibración).
- No genera texto: no soporta tool calling, function calling, agentes ni razonamiento multi-paso generativo.
- Soporte multilingüe: únicamente inglés.

## Casos de uso

- Verificación de afirmaciones: dado un pasaje de evidencia y una afirmación, el modelo devuelve la probabilidad de que la afirmación esté respaldada o contradicha, usando la cabeza de probabilidad (0,834 de accuracy en test). Adecuado para pipelines de fact-checking con revisión humana.
- Triaje con abstención: en flujos donde una decisión automática errónea es costosa, la cabeza de abstención (0,754 de accuracy) permite derivar a revisión humana los casos de baja confianza. Con un presupuesto de error selectivo ≤5%, responde automáticamente el 38,2% de las llamadas de abstención.
- Selección entre opciones en encuestas o anotación: la cabeza de elección elige entre 4 alternativas (0,335 frente a 0,25 de azar), útil como señal auxiliar en anotación asistida, no como decisor autónomo.
- Comparación de pares para ranking: la cabeza de preferencia (0,642 de accuracy) puede ordenar pares de respuestas o ítems en tareas de anotación, con cobertura automática muy baja (0,2%) y solo en modo revisión.
- Detección de riesgo por categorías: la cabeza de riesgo (AUROC macro 0,761) puede señalizar categorías de riesgo en documentos, siempre como indicador exploratorio y nunca como puerta de seguridad.
- Despliegue en CPU o hardware modesto: al ser un modelo de 49,6 M de parámetros en fp32 (189 MB), cabe en cualquier equipo y permite inferencia local de baja latencia para clasificación de decisiones en lotes.
- Filtrado previo en pipelines de datos: usar las cabezas de probabilidad y abstención para descartar o marcar filas ambiguas antes de un proceso más costoso.

## Benchmarks y rendimiento

Resultados sobre test retenido de 14.363 filas, con intervalos de confianza al 95% por bootstrap de 2.000 remuestreos a nivel de fila. La calibración se ajustó en un split separado.

| Cabeza | n | Métrica | Puntuación | IC 95% | Azar |
|---|---:|---|---:|---:|---:|
| probability | 2.599 | accuracy | 0,834 | 0,820–0,848 | 0,50 |
| abstention | 3.326 | accuracy | 0,754 | 0,739–0,768 | 0,50 |
| preference | 1.804 | accuracy | 0,642 | 0,622–0,665 | 0,50 |
| choice | 3.028 | accuracy | 0,335 | 0,318–0,351 | 0,25 |
| scoring | 2.720 slots | pairwise | 0,562 | 0,536–0,589 | 0,50 |
| risk | 2.246 filas | AUROC macro | 0,761 | 0,745–0,776 | 0,50 |

Métricas secundarias: ECE tras calibración de 0,020 / 0,015 / 0,012 / 0,009 (probability / abstention / preference / choice); macro-F1 de riesgo 0,162; MAE normalizado de scoring −0,012 (peor que predecir la media). Con presupuesto de error selectivo ≤5%, los umbrales publicados responden automáticamente el 34,5% de las llamadas de probabilidad, el 38,2% de abstención, el 0,2% de preferencia y el 0% de elección.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (189 MB de pesos más activaciones para contexto de 2048 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB; el entrenamiento se realizó con 2× NVIDIA T4 de 16 GB en DDP.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el modelo no se carga con `transformers.AutoModel`; requiere el código de inferencia del repositorio GitHub del autor (`Predictor.from_bundle`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos de decisión de la misma categoría en la información proporcionada. Como referencia de tamaño, un encoder tipo BERT-base tiene 110 M de parámetros y una ventana de 512 tokens, mientras que RAPPORT v3 tiene 49,6 M y 2048 tokens; sin embargo, no se han publicado resultados comparativos directos con alternativas como DeBERTa-v3-small, MiniLM o clasificadores de NLI estándar.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---:|---:|---|---|
| RAPPORT v3 | 49,6 M | 2048 | Decisión listwise con abstención | CC-BY-SA-4.0 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, incluido el castellano.
- No genera texto: no sirve para conversación, resumen, código ni razonamiento generativo.
- Cabeza de elección experimental: 0,335 frente a 0,25 de azar, con 0% de cobertura automática a error selectivo ≤5%.
- Cabeza de puntuación experimental: MAE normalizado negativo (−0,012), peor que predecir la media.
- Cabeza de riesgo no calibrada y con macro-F1 de 0,162: nunca debe usarse como puerta de seguridad. Un resultado de riesgo silencioso no es evidencia de seguridad.
- Cabeza de preferencia en modo solo revisión: 0,642 de accuracy y 0,2% de cobertura automática.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a decisiones erróneas con confianza alta; la calibración mitiga pero no elimina este riesgo.
- Contexto limitado a 2048 tokens: documentos o conversaciones más largos requieren truncado o segmentación.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartir-al-igual; las obras derivadas deben distribuirse bajo la misma licencia.
- Dependencia de código externo: los pesos no son cargables con `transformers` estándar; requiere el repositorio GitHub del autor, lo que añade un riesgo de mantenimiento.
- Corpus de entrenamiento no distribuido: solo se conservan nombres y licencias para atribución, lo que limita la reproducibilidad completa.
- Entrenamiento en hardware modesto (2× T4): el presupuesto de 1B de tokens se agotó con la pérdida aún en descenso, lo que sugiere margen de mejora no explotado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashmaurya1221/rapport-v3-decision
- Repositorio de código de inferencia: https://github.com/akashmaurya99/rapport-decision
- Dataset de atribución citado: `copenlu/fever_gold_evidence` (CC-BY-SA-3.0)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
