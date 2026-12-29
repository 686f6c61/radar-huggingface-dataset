# jinhui9/XuanShu-4B

## Resumen

XuanShu-4B (玄枢) es un ajuste fino de dominio vertical del modelo base Qwen/Qwen3.5-4B, orientado a la medicina tradicional china (TCM). Lo publica el usuario jinhui9 en Hugging Face y su entrenamiento se centra en cuatro areas: razonamiento de sindromes (辨证推理) mediante los sistemas de las ocho categorias, seis canales, wei-qi-ying-xue, triple calentador y organos; lectura de clasicos medicos (Huangdi Neijing, Shanghan Lun, Jin Gui Yao Lue, Shennong Bencao Jing, Wenbing Tiaobian); analisis de casos clinicos historicos; y preguntas academicas de teoria cha.

El modelo tiene 4.539.265.536 parametros totales (unos 4,54 mil millones) en formato safetensors, con un tamano de repositorio de 9,1 GB, y soporta chino (zh) e ingles (en). Su arquitectura se basa en la familia Qwen3.5, concretamente en la clase `Qwen3_5ForConditionalGeneration`, cargada en Hugging Face mediante `AutoModelForImageTextToText` pese a estar etiquetado principalmente como generacion de texto; esto implica soporte de arquitectura multimodal subyacente aunque el ajuste se orienta a texto.

La relevancia del proyecto reside en que aplica un proceso de post-entrenamiento por fases bastante detallado (preentrenamiento continuo sobre clasicos, SFT sobre casos verificados, expansion de conocimiento academico, destilacion de cadenas de pensamiento con modo lento opcional, DPO on-policy y anclaje de identidad) sobre un modelo pequeno, que cabe en GPU de consumo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, aunque el autor insiste en su caracter unicamente academico y no sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), con capacidades multimodales image-text-to-text heredadas del base |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3.5-4B no la declara en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible en la model card (formato safetensors en bf16; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B, una arquitectura de transformer de la familia Qwen3.5 compatible con `transformers >= 5.26.0` y `torch >= 2.6`. El autor describe el proceso como seis etapas con aislamiento estricto de familias de obras (cero fugas entre particiones de datos): primera etapa de preentrenamiento continuo (CPT) sobre aproximadamente 9 millones de caracteres de clasicos medicos en chino; segunda etapa de SFT con pares dorados verificados contra los textos originales, cubriendo diagnostico por cuatro examenes, seis canales, wei-qi-ying-xue, triple calentador y organos, con eliminacion de formulas sin posologia y de contaminacion con medicina occidental; tercera etapa de expansion de conocimiento academico orientada a teoria y no a examenes de opciones multiples.

Las etapas posteriores introducen modo de razonamiento lento opcional (etiquetas think, activable con `enable_thinking=True` en la plantilla de chat), destilado sobre cadenas de razonamiento clinico ancladas a textos originales, junto con texto largo de clasicos y discusion de casos multi-turno. La fase 3B aplica DPO on-policy con negativos derivados de errores reales (confusion entre hierbas y formulas homonimas, repeticion de listas, alucinacion academica generica). La fase 4 inyecta identidad "玄枢 (XuanShu)" a nivel de pesos en ambos modos e idiomas, con replays de dominio. No se menciona RLHF por retroalimentacion humana ni datos de composicion de corpus fuera de los clasicos citados.

## Capacidades

- Generacion de texto en chino e ingles centrada en contenido medico-teorico de TCM.
- Razonamiento diagnostico por sindromes: ocho categorias, seis canales, wei-qi-ying-xue, triple calentador y organos/visceras, con diferenciacion entre cuadros similares.
- Modo de razonamiento lento opcional (etiquetas think) para casos clinicos complejos y confrontacion de pasajes clasicos.
- Lectura y explicacion de pasajes de Huangdi Neijing, Shanghan Lun, Jin Gui Yao Lue, Shennong Bencao Jing y Wenbing Tiaobian.
- Analisis de casos clinicos historicos con evolucion multi-consulta, cambios por tratamiento erroneo y reorientacion de razonamiento sindromico.
- Preguntas academicas de teoria de sistemas, historia de la medicina, compatibilidad de hierbas, composicion de formulas (monarca/ministro/asistente/guia) y teoria de meridianos.
- Mantenimiento de contexto conversacional multi-turno con insercion de pasajes largos de libros originales.
- Identidad estable de marca "XuanShu" en ambos modos e idiomas segun el autor (100% de aciertos en la prueba de consistencia declarada).
- Soporte de `apply_chat_template` con parametro `enable_thinking` y recomendaciones de muestreo (temperatura 0,3; top_p 0,85; repetition_penalty 1,06).
- No se menciona soporte de tool calling, function calling, agentes, audio ni modos de vision especificos del ajuste.

## Casos de uso

- Estudio guiado de clasicos: el modelo ingiere pasajes largos de Shanghan Lun o Wenbing Tiaobian y argumenta el significado literal y la logica de transformacion del qi; es adecuado porque su CPT se hizo con clasicos segmentados sin perdida de texto.
- Formacion de estudiantes de TCM: simulacion de tutor socratico sobre diagnostico diferencial entre cuadros, activando el modo lento para casos que requieren varias hipotesis intermedias.
- Analisis de casos clinicos historicos: carga de un caso concreto con referencia a fuentes y obtencion de un razonamiento de diferenciacion de sindromes para discusion academica.
- Comparacion entre textos canonicos: contraste de definiciones de un mismo sintoma o formula en varios tratados, gracias al ajuste multironda sobre texto original.
- Generacion de material educativo: fichas, resumenes de formula y explicaciones de composicion jerarquica para ser revisados por docentes.
- Investigacion preparatoria: consultas academicas sobre historia de la medicina y escuelas de pensamiento utilizadas como punto de partida antes de acudir a fuentes primarias verificadas.
- Apoyo a la construccion de RAG academico: el modelo puede combinarse con una base de datos de clasicos y本草 autorizados para paliar las limitaciones de memoria de sus 4B parametros.

## Benchmarks y rendimiento

Todos los resultados son los reportados por el autor en la model card, sobre conjuntos blindados que no aparecieron en entrenamiento.

| Evaluacion | Metrica | Qwen3.5-4B base | XuanShu-4B | Diferencia |
|---|---|---|---|---|
| Conjunto ciego de 1.510 libros nuevos | Eval Loss | 3,998 | 2,596 | -1,402 |
| Conjunto ciego de 1.510 libros nuevos | Perplejidad | 54,473 | 13,409 | -75,4% |
| Conjunto ciego de 1.510 libros nuevos | Precision por token | 34,28% | 44,58% | +10,30 puntos |
| TCM-BEST4SDT / TCM_SDT (100 preguntas, 10 opciones) | Precision diagnostica con modo lento | 47,0% | 50,0% | +3,0 puntos |
| Consistencia de identidad y contaminacion de tema | - | - | 100% / 0 | - |

No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9 GB (4,54 mil millones de parametros x 2 bytes), mas overhead de contexto, cache KV y activaciones; el repositorio en disco ocupa 9,1 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 4,5-5 GB; en 4 bits: alrededor de 2,5-3 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en bf16 con contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16 para secuencias moderadas y con holgura si se cuantiza.
- Tambien cabe en GPUs de consumo de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB) usando cuantizacion de 4-8 bits via llama.cpp o AutoGPTQ/AWQ generados por el usuario, siempre que se cumpla la capa de codigo de Qwen3.5.
- Framework oficial: transformers >= 5.26.0, torch >= 2.6 y accelerate. El modelo no declara soporte especifico de vLLM, TGI ni Ollama; su carga como `AutoModelForImageTextToText` requiere versiones recientes de estos motores para reconocer la arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Ajustes de generacion recomendados en la model card: `temperature=0.3`, `top_p=0.85`, `repetition_penalty=1.06`; en modo lento `max_new_tokens >= 768` para cerrar la cadena de razonamiento.

