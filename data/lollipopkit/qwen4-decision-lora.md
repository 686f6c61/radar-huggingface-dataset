# lollipopkit/qwen4-decision-lora

## Resumen

qwen4-decision-lora es un adaptador LoRA de tipo "modelo de decisión" desarrollado por lollipopkit sobre el modelo base Qwen/Qwen4-35B-A3B-FP8. Su propósito no es la generación de texto libre, sino la clasificación y la toma de decisiones tipadas en un único pase forward: recibe un estado (texto, JSON o imagen) junto con un conjunto de opciones definidas por la petición y devuelve respuestas tipadas (elección entre opciones, sí/no y puntuación ordinal) con probabilidades calibradas extraídas directamente de los logits de la primera posición de cada opción, sin generar tokens de forma autorregresiva.

El adaptador tiene r=32 y alpha=64, con 28,5 millones de parámetros entrenables (un 0,0509 % del total del modelo base). Está pensado para escenarios de decisión de vocabulario abierto con hasta 52 opciones dinámicas por pregunta, y añade soporte multimodal nativo aprovechando las capacidades de visión del modelo base (capturas de pantalla de interfaz, diálogos).

Es relevante porque propone un paradigma distinto al de los LLM generativos para tareas de clasificación y enrutamiento: latencias de decenas de milisegundos, calibración explícita (entrenamiento con Cross-Entropy, Brier y Ranked Probability Score) e invariancia al orden de opciones en modo Luce. Su licencia Apache 2.0 y su compatibilidad con el ecosistema OpenJev lo hacen adecuado para integrarse en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido con MoE: 40 capas (10 x [3 x Gated DeltaNet + 1 x Qwen Sparse Attention]), 256 expertos MoE con 8 enrutados + 1 compartido |
| Parametros totales | 28,5 M entrenables en el adaptador (r=32, alpha=64); modelo base Qwen4-35B-A3B-FP8 |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en el modelo base; el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atención del modelo base: q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z y out_proj, con r=32 y alpha=64. El modelo base Qwen4-35B-A3B-FP8 combina capas Gated DeltaNet (atención lineal de estado) con Qwen Sparse Attention en un esquema de 40 capas, y emplea 256 expertos MoE con 8 enrutados más 1 compartido, además de una tabla de embeddings n-gram de 20B congelada en la capa 2.

El entrenamiento usó aproximadamente 34.000 registros multidominio descontaminados de 19 categorías, procedentes de shenjunhao/OpenJevData-140k (con descontaminación estricta por grupo padre frente a shenjunhao/mmdm y JevBench/jevbench), más escenarios de decisión prácticos bilingües EN/ZH, grupos de elección listwise con softmax de Luce, pares de consistencia metamórfica (envoltorios de negación, umbrales acumulativos ordinales) y alineación multimodal de diálogos de interfaz. La función de pérdida combina Cross-Entropy + 1,0 * Brier + 1,5 * RPS, con temperaturas por tipo de tarea en calibration.json. El barajado de opciones se aplica solo a tareas choice no ordenadas; las tareas score y noul preservan el orden natural.

## Capacidades

- Decisión tipada en un único pase forward: choice (elección entre opciones), noul (sí/no) y score (puntuación ordinal), con hasta 52 opciones dinámicas por pregunta y cero tokens generados.
- Probabilidades calibradas y coherentes extraídas de los logits de la primera posición de cada opción.
- Modo Luce opcional (choice_mode="luce") con puntuación independiente por opción, que garantiza invariancia al orden e independencia de alternativas irrelevantes (IIA).
- Soporte multimodal nativo: acepta imágenes (capturas de pantalla de interfaz, diálogos) mediante la tokenización anti-inyección de apply_chat_template.
- Clasificación de vocabulario abierto y zero-shot classification.
- Servicio compatible con OpenJev: POST /v1/systemone con inferencia por lotes de múltiples preguntas, Read Twice y escalado opcional AutoThink para baja confianza.
- Capacidades multilingües limitadas a inglés y chino.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso en lenguaje natural.

## Casos de uso

