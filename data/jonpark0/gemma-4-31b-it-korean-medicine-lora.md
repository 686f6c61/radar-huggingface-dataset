# jonpark0/gemma-4-31B-it-korean-medicine-lora

## Resumen

`jonpark0/gemma-4-31B-it-korean-medicine-lora` es un adaptador LoRA publicado en Hugging Face que especializa `google/gemma-4-31B-it` en literatura y terminologia de medicina tradicional coreana (한의학). El autor, jonpark0, lo entrena sobre 32.000 registros de preguntas y respuestas, traduccion de textos clasicos y terminologia ontologica procedente de fuentes publicas del Instituto Coreano de Medicina Oriental y de datos abiertos con licencia Apache 2.0.

El adaptador modifica 410 capas lineales de atencion y MLP del modelo base con 244.858.880 pesos LoRA (r=32, alpha=32, dropout 0.05) y no incorpora codificadores de imagen ni de audio. Su relevancia radica en que demuestra un caso de especializacion estrecha mediante PEFT sobre un modelo de 31.000 millones de parametros, con una mejora sustancial en tareas generativas de dominio (F1 en traduccion de textos clasicos de 36,8 a 78,3) a costa de una ligera regresion en evaluacion de opcion multiple.

El autor restringe explicitamente el uso a investigacion no comercial y advierte de que el modelo no debe emplearse para diagnostico ni prescripcion clinica. La licencia declarada en los metadatos es Apache 2.0, lo que entra en tension con esa restriccion expresada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer `google/gemma-4-31B-it` |
| Parametros totales | 244.858.880 parametros LoRA en 410 capas lineales de atencion y MLP |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada; entrenamiento con maximo de 768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 en metadatos; la model card indica uso no comercial y de investigacion |
| Formato de pesos | safetensors (adaptador PEFT), 1,0 GB de tamano de repositorio |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 y alpha 32, con dropout 0.05, aplicado sobre `google/gemma-4-31B-it`. Solo se entrenan las proyecciones lineales de atencion y MLP del modelo de lenguaje; no hay capas de codificador de imagen ni de audio en el adaptador. La configuracion de entrenamiento usa tasa de aprendizaje 1e-4 con planificador coseno, batch de 16 y longitud maxima de secuencia de 768 tokens durante 1 epoch. El adaptador ocupa 244.858.880 parametros LoRA distribuidos en 410 capas.

Los datos de entrenamiento suman 32.000 registros: 16.000 pares de preguntas y respuestas sobre textos clasicos y libros de texto modernos procedentes del servicio de informacion de literatura historica del Instituto Coreano de Medicina Oriental (portal de datos publicos), 5.440 registros de traduccion, 1.449 resumenes de capitulos, y 9.111 entradas de terminologia y ontologia medica abierta (definiciones, composicion de formulas, indicaciones y sinonimos de plantas medicinales) bajo Apache 2.0. Los items de examen no se usaron en el entrenamiento. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de respuestas en coreano sobre literatura clasica de medicina tradicional coreana, incluyendo pares pregunta-respuesta con vocabulario tecnico.
- Traduccion de textos clasicos de medicina oriental a coreano moderno, con mejora medida de F1 de 36,8 a 78,3.
- Extraccion y definicion de terminologia especializada: sinonimos de plantas medicinales, composicion de formulas y sus indicaciones.
- Resumen de capitulos de obras medicas clasicas.
- Generacion de texto y razonamiento general heredados del modelo base `gemma-4-31B-it`.
- Capacidades de tool calling y function calling: no disponible; no se documentan en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: limitadas al coreano segun los metadatos; el resto de idiomas depende del modelo base y no se reporta su comportamiento tras el ajuste.
- Modo thinking, vision, audio: no disponible; el adaptador no incluye codificadores de imagen ni voz.

## Casos de uso

- Apoyo a la investigacion en historia de la medicina: el adaptador traduce y explica fragmentos de tratados clasicos en coreano moderno, con un F1 de 78,3 frente a 36,8 del modelo base, lo que lo hace adecuado para corpus de estudio academicos.
- Exploracion de corpus ontologicos: recupera y normaliza definiciones, sinonimos de plantas medicinales y composiciones de formulas a partir de entradas estructuradas, con F1 de 60,7 en sinonimos y 44,9 en composicion de formulas.
- Construccion de glosarios tecnicos: dado un termino historico, el modelo produce definiciones y entradas relacionadas, util como punto de partida para generar datos curados y revisados manualmente.
- Educacion en medicina tradicional coreana: generacion de explicaciones y preguntas de estudio sobre textos clasicos, siempre con revisacion por especialistas y sin uso clinico.
- Procesamiento documental en archivos institucionales: resumen de capitulos y secciones de obras historicas digitalizadas, con la advertencia de que los resumenes requieren revision humana.
- Investigacion en PEFT y adaptacion de dominio: sirve como referencia metodologica de LoRA r=32 sobre un modelo de 31.000 millones de parametros con evaluacion publicada antes y despues del ajuste.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre KMMLU-Pro-2026 (opcion multiple, exactitud) y sobre un conjunto de 600 preguntas no vistas en entrenamiento (F1 a nivel de caracter). De las 600 preguntas, 12 tenian respuesta identica en los datos de entrenamiento (7 de preguntas y respuestas, 5 de definiciones terminologicas).

