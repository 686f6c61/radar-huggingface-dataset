# eqlx-ai/eqlx-Bilge-9B-Finans-LoRA

## Resumen

eqlx-Bilge-9B-Finans-LoRA es un adaptador LoRA de tipo PEFT desarrollado por eqlx que especializa el modelo base turco Bilge-9B-base (de TÜBİTAK BİLGEM) en la extracción de información estructurada y la respuesta a preguntas sobre documentos financieros en turco. El adaptador no incluye los pesos completos del modelo base: con 378 MB de tamaño, se aplica sobre Bilge-9B-base, que debe descargarse por separado tras aceptar su licencia. Resuelve un problema concreto: la lectura fiable de comunicaciones KAP (el sistema turco de divulgación de información material) y otros documentos financieros, convirtiendo cifras, riesgos y garantías dispersas en JSON estructurado.

La propuesta de valor se apoya en métricas medidas sobre 155 comunicaciones KAP reales: el número de datos mal extraídos baja de 156 a 58 sobre 1.662 campos, los documentos leídos sin error pasan del 53% al 72% y las respuestas correctas sobre el documento suben del 51% al 76%. El adaptador está entrenado con un corpus sintético propio de 55.696 ejemplos y 81.206 respuestas, sin datos de clientes ni comunicaciones KAP reales en el entrenamiento.