- Enrutamiento de peticiones en producción: dado un mensaje de usuario y un conjunto de intenciones predefinidas, el modelo devuelve la elección con probabilidad calibrada en un solo pase, con latencias de 13-21 ms en lote, adecuado para clasificadores de alta frecuencia.
- Moderación y verificación binaria: la tarea noul permite decidir sí/no (por ejemplo, si un contenido cumple una política) con probabilidad calibrada y umbral ajustable, sin generación de texto.
- Evaluación ordinal con rúbrica: la tarea score devuelve una puntuación ordinal calibrada (por ejemplo, calidad de una respuesta en una escala), útil para ranking y control de calidad automatizado.
- Agentes de interfaz sobre capturas de pantalla: gracias al soporte de visión del modelo base, puede decidir la siguiente acción sobre una UI a partir de una captura y un conjunto de opciones, integrándose en flujos de automatización.
- Clasificación zero-shot de documentos y tickets: con opciones definidas en tiempo de petición, permite categorizar sin reentrenamiento, con invariancia al orden en modo Luce.
- Desambiguación en pipelines RAG: decidir entre candidatos recuperados o entre rutas de un grafo de decisión con probabilidades calibradas que permiten aplicar umbrales de confianza.
- Escalado selectivo de cómputo: el AutoThink de baja confianza permite derivar solo los casos dudosos a un modelo mayor, reduciendo coste medio.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Precision | Decision Index | Brier | ECE | Latencia P50 |
|---|---|---:|---:|---:|---:|---:|
| JevBench (jevbench-mini, joint) | 240 casos / 2.240 preguntas, batch=8 | 89,63 % | 91,04 | 0,1430 (0,1509) | 0,0554 | 21,2 ms |
| JevBench (jevbench-mini, Luce T=1.0) | Por opción independiente | 88,75 % | 90,23 | 0,1578 (0,1657) | 0,0650 | 28,4 ms |
| shenjunhao/mmdm (16 categorías) | 320 ítems | 60,62 % / 59,69 % | 69,16 / 69,42 | 0,4621 / 0,4457 | 0,1530 / 0,1367 | 129,3 ms |
| typesafeAI/evalsafe-onet | 600 ítems, batch=8 | 70,33 % | 75,63 (cal) / 74,95 (raw) | 0,4282 | 0,0771 | 163,2 ms |
| OmniDecision (8 dominios, EN/ZH + UI) | 421 ítems | 99,05 % | 99,07 | 0,0179 | 0,0218 | 13,9 ms |

Comparativa oficial en jevbench-mini (50 relaciones metamórficas):

| Modelo | Coherencia global | REP | BAT | MEA | LOG | CHO | Gold Acc | Brier | Sel@80% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen4-decision-lora (Luce T=1.0) | 92,35 | 93,06 | 100,0 | 70,34 | 98,33 | 100,0 | 88,75 % | 0,1578 | 98,45 % |
| qwen4-decision-lora (joint) | 85,17 | 88,61 | 100,0 | 70,83 | 98,33 | 68,06 | 89,63 % | 0,1430 | 98,90 % |
| open-jev-9b (líder) | 83,85 | 81,94 | 100,0 | 50,25 | 87,08 | 100,0 | 88,44 % | 0,1536 | — |
| Qwen4-35B-A3B-FP8 (base) | 82,18 | 85,56 | 100,0 | 62,01 | 92,50 | 70,83 | 89,11 % | 0,1766 | 96,71 % |
| jevany-gemma-4b | 81,20 | 81,39 | 100,0 | 51,96 | 83,75 | 88,89 | 87,62 % | 0,1565 | — |
| jevany-qwen-4b | 79,39 | 81,67 | 100,0 | 52,21 | 78,33 | 84,72 | 88,80 % | 0,1499 | — |

## Requisitos de hardware

- El modelo base Qwen4-35B-A3B-FP8 requiere aproximadamente 56 GB de VRAM en FP8.
- GPU recomendadas: 1x H100 80 GB, RTX PRO 6000 96 GB, o 2x GPU de 48 GB con device_map="auto".
- No cabe en GPU de consumo de gama alta estándar (24 GB o menos) sin cuantización adicional del modelo base.
- Opciones de despliegue: el adaptador incluye serving/serve_local_decision.py, que expone POST /v1/systemone con inferencia por lotes; el stack es PyTorch + PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencias medidas: 13,9 ms (OmniDecision), 21,2 ms (JevBench joint), 28,4 ms (Luce), 129,3 ms (mmdm) y 163,2 ms (evalsafe-onet) en P50 con batch=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Coherencia JevBench-mini | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| qwen4-decision-lora | Adaptador 28,5 M sobre base 35B-A3B | no disponible | 92,35 (Luce) / 85,17 (joint) | Apache 2.0 | Hugging Face |
| open-jev-9b | 9B | no disponible | 83,85 | no disponible | Hugging Face |
| jevany-gemma-4b | 4B | no disponible | 81,20 | no disponible | Hugging Face |
| jevany-qwen-4b | 4B | no disponible | 79,39 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano.
- El adaptador no genera texto libre: cualquier tarea que requiera redacción, razonamiento explícito o conversación multi-turno queda fuera de su alcance.
- El rendimiento en mmdm es notablemente inferior (60,62 % de precisión, Brier 0,4621) frente a los resultados en JevBench y OmniDecision, lo que sugiere sensibilidad al dominio.
- La calibración depende de las temperaturas por tipo de tarea de calibration.json; usarlo sin ellas puede degradar las probabilidades.
- Riesgo de alucinación en el sentido de elección de opciones no pertinentes cuando el conjunto de opciones no cubre el estado de entrada; conviene definir un umbral de confianza y una opción de reserva.
- El modelo base en FP8 exige hardware de gama alta (unos 56 GB de VRAM); no es desplegable en GPU de consumo sin cuantización adicional no documentada.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 para uso comercial.
- El adaptador tiene muy pocas descargas (81) y un solo like en el momento de la consulta; la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/lollipopkit/qwen4-decision-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/shenjunhao/OpenJevData-140k
- Benchmark JevBench: https://huggingface.co/datasets/JevBench/jevbench
- Dataset mmdm: https://huggingface.co/datasets/shenjunhao/mmdm
- Dataset evalsafe-onet: https://huggingface.co/datasets/typesafeAI/evalsafe-onet
