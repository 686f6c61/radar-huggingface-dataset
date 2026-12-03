# ambitionmagician/drbrentallenjensen-sewing

## Resumen

drbrentallenjensen-sewing es un modelo de lenguaje especializado en costura y confeccion historica, desarrollado por el Dr. Brent Allen Jensen dentro de su linea de investigacion "Radical Blueprinting Research" y de la coleccion "Deep Archives" (Forgotten Crafts #3). Se trata de un ajuste fino mediante LoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros, entrenado sobre 155.207 palabras extraidas de tres libros de costura y sastreria de dominio publico.

El modelo no pretende competir en capacidades generales: su objetivo es responder preguntas sobre construccion de prendas, cortes, ajustes, costura a mano y a maquina, remiendos domesticos y la terminologia de epoca de la sastreria historica, usando el lenguaje de las propias costureras que escribieron los manuales. Segun la model card, sus respuestas son notablemente mas directas que las del modelo base: la longitud media de respuesta cae de unos 598 caracteres a unos 171 en el conjunto de examen.

Es relevante como ejemplo de especializacion de bajo coste sobre un modelo pequeno (1.5B) y de metodologia de evaluacion rigurosa con preguntas selladas (el 15% final de cada libro se reservo antes del entrenamiento, con cero filtracion verificada). Se distribuye en formato GGUF bajo licencia Apache 2.0, con 272 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino LoRA (q/v, r8, alpha 16) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct; el valor no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos GGUF; no se detallan los niveles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); tamano del repo 1.0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros, y se ajusta mediante LoRA con rango 8 y alpha 16 aplicado a las proyecciones de query y value. El entrenamiento consistio en 175 actualizaciones sobre un corpus de 155.207 palabras procedentes de tres libros verificados de dominio publico sobre costura, sastreria y labores de aguja. No se menciona el uso de RLHF ni DPO; el proceso descrito es un ajuste supervisado sobre el corpus.

La innovacion metodologica destacable no esta en la arquitectura sino en la evaluacion: el ultimo 15% de cada libro fuente se reservo antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen de 50 preguntas estuvo presente en los datos de entrenamiento (filtracion cero, verificada). El modelo se entreno y examino en diciembre de 2026.

## Capacidades

- Generacion de texto conversacional en ingles sobre costura y sastreria historica.
- Respuesta a preguntas sobre construccion de prendas: entretelas, costuras, cortes y ajustes.
- Tecnica de costura a mano y practica temprana de costura a maquina.
- Remiendo domestico y conservacion de prendas.
- Terminologia de epoca de la sastreria y la costura.
- Estilo de respuesta conciso y directo (longitud media reducida de ~598 a ~171 caracteres frente al base).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Consulta de referencia para recreacion historica: el modelo responde con la terminologia y las tecnicas de los manuales de epoca, util para recreadores, vestuaristas de teatro y museos que necesitan vocabulario y metodos historicos.
- Asistente de sastreria domestica: respuestas breves y directas sobre ajustes, entretelas y remiendos, adecuadas para consultas rapidas en taller.
- Apoyo a la docencia de costura: el modelo puede explicar tecnicas de costura a mano y a maquina con el lenguaje de los manuales, sirviendo como material de consulta para formadores.
- Documentacion y catalogacion de archivos textiles: ayuda a interpretar terminos antiguos de costura y a redactar descripciones coherentes con la literatura de epoca.
- Generacion de contenido editorial especializado: borradores de articulos o guias sobre labores de aguja historicas, con estilo conciso y terminologia consistente.
- Prototipado de asistentes conversacionales de nicho: al ser un GGUF de 1,5B, puede desplegarse en local para experimentar con especializacion de dominio a bajo coste, por ejemplo en un chatbot de una merceria o tienda de labores.

## Benchmarks y rendimiento

Resultados del examen sellado de 50 preguntas publicado en la model card:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| F1 medio | 0,129 | 0,270 |
| Categoria de cantidades (F1) | 0,156 | 0,411 |
| Comparacion cara a cara (victorias/derrotas/empates) | — | 34 / 9 / 7 frente al base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un modelo de 1,5B en GGUF, las cuantizaciones de 4 bits suelen ocupar alrededor de 1 GB de pesos, aunque la model card no detalla los niveles incluidos.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: si, por el tamano del modelo (1,5B); no se detallan modelos concretos.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-sewing`), llama.cpp y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| drbrentallenjensen-sewing | 1,5B | no disponible | Costura historica (LoRA sobre Qwen2.5) | Apache 2.0 |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible en la informacion | Proposito general, instrucciones | Apache 2.0 |
| drbrentallenjensen-woodwork | no disponible | no disponible | Carpinteria historica (misma linea) | no disponible |
| drbrentallenjensen-metalwork | no disponible | no disponible | Metalurgia historica (misma linea) | no disponible |

Las fichas de los modelos hermanos de la linea Deep Archives se citan en la model card, pero no se aportan sus especificaciones detalladas.

## Limitaciones y advertencias

- El modelo solo responde en ingles; no soporta castellano ni otros idiomas.
- Riesgo de alucinacion: al ser un ajuste sobre un corpus pequeno de 155.207 palabras, puede generar detalles plausibles pero incorrectos sobre tecnicas no cubiertas por los libros.
- Sesgos de epoca: los manuales fuente preceden a las normas modernas; el contenido sobre tintes, mordientes y quimica de quitamanchas (bencina, cloruro de cal, aguarras, amoniaco) es registro historico, nunca consejo actual. No debe seguirse como practica vigente.
- Ambito muy restringido: fuera de costura y sastreria historica, su rendimiento sera inferior al del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del contenido historico.
- No se detallan los niveles de cuantizacion incluidos ni la longitud de contexto efectiva del GGUF; conviene verificarlo antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sewing
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ejecucion con Ollama: `ollama run ambitionmagician/drbrentallenjensen-sewing`
- Modelos hermanos de la linea (citados en la model card): drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite (sin URL directa en la informacion proporcionada)
- Paper, blog o repositorio adicional: no disponibles en la informacion proporcionada.
