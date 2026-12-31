# decido-ai/decido-26b-a4b

## Resumen
Decido 26B-A4B es un modelo de decisión calibrado desarrollado por decido-ai, un fine-tune LoRA de Google Gemma 4 26B-A4B-it (arquitectura Mixture-of-Experts con 26.000 millones de parámetros totales y unos 4.000 millones activos por token). Su función no es generar texto libre, sino recibir un documento (`state`) y una batería de preguntas tipadas —sí/no (`noul`), elección única (`choice`) o escala ordenada (`score`)— y devolver una probabilidad para cada etiqueta candidata, mediante el cálculo de la probabilidad del siguiente token sobre etiquetas de un solo token y un softmax con temperatura ajustada por tipo.

El modelo se distribuye como GGUF de 8 bits (Q8_0) para llama.cpp y está pensado para ejecutarse en CPU de portátil con unos 30 GB de RAM. En los seis grupos de benchmark públicos empleados para comparar reproducciones abiertas de Jev 1.13 (AutoTrust), el archivo GGUF publicado obtiene una media de 85,38 frente a los 83,85 publicados de Jev 1.13, entrenado solo con datos públicos y sin salidas de Jev ni de Claude. La calibración (Brier multiclase) mejora a Jev en 4 de 5 conjuntos, aunque empeora en Kev v9 dev (0,267 frente a 0,212).