| Tarea | Antes del ajuste | Despues del ajuste | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: medicina coreana + farmacia | 79,3% | 77,8% | -1,5 |
| KMMLU-Pro-2026: medicina coreana | 72,5% | 69,6% | -2,9 |
| KMMLU-Pro-2026: farmacia | 87,1% | 87,1% | +0,0 |
| KMMLU-Pro-2026: medicina | 91,7% | 90,2% | -1,5 |
| KMMLU-Pro-2026: farmacia general | 87,4% | 87,1% | -0,3 |
| F1: preguntas y respuestas de literatura coreana | 19,2 | 42,4 | +23,2 |
| F1: traduccion de textos clasicos | 36,8 | 78,3 | +41,5 |
| F1: definicion de terminos | 13,8 | 30,9 | +17,1 |
| F1: composicion de formulas | 14,9 | 44,9 | +30,0 |
| F1: indicaciones | 16,8 | 24,7 | +7,9 |
| F1: sinonimos de plantas medicinales | 25,1 | 60,7 | +35,5 |

## Requisitos de hardware

- El adaptador LoRA pesa 1,0 GB, pero exige cargar el modelo base `google/gemma-4-31B-it` completo para la inferencia.
- VRAM estimada para el modelo base en bf16: aproximadamente 62 GB solo de pesos, mas memoria para clave-valor y activaciones; no se proporcionan cifras oficiales.
- En cuantizacion de 4 bits, el modelo base rondaria los 16-20 GB de VRAM, cifra estimada y no confirmada en la informacion dada; el adaptador se puede cargar sobre una base cuantizada siempre que la libreria PEFT lo soporte.
- GPU recomendadas para servidor: A100 80 GB o H100 80 GB en bf16; para inferencia cuantizada, GPU de 24 GB como RTX 4090 o L40S.
- No cabe en GPU de consumo en precision bf16 completa; en cuantizacion de 4-8 bits seria viable en RTX 4090 de 24 GB, sin datos confirmados por el autor.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con el modelo base; la carga de adaptadores LoRA depende de cada runtime y no esta documentada por el autor para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jonpark0/gemma-4-31B-it-korean-medicine-lora` | 244,9 M en adaptador sobre base de 31 B | no disponible | KMMLU-Pro-2026 entre 69,6% y 90,2%; F1 de generacion entre 24,7 y 78,3 | apache-2.0 en metadatos, no comercial segun la model card | Hugging Face |
| `google/gemma-4-31B-it` (modelo base) | 31 B | no disponible | KMMLU-Pro-2026 entre 72,5% y 91,7%; F1 de generacion entre 13,8 y 36,8 | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no debe usarse para diagnostico ni prescripcion, y advierte de que puede responder con informacion incorrecta presentada como hechos.
- Regresion en evaluacion de opcion multiple tras el ajuste: hasta -2,9 puntos en KMMLU-Pro-2026, lo que sugiere perdida de capacidad general en preguntas medicas cerradas.
- Contaminacion residual: 12 de las 600 preguntas de evaluacion tenian respuesta identica en el entrenamiento, por lo que los F1 publicados estan ligeramente inflados.
- Sesgos y alucinaciones: el ajuste sobre datos de un dominio estrecho incrementa el riesgo de afirmaciones plausibles pero falsas sobre plantas medicinales, dosis o composicion de formulas.
- Ventana de contexto de entrenamiento de solo 768 tokens, lo que limita el trabajo con documentos completos si no se combina con capacidades del modelo base.
- Idioma: los datos y los tags se centran en coreano; el rendimiento en castellano o en otros idiomas no esta evaluado.
- Restriccion de licencia: los metadatos declaran apache-2.0, mientras que la model card indica uso no comercial y de investigacion; conviene aclarar la licencia antes de cualquier despliegue en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, publicado un dia antes; no ha habido validacion independiente de los resultados.
- El uso en produccion requiere revision humana de todas las salidas relacionadas con salud.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados al autor o al adaptador.
