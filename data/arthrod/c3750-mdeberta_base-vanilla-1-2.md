# arthrod/c3750-mdeberta_base-vanilla-1-2

## Resumen

c3750-mdeberta_base-vanilla-1-2 es un modelo de extraccion de entidades nombradas (NER) del tipo GLiNER, construido sobre el encoder `microsoft/mdeberta-v3-base`. Lo desarrolla el usuario arthrod y esta disenado especificamente para deteccion de informacion personal identificable (PII) en portugues de Brasil e ingles. La libreria de referencia es GLiNER, que permite reconocimiento de entidades zero-shot mediante etiquetas definidas en tiempo de inferencia, sin necesidad de reentrenar el modelo para cada esquema de entidades.

Se trata de un experimento temprano de agosto de 2025, conservado unicamente porque dispone de DOI (10.57967/hf/8513). El propio autor lo marca como obsoleto ("superseded") y recomienda modelos posteriores de su suite para deteccion de PII en portugues. El entrenamiento se detuvo en el paso 3.750 de los 15.000 previstos y los pesos publicados en la raiz del repositorio son en realidad una copia del checkpoint-1250, no del checkpoint-3750 que sugiere el nombre.

La relevancia de esta ficha es documental: registra un intento fallido de fine-tuning cuyo unico metrique registrado (eval loss) empeoro tras el entrenamiento, pasando de 4.409 en el paso 0 a valores entre 19.600 y 21.800 en los checkpoints guardados. No se calculo nunca F1 ni ninguna otra metrica de tarea. El repositorio ocupa 53,2 GB por acumular 15 checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER span-level (span_mode markerV0) sobre encoder transformer mDeBERTa-v3-base |
| Parametros totales | no disponible (el encoder base mDeBERTa-v3-base ronda los 278M, pero el total GLiNER no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe exportacion ONNX en `onnx/model.onnx`, opset 19) |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`) y ONNX (`onnx/model.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GLiNER: un encoder transformer (mDeBERTa-v3-base) que procesa conjuntamente el texto y las etiquetas de entidad, y una cabeza de clasificacion a nivel de span que puntua candidatos. El modo de span es `markerV0`, denominado "vanilla" en el nombre del repositorio, frente a variantes mas elaboradas como token-level. mDeBERTa-v3-base es un modelo multilingue con atencion desenredada (disentangled attention) y objetivo de preentrenamiento RTD, lo que le da buena capacidad de representacion en lenguas romanicas como el portugues.

El entrenamiento se planifico para 15.000 pasos con guardado cada 250 pasos, pero se interrumpio en el paso 3.750. No se documenta en la model card el volumen de datos, la composicion del dataset ni si se aplico RLHF o DPO (en NER no es habitual). La unica metrica registrada es la eval loss, que paso de 4.409 en el paso 0 a un rango de 19.600-21.800 en todos los checkpoints posteriores, lo que indica sobreajuste severo o un problema de configuracion del entrenamiento. No se calculo F1 para ningun checkpoint. El significado del sufijo `1-2` del nombre no esta documentado.

## Capacidades

- Extraccion de entidades nombradas zero-shot mediante etiquetas arbitrarias definidas en inferencia (por ejemplo, "cpf document number", "location city").
- Deteccion de PII en portugues de Brasil e ingles: nombres, documentos, direcciones, etc.
- Clasificacion a nivel de span con puntuacion de confianza por entidad y umbral configurable.
- Inferencia via libreria GLiNER (`GLiNER.from_pretrained`) y via ONNX.
- No soporta tool calling ni function calling.
- No esta disenado como agente ni para razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a los dos idiomas declarados; el encoder base es multilingue pero el fine-tuning se orienta a pt/en.
- No se ha validado su calidad con metricas de tarea, por lo que las capacidades anteriores son teoricas segun la arquitectura, no verificadas empiricamente.

## Casos de uso

