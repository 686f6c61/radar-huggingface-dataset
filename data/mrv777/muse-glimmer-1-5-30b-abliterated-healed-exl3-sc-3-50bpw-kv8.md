# mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8 es una cuantización EXL3 de un modelo multimodal de 30.000 millones de parámetros publicado por el usuario mrv777 en Hugging Face. Deriva del modelo base meta-models/Muse-Glimmer-1.5-30B, al que se ha aplicado una edición de tipo abliteration (eliminación de la dirección de rechazo) seguida de un proceso de "KL-healing" para recuperar calidad de distribución. La cuantización resultante, de 3,50 bits por peso (bpw) en el decodificador de texto con proyecciones de atención KV fijadas a 8,0 bpw, ocupa 18,60 GB en disco (17,32 GiB).

El modelo resuelve un problema muy concreto: disponer de un modelo de 30B multimodal y sin restricciones de contenido (respuestas sin rechazos) en un formato que cabe por debajo de los 20 GB, lo que permite ejecutarlo en equipos con Apple Silicon de gran memoria y en GPUs con 24 GB de VRAM. Es relevante ahora porque la combinación de abliteration con sanación por divergencia KL logra que la versión de 3,50 bpw supere a la versión anterior sin sanear de 4,00 bpw en discrepancia KL sobre seis dominios.

