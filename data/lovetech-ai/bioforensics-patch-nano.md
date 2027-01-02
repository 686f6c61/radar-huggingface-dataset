# lovetech-ai/bioforensics-patch-nano

## Resumen

`bioforensics-patch-nano` es un modelo de extracción de características de imagen desarrollado por lovetech-ai, diseñado como verificador final de parches ("patch verifier") para pipelines de forense de figuras biomédicas y detección de reutilización de imágenes en publicaciones científicas. Con tan solo 446.026 parámetros (0,45 M) y un tamaño de 1,74 MB en formato ONNX, ocupa la posición de "etapa 3" dentro de una suite de siete modelos orientada a la integridad investigadora: recibe parches en escala de grises de 32×32 píxeles y devuelve descriptores de 128 dimensiones con estructura Matryoshka (recortables a 32 y 64 dimensiones).

Su relevancia radica en la combinación de precisión extrema a cero falsos positivos y coste computacional mínimo. El autor declara un 83,00 % de TPR con 0 falsos positivos sobre 800 negativos (récord declarado en su benchmark Stage 3) y un ROC-AUC de 0,9523, ejecutándose en 101 ms para 250 parches en CPU de 4 hilos y 2,50 ms en una RTX 3090 en bf16. La arquitectura emplea un stem de entrada sin BatchNorm, lo que lo hace invariante a recortes y antisimétrico exacto frente a inversión de polaridad, de modo que las inversiones de contraste se anulan en una sola pasada.

Está pensado para integrarse como filtro quirúrgico de alta precisión después de etapas de recuperación más costosas (modelos de imagen completa o descriptores de parche más grandes), reduciendo drásticamente las falsas alarmas entre paneles de un mismo artículo. La licencia es Apache-2.0 y los pesos se distribuyen en ONNX y safetensors. El modelo se publicó el 1 de enero de 2027 y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera para extracción de descriptores locales; stem de entrada sin BatchNorm; no se especifica el detalle de capas |
| Parametros totales | 446.026 (0,45 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada: parches en escala de grises de 32×32 píxeles |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica / no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 1,74 MB) y safetensors (`model.safetensors`, 1,71 MB) |
| Entrada | `raw_patch (N, 1, 32, 32)` en [0, 1], escala de grises, canónicos y orientados |
| Salida | `desc_128 (N, 128)`, descriptores Matryoshka (32 / 64 / 128-d) |
| Pipeline (Hub) | image-feature-extraction |
| Paridad ONNX / safetensors | Max-abs 3,00e-07 (ONNX) y 0,0 de diferencia (safetensors) |

## Arquitectura y entrenamiento

Se trata de un codificador convolucional compacto especializado en descriptores locales de parches biomédicos. La entrada son parches canónicos de 32×32 en escala de grises extraídos alrededor de landmarks Bio-DoG (puntos de interés detectados con un detector tipo Difference of Gaussians adaptado a imágenes biomédicas). El modelo produce un vector de 128 dimensiones normalizado (unitario), con la propiedad Matryoshka de poder truncarse a 32 o 64 dimensiones manteniendo utilidad. Destaca el stem de entrada sin normalización por lotes, diseñado para ser 100 % invariante a recortes y exactamente antisimétrico respecto a la polaridad (`stem(1 − x) == −stem(x)`), lo que elimina el efecto de las inversiones de contraste sin pasos adicionales.

El entrenamiento se realizó exclusivamente con datos CC-BY / CC0, según declara el autor, lo que permite mantener la licencia Apache-2.0 sin restricciones de datos derivados. No se documentan en la información disponible el número de tokens (al no ser un modelo de lenguaje), la composición exacta del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. El modelo se usa en tándem con un detector de landmarks y un estimador robusto (MAGSAC) para resolver la afinidad geométrica entre dos figuras y generar superposiciones de verificación.

## Capacidades

- Extracción de descriptores locales de 128 dimensiones a partir de parches de 32×32 en escala de grises, con salida Matryoshka reducible a 32 y 64 dimensiones.
- Coincidencia de keypoints entre figuras biomédicas mediante comparación de descriptores y verificación geométrica posterior.
- Verificación de reutilización de figuras con orientación a cero falsos positivos: 83,00 % de TPR a 0 FP declarados en el benchmark Stage 3.
- Invariancia a recortes (crop-invariance) y antisimetría exacta de polaridad, que neutraliza inversiones de contraste.
- Buen rendimiento en emparejamiento a gran escala: evaluación 10.000-way celebrada sobre BioPatch-10k con Recall@1 de 57,57 y MMA de 80,16.
- Capacidad de operar sobre regiones parciales de figuras (por ejemplo, recortes del 25 % de área en imágenes de fluorescencia con núcleos repetitivos) donde los codificadores de imagen completa fallan.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión para extracción de características.

