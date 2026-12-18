# ArushVS/em-credit-stress-extractor-lora

## Resumen

`em-credit-stress-extractor-lora` es un adaptador LoRA de QLoRA, desarrollado por el usuario ArushVS, que ajusta el modelo base `unsloth/Qwen3-8B-unsloth-bnb-4bit` (una versión cuantizada en 4 bits de Qwen3-8B) para la extracción estructurada de señales de estrés crediticio en mercados emergentes, tanto de deuda soberana como corporativa. El adaptador se entrenó con 319 ejemplos sintéticos validados contra un esquema JSON, con un 18,8 % de casos negativos benignos, usando Unsloth + QLoRA con rango 16 y `lora_alpha=16` en FP16 sobre una GPU T4 durante 2 épocas, alcanzando una pérdida final de entrenamiento de 0,405.

El modelo resuelve un problema muy concreto de análisis financiero: convertir informes o extractos textuales de crédito en mercados emergentes en salidas JSON estructuradas que indiquen si existe estrés crediticio, su categoría y la evidencia textual literal que lo respalda. Su relevancia radica en que demuestra que un ajuste LoRA de bajo coste sobre un modelo de 8B puede mejorar la precisión de categorización (del 82,4 % al 88,2 % en la evaluación held-out) manteniendo un 100 % de validez de esquema y una verificabilidad determinista de la evidencia mediante coincidencia exacta de subcadenas.

El repositorio ocupa 0,2 GB, lo que confirma que se distribuye únicamente el adaptador (no los pesos completos del modelo base), y se publica bajo licencia Apache 2.0. No consta información sobre idiomas soportados ni sobre la pipeline declarada en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA entrenado mediante QLoRA |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); adaptador entrenado en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Qwen3-8B-unsloth-bnb-4bit`, una versión del transformer decoder-only Qwen3-8B cuantizada en 4 bits para reducir el consumo de memoria. El ajuste se realizó con QLoRA mediante la librería Unsloth, con rango `r=16`, `lora_alpha=16`, precisión FP16 y una GPU T4. El conjunto de entrenamiento consta de 319 ejemplos sintéticos validados contra un esquema, con un 18,8 % de casos negativos benignos (sin estrés), y se entrenó durante 2 épocas hasta una pérdida final de entrenamiento de 0,405.

No se documenta en la información disponible la composición detallada del dataset, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es de tipo aplicado: el ajuste está orientado a la extracción estructurada con evidencia literal verificable, lo que permite evaluar la fidelidad de las citas de forma determinista comprobando si el campo `evidence_quote` aparece como subcadena exacta en el texto de entrada.

## Capacidades

- Extracción estructurada de señales de estrés crediticio en deuda soberana y corporativa de mercados emergentes, con salida en JSON validado contra esquema.
- Detección binaria de estrés crediticio (con casos negativos benignos contemplados en el entrenamiento).
- Clasificación del estrés en categorías específicas (precisión exacta del 88,2 % en la evaluación held-out).
- Extracción de evidencia textual literal (`evidence_quote`) verificable por coincidencia exacta de subcadena en el texto de entrada.
- Generación de salida JSON con un 100 % de validez de esquema en la evaluación held-out.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Análisis automatizado de informes de crédito soberano: el modelo procesa extractos de informes de deuda de mercados emergentes y devuelve un JSON con la detección de estrés, su categoría y la cita literal que lo respalda, lo que facilita la revisión humana posterior.
- Monitorización de carteras de renta fija corporativa: integrado en un pipeline que recibe boletines y notas de analistas, el adaptador permite clasificar automáticamente eventos de estrés por emisor y alimentar alertas.
- Verificación de evidencia en flujos de compliance: al exigir que la evidencia sea una subcadena exacta del texto de entrada, la salida es auditable de forma determinista, lo que resulta adecuado para procesos con trazabilidad documental.
- Enriquecimiento de bases de datos de riesgo: la salida JSON con esquema fijo permite insertar directamente los resultados en tablas estructuradas sin post-procesado complejo.
- Prototipado rápido de extracción de señales financieras: al ser un adaptador LoRA sobre un modelo de 8B, puede desplegarse con requisitos de hardware moderados para validar la viabilidad de un caso de uso antes de invertir en un modelo mayor.
- Filtrado de documentos relevantes en grandes volúmenes: el modelo puede usarse como primera etapa para descartar extractos sin estrés (casos negativos benignos) antes de un análisis más profundo.
- Investigación académica sobre extracción estructurada con evidencia verificable: el enfoque de evaluación determinista de la groundedness sirve como referencia metodológica para otros dominios.

## Benchmarks y rendimiento

Evaluación held-out sobre 17 informes reales de crédito en mercados emergentes, con decodificación greedy determinista:

| Metrica (n = 17) | Base Qwen3-8B | LoRA ajustado |
|---|---:|---:|
| Validez de esquema JSON (%) | 100,0 % | 100,0 % |
| F1 de detección de estrés | 1,0 | 1,0 |
| Precisión exacta de categoría de estrés (%) | 82,4 % | 88,2 % |
| Groundedness de evidencia literal (%) | 90,9 % | 90,9 % |
| Latencia media (s/extracto) | 7,27 s | 6,83 s |

La groundedness se comprueba determinísticamente verificando si los valores no nulos de `evidence_quote` aparecen como subcadenas literales exactas en el informe de entrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen3-8B en 4 bits, el modelo base cuantizado requiere del orden de 5-6 GB de VRAM, más el adaptador LoRA (repositorio de 0,2 GB).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4 en FP16 con QLoRA; para inferencia son suficientes GPUs con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (por ejemplo, RTX 3070, RTX 4060 Ti 16 GB, RTX 4090), aunque no se documenta confirmación explícita.
- Opciones de despliegue: no se documentan opciones específicas en la información disponible; al ser un adaptador LoRA sobre un modelo cuantizado en 4 bits, las opciones habituales serían vLLM, llama.cpp u Ollama con el modelo base correspondiente, pero no hay confirmación en la model card.
- Latencia y throughput: latencia media de 6,83 s por extracto con decodificación greedy en la evaluación held-out (7,27 s para el modelo base); no se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-credit-stress-extractor-lora` (este) | Adaptador LoRA sobre Qwen3-8B | No disponible | Precisión de categoría 88,2 %; F1 de estrés 1,0; groundedness 90,9 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Base Qwen3-8B (sin ajuste) | 8B | No disponible | Precisión de categoría 82,4 %; F1 de estrés 1,0; groundedness 90,9 % | Apache 2.0 | Hugging Face |
| `unsloth/Qwen3-8B-unsloth-bnb-4bit` | 8B (4 bits) | No disponible | Modelo base cuantizado sobre el que se entrena el adaptador | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables específicos de extracción de estrés crediticio en mercados emergentes.

## Limitaciones y advertencias

- El conjunto de entrenamiento es sintético y pequeño (319 ejemplos), lo que limita la generalización a distribuciones reales no representadas.
- La evaluación held-out se realizó sobre solo 17 informes, una muestra muy pequeña que no permite extraer conclusiones estadísticamente robustas.
- La groundedness del 90,9 % implica que aproximadamente un 9 % de las evidencias extraídas no son coincidencias literales exactas en el texto de entrada, lo que exige validación posterior en producción.
- La precisión exacta de categoría del 88,2 % deja un margen de error relevante para aplicaciones de decisión crediticia automatizada.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-8B y del adaptador antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se documenta la pipeline de inferencia ni el formato exacto de prompt esperado, lo que puede dificultar la integración directa.

## Enlaces

- Hugging Face: https://huggingface.co/ArushVS/em-credit-stress-extractor-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
