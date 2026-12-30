# Abraao-SPX/anjo-da-guarda-ptbr

## Resumen

Anjo da Guarda PT-BR (v2.2) es un clasificador multiclase de texto en portugués de Brasil desarrollado por el usuario Abraao-SPX, orientado a la detección probabilística de señales de fraude e ingeniería social en mensajes. Se construye sobre el checkpoint `neuralmind/bert-base-portuguese-cased` (BERTimbau Base), un transformer encoder de tipo BERT con 110 millones de parámetros, y se distribuye como modelo ONNX en cuantización INT8 de 104,70 MB, con verificación de integridad SHA-256. El modelo cubre 13 categorías de riesgo, desde conversación normal hasta extorsión o suplantación de terceros.

El problema que resuelve es la triaje preventiva de mensajes sospechosos, por ejemplo para alertar a usuarios de edad avanzada (50+) ante posibles estafas en conversaciones. No emite un veredicto de culpabilidad: devuelve probabilidades calibradas mediante Temperature Scaling (T = 1,1569) junto con señales estructurales como ofuscación, leet speak o URLs sospechosas, y orientaciones prácticas. Se entrenó sobre 121.085 mensajes únicos sin datos personales identificables, con una partición de 96.887 de entrenamiento, 12.099 de validación y 12.099 de test.

Es relevante ahora porque demuestra que un modelo base pequeño y desplegable íntegramente en CPU (11,58 ms por mensaje en la versión INT8) puede alcanzar 95,52 % de exactitud en test y 100 % en un conjunto stress ciego de 65 casos inéditos, con una reducción de tamaño de 3,97 veces respecto a FP32. La licencia Apache-2.0 facilita su integración en productos comerciales de mensajería o banca digital.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERTimbau Base) |
| Parametros totales | 110 millones (estimado para bert-base-portuguese-cased; el autor no lo indica de forma explícita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens (MAX_LENGTH configurado en entrenamiento) |
| Tipos de cuantizacion | FP32 (PyTorch) e INT8 (ONNX) |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, 104,70 MB) y pesos PyTorch FP32 (415,81 MB según la evaluación) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT estándar de 12 capas tomado del checkpoint `neuralmind/bert-base-portuguese-cased`, adaptado como cabeza de clasificación multiclase de 13 etiquetas. El entrenamiento se realizó en una NVIDIA A100-SXM4-40GB durante 3 épocas con tasa de aprendizaje 2e-5, `label_smoothing = 0.0` y longitud máxima de secuencia 192 tokens. El conjunto de datos consta de 121.085 mensajes únicos sin PII, particionado de forma estratificada en 96.887 ejemplos de entrenamiento, 12.099 de validación y 12.099 de test.

La innovación técnica destacable no está en la arquitectura del backbone, sino en el pipeline de calibración y despliegue: se aplica Temperature Scaling con T = 1,1569 ajustado sobre el conjunto de validación, lo que reduce el error de calibración esperado (ECE) de 0,0205 a 0,0136, y se exporta a ONNX INT8 con verificación de integridad SHA-256. La cuantización mantiene paridad alta con FP32 (47 de 50 casos idénticos en el benchmark adversarial, 94,0 %) mientras reduce el tamaño de 415,81 MB a 104,70 MB y el tiempo de inferencia en CPU de 23,65 ms a 11,58 ms por mensaje. No se informa de uso de RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación de texto en 13 categorías de riesgo: `NORMAL`, `PEDIDO_DINHEIRO`, `FALSO_INTERMEDIARIO`, `PEDIDO_CREDENCIAL`, `INVESTIMENTO_SUSPEITO`, `LINK_MALICIOSO`, `MENSAGEM_SUSPEITA`, `SUBLIMACAO_MENSAGEM`, `EMERGENCIA_FINANCEIRA`, `AMEACA_EXTORSAO`, `ENCOMENDA_TAXA`, `FALSA_DOACAO_HERANCA` y `SONDAGEM_FINANCEIRA`.
- Detección de señales de ingeniería social en portugués de Brasil: falsos familiares con cambio de número, falsas centrales telefónicas, falsos secuestros, sextorsión, phishing, suplantación de Correos o de la Receita Federal.
- Detección de ofuscación textual: leet speak (`m4nd4`), caracteres separados (`p.i.x`, `c-v-v`) y migración forzada de canal de conversación.
- Salida probabilística calibrada, no determinista: el modelo devuelve probabilidades y niveles de riesgo (`BAIXO`, `MODERADO`, `ALTO`, `CRITICO`), además de orientaciones prácticas.
- Extracción de señales estructurales (ofuscación, leet speak, URLs sospechosas) reportadas en la model card.
- Inferencia en CPU mediante ONNX Runtime con `tokenizers` y `huggingface_hub`.
- Soporte de hard negatives legítimos en la clase `NORMAL`, entrenados para reducir falsos positivos sobre conversaciones afectuosas genuinas.
- No dispone de tool calling, función de agente, modo thinking, visión, audio ni generación de texto; es un clasificador puro.

