# jeffpeng3/0c-ja-reranker

## Resumen

0c-ja-reranker es un modelo de reranking especializado en japonés, desarrollado por jeffpeng3 dentro del proyecto 0C, un motor de método de entrada (IME) para japonés. Su función es resolver el problema de los homófonos: dado un contexto alrededor de una posición ancla y un conjunto de candidatos del diccionario que comparten la misma lectura fonética, el modelo puntúa cada superficie candidata en función de su adecuación al contexto. No es un modelo generativo, sino un encoder que produce un logit escalar por candidato.

Arquitectura y tamaño: se trata de un transformer encoder de 8 capas, dimensión oculta 512 y 8 cabezas de atención, con una cabeza escalar sobre el slot del candidato. Suma 33.864.193 parámetros. La ventana de despliegue es de 60 tokens por lado (secuencia de 124 posiciones), aunque el checkpoint se entrenó con 120 tokens por lado y posiciones absolutas aprendidas.

Relevancia: el modelo se distribuye en formato ONNX (runtime onnxruntime) con cuantización int8 dinámica como archivo de producción, lo que permite inferencia en CPU con latencias de decenas de milisegundos por grupo de candidatos. Es relevante para quien construya IMEs o sistemas de corrección de texto japonés que necesiten desambiguar homófonos con contexto local, sin depender de un LLM grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 8 capas, d_model 512, 8 cabezas, cabeza escalar sobre el slot del candidato |
| Parametros totales | 33.864.193 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 60 tokens por lado (secuencia 124 en despliegue); entrenado con 120 tokens por lado |
| Tipos de cuantizacion | int8 dinámica (archivo de producción); fp32 no distribuido (referencia 39,57 ms batch-5) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (model.int8.onnx); vocabulario SentencePiece de 32.768 piezas (vocab.model, vocab.json) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 8 capas con dimensión 512 y 8 cabezas de atención, rematado por una cabeza escalar que puntúa el slot del candidato. El layout de entrada es específico: posición 0 para el token bos, 60 slots para contexto izquierdo alineado a la derecha, eos en la posición 61, el candidato en la 62, eos en la 63 y 60 slots para contexto derecho alineado a la izquierda, con relleno en id 0 y máscara de atención a 0. Las posiciones absolutas aprendidas se mantienen fijas en el grafo ONNX: el token izquierdo más cercano queda en la posición 120, el candidato en la 122 y el derecho más cercano en la 124. Alimentar el layout compacto con posiciones por defecto (arange) pierde unos 9 puntos de top-1.

El checkpoint distribuido parte de pesos iniciales del núcleo público y se sometió a 2.000 pasos de fine-tuning sobre un corpus experimental CC BY-SA. La cuantización int8 es dinámica, sin conjunto de calibración. La paridad fp32 ONNX frente a PyTorch se verificó sobre 240 grupos del test combinado a secuencia 124 (1.091 filas de candidatos): ids de token idénticos y diferencia absoluta máxima de score de 2,98e-5, con argmax y ranking idénticos. La versión int8 no se declara paridad numérica exacta: diferencia máxima de score de 0,241 con el mismo top-1 y 0,0007 de diferencia de MRR en los grupos de paridad.

## Capacidades

- Puntuación de candidatos homófonos en contexto: recibe un grupo de superficies candidatas con la misma lectura y devuelve un logit por candidato; se compara dentro del grupo (mayor es mejor).
- Desambiguación contextual en japonés para IME: selecciona la superficie correcta según el contexto izquierdo y derecho.
- Reranking completo o con gating top-3: el gating puntúa solo los tres candidatos estadísticamente mejores, con un techo de cobertura top-1 del 98,21 % en el conjunto combinado y del 92,00 % en la sonda de estilo.
- Inferencia por lotes: acepta batch de candidatos en un solo forward (batch 5 medido) o batch 1 por candidato.
- Longitud de secuencia dinámica: acepta secuencias menores de 124, aunque solo reproduce las posiciones entrenadas para el prefijo; en producción conviene rellenar a 124.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un encoder de scoring, no un modelo generativo.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Conversión de entrada en IME japonés: integrar el modelo en el pipeline de conversión de kana a kanji para elegir entre homófonos según el contexto de la frase; sus 60 tokens por lado cubren el contexto local típico de una cláusula.
- Corrección de texto japonés en producción: reranking de candidatos generados por un diccionario o un conversor base, usando los logits para reordenar la salida antes de mostrarla al usuario.
- Autocompletado en editores y procesadores de texto: puntuar variantes de una misma lectura mientras el usuario escribe, con latencia de 21,52 ms mediana por grupo en CPU (batch 1, 3-8 candidatos).
- Normalización de texto en pipelines de NLP: desambiguar homófonos antes de tareas posteriores como análisis morfológico o traducción, sin coste de GPU.
- Despliegue en dispositivos sin GPU: el archivo int8 corre en CPU con ONNX Runtime, con un delta de RSS atribuible al modelo de 62,11 MB y arranque en frío de 86,47 ms en el host de exportación.
- Filtrado de candidatos en sistemas de búsqueda o dictado por voz: reranking de transcripciones homófonas generadas por un ASR japonés antes de la entrega final.
- Evaluación de conversores existentes: usar los scores como señal de calidad para comparar diccionarios o motores de conversión en un conjunto de prueba.

