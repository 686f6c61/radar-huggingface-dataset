# decido-ai/decido-26b-a4b

## Resumen

Decido 26B-A4B es un modelo de decisión calibrado publicado por decido-ai, un fine-tune LoRA sobre google/gemma-4-26B-A4B-it. No es un modelo generativo de propósito general: recibe un documento (el "estado") y una pregunta tipada (sí/no, elección única u ordenación en escala) y devuelve una distribución de probabilidad sobre las etiquetas de respuesta. Está pensado para clasificación y toma de decisiones con incertidumbre cuantificada, no para conversación libre.

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de 25.233.142.046 parámetros totales, con aproximadamente 4B activos por token según la model card. Se distribuye principalmente como GGUF de 8 bits para llama.cpp, con el objetivo explícito de ejecutarse en CPU de portátil con unos 30 GB de RAM, y también hay pesos bf16 para GPU. El repositorio ocupa 28,9 GB.

Su relevancia actual radica en que es una reproducción abierta y entrenada solo con datos públicos de la categoría de modelos de decisión representada por TypeSafe Jev 1.13, con resultados comparables o superiores en la media de seis grupos de benchmark (85,38 frente a 83,85 publicado por Jev). El autor advierte que ese margen debe leerse como supervisado en dominio. El modelo ha sido renombrado como Decido-1 26B-A4B y este repositorio se mantiene por compatibilidad de descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), fine-tune LoRA de google/gemma-4-26B-A4B-it |
| Parámetros totales | 25.233.142.046 |
| Parámetros activos | ~4B por token (según model card) |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue con llama.cpp (`-c 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantización | GGUF Q8_0 (fichero distribuido); pesos bf16 para GPU en el repositorio sucesor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 26B-A4B, un transformer con mezcla de expertos de 26B parámetros totales y unos 4B activos por token, y se adapta mediante LoRA para una tarea concreta: lectura de un documento y respuesta a preguntas tipadas. La innovación principal no está en la arquitectura sino en el mecanismo de lectura (readout): el modelo no genera texto libre, sino que se toma la probabilidad del siguiente token sobre etiquetas de un solo token (Yes/No; A–Z, o A0–Z9 por encima de 26 opciones; 0–9 para escalas), se aplica softmax sobre esas etiquetas y se ajusta una temperatura por tipo de pregunta (noul 1.027, choice 1.146, score 1.013, fijadas sobre tareas de validación y guardadas en `bundle/temps.json`). Cada pregunta se decodifica por separado a partir del estado cacheado, de modo que la respuesta a una pregunta nunca depende de las demás.

El prompt es fijo y está en `bundle/template.json`: una instrucción de sistema que trata el documento como dato no fiable, el estado entre etiquetas de documento y un bloque de pregunta. El entrenamiento se realizó únicamente con datos públicos, sin salidas de Jev ni de Claude, según declara el autor, y la procedencia y licencias de los datos están en el fichero `NOTICE`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación binaria (sí/no) sobre un documento de entrada, devolviendo probabilidad calibrada.
- Elección única entre opciones etiquetadas (hasta 26 con etiquetas A–Z, y A0–Z9 por encima de 26).
- Puntuación en escala ordenada de 0 a 9.
- Calibración explícita de las probabilidades mediante temperaturas por tipo de pregunta.
- Determinismo: respuestas bit-idénticas en llamadas repetidas, órdenes de petición y número de hilos en CPU.
- Robustez al orden de opciones: tasa de volteo del 4,8% agrupada, 1,4% con `perm=4`.
- Tratamiento del documento como dato no fiable, con instrucción explícita de no seguir instrucciones embebidas en el texto.
- Ejecución en CPU con llama.cpp estándar, sin necesidad de GPU.
- No soporta tool calling, agentes, visión, audio ni generación libre de texto como capacidades documentadas.

## Casos de uso

- Moderación y triaje de contenido: dado un texto de usuario, formular preguntas de sí/no ("¿contiene datos personales?", "¿es una amenaza?") y usar la probabilidad devuelta para fijar umbrales de revisión humana, aprovechando la calibración del modelo.
- Enrutamiento de tickets de soporte: presentar el ticket como estado y una pregunta de elección única con las categorías del sistema, y usar la distribución sobre etiquetas para asignar cola o escalar cuando la confianza sea baja.
- Verificación de cumplimiento documental: comprobar si un contrato o política contiene cláusulas requeridas mediante preguntas binarias independientes, con la ventaja de que cada pregunta se decodifica por separado y no contamina a las demás.
- Encuestas y codificación de respuestas abiertas: mapear respuestas de texto libre a escalas ordenadas de 0 a 9 (satisfacción, acuerdo, gravedad) con probabilidad calibrada en lugar de una etiqueta dura.
- Evaluación de candidatos o solicitudes: puntuar ítems de un expediente con preguntas de escala, usando el documento completo como estado y manteniendo el determinismo entre ejecuciones para auditoría.
- Clasificación de documentos en pipelines por lotes en CPU: al ejecutarse con llama.cpp en CPU y cachear el estado una sola vez por documento, permite procesar muchas preguntas sobre el mismo texto con un coste marginal por pregunta, adecuado para servidores sin GPU.
- Análisis de riesgo en revisión de contratos o informes: combinar preguntas binarias y de elección para producir un perfil de riesgo con probabilidades comparables entre documentos.

## Benchmarks y rendimiento

Resultados del GGUF Q8_0 distribuido. Cinco grupos medidos solo en CPU; OpenJev medido sobre el mismo fichero con llama.cpp CUDA (las 222k peticiones; una muestra de 300 por tarea en CPU coincide en el 97,4% de los ítems).

| Grupo | Decido (GGUF) | Jev 1.13 (publicado) | Base zero-shot | Decido sin splits de entrenamiento en dominio |
|---|---:|---:|---:|---:|
| JevBench (231) | 87,61 | 87,18 | 83,83 | 89,30 |
| Kev (6 splits) | 84,35 | 85,52 | 78,83 | 82,66 |
| OpenJev text (18 tareas) | 78,37 | 72,96 | 56,88 | 67,77 |
| Nimble (282) | 87,23 | 91,84 | 82,27 | 86,17 |
| VitaminC (599) | 86,14 | 78,46 | 73,62 | 79,47 |
| MASSIVE-en (350) | 88,57 | 87,14 | 86,86 | 86,86 |
| Media de seis grupos | 85,38 | 83,85 | 77,05 | 82,04 |

Calibración (Brier multiclase, menor es mejor; referencia de Jev entre paréntesis): JevBench 0,169 (0,181), Kev v4 dev 0,210 (0,211), VitaminC 0,202 (0,313), MASSIVE 0,164 (0,204); peor en Kev v9 dev 0,267 (0,212).

El autor advierte que el margen frente a Jev debe interpretarse como supervisado en dominio: sin los splits de entrenamiento de los datasets puntuados, la receta obtiene 82,04, por debajo de Jev, que fue evaluado zero-shot. Los números de Jev proceden de la ejecución publicada por AutoTrust, no de ejecutar Jev en el harness del autor.

## Requisitos de hardware

- RAM estimada: unos 30 GB por proceso con el GGUF Q8_0 en CPU.
- VRAM estimada para inferencia: no disponible para el fichero GGUF; los pesos bf16 del repositorio sucesor requieren GPU, pero no se publica la VRAM exacta.
- GPU recomendadas: no disponible. El autor no publica requisitos de VRAM ni GPU objetivo.
- CPU: el modelo está diseñado para ejecutarse en CPU; el ejemplo usa 10 hilos (`-t 10`).
- ¿Cabe en GPU de consumo? No disponible. Por tamaño (25,2B parámetros), en bf16 no cabría en GPUs de consumo de 24 GB; en cuantizaciones menores no se documenta.
- Despliegue: llama.cpp estándar (`llama-server`), con contexto de 16.384 tokens. También existe el paquete `decido-ai` (`pip install decido-ai`) con binarios precompilados para macOS en Apple Silicon, Linux y Windows.
- Latencia (Apple M4 Pro, solo CPU, 10 hilos): estado de ~1k tokens más 5 preguntas, p50 4,14 s y p95 4,26 s; carga inicial de 97 s.
- Rendimiento: el coste es una pasada sobre el estado más un coste por pregunta, ya que el estado se lee una vez y se cachea.
- Varianza por plataforma: salidas bit-idénticas en una misma máquina, pero los kernels de x86 y Apple Silicon redondean de forma distinta; en 1.130 ítems idénticos, M4 Pro y servidor x86 coincidieron en el 94–100% de respuestas por grupo, con 31 de 32 discrepancias en llamadas ajustadas (margen < 0,1). Se espera ±1,5 puntos por grupo en grupos pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media de seis grupos | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Decido 26B-A4B | 25,2B totales, ~4B activos | 16.384 (ejemplo de despliegue) | 85,38 | Apache-2.0 | GGUF y safetensors en Hugging Face; paquete pip |
| TypeSafe Jev 1.13 | no disponible | no disponible | 83,85 (publicado) | no disponible | referenciado por el autor; no se ejecutó en su harness |
| Gemma 4 26B-A4B-it (base zero-shot) | 25,2B totales, ~4B activos | no disponible | 77,05 | licencia del modelo base, no disponible en esta ficha | Hugging Face (google/gemma-4-26B-A4B-it) |

La comparación con Jev no es de protocolo idéntico: Jev fue evaluado zero-shot y sus cifras provienen de la ejecución publicada por AutoTrust. El autor indica además que, sin splits de entrenamiento en dominio, Decido queda en 82,04, por debajo de Jev.

## Limitaciones y advertencias

- El margen frente a Jev es en gran medida supervisado en dominio; la ablación sin splits de entrenamiento de los datasets puntuados cae a 82,04, por debajo de Jev.
- Peor calibración que Jev en Kev v9 dev (0,267 frente a 0,212).
- Solo inglés: no hay soporte multilingüe documentado.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso; su uso fuera del esquema de preguntas tipadas no está soportado.
- Dependencia del prompt fijo de `bundle/template.json` y de las temperaturas de `bundle/temps.json`; alterarlos invalida la calibración.
- Varianza entre plataformas (x86 frente a Apple Silicon) de hasta ±1,5 puntos por grupo en grupos pequeños, aunque determinista en una misma máquina.
- Tasa de volteo por orden de opciones del 4,8% agrupada (1,4% con `perm=4`).
- Riesgo de inyección de prompt desde el documento: el modelo está instruido para tratar el estado como no fiable, pero no se documenta una garantía formal.
- Licencia Apache-2.0 para el modelo, con procedencia y licencias de los datos de entrenamiento en `NOTICE`; conviene revisar ese fichero antes de uso comercial.
- El repositorio es un nombre de pre-lanzamiento; el desarrollo activo continúa en decido-ai/decido-1-26b-a4b.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-26b-a4b
- Repositorio sucesor (Decido-1 26B-A4B): https://huggingface.co/decido-ai/decido-1-26b-a4b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