## Casos de uso

- Filtrado preventivo en aplicaciones de mensajería: integrar el clasificador en el cliente o en el backend para etiquetar mensajes entrantes como sospechosos y mostrar avisos a usuarios mayores de 50 años, con 192 tokens de contexto y latencia de 11,58 ms por mensaje en CPU.
- Protección de personas mayores en telefonía o SMS: clasificar mensajes de texto en tiempo real para señalar supuestos falsos familiares o falsas centrales antes de que el usuario realice transferencias.
- Triaje en plataformas bancarias o de medios de pago: analizar descripciones de transferencia, notas de Pix o conversaciones de soporte para priorizar revisiones ante patrones de `PEDIDO_DINHEIRO` o `PEDIDO_CREDENCIAL`.
- Detección de phishing en canales de chat de atención al cliente: usar la clase `LINK_MALICIOSO` y las señales de URL sospechosa para alertar a operadores antes de que un cliente haga clic.
- Envío priorizado de alertas en centros de soporte: discriminar entre mensajes `NORMAL` y categorías `ALTO` o `CRITICO` para asignar revisión humana solo a los casos de riesgo, evitando bananeos automáticos.
- Investigación y monitorización de tendencias de fraude: analizar corpus de mensajes etiquetados para cuantificar la prevalencia de cada categoría a lo largo del tiempo.
- Formación y elaboración de materiales educativos: usar la taxonomía de 13 clases y las orientaciones prácticas del paquete oficial para construir simulaciones de estafa etiquetadas.
- Detección de ofuscación en canales de mensajería empresarial: la clase `MENSAGEM_SUSPEITA` cubre patrones como `p.i.x` o `c-v-v`, útil para alimentar reglas de filtrado complementarias.

## Benchmarks y rendimiento

Evaluación realizada por el autor sobre dos benchmarks humanos aislados del entrenamiento (130 casos adversariales y 65 casos de estrés ciego) y sobre el split de test de 12.099 ejemplos.

| Modelo | test_split (12.099) | golden_adversarial (130) | blind_stress (65) | Tamano / Latencia CPU |
|---|---|---|---|---|
| heuristic_fallback (reglas) | No disponible | 68,46 % acc / 0,7235 F1 | No disponible | stdlib / 0,26 ms |
| Baseline TF-IDF + LogisticRegression | 90,92 % acc / 0,9085 F1 | 94,62 % acc / 0,9461 F1 | 96,92 % acc / 0,9689 F1 | No disponible |
| BERTimbau Base v2.2 (PyTorch FP32) | 95,52 % acc / 0,9541 F1 | 96,15 % acc / 0,9609 F1 | 100,00 % acc / 1,0000 F1 | 415,81 MB / 23,65 ms |
| BERTimbau Base v2.2 (model_int8.onnx) | No disponible | 95,38 % acc / 0,9543 F1 | 100,00 % acc / 1,0000 F1 | 104,70 MB / 11,58 ms |

Datos adicionales de calibración y robustez reportados por el autor:

| Metrica | Valor |
|---|---|
| ECE tras Temperature Scaling (validación, 12.099) | 0,0136 (desde 0,0205) |
| F1 binario de estafa (validación) | 0,9880 |
| Hard-negative FPR (validación) | 2,68 % |
| Precisión binaria de estafa, golden_adversarial (INT8) | 99,08 % |
| Hard-negative FPR, golden_adversarial (INT8) | 14,29 % (1/7) |
| Exactitud y Macro-F1, blind_stress (INT8) | 100,00 % / 1,0000 |
| Paridad FP32 vs INT8 en adversarial | 47/50 (94,0 %) |
| Significancia McNemar, BERTimbau vs TF-IDF (test_split) | χ² = 364,12, p < 1e-6, +0,0456 Macro-F1 (IC 95 % [+0,0405, +0,0505]) |
| Significancia McNemar, ONNX INT8 vs heurístico (golden + blind, n = 195) | χ² = 50,21, p < 1e-6, +0,2641 Macro-F1 (IC 95 % [+0,2012, +0,3314]) |

