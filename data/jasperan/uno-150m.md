# jasperan/uno-150m

## Resumen

uno-150m es un modelo ligero de clasificación probabilística desarrollado por jasperan (proyecto independiente) que implementa un "typed-decision" o "System One": dado un estado textual y un conjunto de preguntas tipadas con opciones proporcionadas por el llamante, devuelve una probabilidad calibrada para cada opción en un único forward pass. No genera texto en ningún caso; su función es actuar como compuerta probabilística rápida dentro de bucles de agentes.

El modelo parte del backbone `jhu-clsp/mmBERT-small` (licencia MIT), afinado completamente, al que se añade una cabeza de decisión con marcadores de opción entrenada desde cero. Cuenta con 140.643.073 parámetros totales y un límite de contexto de 512 tokens. Soporta tres tipos de pregunta: `noul` (probabilidad binaria de sí), `choice` (distribución sobre opciones) y `score` (distribución ordinal con nivel esperado).

Es relevante porque cubre decisiones operativas de agentes (memoria: store/update/forget/retrieve/ignore; control: continue/observe/escalate/stop; enrutado y triaje de flujos) en inglés y español, con calibración medida (ECE 0.033 en test interno) y latencias muy bajas (unos 21 ms por decisión en GPU A10), lo que lo hace apto para producción en bucles de agente donde la latencia importa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone mmBERT-small) + cabeza de decisión con marcadores de opción entrenada desde cero |
| Parámetros totales | 140.643.073 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | fp16 (export ONNX incluido); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés y español |
| Licencia | Apache-2.0 (backbone mmBERT-small con licencia MIT) |
| Formato de pesos | safetensors, ONNX (fp16), PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer encoder basado en `jhu-clsp/mmBERT-small` completamente afinado, al que se le añade una cabeza de decisión específica que incorpora marcadores de opción en la entrada. La cabeza produce, en un solo forward pass, una distribución de probabilidad sobre las opciones suministradas por el llamante, para cada pregunta tipada. El límite de contexto es de 512 tokens.

El entrenamiento se realizó sobre el split de train del dataset `jasperan/uno-decisions` (101.957 decisiones, incluyendo el enriquecimiento v2), con entropía cruzada suave contra distribuciones de probabilidad gold (5 épocas, early stopping, mejor época 2). Posteriormente se aplicó un ajuste fino estilo RLCD con funciones de scoring propias (Brier, log score y ranked probability score), anclado por KL al checkpoint SFT (1 época, seleccionada en validación). Se aplicó temperature scaling por tipo de pregunta ajustado únicamente en el split de calibración, y el orden de las opciones se aleatorizó durante el entrenamiento para evitar sesgos posicionales.

## Capacidades

- Clasificación probabilística tipada: devuelve probabilidad calibrada por opción en un único forward pass, sin generación de texto.
- Preguntas binarias (`noul`): probabilidad P(sí).
- Preguntas de elección (`choice`): distribución sobre las opciones proporcionadas.
- Preguntas de scoring (`score`): distribución ordinal más nivel esperado.
- Decisiones de memoria de agente: store, update, forget, retrieve, ignore.
- Control de agente: continue, observe, escalate, stop, needs-review, riesgo y urgencia.
- Enrutado y triaje de flujos de trabajo.
- Multilingüe en inglés y español, con ejemplos de code-switching EN/ES en entrenamiento.
- Robustez ante permutación de opciones (91,8 % de acuerdo en argmax sobre 800 filas de validación) y ante inyección de prompt en pruebas puntuales.
- Export ONNX fp16 con paridad máxima de diferencia de probabilidad de 0,0003.

## Casos de uso

- Gestión de memoria de agentes conversacionales: decidir si una información debe almacenarse, actualizarse, olvidarse o ignorarse en memoria a largo plazo, usando preguntas `choice` y `noul` con opciones definidas por el desarrollador.
- Enrutado de intenciones y herramientas: clasificar la intención del usuario o seleccionar la herramienta adecuada en un pipeline de agente, aprovechando la distribución calibrada sobre opciones para umbralizar con confianza.
- Triaje de flujos de trabajo: puntuar urgencia o riesgo de una incidencia con preguntas `score` y derivar a revisión humana cuando la probabilidad de escalado supere un umbral.
- Control de bucle de agente: decidir entre continuar, observar, escalar o detener en cada iteración, con latencia de milisegundos que permite integrarlo en cada paso del bucle.
- Compuerta previa a acciones irreversibles: usar la probabilidad calibrada como filtro rápido antes de ejecutar acciones costosas, con revisión humana obligatoria en los casos de baja confianza.
- Atención al cliente automatizada en español e inglés: clasificar peticiones y decidir la acción de memoria o el nivel de escalado en conversaciones multi-turno, con la ventaja de cubrir ambos idiomas en un mismo modelo.
- Moderación de decisiones en sistemas multiagente: clasificar estados y decidir si un agente debe intervenir, observar o escalar, con bajo coste computacional por decisión.

