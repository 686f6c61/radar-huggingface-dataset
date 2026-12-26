# Chargezen/Chargezen-ChurnPulse-10M-ONNX

## Resumen
Chargezen-ChurnPulse-10M-ONNX es un clasificador estado (stateful) de text-classification desarrollado por Chargezen, diseñado para detectar la escalada de frustración de un suscriptor y las solicitudes de reembolso que superan el límite automático en un ticket de atención al cliente. El modelo combina un codificador neuronal de aproximadamente 9,91 millones de parámetros activos (Dilated-Conv1D + 5 capas de transformer) con un módulo recurrente de estado de hilo de 2.048 bytes, más un hook determinista de 8 características calculadas (velocidad y política de límites), y produce además saliencia de tokens y embeddings de documento.

Su relevancia radica en que los clasificadores léxicos sin estado no capturan la aceleración de mayúsculas y exclamaciones entre turnos ni comparan requested_usd frente a max_auto_credit_usd; ChurnPulse-10M-ONNX sí lo hace en el borde o en navegador vía ONNX Runtime (INT8, 18,01 MB) con un p50 de 7,85 ms en CPU monohilo. Está pensado como router de enrutamiento, no como generador de respuestas: los tickets clasificados como OFFER_PAUSE_OR_SKIP o HOLD_FOR_SUPERVISOR deben pasar a Chargezen-CalmDesk-4B o a un supervisor humano. Licencia Apache-2.0 y publicación el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dilated-Conv1D + Transformer de 5 capas + modulo RNN con estado de hilo (stateful-rnn) + hook de 8 caracteristicas deterministas |
| Parametros totales | 9.911.461 parametros activos (encoder INT8: 18,01 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa secuencias de 128 tokens) |
| Tipos de cuantizacion | INT8 (y variante FP32 de 44,05 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, state_step.onnx) |

## Arquitectura y entrenamiento
El modelo empareja un encoder neuronal de 9.911.461 parámetros activos formado por Dilated-Conv1D seguido de un transformer de 5 capas (encoder_int8.onnx, 18,01 MB) con un módulo recurrente con compuertas para el estado de hilo (state_step.onnx, grafo de 5.526.302 bytes) que mantiene prev_state de tipo float32[B, 512] (2.048 bytes por hilo) y produce doc_embedding de float32[B, 384], next_state y sequence_logits. Además incorpora un hook determinista de 8 características calculadas (velocidad de escalada y política de límites) que se fusiona con la representación neuronal agrupada.

El tokenizador DomainWordHashTokenizer se ajusta estrictamente sobre el split de train. La calibración se realiza mediante split-conformal sobre hilos calmados del split de validation con alpha = 0.02, obteniendo q_hat = 0.0127. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el dataset asociado es Chargezen/CalmDeskBench-2027. La coincidencia entre INT8 y FP32 es del 100,00% según la model card.

## Capacidades
- Clasificación de texto para enrutamiento de tickets de soporte (churn-prediction y detección de escalada).
- Predicción de política y retención (policy-hold): clasifica solicitudes sobre límites como OFFER_PAUSE_OR_SKIP o HOLD_FOR_SUPERVISOR.
- Calibración conforme (conformal-prediction) con umbral q_hat = 0.0127 para acotar la tasa de falsos positivos.
- Gestión de estado recursivo por hilo de conversación con 2.048 bytes de memoria por ticket.
- Integración de 8 características deterministas de velocidad y comparación de límites (requested_usd frente a max_auto_credit_usd).
- Salida de saliencia de tokens y embedding de documento (384 dimensiones).
- Ejecución en navegador vía onnxruntime-web (WASM) y en workers de borde.
- No dispone de generación de texto, tool calling, visión ni audio; para la respuesta al cliente debe delegarse en Chargezen-CalmDesk-4B o un supervisor humano.

## Casos de uso
- Enrutamiento de tickets en tiempo real: cada turno entrante se puntúa con INT8 en 7,85 ms p50 en CPU monohilo y la salida decide si se automatiza, se pausa o se escala a supervisor.
- Detección de escalada de frustración: el módulo stateful mide la aceleración de mayúsculas y exclamaciones de Turn 1 a Turn N, algo que un clasificador sin estado TF-IDF no puede hacer (98,02% frente a 100,00% de accuracy en CalmDeskBench-2027).
- Protección frente a contracargos y reembolsos indebidos: compara requested_usd con max_auto_credit_usd antes de que un bot apruebe el pago, con FPR empírico de 4,05% y TPR de escalada del 100,00%.
- Despliegue en navegador o borde sin servidor de GPU: el modelo de 18,01 MB cabe en un worker con ONNX Runtime WASM y persiste solo 2.048 bytes por ticket activo.
- Prefiltrado antes de un generador: los tickets enrutados a OFFER_PAUSE_OR_SKIP o HOLD_FOR_SUPERVISOR invocan a Chargezen-CalmDesk-4B para redactar la respuesta empática, reduciendo el coste del LLM de 4B al no aplicarlo a todos los hilos.
- Monitorización de reclamaciones con variable de calibración: la calibración conformal fija q_hat = 0.0127 (alpha = 0.02), lo que permite a un helpdesk ajustar su umbral de intervención según la tolerancia a falsos positivos.
- Auditoría de decisiones automatizadas: la saliencia de tokens sirve para explicar por qué un ticket se clasificó como escalada o exceso de límite en un proceso de revisión de cumplimiento.

