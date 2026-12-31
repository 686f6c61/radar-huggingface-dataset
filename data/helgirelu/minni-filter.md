# helgirelu/minni-filter

## Resumen

`minni-filter` es un modelo de etiquetado de tokens (token classification) especializado en la detección de información personal identificable (PII) y secretos en textos multilingües. Lo desarrolla ReLU ehf. y se publica bajo la cuenta de Hugging Face de helgirelu, como el componente neuronal del programa homónimo `minni-filter`, escrito en Rust y publicado en GitHub.

El modelo parte de `hotchpotch/bekko-embedding-v1-a25m` (MIT) y se reentrena para reconocer nombres, direcciones, teléfonos, números de identidad, fechas de nacimiento y secretos en 28 idiomas, con especial atención al islandés. Su propuesta diferencial es el despliegue: un único archivo de 160 MB con pesos en 8 bits que se ejecuta en CPU sin Python ni GPU, integrándose en un binario Rust para anonimización conforme a RGPD en entornos donde no es viable levantar un stack de Python con Transformers.

Es relevante ahora porque cubre un hueco práctico: la anonimización PII en producción suele requerir modelos grandes o servicios en la nube, y este modelo ofrece un artefacto autocontenido y ligero con resultados declarados superiores a DeTars-PII, GLiNER2-PII y el filtro de OpenAI en las métricas de la model card, aunque buena parte de esos datos provienen del propio autor y de conjuntos de evaluación parcialmente solapados con el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de `hotchpotch/bekko-embedding-v1-a25m`, ajustado para token classification |
| Parametros totales | no disponible (pesos en 8 bits; archivo de 160 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en 8 bits (INT8) en un archivo propio; no se ofrecen otras cuantizaciones |
| Idiomas soportados | 28: is, en, da, sv, no, fi, de, nl, fr, es, pt, it, pl, cs, sk, sl, hr, hu, ro, bg, el, et, lv, lt, ga, mt |
| Licencia | CC BY-SA 4.0 para el archivo del modelo; MIT para el programa |
| Formato de pesos | formato propio del programa minni-filter; Transformers no puede cargarlo (no hay GGUF ni safetensors estándar) |

## Arquitectura y entrenamiento

El modelo se construye sobre `hotchpotch/bekko-embedding-v1-a25m`, un encoder de tamaño reducido (la denominación a25m apunta a unos 25 millones de parámetros en el modelo base, aunque el dato exacto no está confirmado en la información disponible). Sobre esa base se realiza un ajuste fino para token classification con etiquetas de PII, cuantizado posteriormente a 8 bits para reducir el peso a un único archivo de 160 MB.

El entrenamiento combina conjuntos públicos, registros públicos de direcciones y textos sintéticos: `ai4privacy/pii-masking-openpii-1m`, `nvidia/Nemotron-PII`, `gretelai/synthetic_pii_finance_multilingual`, `tartuNLP/EstNER`, `danrun/WikiNER-fr-gold` y `danish-foundation-models/icelandic-dynaword`. Los nombres islandeses se aprendieron de MIM-GOLD-NER (Ingólfsdóttir, Guðjónsson y Loftsson), y la lista de nombres y calles islandesas procede de BÍN del Instituto Árni Magnússon. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO, algo poco habitual en un modelo de etiquetado.

La innovación técnica no está en la arquitectura sino en el empaquetado: el modelo se distribuye como el motor de un binario Rust autocontenido que corre en CPU, sin Python ni tarjeta gráfica, y que combina las predicciones del modelo con patrones deterministas del programa para cubrir direcciones, teléfonos y números de identidad.

## Capacidades

- Detección de nombres de personas en 28 idiomas, con refuerzo específico para islandés.
- Detección de direcciones postales, teléfonos y números de identificación.
- Detección de fechas de nacimiento y de secretos (credenciales, claves) según la descripción de la model card.
- Etiquetado de entidades para anonimización mediante reemplazo con marcadores (`[Name-1]`, `[Address-1]`, `[Phone-1]`, etc.), según el ejemplo de la model card.
- Combinación de predicciones neuronales con reglas del programa para mejorar la cobertura.
- Ejecución en CPU sin dependencias de Python ni GPU.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo discriminativo de etiquetado.

## Casos de uso

- Anonimización de documentos antes de enviarlos a un LLM externo: el modelo marca nombres, direcciones y teléfonos para sustituirlos por marcadores y evitar fugas de datos en prompts de terceros.
- Cumplimiento RGPD en servicios backend: integrado en un binario Rust, permite filtrar PII en logs y en texto libre de usuarios sin añadir un stack de Python ni servicios en la nube.
- Desidentificación de registros clínicos o financieros: los datos sintéticos de `gretelai/synthetic_pii_finance_multilingual` y `nvidia/Nemotron-PII` cubren entidades típicas de estos dominios, útiles para preprocesar expedientes antes de analítica.
- Limpieza de logs y trazas de aplicaciones: al ejecutarse en CPU y con un único archivo, encaja en pipelines de ingestión donde no hay GPU disponible.
- Anonimización de correos y formularios de atención al cliente: el ejemplo de la model card muestra sustitución de nombres, direcciones y teléfonos en texto libre en varios idiomas europeos.
- Procesamiento de textos en islandés y otros idiomas escandinavos: es el caso donde el modelo declara un mayor salto frente a alternativas (96,3 sobre 10,6 del filtro de OpenAI en nombres islandeses marcados por personas, según el autor).
- Filtrado previo en datasets para entrenamiento o publicación: se usaría como paso de preprocesado antes de liberar corpus que puedan contener PII.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a "detalles ocultos de 100" (porcentaje de entidades PII ocultas completamente) combinando el modelo con los patrones del programa:

| Tarea | minni-filter | DeTars-PII | GLiNER2-PII | Filtro de OpenAI |
|---|---|---|---|---|
| Nombres, cinco conjuntos públicos de test | 98,8 | 90,4 | 88,9 | 82,6 |
| Nombres, 14 idiomas, marcados por personas | 93,7 | 90,4 | 85,8 | 26,4 |
| Nombres, islandés, marcados por personas | 96,3 | 92,6 | 91,6 | 10,6 |
| Direcciones reales, 37 países | 99,8 | 93,9 | 88,3 | 55,2 |
| Teléfonos, 138 países | 99,3 | 95,3 | 94,2 | 92,8 |

Advertencias sobre estas cifras: el autor indica que algunos conjuntos de test se parecen a los textos de entrenamiento, y remite a `filter/docs/results.md` para ver qué resultados son más fiables y dónde otros modelos son mejores. No hay resultados publicados de MMLU, HumanEval, GSM8K ni benchmarks generativos, dado que no es un modelo generativo.

## Requisitos de hardware

- Inferencia en CPU ordinaria: el autor afirma explícitamente que funciona en un procesador normal sin GPU ni Python.
- Tamaño en disco: un único archivo de 160 MB con pesos en 8 bits; el repositorio ocupa 0,2 GB.
- VRAM: no aplica en el modo previsto (CPU); no se publican requisitos para ejecución en GPU.
- GPU recomendadas: no disponible; el modelo no está pensado para GPU.
- Despliegue: binario `minni-filter` de Rust (repositorio `knotwerk/minni`); el archivo no es cargable por Transformers, por lo que no hay soporte documentado en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | Licencia | Formato / despliegue | Rendimiento declarado |
|---|---|---|---|---|---|
| minni-filter | Token classification PII | 28 | CC BY-SA 4.0 (modelo), MIT (programa) | Archivo propio de 8 bits, binario Rust en CPU | Ver tabla de benchmarks |
| DeTars-PII | Detección PII | no disponible | no disponible | no disponible | Por debajo de minni-filter en las cinco métricas del autor |
| GLiNER2-PII | Detección PII basada en GLiNER | no disponible | no disponible | no disponible | Por debajo de minni-filter en las cinco métricas del autor |
| Filtro PII de OpenAI | Servicio/filtro propietario | no disponible | Propietaria | API en la nube | Muy inferior en nombres multilingües e islandés según el autor |

Los datos de los tres comparadores proceden de la propia model card y del documento de resultados del autor; no se dispone de cifras independientes ni de especificaciones técnicas detalladas de esas alternativas.

## Limitaciones y advertencias

- Sesgos: el modelo está fuertemente reforzado en islandés y en tipologías de nombres escandinavos; el rendimiento en otros idiomas marcados por personas (93,7 %) es inferior al de conjuntos públicos (98,8 %), lo que sugiere sensibilidad al estilo del texto.
- Riesgo de falso negativo: el propio autor advierte de que ningún filtro lo encuentra todo y recomienda revisar una muestra de los textos propios antes de confiar en el modelo.
- Solapamiento train/test: algunos conjuntos de evaluación son similares a los datos de entrenamiento; las cifras pueden sobreestimar el rendimiento en producción.
- Contexto: no se especifica la longitud máxima de contexto; los textos largos pueden requerir troceado.
- Licencia: CC BY-SA 4.0 impone atribución y compartir-igual sobre el archivo del modelo, lo que puede afectar a productos derivados; el programa es MIT. Verificar compatibilidad en uso comercial.
- Formato propietario: no es cargable por Transformers ni por los servidores de inferencia habituales, lo que limita su integración a quien use el binario `minni-filter`.
- Secretos detectados: no se detallan métricas específicas para la detección de secretos ni tipos de credenciales cubiertos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación externa.

## Enlaces

- [Modelo en Hugging Face: helgirelu/minni-filter](https://huggingface.co/helgirelu/minni-filter)
- [Programa minni-filter (Rust) en GitHub](https://github.com/knotwerk/minni/tree/main/filter)
- [Repositorio minni](https://github.com/knotwerk/minni)
- [Resultados detallados](https://github.com/knotwerk/minni/blob/main/filter/docs/results.md)
- [Modelo base: hotchpotch/bekko-embedding-v1-a25m](https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m)
- [MIM-GOLD-NER (Instituto Árni Magnússon)](http://hdl.handle.net/20.500.12537/230)
- [Beygingarlýsing íslensks nútímamáls (BÍN)](https://bin.arnastofnun.is)
