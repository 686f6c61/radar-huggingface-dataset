# classla/xlm-r-rogsent-ctx-si

## Resumen

xlm-r-rogsent-ctx-si es un modelo de regresión de sentimiento para diálogo en esloveno desarrollado por Ivan Porupski en el Institut Jožef Stefan (Liubliana). A diferencia de los clasificadores de sentimiento convencionales, este modelo no puntúa un enunciado aislado: recibe el turno objetivo junto con los turnos anteriores de la misma conversación y devuelve un escalar en el rango [0, 5] de la escala ordinal ParlaSent, donde los valores bajos indican sentimiento negativo, los altos positivo y la zona media neutral.

El modelo parte del backbone classla/xlm-r-parlasent (XLM-R-Large con preentrenamiento MLM sobre corpus parlamentario esloveno y ajuste fino previo en ParlaSent) y añade una cabeza de regresión lineal (1024 → 1) entrenada con pérdida MSE sobre el corpus ROG-Dialog v2. La innovación principal es el renderizado causal del contexto: solo se incorporan los turnos previos al objetivo, unidos mediante el separador de XLM-R y con el turno a puntuar marcado con un prefijo de hablante (`A: `, `B: `…). Esta restricción causal lo hace apto para agentes de diálogo en vivo y transcripción en streaming, donde los turnos futuros aún no existen.

