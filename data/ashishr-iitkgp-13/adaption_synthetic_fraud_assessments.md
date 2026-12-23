# ashishr-iitkgp-13/adaption_synthetic_fraud_assessments

## Resumen

`ashishr-iitkgp-13/adaption_synthetic_fraud_assessments` es un adaptador LoRA entrenado mediante SFT sobre el modelo base `google/gemma-3-4b-pt`, desarrollado por el usuario ashishr-iitkgp-13 con la plataforma AutoScientist de Adaption Labs. Su propósito es especializar un modelo de 4.000 millones de parámetros en la evaluación de casos sintéticos de fraude financiero, cubriendo categorías como card testing, account takeover, anomalías de velocidad, de comercio, de dispositivo y de geolocalización, así como casos límite legítimos y señales mixtas ambiguas.

El adaptador se publica como pesos PEFT en formato safetensors (0,5 GB de repositorio), con rango LoRA 64, alpha 128 y dropout 0,05, aplicado sobre los módulos de proyección q, k, v, o, gate, up y down. Se entrenó en precisión mixta BF16 con pesos maestros FP32, sin cuantización, durante 4 épocas con tasa de aprendizaje 5e-5 y scheduler coseno. El modelo está orientado a inglés y se distribuye bajo licencia "other" heredada de Gemma 3.