Es relevante ahora porque demuestra un patrón de especialización vertical barato (un adaptador de menos de 400 MB) sobre un modelo soberano turco de 9B parámetros, con despliegue en servidor propio y un enfoque explícito en la abstención: el 63% de los campos de los ejemplos de extracción están deliberadamente vacíos para enseñar al modelo a no inventar datos ausentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Bilge-9B-base |
| Parámetros totales | no disponible (adaptador de 378 MB; el modelo base es de 9B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta mediante PEFT sobre Bilge-9B-base, un transformer decoder-only de 9B parámetros. El repositorio solo contiene los pesos LoRA (0,4 GB), de modo que la inferencia requiere cargar el modelo base en bfloat16 y aplicar el adaptador con `PeftModel.from_pretrained`. La model card no detalla el rango del adaptador ni qué módulos se adaptan.

El entrenamiento se realizó sobre un dataset sintético diseñado desde cero: 55.696 ejemplos distintos y 81.206 respuestas. La metodología invierte el orden habitual: primero se define una empresa ficticia coherente (balance, créditos, socios, garantías y riesgos) y después se genera el texto a partir de esos datos, de forma que la respuesta correcta se conoce a priori y no se infiere del documento. Se cubren siete tipos de documento (balance y cuenta de resultados, informe de actividad, declaración de situación especial, nota de prensa, noticia periodística, nota de analista de crédito y solicitud de préstamo), múltiples formatos numéricos ("566,7 mn TL", "270.971 bin TL", pérdidas entre paréntesis, TL, dólar y euro), trampas deliberadas (cifras del ejercicio anterior, préstamos cancelados, negaciones como "no existe litigio") y ocho categorías de riesgo (concordato, impago, litigio, sanción fiscal, opinión de auditor condicionada, incertidumbre de continuidad, concentración de clientes y riesgo de tipo de cambio). El 63% de los campos de los ejemplos de extracción se dejaron vacíos a propósito para entrenar la abstención. El dataset no se publica y no se especifican detalles de RLHF o DPO.

## Capacidades

- Extracción de información financiera a JSON estructurado: ingresos, beneficio, deuda, préstamos, garantías, socios y riesgos.
- Respuesta a preguntas sobre el documento (document question answering) con grounding en el texto aportado.
- Manejo de formatos numéricos turcos heterogéneos: millones, miles, paréntesis para pérdidas, liras, dólares y euros.
- Abstención calibrada: omite campos ausentes en lugar de inventarlos.
- Discriminación de trampas documentales: cifras del ejercicio anterior, préstamos cerrados, negaciones ("no incurrió en impago") que no deben registrarse como riesgo.
- Clasificación de ocho tipos de riesgo financiero.
- Uso conversacional mediante plantilla de chat (`apply_chat_template`).
- Idiomas: turco como idioma principal de trabajo; inglés declarado en los metadatos.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Concesión de crédito: extraer de la carta de solicitud los préstamos vigentes, vencimientos y garantías en una lista JSON que alimente el sistema de scoring, evitando la lectura manual de cada expediente.
- Análisis financiero: volcar a una tabla los ingresos, EBITDA, deuda y patrimonio recogidos en el texto de un informe, con normalización automática de unidades (millones, miles).
- Relaciones con inversores e investigación: localizar en una declaración de empresa la información sobre préstamos, participaciones y riesgos para alimentar notas de research.
- Cumplimiento y seguimiento regulatorio: procesar comunicaciones KAP y marcar automáticamente las que contengan riesgos de las ocho categorías entrenadas (concordato, impago, sanción fiscal, etc.).
- Despliegue en servidor propio: al ejecutarse en infraestructura interna con unos 20 GB de VRAM, permite procesar documentos confidenciales sin enviarlos a la nube.
- Primera pasada con revisión humana: el modelo hace la lectura inicial y el especialista valida, reduciendo el tiempo de triaje en equipos de análisis de crédito.
- Extracción de datos para bases de datos financieras: poblar un almacén estructurado a partir de notas de prensa y notas de analista con formato libre.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 155 comunicaciones KAP reales (no usadas en entrenamiento):

| Métrica | Bilge-9B-Base | Con LoRA eqlx |
|---|---|---|
| Datos mal extraídos (sobre 1.662 campos) | 156 | 58 |
| Documentos leídos sin error | 53% | 72% |
| Respuestas correctas sobre el documento | 51% | 76% |

Ejemplo cualitativo del autor sobre un documento sintético no visto en entrenamiento: el modelo base multiplicó por diez los ingresos (5.667.000.000 frente a 566.700.000) y los pasivos totales (2.863.000.000 frente a 286.300.000), no detectó el riesgo de sanción fiscal y el adaptador corrigió ambos importes y sí identificó la sanción. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para el modelo base en bfloat16 más el adaptador (según la model card).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs de 24 GB en adelante son el mínimo práctico.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090; con cuantización del modelo base cabría en GPUs de 16 GB, aunque el adaptador no documenta recetas de cuantización.
- Opciones de despliegue: transformers (>=5) + peft + accelerate, según el ejemplo oficial; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| eqlx-Bilge-9B-Finans-LoRA | LoRA sobre Bilge-9B | 9B (base) | no disponible | Extracción financiera en turco | bilge-community-1.0 |
| Bilge-9B-base | Modelo base | 9B | no disponible | Propósito general en turco | bilge-community-1.0 |
| Alternativas especializadas en finanzas en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se distribuye el adaptador: es imprescindible descargar Bilge-9B-base y aceptar previamente su licencia en Hugging Face.
- El modelo está especializado en turco; el rendimiento en inglés u otros idiomas no está medido.
- Entrenado exclusivamente con datos sintéticos: puede degradarse ante estilos documentales reales no representados (escaneos, tablas complejas, OCR ruidoso).
- Riesgo de alucinación persistente: aunque se entrena la abstención, un 28% de documentos siguen leyéndose con algún error y un 24% de preguntas se responden incorrectamente; requiere validación humana en producción.
- Licencia bilge-community-1.0: conviene revisar el texto completo antes de uso comercial; el autor no especifica restricciones concretas en la model card.
- Sin relación ni respaldo de TÜBİTAK o TÜBİTAK BİLGEM; el nombre "Bilge" se usa solo como referencia al modelo base.
- El dataset de entrenamiento y la instrucción de extracción (`cikarim_talimati.txt`) determinan el formato de salida: usar otras instrucciones puede degradar la calidad del JSON.
- No se documentan contexto máximo, cuantizaciones soportadas ni latencias, lo que dificulta planificar despliegues a gran escala.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa todavía inexistentes.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/eqlx-ai/eqlx-Bilge-9B-Finans-LoRA
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del autor: https://eqlx.ai/tr