## Benchmarks y rendimiento

| Evaluación | n | Accuracy | Brier | ECE |
|---|---:|---:|---:|---:|
| uno-decisions test | 6.976 | 0,754 | 0,333 | 0,033 |
| uno-decisions validation | 6.218 | 0,768 | 0,309 | 0,045 |
| LocalLLaMA typed-decisions test (externo, nunca entrenado) | 2.000 | 0,759 | 0,341 | 0,060 |

Desglose del test por idioma: inglés 0,764 (n=4.630), español 0,733 (n=2.346). Por tipo de pregunta: `choice` 0,767, `noul` 0,796, `score` 0,700. La v1 del modelo obtuvo 0,712 en test y 0,744 en externo; el enriquecimiento de datos v2 y la pasada RLCD explican la mejora. La variante solo SFT de v2 obtuvo 0,740 en test y 0,735 en externo, de modo que RLCD mejoró en ambas evaluaciones.

Fuentes de test más débiles: supply-chain 0,40, healthcare claims 0,49, procedural 0,57, SOC disposition 0,56.

Latencia (estado corto, GPU A10): aproximadamente 21 ms por decisión individual y 2,7 ms en lote de 32. En CPU (8 hilos, máquina con carga moderada): aproximadamente 26 ms por decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140,6 M de parámetros; en fp32 ocupa aproximadamente 0,56 GB y en fp16 unos 0,28 GB, más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; se han medido latencias en una A10. Funciona también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior), e incluso en CPU con latencias de decenas de milisegundos.
- Opciones de despliegue: PyTorch con `transformers` y `safetensors` (scripts `uno_model.py` e `inference.py` autocontenidos), y export ONNX fp16 (`model_fp16.onnx`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 21 ms por decisión en GPU A10 y 2,7 ms en lote de 32; aproximadamente 26 ms por decisión en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy typed-decisions | Idiomas | Licencia |
|---|---:|---:|---:|---|---|
| uno-150m | 140,6 M | 512 | 0,759 (externo) | EN, ES | Apache-2.0 |
| Laya (especialista 421M de TypeSafe/Convai) | 421 M | No disponible | 0,766 (según su model card) | No disponible | No disponible |
| Alternativas adicionales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con Laya procede de la propia model card del autor: Laya publica 0,766 de accuracy en los flujos typed-decisions, frente a 0,759 de uno-150m con aproximadamente un tercio de los parámetros, y además uno-150m cubre español y decisiones de memoria de agente. El autor advierte que Laya no se ejecutó localmente y que las definiciones de métrica pueden diferir ligeramente. uno-150m se entrenó con el split de train de typed-decisions (6.000 filas); su split de test nunca se usó en entrenamiento.

## Limitaciones y advertencias

- Entrenado mayoritariamente con estados sintéticos o estructurados; se espera degradación con prosa real desordenada, documentos largos (límite de 512 tokens) y dominios fuera de operaciones de agente, enrutado de intención/herramientas y los flujos de entrenamiento.
- Rendimiento débil en algunas fuentes de test: supply-chain 0,40, healthcare claims 0,49, procedural 0,57, SOC disposition 0,56; algunas etiquetas de los harness son resultados solo débilmente predecibles a partir de los campos visibles, por diseño.
- La calibración es buena en distribución (ECE 0,033 en test) pero peor en externo (0,060); se recomienda reajustar las temperaturas con decisiones etiquetadas propias antes de usar las probabilidades como compuerta de acciones irreversibles.
- El español es más fuerte en decisiones de memoria e intención; el español de estilo harness con valores de campo en inglés también está representado en el entrenamiento.
- No es un chatbot general, ni un guardrail de seguridad, ni un sustituto de la revisión humana en acciones irreversibles.
- Licencia Apache-2.0 para el modelo; el backbone mmBERT-small es MIT. Las licencias de los datos de entrenamiento son por fuente según la dataset card.
- Riesgo de alucinación no aplica en el sentido generativo (no genera texto), pero las probabilidades pueden ser erróneas en dominios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/uno-150m
- Dataset de entrenamiento: https://huggingface.co/datasets/jasperan/uno-decisions
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
