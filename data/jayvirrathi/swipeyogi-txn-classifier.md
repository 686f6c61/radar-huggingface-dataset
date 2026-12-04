# jayvirrathi/swipeyogi-txn-classifier

## Resumen

swipeyogi-txn-classifier es un modelo de clasificación de texto derivado de distilbert-base-uncased (66,9 millones de parámetros) afinado completamente para mapear narraciones de transacciones bancarias indias (incluidas las de UPI) a una de las 30 categorías de gasto e ingreso definidas por la aplicación Swipeyogi. Lo desarrolla el usuario jayvirrathi y resuelve un problema muy concreto: convertir cadenas como `UPI/DR/412345678901/SRI BALAJI MEDICALS/YESB/q81@ybl/Payment` en etiquetas como `pharmacy`, algo que un motor de reglas convencional solo acierta en el 22,1% de los casos según la propia model card.

El modelo es deliberadamente pequeño y desplegable: se distribuye en safetensors y en ONNX (incluida una versión int8 de 67,4 MB) y está pensado para ejecutarse tanto en servidor como en navegador mediante transformers.js, Node o Python. Su relevancia práctica está en que demuestra que un DistilBERT afinado supera ampliamente a un clasificador TF-IDF + regresión logística en generalización a comercios nunca vistos (61,2% frente a 50,2% de accuracy), aunque con una calibración notablemente peor.

