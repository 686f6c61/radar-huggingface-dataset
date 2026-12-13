# FataLabs/Rho1

## Resumen

Rho1 es un modelo de decisión determinista desarrollado por FataLabs, construido sobre `microsoft/Phi-4-mini-instruct` (3.8B parámetros) mediante la fusión de cabezas de clasificación entrenadas y un adaptador LoRA. No es un generador de texto: no emite tokens libres, sino que devuelve distribuciones de probabilidad sobre opciones proporcionadas por el llamante, puntuaciones de rúbrica ordenadas o valores tipados anclados a un fragmento literal del documento de entrada. Está pensado para tareas de clasificación, enrutamiento, decisiones documentales y extracción con esquema en tiempo de ejecución.

La propuesta diferencial es la calibración y la abstención como salida de primera clase: si un campo no está en el documento, debe devolverlo como ausente en lugar de inventarlo. El modelo se distribuye únicamente en safetensors (FP16, BF16, FP32, INT8 y FP8), con licencia Apache 2.0, y soporta hasta 50 preguntas paralelas sobre un mismo documento. Su relevancia actual reside en ofrecer una alternativa local, determinista y calibrada a los grandes modelos cerrados para pipelines de decisión estructurada, a costa de un rendimiento limitado en las categorías más exigentes.

El modelo es solo texto, sin soporte de imagen ni audio, y su cobertura multilingüe es desigual: el inglés es el idioma principal y las capacidades de extracción en chino y japonés son nulas por falta de datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Phi-4-mini-instruct) con cabezas de decisión fusionadas y LoRA |
| Parámetros totales | 3.8B (base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se han probado contextos de al menos 1.169 tokens) |
| Tipos de cuantización | FP16, BF16, FP32, INT8 (g128), FP8 (e4m3, e5m2 sim); INT4 g128 RTN falla la puerta de calidad |
| Idiomas soportados | en, zh, es, fr, de, ja (cobertura desigual); zero-shot medido en 15 idiomas adicionales del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors únicamente (sin GGUF, sin ONNX, sin pickle) |

## Arquitectura y entrenamiento

Rho1 parte de Phi-4-mini-instruct, un transformer decoder-only de 3.8B parámetros, y sustituye la generación libre por un conjunto de cabezas de decisión entrenadas y fusionadas con un adaptador LoRA. El resultado es un modelo que, dada una pregunta estructurada y un contexto, produce una distribución de probabilidad sobre las opciones del llamante, una puntuación de rúbrica o un valor tipado (enum, booleano, número, fecha o span del documento). La calibración final se ajustó exclusivamente sobre validación (n=515) con temperatura T=0.9158, `abstain_confidence`=0.3462, `abstain_margin`=0.03 y `present_threshold`=0.5; el conjunto de test congelado nunca se usó para el ajuste.

El entrenamiento cubre clasificación, enrutamiento, decisiones documentales, puntuación de rúbrica y extracción con esquema. Los datos de lectura de documentos y rúbrica son solo en inglés; los datos de decisión no ingleses son en su mayoría enunciados cortos estilo asistente. La extracción en chino y japonés no tiene datos de entrenamiento. No se documentan en la información disponible detalles sobre volumen total de tokens, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación determinista sobre opciones proporcionadas por el llamante (choice-N).
- Enrutamiento de consultas y utterances cortas hacia acciones o categorías.
- Decisiones documentales: responder preguntas estructuradas sobre un documento de entrada.
- Puntuación de rúbrica ordenada (aunque es la familia más débil medida).
- Extracción tipada con esquema en tiempo de ejecución: enum, booleano, número, fecha y span literal del documento.
- Hasta 50 preguntas paralelas sobre un mismo documento.
- Abstención como salida de primera clase: los campos ausentes se devuelven como ausentes.
- Capacidades multilingües limitadas: en, zh, es, fr, de, ja, con extracción fiable solo en inglés y parcialmente en es/fr/de.
- Sin soporte de tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica utterances cortas hacia el departamento o flujo correcto con una precisión medida del 0,9625 en la familia de routing, adecuado por su calibración y bajo coste por decisión.
- Clasificación de tickets o correos en pipelines de triaje: asigna categorías de un conjunto cerrado con probabilidades calibradas (ECE en torno a 0,03 en test), lo que permite umbrales de confianza fiables.
- Extracción de campos estructurados de contratos o facturas: recupera valores tipados (fechas, importes, enums) anclados a spans literales, con detección fiable de presencia/ausencia (0,938) aunque la coincidencia exacta sea débil (0,146).
- Decisiones documentales por lotes: responde hasta 50 preguntas sobre un mismo documento en una sola pasada, útil para revisiones de cumplimiento o extracción masiva de metadatos.
- Filtro de abstención en pipelines de datos: al devolver ausente lo que no está en el documento, evita propagar valores inventados a sistemas posteriores.
- Despliegue local de bajo coste: con FP16 en una Tesla T4 y latencia mediana de 0,045 s por decisión con batching, encaja en entornos con requisitos de privacidad o sin acceso a APIs cerradas.
- Enrutamiento multilingüe zero-shot: cobertura medida en 15 idiomas adicionales del modelo base con precisión 0,945 para utterances cortas, útil en sistemas de routing global.

## Benchmarks y rendimiento

Test privado congelado (n=1.130 decisiones):

| Métrica (test) | Baseline sin entrenar | Rho1 |
|---|---:|---:|
| Exactitud | 0,6885 | 0,7248 |
| ECE calibrado (10 bins) | 0,0332 | 0,0302 |
| Brier calibrado | 0,4315 | 0,3662 |
| NLL calibrado | 0,8636 | 0,7139 |