Es relevante ahora porque demuestra que una tarea de decisión estructurada y calibrada puede resolverse en hardware de consumo con salidas deterministas (idénticas bit a bit en llamadas repetidas, órdenes de petición y número de hilos en CPU) y una tasa de inversión por orden de opciones del 4,8 % (1,4 % con `perm=4`). El repositorio es el nombre de prepublicación de Decido-1: los mismos pesos viven en `decido-ai/decido-1-26b-a4b`, que añade pesos bf16 para GPU y el paquete `pip install decido-ai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer MoE), fine-tune LoRA sobre google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (26.000 millones, según la model card) |
| Parametros activos | ~4B por token |
| Longitud de contexto | No publicada en la model card; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q8_0 (archivo publicado); bf16 disponible en el repositorio sucesor Decido-1 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (procedencia y licencias de datos de entrenamiento en `NOTICE`) |
| Formato de pesos | GGUF (safetensors también etiquetado en el repositorio) |

## Arquitectura y entrenamiento
El modelo parte de Google Gemma 4 26B-A4B-it, un transformer con mezcla de expertos de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, y se adapta mediante LoRA para una tarea de lectura de etiquetas: el prompt fijo (`bundle/template.json`) coloca el documento dentro de etiquetas `<document>` tratado como datos no confiables, seguido de un bloque de pregunta; la salida es la probabilidad del siguiente token sobre etiquetas de un solo token (Yes/No; A–Z o A0–Z9 por encima de 26 opciones; 0–9 para escalas), con softmax y temperatura por tipo ajustada en tareas de validación (noul 1,027; choice 1,146; score 1,013, en `bundle/temps.json`). Cada pregunta se decodifica por separado a partir del estado cacheado, de modo que la respuesta a una pregunta no depende de las demás.

Los datos de entrenamiento son públicos: la model card declara explícitamente que no se usaron salidas de Jev ni de Claude. La evaluación incluye una ablación entrenada sin ningún split de entrenamiento de los conjuntos puntuados, que obtiene 82,04 de media en GPU bf16, frente a 77,05 del base zero-shot y 85,38 del GGUF publicado; el propio autor advierte que el margen sobre Jev (85,38 frente a 83,85) debe leerse como supervisión en dominio. No se indica el número de tokens de entrenamiento ni la composición detallada del dataset en la información disponible. Como innovación operativa destaca la decodificación independiente por pregunta sobre estado cacheado, que reduce el coste a una pasada sobre el documento más un coste por pregunta.

## Capacidades
- Decisión sobre documentos: responde preguntas sí/no (`noul`), elección única (`choice`) y escalas ordenadas (`score`) devolviendo probabilidades calibradas.
- Salida probabilística con etiquetas de un solo token y softmax con temperatura por tipo, no generación de texto libre.
- Robustez a inyección de prompt: el documento se marca como no confiable y el template instruye a no seguir instrucciones contenidas en él.
- Determinismo en CPU: respuestas idénticas bit a bit entre llamadas repetidas, órdenes de petición y número de hilos.
- Estabilidad frente al orden de opciones: tasa de inversión del 4,8 % agrupada (1,4 % con `perm=4`).
- Evaluación por lotes de múltiples preguntas sobre un mismo documento, con estado cacheado y decodificación independiente por pregunta.
- Soporte de `llama-server` con endpoints compatibles (`endpoints_compatible`).
- Capacidades conversacionales mínimas (tag `conversational`) y soporte de modo de pensamiento mediante etiquetas think en el template.
- Sin capacidades de visión, audio, tool calling ni agentes declaradas en la información disponible.

## Casos de uso
- Triaje documental en back office: pasar contratos, informes o expedientes como `state` y lanzar preguntas sí/no ("¿existe cláusula de penalización?") para clasificar y priorizar colas con probabilidades calibradas, ejecutándose en CPU sin GPU.
- Cribado de candidaturas y cumplimiento normativo: usar preguntas `choice` con etiquetas A–Z para asignar categorías (tipo de incidencia, nivel de riesgo) y umbralizar sobre la probabilidad devuelta.
- Encuestas y anotación asistida: escalas `score` de 0–9 con temperatura ajustada (1,013) para obtener puntuaciones calibradas y medir acuerdo con anotadores humanos vía Brier.
- Bots de cualificación con respuesta estructurada: encadenar el modelo en `llama-server` para clasificar consultas entrantes en categorías cerradas con salida determinista, lo que simplifica las pruebas de regresión en CI.
- Evaluación reproducible en entornos sin GPU: el archivo Q8_0 corre con llama.cpp en CPU (M4 Pro, 10 hilos: p50 4,14 s y p95 4,26 s para un estado de ~1.000 tokens y 5 preguntas) y con resultados idénticos en cada ejecución en la misma máquina.
- Moderación y filtrado de contenido: preguntas binarias sobre documentos con salvaguarda explícita frente a instrucciones embebidas, adecuada para pipelines que procesan texto de terceros.
- Investigación en calibración: base para comparar métodos de lectura de etiquetas y temperaturas por tipo, con métricas Brier y tasas de inversión por orden de opciones.

## Benchmarks y rendimiento
GGUF publicado (Q8_0); cinco grupos medidos solo en CPU y OpenJev sobre el mismo archivo con llama.cpp CUDA (222k peticiones; una muestra CPU de 300 por tarea coincide en el 97,4 % de los ítems).

| Grupo | Decido (GGUF) | Jev 1.13 (publicado) | Base zero-shot | Decido sin splits en dominio |
|---|---:|---:|---:|---:|
| JevBench (231) | 87,61 | 87,18 | 83,83 | 89,30 |
| Kev (6 splits) | 84,35 | 85,52 | 78,83 | 82,66 |
| OpenJev text (18 tareas) | 78,37 | 72,96 | 56,88 | 67,77 |
| Nimble (282) | 87,23 | 91,84 | 82,27 | 86,17 |
| VitaminC (599) | 86,14 | 78,46 | 73,62 | 79,47 |
| MASSIVE-en (350) | 88,57 | 87,14 | 86,86 | 86,86 |
| Media de seis grupos | 85,38 | 83,85 | 77,05 | 82,04 |

Calibración (Brier multiclase, menor es mejor; referencia de Jev entre paréntesis): JevBench 0,169 (0,181); Kev v4 dev 0,210 (0,211); VitaminC 0,202 (0,313); MASSIVE 0,164 (0,204); Kev v9 dev 0,267 (0,212). Mejor en 4 de 5, peor en Kev v9 dev. Robustez: inversión por orden de opciones del 4,8 % agrupada (1,4 % con `perm=4`), frente al 14,6 % de Jev con 64 opciones y ~7 % con 16. Varianza de plataforma: en 1.130 ítems idénticos, Apple M4 Pro y el servidor x86 coincidieron en el 94–100 % de respuestas por grupo; 31 de 32 discrepancias tuvieron margen < 0,1 y ninguno de los dos fue sistemáticamente mejor (14 frente a 10 ítems). Los números de Jev proceden de la ejecución publicada por AutoTrust, no de la misma batería de evaluación.

## Requisitos de hardware
- VRAM/RAM: el GGUF Q8_0 necesita ~30 GB de RAM por proceso en CPU; la carga inicial única en Apple M4 Pro tarda 97 s. No se publican requisitos de VRAM para GPU.
- GPU recomendadas: no disponibles en la model card. Existen pesos bf16 en el repositorio sucesor `decido-ai/decido-1-26b-a4b` para ejecución en GPU; el conjunto OpenJev se midió con llama.cpp CUDA.
- GPU de consumo: no se confirma compatibilidad con tarjetas de consumo en la información disponible; el caso de uso declarado es CPU de portátil.
- Despliegue: llama.cpp (stock, `llama-server -m decido-26b-a4b-q8_0.gguf -c 16384 -t 10 --port 8080`, compatible con endpoints); paquete `decido-ai` en el repositorio sucesor (macOS Apple Silicon, Linux y Windows). No hay mención a vLLM, TGI ni Ollama.
- Latencia y throughput: en Apple M4 Pro, solo CPU, 10 hilos, con estado de ~1.000 tokens y 5 preguntas: p50 de 4,14 s, p95 de 4,26 s; carga inicial de 97 s. El coste equivale a una pasada sobre el estado más un coste por pregunta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media de 6 grupos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decido 26B-A4B (este) | 26B totales, ~4B activos | No publicada; ejemplo con 16.384 | 85,38 (GGUF Q8_0) | Apache-2.0 | GGUF/safetensors en Hugging Face; CPU |
| Jev 1.13 (AutoTrust, referencia publicada) | No disponible | No disponible | 83,85 (publicado, evaluado zero-shot) | No disponible | No disponible |
| Gemma 4 26B-A4B-it (base) | 26B totales, ~4B activos | No disponible | 77,05 (zero-shot en la misma batería) | No disponible en la información | Hugging Face |

## Limitaciones y advertencias
- El margen sobre Jev (85,38 frente a 83,85) es en dominio supervisado: sin los splits de entrenamiento de los conjuntos puntuados, la receta baja a 82,04, por debajo de Jev (evaluado zero-shot). No debe interpretarse como superioridad general.
- La calibración empeora en Kev v9 dev (0,267 frente a 0,212 de Jev).
- Solo inglés (`en`); no hay soporte multilingüe declarado.
- No es un modelo generativo: está diseñado para preguntas de etiqueta única y no debe usarse para texto libre, razonamiento abierto ni diálogo general.
- Los umbrales de respuesta son sensibles a la temperatura fijada por tipo; modificarla cambia la calibración publicada.
- Varianza entre plataformas: las salidas son idénticas bit a bit en una misma máquina, pero x86 y Apple Silicon redondean de forma distinta; esperar ±1,5 puntos por grupo en grupos pequeños.
- La longitud de contexto máxima no está publicada y la ventana de 16.384 del ejemplo debe validarse antes de producción.
- Riesgo de inyección de prompt mitigado por el template (documento tratado como no confiable), pero no eliminado; auditar en dominios adversariales.
- Licencia Apache-2.0 permite uso comercial; consultar `NOTICE` para procedencia y licencias de los datos de entrenamiento (no detalladas en la información disponible) antes de redistribuir.
- Requiere del orden de 30 GB de RAM por proceso en la configuración Q8_0, lo que puede exceder máquinas de consumo modestas.

## Enlaces
- Repositorio principal (nombre de prepublicación): https://huggingface.co/decido-ai/decido-26b-a4b
- Repositorio sucesor Decido-1 (mismos pesos GGUF, bf16 y paquete pip): https://huggingface.co/decido-ai/decido-1-26b-a4b
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
