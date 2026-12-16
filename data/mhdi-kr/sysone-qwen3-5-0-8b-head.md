# mhdi-kr/sysone-qwen3.5-0.8b-head

## Resumen

SysOne Qwen3.5-0.8B Decision Head es una cabeza de decisión ligera (aproximadamente 2 MB) que se acopla de forma quirúrgica al backbone de texto de Qwen/Qwen3.5-0.8B, con el `lm_head` y los módulos de visión eliminados. El modelo lo publica el usuario mhdi-kr y se distribuye con licencia Apache 2.0. Su propósito es convertir un modelo de lenguaje pequeño en un clasificador calibrado capaz de resolver tres primitivas de decisión tipo "System-One" en una única pasada forward con prefijo compartido: selección discreta entre opciones no ordenadas (`choice`), evaluación de rúbricas ordenadas (`score`) y proposiciones binarias sí/no (`noul`).

La cabeza contiene 527.557 parámetros (0,07 % del total del modelo base), con `head_dim=64` y `dropout=0.3`, y se inicializa mediante una sonda lineal extraída de `lm_head["Yes"] - lm_head["No"]` más un MLP residual de interacción con inicialización a cero. Se destila a partir de las probabilidades suaves de Qwen4-35B-A3B sobre 150 ejemplos de allenai/ai2_arc (ARC-Challenge), seguido de una calibración post-hoc de temperatura con L-BFGS (`tau = 0.7924`).

Es relevante porque demuestra que una cabeza de decisión de menos de un megabyte puede mejorar de forma medible la calibración y la concordancia con un profesor de 35B en un modelo de 0,8B, manteniendo invariancia exacta al orden de las opciones (tasa de flip de 0,0 %, deriva de `6e-8`). El resultado es un componente reutilizable para enrutado, triaje y clasificación con incertidumbre cuantificada en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza de decisión (sonda lineal + MLP residual) sobre backbone transformer Qwen3_5TextModel congelado |
| Parámetros totales | 527.557 en la cabeza (0,07 % del modelo base); el backbone Qwen3.5-0.8B se mantiene congelado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone Qwen3.5-0.8B) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`head.safetensors`) + `decision_config.json` |

## Arquitectura y entrenamiento

La cabeza se construye sobre el backbone de texto de Qwen/Qwen3.5-0.8B (`Qwen3_5TextModel`), que permanece congelado durante toda la destilación, tras eliminar quirúrgicamente el `lm_head` y los módulos de visión. La cabeza en sí combina una sonda lineal inicializada a partir de la diferencia de logits `lm_head["Yes"] - lm_head["No"]` del modelo base con un MLP residual de interacción inicializado a cero, con `head_dim=64` y `dropout=0.3`. El resultado son 527.557 parámetros entrenables (0,07 % del total).

El entrenamiento consiste en destilación por divergencia KL más pérdida Brier y un anclaje L2 a la sonda zero-shot con peso 0,05, sobre 150 ejemplos de ARC-Challenge etiquetados de forma suave por Qwen4-35B-A3B. Se usa early stopping sobre 30 ejemplos de validación, con mejor época en la 3. Posteriormente se aplica una calibración post-hoc de temperatura mediante L-BFGS que fija `tau = 0.7924`. La innovación técnica principal es el diseño de prefijo compartido: las tres primitivas (`choice`, `score`, `noul`) se resuelven en una sola pasada forward, lo que garantiza invariancia exacta al orden de las opciones (tasa de flip de 0,0 % y deriva de `6e-8`).

## Capacidades

- Clasificación discreta entre opciones no ordenadas (`choice`) con softmax calibrado.
- Evaluación de rúbricas ordenadas (`score`) que devuelve puntuación esperada, leyenda y distribución.
- Proposiciones binarias sí/no (`noul`) con probabilidad calibrada en el intervalo [0, 1].
- Resolución de las tres primitivas en una única pasada forward con prefijo compartido.
- Invariancia exacta al orden de presentación de las opciones.
- Calibración de incertidumbre (ECE, Brier) mejorada respecto al backbone sin destilar.
- Soporte de múltiples preguntas simultáneas sobre un mismo estado o mensaje de entrada (`decide_questions`).
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio: el `lm_head` y los módulos de visión fueron eliminados.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el mensaje del cliente como estado y responde en una sola llamada a preguntas de tipo `choice` (equipo responsable), `noul` (si requiere escalado inmediato) y `score` (severidad en una rúbrica de cuatro niveles), tal como muestra el ejemplo de la model card.
- Enrutado de consultas en un sistema multiagente: la cabeza decide a qué agente o herramienta corresponde cada entrada mediante `choice` con opciones no ordenadas, aprovechando la invariancia al orden para que el resultado no dependa del orden en que se enumeren los candidatos.
- Moderación de contenido con umbral calibrado: las preguntas `noul` devuelven probabilidades calibradas en [0, 1], lo que permite fijar umbrales de decisión con una ECE de 0,1896 en lugar de depender de logits sin calibrar.
- Evaluación automática de rúbricas: la primitiva `score` devuelve la puntuación esperada y la distribución completa sobre la rúbrica, útil para valorar respuestas de modelos o ítems de calidad con incertidumbre explícita.
- Clasificación en dispositivos con recursos limitados: al añadir solo 527.557 parámetros sobre un backbone de 0,8B, el conjunto cabe en GPU de consumo y permite inferencia local de clasificación sin servir un modelo generativo completo.
- Filtrado previo en pipelines de razonamiento: usar la cabeza como primera etapa para descartar o priorizar consultas antes de invocar un modelo mayor, reduciendo coste computacional en las entradas que se resuelven con una decisión binaria o de rúbrica.
- Investigación en destilación y calibración: el repositorio incluye `eval_report.md` con el informe completo de las siete etapas de cirugía, destilación, calibración y evaluación, lo que lo convierte en una referencia reproducible para experimentos de cabezas de decisión.