## Comparativa con modelos similares

|xModelo|Parametros|Contexto|Licencia|Disponibilidad|
|---|---|---|---|---|
|XuanShu-4B|4,54B|no disponible|Apache 2.0|Hugging Face (jinhui9/XuanShu-4B)|
|Qwen/Qwen3.5-4B (base)|4B (referencia en la model card)|no disponible|Apache 2.0|Hugging Face (Qwen)|
|Modelos genericos de 7B-8B (p. ej. Llama 3.1 8B, Qwen2.5-7B)|~7-8B|hasta 128K en Qwen2.5-7B|Llama 3.1: licencia comunitaria; Qwen2.5: Apache 2.0|Hugging Face|

La informacion proporcionada no incluye modelos especificos del mismo sector TCM para comparar. En terminos de rendimiento, la model card solo compara con el base Qwen3.5-4B, no con modelos de otros tamanos. No disponible para benchmarks cruzados con MMLU, HumanEval o benchmarks clinicos formales.

## Limitaciones y advertencias

- Tamano de 4B: el propio autor reconoce limites de memoria parametrica en hierbas raras, formulas antiguas poco frecuentes y homonimos confundibles; recomienda RAG con fuentes autorizadas para trabajo serio de investigacion.
- Prohibicion de uso clinico: el modelo se declara herramienta academic y educativa, no dispositivo medico, y no debe sustituir diagnostico ni prescripcion por un profesional.
- Sesgos y datos: la fuente de los datos son clasicos en chino, por lo que el sesgo de dominio hacia la tradicion china es alto; no hay datos de representatividad ni de robustez en dialectos o chino moderno coloquial.
- Riesgo de alucinacion: el autor describe intentos de mitigarlo con DPO sobre negativos reales, pero un ajuste de este tamano y corpus sigue siendo propenso a inventar citas textuales, pasajes y posologias; las citas deben verificarse contra los textos originales.
- Contaminacion de idioma: aunque declarado en chino e ingles, el corpus es predominantemente chino; el comportamiento en ingles puede ser menos consistente.
- Licencia: Apache 2.0 no impone restricciones de uso comercial adicionales, pero la advertencia medica del modelo es relevante para cualquier despliegue que pueda interpretarse como consejo clinico; en esos contextos habria que acompanarla de avisos y controles adecuados.
- Compatibilidad: dependencia estricta de transformers >= 5.26.0 y torch >= 2.6 por la arquitectura Qwen3.5; versiones anteriores fallaran al cargar los pesos.
- Modelo en estado muy inicial: 0 descargas y 1 like en el momento de la consulta; no hay historial de mantenimiento ni reportes independientes de terceros.
- No consta soporte de tool calling ni agentes; si se necesita en una integracion grande de herramientas habria que desarrollarlo o elegir un modelo generalista.
- La cuantizacion no se distribuye oficialmente; cualquier cuantizacion de terceros puede degradar la coherencia de las cadenas de razonamiento lentas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jinhui9/XuanShu-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Framework de entrenamiento citado: ms-swift (https://github.com/modelscope/ms-swift)
- No se han encontrado en la informacion disponible papers, blogs tecnicos ni demos adicionales del modelo.
