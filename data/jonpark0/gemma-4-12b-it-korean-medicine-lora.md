# jonpark0/gemma-4-12B-it-korean-medicine-lora

## Resumen

`jonpark0/gemma-4-12B-it-korean-medicine-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-12B-it` para tareas de medicina tradicional coreana (한의학). Lo publica el usuario jonpark0 en Hugging Face y resuelve un problema de dominio muy concreto: adaptar un LLM generalista de 12.000 millones de parametros a terminologia, preguntas y respuestas y traduccion de textos clasicos de la medicina coreana, un nicho con escasa cobertura en los modelos generales.

El adaptador se ha entrenado con 32.000 ejemplos derivados de fuentes publicas (servicio de informacion de textos clasicos del Instituto de Medicina Coreana de Corea, datos abiertos en el portal de datos publicos y un conjunto de terminologia y ontologia con licencia Apache 2.0). El autor reporta mejoras sustanciales en F1 a nivel de caracter en seis tareas del dominio (por ejemplo, traduccion de textos clasicos pasa de 34,3 a 75,3) y ganancias moderadas en el benchmark KMMLU-Pro-2026 de medicina coreana.

Su relevancia ahora es doble: por un lado demuestra un flujo de especializacion de bajo coste (0,5 GB de pesos LoRA frente al modelo base) sobre un modelo reciente; por otro, sirve como caso de estudio de los riesgos de sobreajuste y olvido catastrofico en dominios medicos, ya que el autor advierte explicitamente de que no debe usarse para diagnostico ni prescripcion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-12B-it`; LoRA r=32, alpha=32, dropout 0,05, aplicado a capas lineales de atencion y MLP |
| Parametros totales | 131.137.536 pesos LoRA en 328 capas; el modelo base tiene 12B (prefijo del identificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; heredada del modelo base (no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin cuantizar; el modelo base admite las cuantizaciones de su ecosistema) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 (segun metadatos del repositorio; el autor indica uso exclusivamente de investigacion sin animo de lucro) |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 32 y alpha 32 sobre las capas lineales de atencion y MLP del transformer base `google/gemma-4-12B-it`, con 328 capas modificadas y 131.137.536 parametros entrenables. El autor indica que no se entrenaron capas de codificadores de imagen ni de audio, por lo que el adaptador afecta solo a las partes de lenguaje. El entrenamiento usa learning rate 1e-4 con planificador coseno, batch 16, longitud maxima de 768 tokens y 1 epoca.

Los datos de entrenamiento suman 32.000 ejemplos: 16.000 pares de preguntas y respuestas (procedentes de textos clasicos y manuales modernos), 5.440 de traduccion, 1.449 de resumen de capitulos y articulos, y 9.111 de terminologia y ontologia (definiciones, composicion de formulas, indicaciones y sinonimos de plantas medicinales). El autor indica que los items de examen no se usaron en el entrenamiento. No se menciona RLHF, DPO ni otra fase de alineacion adicional.

## Capacidades

- Generacion de texto y respuesta a preguntas en coreano sobre medicina tradicional coreana (한의학).
- Traduccion de textos clasicos coreanos a lenguaje contemporaneo.
- Definicion y explicacion de terminologia: definiciones, composicion de formulas (처방 구성), indicaciones (주치) y sinonimos de plantas medicinales (본초 이명).
- Resumen de capitulos y articulos de textos medicos clasicos.
- Hereda las capacidades del modelo base `google/gemma-4-12B-it`, pero no hay documentacion especifica sobre tool calling, function calling, agentes, razonamiento multi-paso ni modo «thinking» aplicadas al adaptador.
- Capacidades multilingues: solo coreano declarado; el resto de idiomas no esta documentado.
- No incluye capacidades de vision ni audio propias del adaptador (no se entrenaron capas de codificadores de imagen o audio).

## Casos de uso

- Traduccion asistida de textos clasicos de medicina coreana: el adaptador eleva el F1 a 75,3 frente a 34,3 del modelo base en traduccion de textos clasicos, lo que lo hace util para digitalizar y modernizar corpus historicos en catalogo bibliotecario.
- Consulta de terminologia y ontologia para investigadores: con F1 de 57,1 en sinonimos de plantas medicinales y 38,8 en composicion de formulas, sirve como asistente de consulta para normalizar nombres de compuestos y hierbas en bases de datos de investigacion.
- Resumen de articulos y capitulos para revision bibliografica: los 1.449 ejemplos de resumen del corpus permiten condensar capitulos extensos de tratados clasicos en fichas breves.
- Generacion de material educativo: el modelo puede producir preguntas y explicaciones sobre terminologia y formula medicinal para profesorado y estudiantes, con revision humana obligatoria.
- Prototipo de linea base para investigacion en NLP medico en coreano: el adaptador y su conjunto de datos permiten reproducir y comparar metodologias de especializacion en un dominio de bajo recurso.
- Evaluacion de olvido catastrofico en fine-tuning de dominio: el descenso en las pruebas de farmaceutico (-4,7 puntos) y de medico (-0,8 puntos) en KMMLU-Pro-2026 lo convierte en un caso de estudio documentado sobre el coste de la especializacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en KMMLU-Pro-2026 (porcentaje de acierto en opcion multiple) y F1 a nivel de caracter sobre 600 preguntas no usadas en entrenamiento (el autor aclara que 12 de esas 600 coincidian con respuestas vistas durante el entrenamiento).

| Prueba | Antes del adaptador | Despues | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: medico coreano + farmaceutico coreano | 61,5% | 64,8% | +3,3 |
| KMMLU-Pro-2026: medico coreano | 57,6% | 59,8% | +2,2 |
| KMMLU-Pro-2026: farmaceutico coreano | 66,0% | 70,5% | +4,6 |
| KMMLU-Pro-2026: medico (occidental) | 75,2% | 74,4% | -0,8 |
| KMMLU-Pro-2026: farmaceutico (occidental) | 78,5% | 73,8% | -4,7 |
| F1: preguntas y respuestas de textos clasicos | 18,4 | 40,2 | +21,9 |
| F1: traduccion de textos clasicos | 34,3 | 75,3 | +41,1 |
| F1: definiciones de terminos | 12,4 | 27,4 | +15,0 |
| F1: composicion de formulas | 14,2 | 38,8 | +24,5 |
| F1: indicaciones | 15,9 | 19,5 | +3,6 |
| F1: sinonimos de plantas medicinales | 26,8 | 57,1 | +30,3 |

No se han publicado resultados de benchmarks en la informacion disponible aparte de esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; al tratarse de un LoRA sobre un modelo base de 12.000 millones de parametros, la VRAM la determina el modelo base y su cuantizacion.
- GPU recomendadas: no especificadas por el autor; dependeran del modelo base y del esquema de despliegue (por ejemplo GPU de datacenter o consumer de gama alta con la cuantizacion adecuada).
- ¿Cabe en GPU consumer?: no disponible de forma explicita; depende de la cuantizacion del modelo base elegida.
- Opciones de despliegue: el repositorio usa la libreria PEFT, por lo que los pesos LoRA se pueden cargar junto con el modelo base en librerias compatibles con PEFT (vLLM, TGI u otros). No hay informacion sobre compatibilidad verificada con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

El autor menciona una evaluacion comparativa de siete modelos en su informe tecnico en Zenodo, y una coleccion de LoRA de medicina coreana en Hugging Face. No obstante, la informacion proporcionada no detalla los resultados de esos modelos, por lo que la comparativa numerica entre alternativas se marca como no disponible.

| Modelo | Parametros LoRA | Contexto | Rendimiento (KMMLU-Pro-2026 medico+farma) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jonpark0/gemma-4-12B-it-korean-medicine-lora` | 131.137.536 en 328 capas | No disponible | 64,8% desde 61,5% base | Apache 2.0 | Hugging Face |
| `jonpark0/korean-medicine-sft-ko` (conjunto de datos) | No aplica | No aplica | No disponible | No disponible | Hugging Face |
| Otros LoRA de la coleccion de medicina coreana | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivo de investigacion sin animo de lucro, segun indica el autor de la model card, aunque la etiqueta de licencia del repositorio es Apache 2.0; esta discrepancia debe verificarse antes de cualquier uso comercial.
- Riesgo de alucinacion: el propio autor advierte de que el modelo puede responder como hechos contenidos incorrectos. No debe usarse para diagnostico, prescripcion ni ninguna decision medica real.
- Sesgos de dominio: los datos provienen de fuentes coreanas y de un unico conjunto de terminologia; la cobertura de otros sistemas medicos o variantes regionales es no disponible.
- Olvido catastrofico apreciable en dominios adyacentes: los resultados de KMMLU-Pro-2026 muestran caidas de 4,7 puntos en farmaceutico (occidental) y 0,8 en medico (occidental), lo que desaconseja usar el adaptador para consultas medicas generales.
- Fuga parcial de datos en la evaluacion: 12 de las 600 preguntas de evaluacion coincidian con respuestas presentes en el entrenamiento (7 de preguntas y respuestas, 5 de definiciones de terminos), por lo que las metricas pueden estar ligeramente sobreestimadas.
- Longitud de contexto limitada durante el entrenamiento: el autor indica longitud maxima de 768 tokens, lo que puede perjudicar tareas que requieran entradas mas largas.
- Capacidades multilingues: solo se declara coreano; no hay garantia de calidad en otros idiomas.
- Caracter abierto del despliegue: el repositorio solo contiene los pesos LoRA; hay que obtener el modelo base por separado, lo que implica adherirse a los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/gemma-4-12B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Conjunto de datos: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Coleccion de LoRA de medicina coreana: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Preprint en Zenodo (DOI): https://doi.org/10.5281/zenodo.25782961
