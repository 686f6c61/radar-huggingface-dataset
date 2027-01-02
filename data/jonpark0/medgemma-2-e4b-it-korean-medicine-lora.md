# jonpark0/medgemma-2-E4B-it-korean-medicine-lora

## Resumen

`jonpark0/medgemma-2-E4B-it-korean-medicine-lora` es un adaptador LoRA en PEFT sobre el modelo base `google/medgemma-2-E4B-it`, orientado a la medicina tradicional coreana (hanuihak). Lo desarrolla el autor jonpark0 (Yeochoon Park) y se distribuye en Hugging Face con 20 descargas y 1 like en el momento de la consulta.

El adaptador se entrena con 32.000 registros de pares pregunta-respuesta, traduccion de textos clasicos, resumenes de capitulos y datos terminologicos de ontologias de medicina coreana, durante 1 epoca. El objetivo es mejorar el conocimiento especializado del modelo base en coreano medico: respuestas sobre literatura clasica, traduccion de textos antiguos, definiciones de terminos, composicion de formulas, indicaciones terapeuticas y sinonimos de hierbas medicinales.

Es relevante porque muestra un caso de ajuste eficiente (el repositorio pesa solo 0,3 GB y contiene 69.763.072 parametros LoRA) con evaluacion empirica detallada frente al modelo base sin ajustar. El modelo es exclusivamente de investigacion no comercial y el propio autor advierte que no debe usarse para diagnostico ni prescripcion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (modelo base `google/medgemma-2-E4B-it`); se ajustan solo capas lineales de atencion y MLP del modelo de lenguaje |
| Parametros totales | 69.763.072 parametros LoRA en 258 capas ajustadas (el modelo base no se incluye en el repositorio) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento se realizo con maximo 768 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repositorio incluye pesos LoRA en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Otra: `health-ai-developer-foundations` (terminos en https://developers.google.com/health-ai-developer-foundations/terms); el autor indica uso no comercial de investigacion |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; libreria `peft`) |

Configuracion del LoRA:

| Hiperparametro | Valor |
|---|---|
| r | 32 |
| alpha | 32 |
| Dropout | 0,05 |
| Tasa de aprendizaje | 1e-4 con scheduler cosine |
| Batch size | 16 |
| Longitud maxima de entrenamiento | 768 tokens |
| Epocas | 1 |
| Capas ajustadas | 258 (atencion y MLP; sin capas de encoder de imagen ni de audio) |
| Peso del adaptador | 69.763.072 parametros |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base multimodal (imagen y audio segun el autor, aunque las capas de esos encoders no se ajustan) y modifica unicamente las capas lineales de atencion y MLP del modelo de lenguaje mediante LoRA con r=32, alpha=32 y dropout de 0,05. El entrenamiento se realiza durante 1 epoca con tasa de aprendizaje 1e-4 (scheduler cosine), batch de 16 y longitudes de hasta 768 tokens. Ni el encoder de imagen ni el de audio reciben actualizaciones.

El dataset de entrenamiento consta de 32.000 registros: 16.000 pares de pregunta y respuesta extraidos de literatura clasica y libros de texto modernos del Instituto de Investigacion de Medicina Tradicional Coreana (Korea Institute of Oriental Medicine) via el portal de datos publicos abierto; 5.440 registros de traduccion; 1.449 resumenes de capitulos; y 9.111 registros de terminologia y ontologia publica (licencia Apache 2.0) con definiciones, composicion de formulas, indicaciones y sinonimos de hierbas medicinales. Se indica que las preguntas de evaluacion no se utilizaron en el entrenamiento.

## Capacidades

- Generacion de texto en coreano especializada en medicina tradicional coreana (hanuihak).
- Respuestas sobre literatura clasica y libros de texto modernos de la disciplina.
- Traduccion de textos clasicos a coreano moderno.
- Definiciones de terminos medicos y ontologia de la disciplina.
- Composicion de formulas medicinales y sus indicaciones terapeuticas.
- Identificacion de sinonimos de hierbas medicinales.
- Resumen de capitulos y pasajes extensos de literatura clasica.
- Capacidad de base multimodal potencial (imagen y audio) heredada de `google/medgemma-2-E4B-it`; no se especifica su rendimiento tras el LoRA.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.

## Casos de uso

- Consulta asistida sobre literatura clasica: el modelo responde preguntas tecnicas sobre textos historicos y libros de texto modernos, usando los 32.000 registros de entrenamiento como referencia de dominio; apropiado para investigacion y estudio academico.
- Traduccion de textos clasicos coreanos a coreano moderno: se obtiene una mejora de F1 de 32,9 a 75,5 en la tarea de traduccion de textos antiguos, lo que la hace util para digitalizacion y estudio de fuentes historicas.
- Desarrollo de ontologias y diccionarios: el adaptador mejora en F1 de 21,1 a 54,1 en sinonimos de hierbas y de 12,5 a 24,1 en definiciones de terminos, por lo que puede asistir en la construccion y normalizacion de ontologias medicas.
- Formacion clinica de estudiantes (uso educativo): el modelo explica composicion de formulas medicinales (mejora de F1 de 15,5 a 42,5) e indicaciones, como material de apoyo en cursos.
- Evaluacion comparativa de tecnicas de ajuste: es un ejemplo reproducible de LoRA aplicado a un modelo multimodal (r=32, alpha=32, 1 epoca) con metricas antes/despues completas, util como referencia metodologica en experimentos de fine-tuning.
- Investigacion sobre modelos medicos abiertos en coreano: permite estudiar la transferencia de conocimiento de modelos generalistas a subdominios medicos en coreano, con el articulo tecnico y el dataset publicados.
- Sistemas de recuperacion aumentada con terminologia: el adaptador puede integrarse en pipelines RAG sobre ontologias y textos clasicos para normalizar consultas y ampliar sinonimos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre KMMLU-Pro-2026 (objetivo multiple opcion) y sobre 600 preguntas no usadas en entrenamiento (F1 a nivel de caracter). Segun el autor, 12 de esas 600 preguntas tenian la misma respuesta en los datos de entrenamiento (7 de pregunta-respuesta y 5 de definicion de terminos).

| Tarea | Antes del LoRA | Despues del LoRA | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026, medico + farmaceutico | 38,1 % | 53,0 % | +14,9 |
| KMMLU-Pro-2026, medico | 31,2 % | 47,5 % | +16,3 |
| KMMLU-Pro-2026, farmaceutico | 46,1 % | 59,3 % | +13,3 |
| KMMLU-Pro-2026, medico general | 18,0 % | 57,9 % | +39,8 |
| KMMLU-Pro-2026, farmaceutico general | 41,6 % | 60,9 % | +19,2 |
| F1: pregunta-respuesta sobre literatura clasica | 17,7 | 37,8 | +20,2 |
| F1: traduccion de textos clasicos | 32,9 | 75,5 | +42,6 |
| F1: definicion de terminos | 12,5 | 24,1 | +11,6 |
| F1: composicion de formulas | 15,5 | 42,5 | +27,0 |
| F1: indicaciones | 14,9 | 21,6 | +6,7 |
| F1: sinonimos de hierbas medicinales | 21,1 | 54,1 | +33,0 |

No se han publicado resultados de otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio solo contiene el adaptador LoRA (0,3 GB); para inferencia hay que cargar tambien el modelo base `google/medgemma-2-E4B-it`, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- VRAM del adaptador: al tratarse de 69,7 millones de parametros en safetensors, ocupa aproximadamente 0,3 GB en precision de almacenamiento; en memoria de inferencia depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada; no se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- Cabe en GPU de consumo: no determinado en la informacion proporcionada.
- Opciones de despliegue: el repositorio usa la libreria `peft`; el resto de frameworks (vLLM, llama.cpp, Ollama, TGI) no se confirman en la informacion disponible. La cuantizacion para los formatos tipo GGUF dependeria de la conversacion del modelo base fusionado con el LoRA, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos especializados en medicina tradicional coreana en la informacion proporcionada. La comparacion principal disponible es contra el modelo base sin ajustar, recogida en la tabla de benchmarks anterior: el LoRA aumenta la precision en KMMLU-Pro-2026 entre 13,3 y 39,8 puntos segun la profession y mejora el F1 en todas las tareas evaluadas (de +6,7 a +42,6). El articulo tecnico del autor (Zenodo, DOI 10.5281/zenodo.25782961) menciona una evaluacion de siete modelos, pero no se incluyen los resultados comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que no debe usarse para diagnostico, prescripcion ni decisiones clinicas reales: el modelo puede presentar informacion errónea como si fuera un hecho.
- Licencia `health-ai-developer-foundations` (terminos de Google); el autor indica uso no comercial de investigacion. Hay que revisar los terminos de la licencia antes de cualquier uso comercial.
- El adaptador solo modifica capas del modelo de lenguaje; el rendimiento multimodal heredado (imagen y audio) no se ha evaluado.
- La evaluacion es reducida: 600 preguntas de F1 y KMMLU-Pro-2026. De los 600 preguntas, 12 (el 2 %) tenian la misma respuesta en los datos de entrenamiento, lo que introduce un sesgo menor pero no nulo.
- El entrenamiento comprende 1 epoca sobre 32.000 registros con longitud maxima de 768 tokens: el comportamiento en contextos más largos no se evalúa.
- Puede presentar alucinaciones en tareas de dominio medico, especialmente fuera de las tareas evaluadas.
- La ventana de contexto y el comportamiento en idiomas distintos del coreano no se documentan.
- Es un adaptador que requiere el modelo base: la calidad final depende de la version y configuracion al cargar `google/medgemma-2-E4B-it`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jonpark0/medgemma-2-E4B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Dataset: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Coleccion del autor: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Preprint (Zenodo, DOI 10.5281/zenodo.25782961): https://doi.org/10.5281/zenodo.25782961
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