La licencia es Apache-2.0, el idioma declarado es únicamente inglés y el entrenamiento se realizó sobre un dataset sintético, un detalle crítico que el propio autor advierte: los resultados en extractos reales serán previsiblemente inferiores a los publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.976.542 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | fp32 (safetensors/ONNX) e int8 (ONNX) |
| Idiomas soportados | en (solo inglés, texto en alfabeto latino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Etiquetas de salida | 30 categorías con jerarquía padre (food, travel, shopping, bills, entertainment, fuel, health, housing, emi-loans, education, other, income, transfers) |
| Tamano del repositorio | 0,6 GB |
| Modelo base | distilbert/distilbert-base-uncased |

## Arquitectura y entrenamiento

La arquitectura es un encoder DistilBERT estándar: 6 capas, 66 millones de parámetros y tokenizador WordPiece con vocabulario uncased. Sobre la cabeza del encoder se añade una capa de clasificación lineal que proyecta el vector del token `[CLS]` a las 30 categorías. No se empleó LoRA ni adaptadores: el autor indica que a este tamaño el ajuste fino completo es barato, y de hecho el entrenamiento se ejecutó en CPU dentro de un contenedor Docker sobre un Mac con Apple Silicon.

El dataset de entrenamiento es `jayvirrathi/swipeyogi-txn-categories`, de naturaleza sintética, generado para imitar narraciones de transacciones bancarias y de tarjeta indias. La model card no detalla el número de tokens, la composición exacta ni si hubo fases de calibración posteriores; tampoco menciona RLHF ni DPO, algo esperable en un modelo discriminativo de este tipo. La innovación destacable no está en la arquitectura sino en el pipeline de despliegue: exportación a ONNX con cuantización int8 que reduce el tamaño de 267,9 MB a 67,4 MB y el tiempo de inferencia de 10,80 ms a 4,29 ms por ítem, manteniendo la accuracy en el 99,0% sobre el split sintético.

## Capacidades

- Clasificación de texto multietiqueta cerrada: asigna una de 30 categorías a una narración de transacción.
- Reconocimiento de patrones de comercio a partir de palabras presentes en la cadena ("MEDICALS", "PROVISIONS") para generalizar a comercios locales no vistos.
- Salida de probabilidad por clase, lo que permite aplicar umbrales de confianza y estrategias de abstención.
- Inferencia en navegador mediante transformers.js y en Node/Python con los artefactos ONNX incluidos.
- Ejecución en CPU con latencias de milisegundos, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe nula más allá del inglés y alfabeto latino; el propio autor excluye texto no inglés o no latino.
- No es un modelo generativo: no produce texto libre, solo etiquetas y puntuaciones.

## Casos de uso

- Categorización automática en aplicaciones de finanzas personales: el modelo recibe la narración cruda del extracto bancario y devuelve la categoría con su probabilidad, que la app puede mostrar como sugerencia editable por el usuario.
- Pretratamiento en pipelines de agregación de gastos: al ejecutarse en ONNX int8 a 4,29 ms por ítem, puede clasificar lotes de miles de transacciones en segundos dentro de un job batch nocturno.
- Clasificación en el cliente sin enviar datos financieros al servidor: la variante ONNX de 67,4 MB cabe en una aplicación web y permite ejecutar el modelo en el navegador con transformers.js, reduciendo exposición de datos sensibles.
- Capa de respaldo tras un motor de reglas: el autor recomienda ejecutar primero la búsqueda exacta de comercios y usar el modelo solo para lo que las reglas no reconocen, aprovechando el umbral de 0,90 para derivar los casos dudosos a revisión manual.
- Etiquetado asistido para construir datasets propios: el modelo puede preanotar transacciones reales de una organización, que luego se revisan y corrigen para reentrenar o recalibrar sobre datos propios.
- Segmentación de ingresos y transferencias: distingue `salary`, `interest-income`, `refunds`, `transfers`, `credit-card-payment` y `self-transfer`, útil para separar movimientos que no son gasto real en informes de flujo de caja.
- Detección de anomalías de categorización en herramientas de presupuesto: las predicciones con confianza baja pueden señalarse como candidatas a revisión, dado el comportamiento de calibración documentado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset sintético `jayvirrathi/swipeyogi-txn-categories`:

| Modelo | Test acc | Test macro-F1 | Test ECE | Unseen acc | Unseen macro-F1 | Unseen ECE | ms/ítem | Tamaño MB |
|---|---|---|---|---|---|---|---|---|
| Rules (backend actual) | 22,1% | 26,1% | — | 7,2% | 5,6% | — | — | — |
| Baseline TF-IDF + LogReg | 99,5% | 99,5% | 0,047 | 50,2% | 35,2% | 0,072 | 1,62 | 7,5 |
| DistilBERT fp32 | 99,0% | 99,0% | 0,004 | 61,2% | 45,8% | 0,277 | 10,80 | 267,9 |
| DistilBERT ONNX int8 | 99,0% | 99,0% | 0,004 | 61,8% | 46,4% | 0,269 | 4,29 | 67,4 |

Desglose de `test_unseen` por tipo de comercio: marcas nuevas 54,1% (n=2.734) y comercios locales nuevos 91,6% (n=705).

Comportamiento por umbral de confianza (variante ONNX int8):

| Umbral | Cobertura test | Accuracy test | Cobertura unseen | Accuracy unseen |
|---|---|---|---|---|
| 0,50 | 99,5% | 99,3% | 92,6% | 65,7% |
| 0,70 | 99,0% | 99,6% | 84,2% | 70,1% |
| 0,80 | 98,8% | 99,7% | 78,9% | 73,0% |
| 0,90 | 98,6% | 99,8% | 72,1% | 76,1% |
| 0,95 | 98,2% | 99,9% | 66,0% | 79,0% |
| 0,98 | 97,4% | 99,9% | 58,6% | 82,2% |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo fp32 ocupa unos 268 MB y la variante ONNX int8 unos 67 MB, por lo que cabe holgadamente en memoria de cualquier equipo.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: sí, en todas, incluidas las integradas y la CPU de un portátil.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador, Text Embeddings Inference (el repo está marcado como compatible con endpoints), y cualquier servidor que acepte ONNX.
- Latencia y throughput: 10,80 ms por ítem en fp32 y 4,29 ms por ítem en ONNX int8 según el autor; no se publican cifras de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test acc / unseen acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swipeyogi-txn-classifier | 66,9 M | no disponible | 99,0% / 61,2% | Apache-2.0 | Hugging Face |
| Baseline TF-IDF + LogReg (mismo dataset) | no aplica | no aplica | 99,5% / 50,2% | no disponible | interno del autor |
| distilbert-base-uncased (sin afinar) | 66,9 M | 512 tokens | no aplica (no clasifica categorías) | Apache-2.0 | Hugging Face |
| Motor de reglas Swipeyogi | no aplica | no aplica | 22,1% / 7,2% | no disponible | interno del autor |

No se dispone de comparación con otros clasificadores de transacciones publicados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el propio autor advierte que los extractos reales son más sucios y la accuracy será inferior a la publicada.
- Calibración deficiente en datos no vistos: ECE de 0,277 en `test_unseen` frente a 0,004 en `test`, lo que implica que el modelo puede estar "confiadamente equivocado", especialmente con marcas nuevas (54,1% de acierto).
- Sesgo hacia formatos indios: no cubre narraciones de otros países ni texto no inglés o no latino.
- Riesgo de alucinación de categoría: al ser un clasificador cerrado siempre devuelve una de las 30 etiquetas, aunque ninguna sea adecuada; por eso el autor recomienda el umbral de 0,90 con caída a `other` o consulta al usuario.
- Uso prohibido explícito: decisiones de crédito, detección de fraude, suscripción de seguros o cualquier proceso que afecte al acceso a dinero o crédito.
- No debe usarse como única fuente de verdad; la model card lo califica de informativo.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre el rendimiento en dominios distintos del sintético.
- Solo 13 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado, sin resultados verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayvirrathi/swipeyogi-txn-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/jayvirrathi/swipeyogi-txn-categories
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
