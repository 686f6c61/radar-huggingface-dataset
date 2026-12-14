# davolu/modcluster-privacy-firewall

## Resumen

ModCluster AI Privacy Firewall & PII Redactor v1 es un conjunto de cuatro modelos especializados en formato ONNX int8, desarrollados por el usuario davolu, orientados a la deteccion de informacion personal identificable (PII), secretos, inyeccion de prompts y clasificacion DLP. A diferencia de los LLM generativos, no emplea arquitecturas Transformer: cada componente usa redes neuronales ligeras de tipo CNN, BiLSTM, CRF o TCN disenadas para ejecutarse en CPU con un coste computacional minimo.

El pack se presenta como una capa de screening automatizado previa al envio de datos a modelos generativos o servicios externos, con pesos liberados bajo licencia Apache 2.0. Cada fichero pesa entre 2,58 MB y 4,91 MB, lo que permite desplegarlo en entornos con recursos muy limitados, incluidos contenedores o dispositivos edge.

Su relevancia actual radica en la creciente necesidad de filtrar prompts y documentos antes de procesarlos con LLM, tanto por cumplimiento normativo (RGPD, DLP corporativo) como por seguridad frente a prompt injection y jailbreaks. El autor advierte explicitamente de que se trata de una ayuda de screening automatizado y no de asesoramiento legal o de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro modelos independientes: char CNN + BiLSTM + CRF; char dilated TCN tagger; BPE BiLSTM + attention; BPE multi-kernel 1D CNN |
| Parametros totales | No disponible (pesos entre 2,58 MB y 4,91 MB por fichero en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinamico (ONNX) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El pack agrupa cuatro especialistas no Transformer disenados para inferencia en CPU. El detector de PII y secretos combina una CNN a nivel de caracter con una BiLSTM y una capa CRF para etiquetado de secuencias, lo que le permite extraer spans con su tipo asociado. El auto-redactor emplea un TCN dilatado a nivel de caracter para etiquetar y solapar detecciones. El bloqueador de prompt injection usa tokenizacion BPE con una BiLSTM y atencion, y el clasificador DLP utiliza una CNN 1D multi-kernel sobre BPE para clasificar en seis categorias.

La model card indica que los resultados se obtuvieron sobre ai4privacy mas secretos sinteticos y datos de test generados por plantilla, y senala explicitamente una generalizacion mas debil ante formatos no vistos. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este tipo de modelos discriminativos). El runtime y la API se encuentran en un repositorio privado de GitHub (pf_runtime.py, main.py).

## Capacidades

- Deteccion de PII y secretos con etiquetado de spans y tipos (strict span+type F1 0.969 sobre el conjunto de evaluacion).
- Auto-redaccion de texto con solapamiento de detecciones (overlap recall 0.990, leak rate 0.96%).
- Deteccion de prompt injection y jailbreaks (safe-guard acc 0.983 / F1 0.973; jailbreak-cls acc 0.935).
- Clasificacion DLP en seis clases (accuracy 0.975, macro F1 0.977).
- Ejecucion en CPU con modelos de 2,58 a 4,91 MB en int8.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Filtrado previo a LLM: interceptar prompts de usuario antes de enviarlos a un modelo generativo para redactar PII y secretos detectados por el detector y el auto-redactor, reduciendo el riesgo de fuga de datos a terceros.
- Cumplimiento RGPD en pipelines de datos: clasificar documentos entrantes con el clasificador DLP y redactar automaticamente identificadores antes de almacenarlos o procesarlos en sistemas analiticos.
- Proteccion de gateways de API: integrar el bloqueador de prompt injection en un proxy de entrada para rechazar jailbreaks y prompts maliciosos antes de que alcancen al modelo principal.
- Redaccion de logs y trazas: aplicar el auto-redactor sobre registros de aplicacion para eliminar tokens, correos y numeros de identificacion antes de enviarlos a sistemas de observabilidad.
- Screening en entornos edge o air-gapped: desplegar los cuatro modelos ONNX en contenedores ligeros o dispositivos sin GPU, dado su tamano inferior a 5 MB y su ejecucion en CPU.
- Preprocesado en pipelines de RAG: redactar PII en documentos indexados antes de generar embeddings, evitando que informacion sensible quede almacenada en la base vectorial.
- Clasificacion de contenido para DLP corporativo: usar el clasificador de seis clases para etiquetar correos o adjuntos segun su sensibilidad y enrutarlos a revision humana.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado |
|---|---|---|
| privacy-pii-secret-detector.int8.onnx | Strict span+type F1 | 0.969 (P 0.979, R 0.960) |
| privacy-auto-redactor.int8.onnx | Overlap recall | 0.990 |
| privacy-auto-redactor.int8.onnx | Leak rate | 0.96% |
| privacy-prompt-injection-blocker.int8.onnx | Safe-guard accuracy / F1 | 0.983 / 0.973 |
| privacy-prompt-injection-blocker.int8.onnx | Jailbreak-cls accuracy | 0.935 |
| privacy-prompt-injection-blocker.int8.onnx | Deepset accuracy | 0.690 (debil) |
| privacy-dlp-classifier.int8.onnx | Accuracy / macro F1 | 0.975 / 0.977 (6 clases) |

Los resultados se obtuvieron sobre ai4privacy, secretos sinteticos y datos de test generados por plantilla. El autor advierte de una generalizacion mas debil ante formatos no vistos. No se han publicado resultados comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los cuatro modelos estan disenados para ejecucion en CPU en formato ONNX int8.
- GPU recomendadas: no disponibles; el autor no reporta uso de GPU.
- Compatibilidad con GPU consumer: no relevante, al ser modelos de menos de 5 MB ejecutables en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo de los pesos); el runtime y la API se encuentran en el repositorio privado davolu/modcluster-privacy-firewall (pf_runtime.py, main.py).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona latencias "loaded-box" en SUMMARY.json y eval/, pero no se incluyen cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con modelos de terceros. Como referencia cualitativa, el pack se posiciona frente a soluciones de deteccion de PII basadas en LLM o en modelos Transformer tipo Presidio/BERT, pero no se aportan datos numericos de comparacion.

## Limitaciones y advertencias

- El autor declara explicitamente que no es asesoramiento legal ni de cumplimiento, sino una ayuda de screening automatizado.
- Los datos de evaluacion incluyen test generados por plantilla, lo que puede sobreestimar el rendimiento en datos reales.
- Generalizacion mas debil ante formatos no vistos, segun la propia model card.
- El bloqueador de prompt injection obtiene 0.690 de accuracy en el conjunto deepset, lo que indica un rendimiento debil en ese tipo de entradas.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- No es un modelo generativo: no puede explicar sus decisiones ni razonar sobre el contexto.
- La licencia Apache 2.0 permite uso comercial, pero el runtime y la API estan en un repositorio privado, por lo que la integracion completa puede requerir acceso al mismo.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-privacy-firewall
- Repositorio GitHub (privado, segun la model card): davolu/modcluster-privacy-firewall (pf_runtime.py, main.py)
- Ficheros de evaluacion mencionados en la model card: SUMMARY.json y eval/