## Benchmarks y rendimiento

Evaluación sobre 50 preguntas de test reservadas de ARC-Challenge:

| Modelo | Precisión en test | Concordancia con el profesor | KL al profesor (↓) | ECE (↓) | Brier (↓) | Tasa de flip por orden |
|---|---|---|---|---|---|---|
| Profesor (Qwen4-35B-A3B zero-shot) | 82,0 % | 100,0 % | 0,0000 | — | — | 0,0 % |
| Qwen/Qwen3.5-0.8B (cirugía zero-shot) | 54,0 % | 46,0 % | 0,9223 | 0,3107 | 0,7118 | 0,0 % |
| SysOne Qwen3.5-0.8B (destilado + calibrado) | 54,0 % | 60,0 % (+14 %) | 0,7197 (-22 %) | 0,1896 (-39 %) | 0,6138 (-14 %) | 0,0 % (deriva `6e-8`) |

La precisión en test no cambia respecto a la cirugía zero-shot (54,0 % en ambos casos), pero la destilación y la calibración mejoran la concordancia con el profesor en 14 puntos, reducen la KL un 22 %, la ECE un 39 % y el Brier un 14 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone Qwen3.5-0.8B con la cabeza de 2 MB es de tamaño reducido y debería caber en GPU de consumo, pero no se proporcionan cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabeza en consumer GPU: el tamaño del artefacto (0,0 GB en el repo, aproximadamente 2 MB según la model card) sugiere que sí cabe, aunque no se especifican modelos concretos.
- Opciones de despliegue: la model card muestra el uso mediante `transformers.AutoTokenizer` y la clase `SysOneForDecision` del paquete `sysone` (`from_pretrained_qwen` y `decide_questions`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ARC-Challenge (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SysOne Qwen3.5-0.8B Decision Head | 527.557 en la cabeza + backbone 0,8B congelado | No disponible | 54,0 % precisión, ECE 0,1896 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (cirugía zero-shot) | Backbone 0,8B | No disponible | 54,0 % precisión, ECE 0,3107 | No disponible en la información | Hugging Face |
| Qwen4-35B-A3B (profesor) | 35B (MoE) | No disponible | 82,0 % precisión | No disponible en la información | No disponible |

La comparativa se limita a los tres modelos presentes en la evaluación de la model card; no se dispone de datos de otras alternativas de cabeza de decisión o clasificadores calibrados de tamaño comparable.

## Limitaciones y advertencias

- La precisión en test (54,0 % sobre 50 preguntas de ARC-Challenge) es baja en términos absolutos y no mejora respecto al backbone sin destilar; la ganancia se concentra en calibración y concordancia con el profesor.
- La evaluación se realiza sobre solo 50 preguntas de test, una muestra pequeña que limita la significación estadística de las métricas.
- El modelo no genera texto: al eliminar el `lm_head`, no puede usarse para generación, tool calling ni razonamiento multi-paso.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de ARC-Challenge.
- La cabeza se entrenó con 150 ejemplos de ARC-Challenge etiquetados por Qwen4-35B-A3B; su generalización a otros dominios de clasificación no está verificada en la información disponible.
- El uso requiere el paquete `sysone` y la clase `SysOneForDecision`, cuyo mantenimiento y disponibilidad no se detallan.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- El repositorio figura con 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhdi-kr/sysone-qwen3.5-0.8b-head
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/ai2_arc
- Informe de evaluación completo: `eval_report.md` dentro del repositorio del modelo (https://huggingface.co/mhdi-kr/sysone-qwen3.5-0.8b-head/blob/main/eval_report.md)