## Benchmarks y rendimiento

| Modelo / Variante | Accuracy | Macro-F1 | AUROC | AUPRC | ECE (10 bin) | Brier | Tamano / p50 CPU |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| TF-IDF (1-2g) + L2 LogisticRegression (C=4.0) | 98,02% | 0,9795 | 1,0000 | 1,0000 | 0,1440 | 0,0786 | baseline clásico |
| Chargezen-ChurnPulse-10M-ONNX (FP32) | 100,00% | 1,0000 | — | — | — | — | 44,05 MB |
| Chargezen-ChurnPulse-10M-ONNX (INT8) | 100,00% | 1,0000 | 1,0000 | 1,0000 | 0,0131 | 0,0004 | 18,01 MB / 7,85 ms |

La mejora sobre TF-IDF + LogisticRegression es de +1,98 puntos porcentuales, con intervalo de confianza al 95% de [+0,66%, +3,96%] y McNemar p = 3,125e-02. En la calibración split-conformal (alpha = 0,02) se reporta q_hat = 0,0127, FPR empírico de test del 4,05% y TPR de escalada del 100,00%. Los resultados corresponden a CalmDeskBench-2027 y la coincidencia INT8 frente a FP32 es del 100,00%.

## Requisitos de hardware
- Inferencia en CPU: el modelo INT8 (18,01 MB) se ejecuta con CPUExecutionProvider a 7,85 ms p50 en un hilo, por lo que no requiere GPU.
- Opción FP32: 44,05 MB, adecuada para entornos sin cuantización o con verificación de paridad.
- Cabe en cualquier GPU de consumo; no se publican recomendaciones específicas de A100, H100 o RTX 4090.
- Despliegue soportado: ONNX Runtime en Python (CPUExecutionProvider) y onnxruntime-web (WASM) para navegador; también puede ejecutarse en workers de borde.
- Memoria por ticket: 2.048 bytes de prev_state (float32[B, 512]) más un embedding de documento de 384 dimensiones.
- Latencia y throughput: p50 de 7,85 ms en CPU monohilo INT8; no se publica throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Chargezen-ChurnPulse-10M-ONNX | 9.911.461 activos (18,01 MB INT8) | no disponible | Accuracy 100,00%, Macro-F1 1,0000, ECE 0,0131 en CalmDeskBench-2027 | Apache-2.0 | Hugging Face (ONNX) |
| TF-IDF (1-2g) + L2 LogisticRegression (C=4.0) | no disponible | n/a (bolsa de palabras) | Accuracy 98,02%, Macro-F1 0,9795, ECE 0,1440 en CalmDeskBench-2027 | no disponible | baseline clásico, reproducible |
| Chargezen-CalmDesk-4B-LoRA y Chargezen-CalmDesk-4B-GGUF | 4.000 millones | no disponible | no disponible | no disponible | Hugging Face (LoRA, GGUF); rol complementario de generación de respuestas |

No se han identificado otros clasificadores de churn con estado y calibración conformal publicados en la información disponible; las alternativas listadas son el baseline léxico del propio informe y el modelo generador emparejado de 4B, que no es directamente comparable en tarea.

## Limitaciones y advertencias
- El modelo clasifica estado de enrutamiento y saliencia de tokens, no redacta respuestas al cliente; no debe usarse como generador.
- El rendimiento de 100,00% de accuracy se mide en un único benchmark (CalmDeskBench-2027) con un split de test concreto; existe riesgo de sobreajuste al dominio y de degradación fuera de ese conjunto.
- El FPR empírico de test es del 4,05% aunque alpha = 0,02, por lo que las garantías conformales son finitas y aproximadas.
- No se especifican idiomas soportados; el tokenizador DomainWordHashTokenizer probabilísticamente hash y la ausencia de información idiomática recomiendan validar manualmente el rendimiento multilingüe.
- No se dispone de información sobre sesgos poblacionales o lingüísticos, número de tokens de entrenamiento ni composición del dataset más allá de su nombre.
- La licencia Apache-2.0 permite uso comercial con las obligaciones estándar de atribución y aviso; no se describen cláusulas adicionales.
- En producción, los tickets enrutados a OFFER_PAUSE_OR_SKIP o HOLD_FOR_SUPERVISOR deben ir acompañados de una generación con Chargezen-CalmDesk-4B o de un supervisor humano en disputas de sobregiro, y las decisiones automatizadas requieren revisión periódica del umbral.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las características deterministas pueden ser sensibles a formatos de entrada de tickets atípicos.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Chargezen/Chargezen-ChurnPulse-10M-ONNX
- Dataset CalmDeskBench-2027: https://huggingface.co/datasets/Chargezen/CalmDeskBench-2027
- Space de demo en navegador (WASM): https://huggingface.co/spaces/Chargezen/CalmDesk-Churn-Velocity-and-DeEscalator
- Modelo emparejado (LoRA 4B): https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-LoRA
- Modelo emparejado (GGUF 4B): https://huggingface.co/Chargezen/Chargezen-CalmDesk-4B-GGUF
- Guía de producción: https://chargezen.com/blog/calmdesk-subscriber-churn-deescalator-macbook-mlx
- Suscripciones y concierge de Chargezen: https://chargezen.com/subscriptions
- Notebook de inicio rápido: notebooks/quickstart_colab.ipynb (referenciado en la model card)