- Anonimizacion de registros clinicos en portugues: el modelo puede etiquetar nombres de pacientes, CPF y direcciones en historiales antes de almacenarlos, aunque la falta de F1 obliga a validacion manual previa a produccion.
- Enmascaramiento de PII en logs de aplicaciones: integrado en un pipeline de preprocesado, permitiria sustituir entidades sensibles por placeholders en texto pt-BR, con la salvedad de que el autor recomienda sus modelos posteriores para este fin.
- Prototipado rapido de esquemas NER personalizados: al ser zero-shot, permite probar etiquetas nuevas sin reentrenar, util en fases de exploracion.
- Investigacion sobre span-level GLiNER: sirve como referencia historica y comparativa frente a variantes token-level de la misma suite del autor.
- Deteccion de PII en correos y formularios en ingles: el modelo declara soporte de ingles y podria aplicarse a clasificacion de campos sensibles, siempre con umbral conservador.
- Reproducibilidad de experimentos: al tener DOI, es citables en trabajos que analicen fallos de fine-tuning de GLiNER o la evolucion de la suite de arthrod.
- Base para fine-tuning posterior: los pesos podrian servir de inicializacion, aunque el autor dirige explicitamente a sus modelos actuales (`gliner-mmbert-small-ptbr-pii-full-3x-v1`, `gliner-opf-ptbr-pii-v1`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica registrada es la eval loss, que empeoro tras el inicio del fine-tuning:

| Checkpoint | Eval loss |
|---|---|
| Paso 0 | 4.409 |
| Checkpoints posteriores (250-3.750) | 19.600-21.800 |

No existe F1, precision, recall ni ninguna metrica de tarea para ningun checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un encoder base de ~278M parametros en fp32 se situaria en torno a 1-2 GB, y en fp16 en torno a 0,6-1 GB, mas overhead de la cabeza GLiNER.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) deberia bastar para inferencia; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, etc.
- Opciones de despliegue: libreria GLiNER (version 0.2.25 o superior), ONNX Runtime para el export `onnx/model.onnx`, y potencialmente contenedores con PyTorch.
- Advertencia de descarga: `GLiNER.from_pretrained` puede descargar el snapshot completo (~55 GB, 15 checkpoints); conviene usar `snapshot_download` con `allow_patterns` para bajar solo la raiz o un checkpoint concreto. GLiNER 0.2.25 no acepta el argumento `subfolder`, por lo que hay que pasar una ruta local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| arthrod/c3750-mdeberta_base-vanilla-1-2 | no disponible (encoder ~278M) | no disponible | MIT | Legacy, obsoleto | Eval loss empeorada, sin F1 |
| arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1 | no disponible | no disponible | no disponible | Recomendado por el autor | GLiNER mmBERT-small para PII pt-BR |
| arthrod/gliner-opf-ptbr-pii-v1 | no disponible | no disponible | no disponible | Actual | Fine-tune OpenAI Privacy Filter para PII pt-BR |
| arthrod/v1-deberta_large-token_level-1-7 | no disponible | no disponible | no disponible | Legacy con metricas | Fine-tune de gliner-pii-large, 8k pasos, dispone de eval metrics |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo explicitamente obsoleto segun su autor; no debe usarse en produccion para deteccion de PII.
- Los pesos de la raiz son una copia de checkpoint-1250, no de checkpoint-3750 como sugiere el nombre.
- Entrenamiento interrumpido en el paso 3.750 de 15.000 previstos.
- Eval loss empeorada tras el fine-tuning (de 4.409 a 19.600-21.800), indicio de sobreajuste o mala configuracion.
- Ausencia total de metricas de tarea (F1, precision, recall); imposible evaluar calidad real.
- Riesgo elevado de alucinacion de entidades y de falsos positivos/negativos en PII.
- Solo declarados pt y en; comportamiento en otras lenguas no verificado.
- Licencia MIT permite uso comercial, pero la falta de validacion desaconseja ese uso.
- El repositorio pesa 53,2 GB por los 15 checkpoints; riesgo de descargas masivas accidentales.
- El snippet de la model card no fue ejecutado contra estos pesos segun el propio autor.
- El significado del sufijo `1-2` del nombre no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthrod/c3750-mdeberta_base-vanilla-1-2
- DOI: https://doi.org/10.57967/hf/8513
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Modelo recomendado actual (pt-BR PII): https://huggingface.co/arthrod/gliner-mmbert-small-ptbr-pii-full-3x-v1
- Fine-tune OpenAI Privacy Filter: https://huggingface.co/arthrod/gliner-opf-ptbr-pii-v1
- Benchmark de la suite actual: https://huggingface.co/datasets/arthrod/gliner-opf-ptbr-pii-bench-v1
- Dataset de revision comparativa: https://huggingface.co/datasets/arthrod/gliner_review_comparison
- Demo interactiva: https://huggingface.co/spaces/arthrod/gliner-opf-ptbr-pii-demo
- Modelos Ettin GLiNER: https://huggingface.co/arthrod/gliner-ettin-68m-ptbr-pii-full-3x-v1
- Modelo Ettin-32M: https://huggingface.co/arthrod/gliner-ettin-32m-ptbr-pii-full-3x-v1
- Log de experimentos: https://huggingface.co/arthrod/attempt_vanilla
- Modelo legacy token-level: https://huggingface.co/arthrod/c5k-deberta_base-token_level-1-2
- Modelo legacy LoRA Ettin-68M: https://huggingface.co/arthrod/v0-ettin68m-token_level-0-3
- Modelo legacy DeBERTa-large con metricas: https://huggingface.co/arthrod/v1-deberta_large-token_level-1-7
- Modelo legacy DeBERTa-small fallido: https://huggingface.co/arthrod/v1-deberta_small-token_level-0-6