Por familia (test): routing n=400 acc 0,9625; document n=150 acc 0,84; classification n=500 acc 0,57; rubric n=80 acc 0,2875, MAE 0,996. Consistencia ante permutación 0,8167. Extracción (slice congelado aparte): exact match 0,146, span F1 0,407, precisión present/absent 0,938, frente a un techo estructural de exact match de 0,478.

Benchmarks externos (15.295 decisiones, FP16, T=0,9159):

| Categoría | Exactitud | ECE | n | Protocolo / contaminación |
|---|---:|---:|---:|---|
| JevBench público | 0,6837 | 0,0683 | 196 | subconjunto público, limpio |
| Kev transfer-v4 | 0,7385 | 0,0639 | 654 | limpio |
| typed-decisions | 0,5305 | 0,0760 | 2.000 | limpio; gold sintético |
| BANKING77 | 0,9124 | 0,0703 | 2.933 | choice-8, etiquetas vistas en entrenamiento |
| CLINC150+OOS | 0,9587 | 0,0828 | 5.356 | choice-8, etiquetas vistas en entrenamiento |
| MASSIVE zero-shot | 0,8500 | 0,0348 | 600 | choice-8 |
| When2Call | 0,3625 | 0,0772 | 3.556 | choice-4, limpio |

Versiones safetensors (mismo test congelado):

| Versión | Tamaño | Exactitud | ECE | Veredicto |
|---|---:|---:|---:|---|
| fp16 | 7,73 GB | 0,7257 | 0,0317 | referencia, recomendada |
| int8_g128 | 4,56 GB | 0,7257 | 0,0320 | aprobada estrictamente |
| bf16 | 7,73 GB | 0,7239 | 0,0295 | aprobada estrictamente |
| fp32 | 15,40 GB | 0,7248 | 0,0302 | aprobada; cota superior de merge |
| fp8_e4m3 | 4,51 GB | 0,7283 | 0,0350 | aprobada laxamente |
| fp8_e5m2_sim | 4,51 GB | 0,7204 | 0,0337 | solo simulación, no servible |
| int4_g128_rtn | 3,00 GB | 0,6920 | 0,0280 | falla la puerta, no usar |

Velocidad (FP16, Tesla T4, medida): latencia mediana por decisión con batching 0,045 s; ejemplo corto individual 0,071 s; contexto largo individual (1.169 tokens) 0,94 s.

## Requisitos de hardware

- VRAM estimada: FP16/BF16 en torno a 7,73 GB de pesos; INT8 y FP8 en torno a 4,5 GB; FP32 15,40 GB. La VRAM total debe sumar activaciones y overhead de runtime.
- GPU recomendadas: Tesla T4 medida y suficiente para FP16; A100, H100 o L40S para mayor throughput; RTX 4090 y GPUs consumer de 12-24 GB válidas para FP16 e INT8.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más para FP16 (con margen ajustado) y 6 GB o más para INT8/FP8.
- Opciones de despliegue: transformers (librería declarada); al distribuirse solo en safetensors, no hay soporte nativo de llama.cpp, Ollama ni GGUF. No se documenta soporte de vLLM o TGI.
- Latencia y throughput: mediana de 0,045 s por decisión con batching en T4; 0,071 s en ejemplo corto individual; 0,94 s en contexto de 1.169 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rho1 | 3.8B | no disponible | Decisión estructurada, calibrada, con abstención | Apache 2.0 | Safetensors en HF |
| Phi-4-mini-instruct (base) | 3.8B | no disponible | Generación de texto e instrucciones | MIT | HF, múltiples formatos |
| Modelos de decisión cerrados de mayor tamaño | no disponible | no disponible | Decisión estructurada | Propietaria | API |

Rho1 pierde frente a modelos de decisión cerrados o de mayor tamaño en las categorías plenamente comparables (typed-decisions, When2Call). Sus ventajas son calibración, determinismo, abstención, preguntas paralelas y ejecución local.

## Limitaciones y advertencias

- No es un generador de texto: no sirve para chat, generación libre ni moderación de contenido.
- No debe usarse para decisiones de riesgo financiero.
- La familia de rúbrica es la más débil: exactitud 0,2875, por debajo del baseline sin entrenar en exactitud, aunque el MAE mejora.
- La extracción tipada exacta es débil (exact match 0,146); la detección de presencia/ausencia es mucho más fiable (0,938).
- Consistencia ante permutación de opciones 0,8167: el orden de las opciones cambia aproximadamente una respuesta de cada cinco.
- Extracción en chino y japonés sin datos de entrenamiento: no reclamar esa capacidad.
- Extracción en español, francés y alemán más débil y menos probada que en inglés, y no sobre prosa general.
- Lectura de documentos y rúbrica entrenadas solo en inglés.
- La cobertura zero-shot en 15 idiomas se midió solo para routing de utterances cortas, no para documentos, rúbrica ni extracción; cs y uk no se midieron.
- INT4 g128 RTN falla la puerta de calidad y no debe tratarse como equivalente a FP16.
- Algunos benchmarks externos usan protocolos no comparables con la literatura de etiqueta completa (BANKING77 y CLINC150 con choice-8 y etiquetas vistas en entrenamiento).
- Riesgo de alucinación mitigado por la abstención, pero no eliminado; verificar umbrales de confianza en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FataLabs/Rho1
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