## Casos de uso

- Auditoría de integridad científica en editoriales: integrado como etapa 3 en un pipeline de cribado de figuras, recibe parches candidatos generados por un detector de landmarks y confirma reutilización con alta precisión y cero falsos positivos sobre superposiciones adversariales, reduciendo la carga de revisión humana.
- Detección de reutilización entre artículos distintos: combinado con un índice de descriptores, permite recuperar coincidencias entre paneles de papers diferentes en un corpus grande y luego verificar cada par candidato mediante el emparejamiento geométrico de parches.
- Desambiguación de paneles del mismo artículo: en 600 pares duros del mismo paper y misma modalidad, el autor reporta solo 11 falsos positivos (1,8 %) frente al 21-29 % de falsos positivos de modelos de imagen completa; resulta adecuado para reducir la fatiga de revisores.
- Cribado a escala masiva en CPU: con 2.476 parches por segundo en un CPU de 4 hilos y 101 ms por 250 parches, se puede procesar corpus completos de figuras en infraestructura sin GPU, por ejemplo en servidores editoriales ya existentes.
- Servicio como microservicio ligero tras un orquestador: el artefacto ONNX de 1,74 MB se desplegable en contenedores sin GPU y exponerse como endpoint de verificación por lotes (hasta 4.096 parches por lote en RTX 3090 con 105.144 parches/segundo).
- Verificación subpíxel para revisión humana: tras el emparejamiento de parches se resuelve la afinidad con MAGSAC y se genera una superposición animada de alineación para que el revisor inspeccione visualmente el solapamiento, un paso útil en flujos de arbitraje editorial.
- Análisis forense en investigación académica y de imágenes médicas: permite comprobar si dos figuras, aunque presenten inversión de contraste o recortes parciales, provienen de la misma fuente original.

## Benchmarks y rendimiento

Los siguientes datos provienen del `model-index` de la model card del autor y no están verificados por terceros (campo `verified: false`).

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| Stage 3, verificación de 5 puertas (1.400 pares) | TPR @ 0 falsos positivos (0 / 800 negativos) | 83,00 |
| Stage 3, verificación de 5 puertas (1.400 pares) | TPR positivo de 5 puertas | 87,50 |
| Stage 3, verificación de 5 puertas (1.400 pares) | ROC-AUC | 0,9523 |
| Emparejamiento celebrado 10.000-way (BioPatch-10k, 128-d) | Recall@1 | 57,57 |
| Emparejamiento celebrado 10.000-way (BioPatch-10k, 128-d) | MMA | 80,16 |

Datos de rendimiento adicionales declarados en la model card:

| Escenario | Latencia / rendimiento |
|---|---|
| CPU de 4 hilos, ONNX, 250 parches | 101,0 ms (2.476 parches/s); 17,3× más rápido que BioPatch-v2 Flagship |
| RTX 3090 en bf16, 250 parches | 2,50 ms (105.144 parches/s con lote de 4.096) |
| Stage 3, desglose de TPR positivo | 78,3 % real, 93,6 % sintético, 0 falsos positivos adversariales, 11 falsos positivos duros (negativos del mismo paper) |
| Pares duros del mismo paper (600 pares) | 1,8 % de falsas alarmas (11/600) frente a 21-29 % de modelos de imagen completa |

## Requisitos de hardware

- VRAM estimada: ínfima por el tamaño del modelo (1,74 MB en ONNX); con lotes grandes, la memoria la determina el tamaño del lote y los tensores de parches, no los pesos. No se dispone de una cifra de VRAM declarada.
- GPU recomendadas: el autor presenta métricas sobre una RTX 3090 en bf16 (2,50 ms / 250 parches a lote 4.096), pero el modelo cabe en cualquier GPU consumer disponible (por ejemplo, RTX 3050 o superiores) e incluso integradas.
- Cabe en GPU consumer: sí, con margen amplio; el componente limitante es el detector de landmarks Bio-DoG y el pipeline de emparejamiento, no la red en sí.
- Despliegue: ONNX Runtime (probado con CPU de 4 hilos), PyTorch con pesos safetensors; no se documentan despliegues específicos en vLLM, llama.cpp ni Ollama, dado que no es un modelo de lenguaje.
- Throughput: 2.476 parches/s en CPU de 4 hilos (ONNX) y 105.144 parches/s en RTX 3090 en bf16 con lote de 4.096; latencia por lote de 250 parches de 101,0 ms en CPU y 2,50 ms en GPU.