## Benchmarks y rendimiento

Conjunto de test combinado P2-23F, 16.000 grupos (8.000 del núcleo público + 8.000 CC BY-SA), métricas top-1 y MRR:

| Modelo | top-1 | MRR | top-1 público | top-1 extra |
|---|---:|---:|---:|---:|
| Este modelo, reranking completo | 85,36 | 0,9187 | 82,60 | 88,11 |
| Este modelo, gating top-3 | 86,45 | 0,9242 | 83,98 | 88,93 |
| Baseline trigram-left | 85,76 | 0,9188 | 84,76 | 86,75 |
| Mismo checkpoint, contexto de 240 tokens | 85,92 | 0,9222 | 83,40 | 88,45 |

Sonda de estilo de autoría, 400 frases cortas:

| Género | Este modelo | Gating top-3 | Trigram-left |
|---|---:|---:|---:|
| Conversación | 69,29 | 72,86 | 55,71 |
| Negocios | 75,38 | 73,08 | 62,31 |
| Web | 80,00 | 79,23 | 63,08 |
| Global | 74,75 | 75,00 | 60,25 |

Latencia en ONNX Runtime CPU, 8 hilos intra-op, secuencia 124, mediana y p95 por grupo en el host de exportación (NVIDIA GB10, CPU EP):

| Métrica | Mediana | p95 |
|---|---:|---:|
| model.int8.onnx, batch 1 por grupo (3-8 candidatos) | 21,52 ms | 32,08 ms |
| model.int8.onnx, batch 5 por grupo (un forward) | 23,16 ms | 23,36 ms |
| batch 1 por candidato | 5,35 ms | 5,42 ms |

Arranque en frío en proceso nuevo: 86,47 ms (creación de sesión 76,90 ms, primera inferencia 9,57 ms). RSS: 51,04 MB antes de cargar, 108,16 MB después, 113,16 MB tras inferencia; delta atribuible al modelo 62,11 MB. El host estaba compartido con otras tareas (load average 6,2), por lo que las cifras absolutas son conservadoras.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se distribuye para CPU con ONNX Runtime. El delta de RSS atribuible al modelo es de 62,11 MB y el pico de RSS 113,16 MB.
- GPU recomendadas: no se documentan; el modelo está exportado para CPUExecutionProvider. Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer: el archivo int8 con 33,86 M de parámetros y 62 MB de delta de memoria es apto para portátiles y servidores modestos.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider) con el archivo model.int8.onnx; requiere SentencePiece con el vocabulario de 32.768 piezas. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de encoder.
- Latencia y throughput: 21,52 ms mediana por grupo con batch 1 (3-8 candidatos) y 23,16 ms con batch 5 en un solo forward; 5,35 ms por candidato en batch 1. El gating top-3 reduce el número de candidatos puntuados y por tanto el coste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 combinado | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| 0c-ja-reranker (este modelo) | 33,86 M | 60 tokens por lado | 85,36 (86,45 con gating top-3) | CC BY-SA 4.0 | ONNX int8 en Hugging Face |
| Baseline trigram-left (referencia interna del autor) | no disponible | no disponible | 85,76 | no disponible | no disponible |
| Mismo checkpoint con contexto de 240 tokens | 33,86 M | 240 tokens por lado | 85,92 | CC BY-SA 4.0 | no disponible como archivo separado |

No se dispone de datos de otros rerankers japoneses comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: solo puntúa candidatos homófonos en japonés; no genera texto ni sirve para otras tareas de NLP.
- Dependencia estricta del layout: usar posiciones por defecto en lugar de las posiciones absolutas del grafo pierde unos 9 puntos de top-1; hay que respetar el contrato de entrada (bos, contexto izquierdo alineado a la derecha, eos, candidato, eos, contexto derecho alineado a la izquierda, relleno con id 0 y máscara 0).
- Secuencias menores de 124 solo reproducen las posiciones entrenadas para el prefijo; en producción conviene rellenar a 124.
- La cuantización int8 no es paridad numérica exacta: diferencia máxima de score de 0,241 frente a fp32, con el mismo top-1 y 0,0007 de diferencia de MRR en los grupos de paridad.
- El gating top-3 impone un techo de cobertura top-1 del 98,21 % en el conjunto combinado y del 92,00 % en la sonda de estilo; el top-1 con gating no puede superar esos valores.
- Rendimiento inferior en estilo conversacional (69,29 top-1) frente a web (80,00) y negocios (75,38).
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; revisar implicaciones antes de integrar en productos propietarios.
- Riesgo de alucinación no aplica en el sentido generativo, pero los scores son logits crudos y solo son comparables dentro de un mismo grupo de candidatos.
- Las latencias publicadas se midieron en un host compartido con carga alta (load average 6,2) y con 8 hilos intra-op; pueden variar en otros entornos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffpeng3/0c-ja-reranker
- Informe de entrenamiento citado en la model card: docs/reports/P2-25C-extra-export.md (no se proporciona URL)
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