## Requisitos de hardware

- Inferencia en CPU en formato ONNX INT8 con 104,70 MB de pesos y 11,58 ms por mensaje, apto para servidores estándar sin GPU.
- La versión PyTorch FP32 ocupa 415,81 MB y consume 23,65 ms por mensaje en CPU.
- En GPU, los pesos FP32 (≈110 M parámetros) caben con holgura en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090 o RTX 5090; los requisitos de VRAM para inferencia por debajo de 1 GB son estimables, aunque el autor no los publica.
- GPUs de centro de datos como A100-SXM4-40GB se usaron para entrenamiento (3 épocas), no son necesarias para inferencia.
- Opciones de despliegue: ONNX Runtime (vía del paquete oficial `anjo-da-guarda-ptbr-ml`), PyTorch/Transformers para los pesos FP32; no se documentan despliegues con vLLM, TGI ni llama.cpp, ya que el modelo es un encoder BERT y no un LLM generativo.
- Latencia medida en CPU: 0,26 ms para el heurístico de reglas, 11,58 ms para el modelo ONNX INT8; no se publica throughput agregado.
- Demo interactiva en Space de CPU disponible en el enlace proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anjo da Guarda PT-BR v2.2 (ONNX INT8) | 110 M (base BERTimbau) | 192 tokens | 100 % acc en blind_stress (65), 95,38 % acc en adversarial (130) | Apache-2.0 | Hugging Face, Space demo, paquete GitHub |
| Anjo da Guarda PT-BR v2.2 (FP32) | 110 M | 192 tokens | 95,52 % acc / 0,9541 F1 en test_split (12.099) | Apache-2.0 | Hugging Face |
| Baseline TF-IDF + LogisticRegression (del propio autor) | No aplica (modelo lineal disperso) | No aplica | 90,92 % acc / 0,9085 F1 en test_split | No especificada en la model card | Incluido como baseline en la model card |
| Heuristic_fallback (reglas) | No aplica | No aplica | 68,46 % acc / 0,7235 F1 en golden_adversarial | No especificada en la model card | Incluido como baseline en la model card |

No se han identificado en la información disponible otros clasificadores públicos con la misma taxonomía de 13 categorías de fraude en portugués de Brasil. Los dos baselines de la tabla pertenecen al mismo autor y sirven como referencia interna de la mejora obtenida.

## Limitaciones y advertencias

- No sustituye la verificación humana ni el contacto directo por canal oficial: el modelo es preventivo y probabilístico, no acusatorio.
- Evitar bananeos automáticos sin revisión humana; el propio autor lo recomienda expresamente en la model card.
- Textos fuera del portugués de Brasil no están cubiertos directamente; la model card advierte además que audios no transcritos no se procesan.
- La ventana de contexto es de 192 tokens, inferior a la de los modelos BERT base (512); mensajes largos se truncan.
- Riesgo de falsos positivos sobre hard negatives legítimos: el FPR de hard negatives es del 2,68 % en validación y del 14,29 % (1/7) en el benchmark adversarial con la versión INT8.
- La cuantización INT8 introduce una ligera pérdida de paridad frente a FP32 (47 de 50 casos coincidentes, 94 %).
- Los tamaños de los conjuntos adversariales (130) y de estrés ciego (65) son pequeños, por lo que las métricas del 100 % tienen alta varianza y deben tomarse con cautela.
- Sesgos conocidos no documentados por el autor; no se han publicado análisis demográficos ni de sesgo lingüístico regional dentro del portugués brasileño.
- La licencia Apache-2.0 permite uso comercial con atribución y sin garantías; no consta restricción adicional de uso ético en la model card.
- El modelo se creó y actualizó el 27 de diciembre de 2026 y tiene 29 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es todavía muy limitada.
- El dataset de entrenamiento no incluye PII declarada, pero no se publica la composición detallada del dataset ni la metodología de recolección.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Abraao-SPX/anjo-da-guarda-ptbr
- Dataset de entrenamiento: https://huggingface.co/datasets/Abraao-SPX/anjo-da-guarda-ptbr-dataset
- Código fuente y paquete oficial: https://github.com/Abraao-SPX/anjo-da-guarda-ptbr-ml
- Demo interactiva en Space de CPU: https://huggingface.co/spaces/Abraao-SPX/anjo-da-guarda-ptbr-demo
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