El modelo soporta entrada imagen-texto, tool calling con JSON estricto y conversaciones multi-turno. No hay información sobre longitud de contexto ni sobre idiomas oficialmente soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + codificador de visión de 50 capas), según la model card; no se detalla si es MoE o denso |
| Parametros totales | 9.286.525.824 (según metadatos del Hub); el nombre del modelo indica 30B, discrepancia no aclarada en la información proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación menciona needles de 16K y 32K, pero no se especifica el máximo) |
| Tipos de cuantizacion | EXL3-SC (mul1 codebook), 3,50 bpw objetivo en decodificador de texto; 104 proyecciones k_proj/v_proj fijadas a 8,0 bpw (KV8); lm_head en EXL3 de 6 bits; embeddings, layer norms y codificador de visión en BF16 |
| Idiomas soportados | no disponible (la evaluación incluye un dominio multilingüe, sin lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors cuantizados (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal compuesto por un decodificador de texto de 52 capas y un codificador de visión de 50 capas. Sobre los pesos BF16 originales se aplicó primero una edición de abliteration estilo sandwich-norm (OpenUncensored) sobre las 104 proyecciones de escritura residual del decodificador (o_proj y down_proj en las 52 capas). Después se entrenó un LoRA de sanación por KL de rango 16 sobre la matriz residual (256 pasos, learning rate 6e-5) con un paquete de 970 secuencias repartidas en 8 dominios (MMLU, GSM8K, código, chat, WikiText-2, tool calling JSON, ARC-Challenge y multilingüe) más 48 rollouts ancla sin censura. Cada delta fusionado se proyectó ortogonalmente al subespacio de rechazo (V^T ΔW = 0) para impedir que se restaurase la dirección abliterada.

La cuantización se realizó con ExLlamaV3 v1.7.4 usando el flujo sc_trace, sc_measure con --shaped, sc_optimize y convert.py, con auto-calibración sobre los pesos BF16 ya sanados. Los 416 tensores lineales del decodificador se asignaron a anchos de bit legales para Metal 4 NAX (2,5, 3,0, 3,5, 4,0, 5,0 y 8,0 bpw): 16 a 2,5 bpw, 64 a 3,0 bpw, 126 a 3,5 bpw, 98 a 4,0 bpw, 8 a 5,0 bpw y 104 a 8,0 bpw. El resultado son 3,5017 bpw medios y 18,60 GB en disco, que recodificados ocupan 11,20 GiB en slabs Metal 4 NAX.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto (pipeline image-text-to-text), con soporte multimodal verificado en pruebas de visión con PNG de tipo sólido y partido.
- Tool calling y function calling con salida estructurada: se ha validado la generación de JSON estricto con xgrammar y esquemas json_schema, y el formato OpenAI tools.
- Razonamiento matemático (evaluación con problemas de Olimpiada: 9/10 en Hard-10).
- Generación de código compilable (evaluado en tareas de coding adversarial).
- Razonamiento lógico y de discriminación profunda (12/12 en el test de discriminación interna).
- Razonamiento multi-paso con needles de 16K y 32K tokens (8/8 en long_context).
- Modo "thinking": las evaluaciones indican que la versión BF16 se entrenó con mezcla 50/50 de respuesta directa y modo pensamiento con etiquetas think; la evaluación local de la cuantizada se hizo con thinking off.
- Comportamiento "uncensored": 0/125 rechazos verdaderos y 0/125 sermonное (preachiness) según la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno y tool calling con salida JSON estricta, lo que permite integrarlo con sistemas CRM o de tickets que exigen respuestas estructuradas; en las pruebas locales pasa la validación json_schema.
- Generación de código en producción: el modelo produce código correcto en tareas de código compilable y mantiene coherencia en JSON estructurado, un requisito habitual para pipelines de CI/CD donde el paso de salida debe validarse contra un esquema.
- Asistente multimodal sobre documentos: al aceptar imágenes y texto, se puede emplear para extraer o resumir contenido de capturas, diagramas o formularios escaneados sin depender de un modelo de visión separado.
- Análisis de imágenes en aplicaciones de campo: clientes con Apple Silicon que no quieren GPUs de datacenter pueden desplegarlo en local (11,20 GiB en slabs Metal 4 NAX) y consultar imágenes y texto sin enviar datos a servicios externos.
- Investigación en alineación y seguridad: el modelo sirve como referencia de comportamiento abliterado con sanación KL y permite estudiar diferencias de rechazo frente a versiones con censura, gracias a las métricas reproducidas de 0/125 rechazos.
- Evaluación de cuantizaciones y despliegue optimizado: los pesos EXL3+D flash-2 y las métricas KL publicadas (0,07085 frente a 0,07472 en la versión sin sanear) permiten comparar técnicas de cuantización en equipos con menos de 20 GB.
- Tareas matemáticas de competición o razonamiento con needles largos: el modelo pasa 9/10 en problemas de Olimpiada y 8/8 en recuperación de needles de 16K/32K, aplicable a análisis de informes extensos con preguntas al final del documento.

## Benchmarks y rendimiento

Datos de benchmarks publicados por el autor en la model card:

| Metrica | Unhealed EXL3-SC 4.00 bpw-KV8 | Healed EXL3-SC 3.50 bpw-KV8 (este repo) |
|---|---|---|
| Tamano en disco | 20,18 GB | 18,60 GB |
| KL global (83.230 tokens, 6 dominios) | 0,07472 | 0,07085 |
| P95 KL | 0,20462 | 0,19536 |
| Top-1 Match | 92,62% | 92,79% |
| Wiki2 Perplexity | 6,6634 | 6,6852 |
| Code KL | 0,07210 | 0,05220 |
| Tools/JSON KL | 0,09376 | 0,02930 |
| Math/STEM KL | 0,19655 | 0,17196 |

Evaluación local en M5 Ultra (TensorFold Native Metal 4 NAX + DFlash-2):

| Prueba | Resultado |
|---|---|
| TensorFold quality_suite.py (228 items, greedy, thinking off) | 207/228 (90,8%) |
| GSM8K | 96/100 |
| MMLU | 83/100 |
| Instrucciones | 20/20 |
| Long context | 8/8 |
| 12-Task Deep Discrimination Stress (16K/32K needles, matemáticas de Olimpiada, código compilado, lógica, JSON) | 12/12, 258,65 tok/s mediana, 6,69 acc/rd |
| Hard-10 Olympiad Math + Adversarial Coding (max_tokens=4096) | 9/10 (10.469 tokens totales) |
| Multimodal y salidas estructuradas | xgrammar strict json_schema PASS; Vision (solid + split PNG) PASS; OpenAI tools PASS |

El autor indica que en BF16 la etapa de sanación redujo el KL global frente a Stock BF16 un 42,5% (de 0,06832 a 0,03927), el KL de tools_json un 83,5% y el de code un 52,8%.

## Requisitos de hardware

- VRAM estimada: la cuantización ocupa 18,60 GB en disco (17,32 GiB); en slabs Metal 4 NAX se recodifica a 11,20 GiB. Para inferencia en GPU con backend EXL3 se necesita espacio para pesos, KV cache y activaciones; los datos exactos de VRAM pico no están disponibles.
- GPU: se menciona comportamiento verificado en Apple M5 Ultra con Metal 4 NAX. No se especifican modelos NVIDIA concretos.
- Cabe en GPU de consumo: con 17,32 GiB de pesos, cabe en GPUs de 24 GB (p. ej. RTX 4090) siempre que se reserve margen para el KV cache y el contexto; el desglose exacto no está documentado.
- Opciones de despliegue: ExLlamaV3 (librería declarada), con soporte de DFlash-2 como drafter especulativo según las pruebas del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 258,65 tok/s medianos en Apple M5 Ultra con DFlash-2 en el 12-Task Deep Discrimination Stress. No hay datos de latencia para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (3.50 bpw + KV8) | 9.286.525.824 según metadatos | EXL3-SC, safetensors | 18,60 GB | Apache-2.0 | KL global 0,07085; 207/228 en quality_suite |
| mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8 | 30B (nombre) | EXL3-SC, safetensors | 20,17 GB | Apache-2.0 | KL global 0,05796; Top-1 93,81% |
| mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8 | 30B (nombre) | EXL3-SC, safetensors | 21,75 GB | Apache-2.0 | KL global 0,05065; Top-1 94,48% |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B (nombre) | BF16 | no disponible | Apache-2.0 (según el repo derivado) | Punto de referencia; KL 0 por definición |

No hay datos disponibles sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado la dirección de rechazo, por lo que no filtra contenido sensible; no es adecuado para aplicaciones donde se requiera moderación de contenido.
- La sanación KL no garantiza ausencia de alucinaciones; la model card solo reporta fidelity frente a BF16 y tests acotados, no evaluación de alucinación.
- Discrepancia de tamaño: los metadatos del Hub declaran 9.286.525.824 parámetros mientras que el nombre y la model card indican 30B; conviene verificar antes de planificar despliegues.
- Idiomas: no se documentan idiomas soportados; aunque el entrenamiento incluyó un dominio multilingüe, no hay lista ni evaluación por idioma.
- Longitud de contexto: no se especifica el máximo; las pruebas de needles llegan a 32K, pero no confirma el límite oficial.
- Formato propietario: los pesos son EXL3 (ExLlamaV3), no compatibles directamente con vLLM, llama.cpp u otras herramientas que esperan safetensors/GGUF estándar; se requiere ExLlamaV3.
- Licencia Apache-2.0 pero el modelo base es de terceros: verificar obligaciones de atribución y términos del modelo base antes de uso comercial.
- Las métricas publicadas son autoinformadas por el autor en un único entorno (M5 Ultra); no se ha verificado de forma independiente.
- Rendimiento en código, matemáticas y herramientas está evaluado con pruebas internas y un quality suite propio; no equivalen a benchmarks estándar amplios.

## Enlaces

- Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint 4.00 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8
- Checkpoint 4.50 bpw: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8
- Repositorio del modelo base (referencia de commit): revisión 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