Su relevancia radica en que ilustra un flujo completo de especialización vertical con AutoScientist: curación de datos, reequilibrado de clases (de un sesgo inicial 84,6 % High / 8,6 % Medium / 1,0 % Low a un conjunto curado de 1.939 filas), expansión de diversidad con 9.034 filas generales para mitigar el olvido catastrófico y evaluación con win rate del 72 % frente al modelo base en el dominio y del 62 % en generalización amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 64 sobre 7 módulos de proyección (tamaño exacto del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; el modelo base admite las cuantizaciones estándar de Gemma 3 (no detalladas) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (heredada de Gemma 3; consultar términos de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base `google/gemma-3-4b-pt` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con SFT en precisión mixta BF16, manteniendo los pesos entrenables LoRA como maestros FP32 y guardando el adaptador directamente en FP32. Los hiperparámetros registrados incluyen LoRA r=64, alpha=128, dropout=0,05, 4 épocas, batch size máximo, learning rate 5e-5, warmup ratio 0,08, weight decay 0,02, max grad norm 1, scheduler coseno con 0,5 ciclos, min lr ratio 0,1, 5 evaluaciones intermedias y `train_on_inputs=false`. Los módulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`.

Los datos de entrenamiento finales suman 10.973 filas: 1.939 filas curadas del dominio de fraude (nueve categorías: card testing, account takeover, anomalías de velocidad, de comercio, de dispositivo, de viaje imposible/geolocalización, bust-out/liquidación, casos límite legítimos y casos mixtos ambiguos) más 9.034 filas generales añadidas durante el SFT para evitar olvido catastrófico, con expansión de dominio fijada a 0 para preservar el equilibrio de clases. La distribución declarada de las 10.581 filas adaptadas es how-to 16 %, science 12 %, code 10 %, career-workplace 8 %, governance 8 %, personal-finance 5 %, math 5 %, medical 5 %, games 4 %, travel 4 %, product-advice 4 %, parenting-family 4 %, academic-education 4 %, culture 4 %, corporate-business 3 %, language 1 %, legal 1 % y el resto por debajo del 1 %. Durante la curación se recuperaron 22 filas de meta-evaluación corruptas (etapas "Step 1 — Compare" y "Step 2 — Fuse") y se corrigió el sesgo inicial de clases generando casos límite Low/Medium adicionales.

## Capacidades

- Generación de texto en inglés con formato de instrucción (`### Instruction:` / `### Response:`), ya que el modelo base no tiene chat template.
- Evaluación y clasificación de escenarios sintéticos de fraude financiero en nueve categorías definidas.
- Razonamiento de apoyo a analistas: comparación de señales, fusión de evidencia y casos mixtos ambiguos.
- Capacidad de generalización fuera de dominio, con win rate del 62 % frente al modelo base en un conjunto general.
- Hereda las capacidades del modelo base Gemma 3 4B (razonamiento, código, matemáticas, multilingüismo parcial), aunque el ajuste se orienta a inglés y al dominio de fraude.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el formato de instrucción permite encadenar turnos, pero no se declara soporte de agentes.
- Capacidades multimodales: no disponibles en este adaptador (etiquetado como `gemma3_text`).

## Casos de uso

- Triage asistido de alertas de fraude: el adaptador puede recibir una descripción textual de una transacción y su contexto (dispositivo, comercio, geolocalización, velocidad) y emitir una evaluación razonada para que un analista humano priorice la revisión, aprovechando el entrenamiento específico en las nueve categorías de fraude.
- Formación de analistas junior: sirve como generador de explicaciones y casos de estudio sobre patrones como card testing o account takeover, con la ventaja de que el modelo fue entrenado sobre casos sintéticos etiquetados y equilibrados.
- Clasificación de casos límite legítimos: ayuda a distinguir falsos positivos (viajes legítimos, compras inusuales pero válidas) de fraude real, un escenario donde el modelo base rinde peor según la evaluación de win rate.
- Análisis de anomalías de velocidad y de comercio: el adaptador puede resumir secuencias de transacciones y señalar inconsistencias de frecuencia o de categoría de comercio para revisión posterior.
- Evaluación de señales mixtas ambiguas: en escenarios donde coexisten indicadores de fraude y de legitimidad, el modelo produce una evaluación estructurada que documenta la evidencia a favor y en contra.
- Prototipado en hackathons y demos educativas: con 0,5 GB de adaptador y un modelo base de 4B, es viable desplegar una demo interactiva (el autor enlaza una demo en Adaption Labs) sin infraestructura de GPU de gama alta.
- Generación de informes de evaluación de fraude: a partir de un caso, el modelo puede redactar un resumen en inglés con la categoría detectada y la justificación, útil como borrador para documentación interna.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| `synthetic_fraud_assessments` (in-domain), win rate vs. modelo base | 72 % (adaptado) vs. 28 % (base), +44 puntos porcentuales |
| `general` (generalización amplia), win rate vs. modelo base | 62 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son los win rates frente al modelo base en evaluaciones propias del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en BF16 requiere aproximadamente 8-10 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB. El adaptador LoRA añade una sobrecarga mínima (0,5 GB en disco en FP32) y puede fusionarse con el modelo base mediante `merge_and_unload()` para eliminar el coste en inferencia.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para BF16 (RTX 3070/4060 Ti en adelante, A10, L4); para cuantización 4 bits basta con 4-6 GB (RTX 3060, RTX 4060). En entornos de servidor, A100, H100 o L40S ofrecen margen sobrado.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en BF16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. El flujo oficial usa `PeftModel.from_pretrained(...).merge_and_unload()`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ashishr-iitkgp-13/adaption_synthetic_fraud_assessments` | 4B base + LoRA r=64 | No disponible | Win rate 72 % in-domain y 62 % general vs. base | other (Gemma 3) | Hugging Face (40 descargas, 0 likes) |
| `google/gemma-3-4b-pt` (modelo base) | 4B | No disponible en esta ficha | Win rate 28 % in-domain frente al adaptador | Gemma 3 (other) | Hugging Face, ampliamente disponible |
| Adaptadores LoRA de dominio similares en AutoScientist | Variable | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada. La comparación más directa y documentada es frente al modelo base, donde el adaptador mejora el win rate en 44 puntos porcentuales en el dominio de fraude y en 34 puntos en generalización.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre escenarios sintéticos de fraude financiero; el rendimiento sobre datos reales de producción no está validado y puede degradarse.
- Uso previsto como asistente de apoyo a la decisión para analistas humanos, no para bloqueo autónomo de transacciones sin revisión humana en el bucle.
- Idioma limitado al inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Licencia "other" heredada de Gemma 3: es necesario revisar los términos de uso de Google antes de cualquier despliegue comercial.
- Riesgo de alucinación inherente a un modelo de 4B: las evaluaciones de fraude deben tratarse como sugerencias, no como dictámenes.
- El adaptador se entrenó con formato de instrucción en texto plano (`### Instruction:` / `### Response:`) porque el modelo base no tiene chat template; usar plantillas de chat puede degradar la calidad de las respuestas.
- El conjunto de datos original presentaba un sesgo de clases severo (84,6 % High) que se corrigió mediante generación sintética; el equilibrio final depende de la calidad de esos casos generados.
- Evaluación basada en win rates generados por el propio pipeline de AutoScientist, sin benchmarks estándar independientes ni comparación con modelos de fraude especializados.
- El repositorio tiene 40 descargas y 0 likes: es un artefacto de experimento o hackathon, sin evidencia de uso en producción ni mantenimiento continuado.
- La fecha de creación registrada (diciembre de 2026) es posterior a la fecha actual; conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ashishr-iitkgp-13/adaption_synthetic_fraud_assessments
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Adaption Labs: https://adaptionlabs.ai
- Demo interactiva: https://my-app-fjfued.adaptionlabs.app