Con 559,9 millones de parámetros y un formato de pesos safetensors de 2,3 GB, es un modelo compacto orientado a producción en entornos de bajos recursos. Su relevancia radica en cubrir una laguna concreta: el análisis de sentimiento en conversaciones habladas multirruncio en una lengua de recursos limitados como el esloveno, con un diseño que evita la fuga de información del futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-Large) con cabeza de regresión lineal |
| Parametros totales | 559.891.457 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra explícita; ventana de renderizado de 40 palabras de historial previo (W=40); límite del backbone XLM-R (512 tokens) |
| Tipos de cuantizacion | No especificados por el autor; al ser safetensors fp32/fp16 es convertible a GGUF/ONNX (no publicado) |
| Idiomas soportados | Esloveno (sl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa-Large (24 capas, dimensión oculta 1024, 16 cabezas de atención) sobre el que se añade una cabeza `Linear(1024 → 1)` que produce un escalar continuo en [0, 5]. El backbone classla/xlm-r-parlasent ya incorpora un preentrenamiento MLM sobre corpus parlamentario esloveno y un ajuste fino previo en ParlaSent, de modo que el modelo hereda una representación afinada al dominio político-institucional esloveno. El ajuste final se realiza con pérdida MSE sobre las anotaciones ordinales de 6 clases de ROG-Dialog v2.

El entrenamiento utiliza 10.558 enunciados de entrenamiento, 1.323 de desarrollo y 2.233 de test (14.114 en total). Cada objetivo se renderiza con su historial previo: un acumulador recorre hacia atrás los turnos de la misma sesión hasta alcanzar 40 palabras acumuladas, preservando turnos completos. La representación es estrictamente causal (solo turnos anteriores), y el turno objetivo se marca con un prefijo de hablante para que el modelo sepa qué puntuar. No se documenta uso de RLHF ni DPO; es un ajuste supervisado directo. La evaluación colapsa la escala ordinal de 6 clases a 3 (negativo, neutral, positivo) y reporta macro F1, una métrica robusta al fuerte desbalance hacia neutral del corpus.

## Capacidades

- Regresión de sentimiento ordinal en escala [0, 5] sobre enunciados de diálogo en esloveno.
- Puntuación de un turno condicionada a su historial conversacional previo (contexto causal multirruncio).
- Funcionamiento en modo "bare" (enunciado aislado sin contexto) para frases sueltas, aunque con rendimiento inferior.
- Apto para escenarios en vivo: no requiere turnos futuros, por lo que puede ejecutarse en streaming.
- Salida escalar continua que permite umbralizar a 3 clases (negativo/neutral/positivo) o a 6 clases ordinales.
- Capacidades multilingües: no; solo esloveno.
- Tool calling / function calling: no disponible (es un modelo de clasificación, no generativo).
- Razonamiento multi-paso o modo thinking: no disponible.
- Visión o audio: no; el modelo opera sobre texto (las transcripciones ASR se evalúan como entrada textual).

## Casos de uso

- Análisis de sentimiento en atención al cliente por voz: integrado tras un motor ASR, puntúa cada turno del cliente con su historial previo para detectar escalada de frustración en tiempo real, sin esperar al turno siguiente.
- Moderación de comunidades y foros eslovenos: clasificación de hilos de conversación multirruncio para señalar deriva tóxica o negativa, aprovechando el contexto causal para no penalizar respuestas aisladas fuera de tono.
- Análisis de debates parlamentarios y reuniones: el backbone está afinado en dominio parlamentario esloveno, por lo que es adecuado para medir la carga emocional de intervenciones en actas y transcripciones de sesiones.
- Asistentes de reuniones y notas automáticas: al operar en streaming sobre transcripción en vivo, puede etiquetar el tono de cada intervención a medida que se produce, alimentando resúmenes con indicadores de clima conversacional.
- Investigación en lingüística computacional del esloveno: permite estudiar la evolución del sentimiento a lo largo de diálogos y comparar el efecto del contexto frente al modelo hermano sin contexto (classla/xlm-r-rogsent-si).
- Monitorización de calidad en centros de llamadas: agregación de puntuaciones por sesión para detectar conversaciones con sentimiento medio negativo y priorizar su revisión humana.
- Enriquecimiento de datasets de diálogo: etiquetado automático de corpus conversacionales eslovenos con sentimiento por turno y contexto, para su uso en posteriores ajustes finos.

## Benchmarks y rendimiento

Datos declarados por el autor (checkpoint semilla 42; la columna media ± σ agrega 5 semillas). F1_3 es macro F1 tras colapsar la escala ordinal a 3 clases; ρ es la correlación de Spearman entre la predicción escalar y la etiqueta ordinal.

| Conjunto de evaluacion | n | F1_3 media ± σ (n=5) | F1_3 (s42) | ρ (s42) |
|---|---:|---:|---:|---:|
| ROG-gold-full (contexto) | 2233 | 0,578 ± 0,018 | 0,565 | 0,433 |
| ROG-gold-2s (contexto) | 434 | 0,652 ± 0,016 | 0,633 | 0,541 |
| ROG-asr-full (contexto, dev) | 2233 | 0,507 ± 0,017 | 0,496 | 0,358 |
| ParlaSent-test (sin contexto) | 366 | 0,467 ± 0,015 | 0,451 | 0,711 |
| ParlaSpeech-matched (contexto) | 295 | 0,544 ± 0,016 | 0,536 | 0,587 |

Advertencia del autor: la fila ParlaSpeech-matched usa etiquetas generadas por el propio classla/xlm-r-parlasent (campo `ParlaSent_logit`), por lo que mide la cercanía del ajuste fino a su modelo base, no generalización independiente. Además, el autor señala que el modelo solo aprovecha plenamente el contexto cuando el historial previo acumula unas 40 palabras; en el primer turno de una sesión el beneficio contextual es nulo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp32 (559,9 M de parámetros); alrededor de 1,1 GB en fp16 y 0,6 GB en int8. Cifras estimadas por tamaño de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 aportan throughput, pero no son necesarias.
- Cabe en GPU de consumo: sí, holgadamente, en cualquier GPU moderna de 4 GB o más; también en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (librería nativa), text-embeddings-inference (etiqueta `text-embeddings-inference` presente), endpoints compatibles (etiqueta `endpoints_compatible`), ONNX Runtime o llama.cpp previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles como cifras oficiales; por tamaño, la inferencia de un turno con 40 palabras de contexto debería situarse en el orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| classla/xlm-r-rogsent-ctx-si | 559,9 M | Historial previo causal (W=40) | Turno + turnos previos | CC BY-SA 4.0 | Hugging Face |
| classla/xlm-r-rogsent-si | Mismo backbone (~560 M) | Sin contexto | Enunciado aislado | CC BY-SA 4.0 | Hugging Face |
| classla/xlm-r-parlasent | Mismo backbone (~560 M) | Sin contexto | Frase aislada (dominio parlamentario) | No disponible en la información | Hugging Face |

El modelo hermano classla/xlm-r-rogsent-si comparte backbone y datos pero puntúa enunciados en aislamiento; la variante ctx-si añade la ventana causal de historial. classla/xlm-r-parlasent es el modelo base del que ambos derivan y sirve como referencia de dominio parlamentario. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para contrastar cifras directamente.

## Limitaciones y advertencias

- Solo esloveno: no generaliza a otras lenguas ni a variantes dialectales no representadas en ROG-Dialog v2.
- Sesgo de etiquetas: la distribución de ROG-Dialog v2 está fuertemente cargada hacia neutral y subrepresenta lo positivo, lo que puede sesgar las predicciones hacia la zona media de la escala.
- Rendimiento modesto en ASR: el F1_3 sobre transcripción automática (0,496) es notablemente inferior al de texto gold (0,565); los errores del ASR degradan la señal de sentimiento.
- Beneficio contextual condicionado: el contexto solo aporta cuando el historial previo acumula unas 40 palabras; en primeros turnos el modelo opera prácticamente como su hermano sin contexto.
- Riesgo de alucinación de etiqueta: al ser un regresor escalar, no genera texto, pero puede producir puntuaciones espurias en entradas fuera de dominio (texto no conversacional, otros idiomas).
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; revisar implicaciones si se integra en productos propietarios.
- Cifras de benchmarks no verificadas (`verified: false` en el model-index) y sujetas a deriva por no determinismo del entrenador (σ ≈ 0,018 en F1_3 entre semillas).
- La evaluación en ParlaSpeech-matched no es independiente (etiquetas generadas por el modelo base).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/classla/xlm-r-rogsent-ctx-si
- Modelo base: https://huggingface.co/classla/xlm-r-parlasent
- Modelo hermano sin contexto: https://huggingface.co/classla/xlm-r-rogsent-si
- Dataset ROG-Dialog v2 (CLARIN.SI): https://www.clarin.si/repository/xmlui/handle/11356/1948
- Dataset ROG-Dialog en Hugging Face: https://huggingface.co/datasets/classla/ROG-Dialog
- Dataset ParlaSent en Hugging Face: https://huggingface.co/datasets/classla/parlasent
- Dataset ParlaSpeech-SI en Hugging Face: https://huggingface.co/datasets/classla/parlaspeech-SI
- Paper de referencia (arXiv:2306.00419): https://arxiv.org/abs/2306.00419