## Comparativa con modelos similares

La model card incluye comparaciones declaradas por el autor frente a matchers geométricos genéricos y frente a otros modelos de su propia suite. La tabla siguiente resume los datos disponibles:

| Modelo | Tipo | Licencia | Parámetros / tamaño | Rendimiento declarado |
|---|---|---|---|---|
| bioforensics-patch-nano | Verificador de parches locales | Apache-2.0 | 0,45 M / 1,74 MB ONNX | 83,00 % TPR @ 0-FP; 0,9523 AUC; 101 ms / 250p CPU |
| bioforensics-nano | Track 1 CPU / edge | Apache-2.0 | 1,88 M / 7,3 MB | 88,00 % Stage 3 (83,8 real / 90,8 synth / 1 AdvFP; 0,9290 AUC); 25,8 ms / 250p CPU |
| bioforensics-convnextv2-tiny | Track 1 GPU + CPU all-rounder | MIT | 29,0 M / 111 MB | 90,67 % Stage 3 (84,2 real / 95,0 synth / 0 AdvFP; 0,9396 AUC); 90,9 ms / 250p CPU |
| bioforensics-panel-gate | Etapa 1, triaje bio vs. chart | Apache-2.0 | 3,3 M / 12,9 MB | 97,7 % bio, 98,7 % FACS, 74,3 % charts saltados; 80,7 ms / 250p CPU |
| SSCD (Meta) | Codificador de imagen completa | No comercial | No disponible en esta ficha | Superado según el autor en los benchmarks SPP-v2, edición controlada, TissueQuartets y verificación 0-FP |
| LoFTR / EfficientLoFTR / LightGlue | Matchers geométricos genéricos | No disponibles en esta ficha | No disponibles en esta ficha | Superados según el autor en los mismos benchmarks |

El posicionamiento declarado por el autor es que su suite supera a SSCD y a los matchers genéricos en los benchmarks de su dominio, aunque esta comparativa no es independiente y procede de la propia model card.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados por terceros; todas las cifras proceden del autor y conviene reproducirlas en un pipeline propio antes de decisiones de producción.
- El modelo se limita a extracción de descriptores de parches; no genera texto ni razonamiento y requiere un detector de landmarks, un índice de descriptores y un estimador geométrico (MAGSAC) para completar el flujo de verificación.
- Rendimiento de emparejamiento a gran escala limitado: Recall@1 de 57,57 en 10.000-way indica que no es un recuperador de primera etapa eficaz; su punto fuerte es el filtrado de precisión alta, no la recuperación.
- Sensibilidad a los datos y dominios de entrenamiento: aunque se declara entrenado con datos CC-BY / CC0, no se detallan las modalidades cubiertas; el comportamiento en otras modalidades (por ejemplo, figuras no biomédicas) no está documentado.
- El modelo hereda los sesgos de los detectores de landmarks y del corpus de entrenamiento, no cuantificados en la información proporcionada.
- Riesgo de falsos positivos en pares duros del mismo artículo: aunque reducido (1,8 % según el autor), no es nulo; conviene revisión humana en casos de empate.
- Licencia Apache-2.0 permite uso comercial y modificaciones con atribución; no se detallan términos adicionales de los datos de entrenamiento más allá de la referencia a CC-BY / CC0.
- No hay información sobre idiomas ni sobre sesgos en fuentes no inglesas, dado que es un modelo de imagen y la ficha no documenta datos de texto.
- El modelo tiene cero descargas y cero "likes" en el Hub en la fecha de la ficha, lo que indica una adopción nula conocida; no hay evidencia externa de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/bioforensics-patch-nano
- Repositorio de modelos de la suite: https://huggingface.co/lovetech-ai/bioforensics-panel-gate
- Modelo Track 1 CPU / edge: https://huggingface.co/lovetech-ai/bioforensics-nano
- Modelo Track 1 all-rounder: https://huggingface.co/lovetech-ai/bioforensics-convnextv2-tiny
- Información adicional sobre entrenamiento, datasets o paper: no disponible en la información proporcionada.
