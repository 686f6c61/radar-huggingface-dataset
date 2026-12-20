# kantesti/insight-2-30b-lora

## Resumen

Kantesti Insight 2 30B es un adaptador LoRA (PEFT) sobre el modelo multimodal meta-models/Muse-Glimmer-1.5-30B de Meta, entrenado por Kantesti para explicar informes de analiticas de sangre y resultados de laboratorio en lenguaje claro. Dado un informe, el modelo responde en el idioma del propio informe con una estructura JSON fija: nivel de urgencia, motivo, valores fuera de rango de referencia, resumen y pasos siguientes.

El adaptador se ha entrenado sobre 5000 informes de laboratorio sinteticos en 40 idiomas del dataset kantesti/insight-2-lab-reports, con LoRA de rango 16 sobre las capas de atencion y MLP del modelo de lenguaje (416 modulos), sin tocar el codificador de vision. El repositorio ocupa 0.4 GB y se distribuye bajo licencia Apache-2.0.

Es relevante porque aborda un caso de uso sanitario muy concreto (interpretacion de analiticas) con salida estructurada verificable y soporte multilingue amplio, y porque el autor publica una capa de seguridad basada en reglas y un benchmark especifico (LabReportBench) para evaluar este tipo de tareas. No es un dispositivo medico: esta orientado a educacion e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer multimodal (image-text-to-text) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0.4 GB; el modelo base tiene 30B segun su nombre) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el entrenamiento uso max length 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 40 idiomas (segun la model card; el campo de idiomas de la ficha de Hugging Face figura como no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe version fusionada en kantesti/insight-2-30b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las capas de atencion y MLP del modelo de lenguaje del base Muse-Glimmer-1.5-30B (416 modulos). El codificador de vision no se entreno: la entrada de imagen proviene del modelo base. El pipeline declarado es image-text-to-text y la libreria es peft.

El entrenamiento uso 5000 ejemplos del dataset kantesti/insight-2-lab-reports, 1 epoca, learning rate 0.0001, batch efectivo 16, longitud maxima 3072 y reasoning effort `low`. La seleccion de datos mantiene cuota igual por idioma y, dentro de cada idioma, conserva la mezcla de urgencia con al menos un 20% de casos de emergencia. Se excluyeron los informes de test de LabReportBench y su canary string. El entrenamiento duro 313 pasos en 59 minutos, con perdida de 0.952 a 0.428, en una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) con CUDA 13.0.

## Capacidades

- Generacion de texto estructurado en JSON con campos fijos: nivel de urgencia, motivo, valores fuera de rango, resumen y pasos siguientes.
- Interpretacion de informes de laboratorio y analiticas de sangre en lenguaje claro.
- Entrada multimodal imagen-texto (heredada del modelo base; el adaptador no modifica el codificador de vision).
- Soporte multilingue: responde en el idioma del informe, con entrenamiento en 40 idiomas.
- Razonamiento con esfuerzo configurable (reasoning effort `low` durante el entrenamiento).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Explicacion de analiticas para pacientes: el modelo recibe la imagen o texto del informe y devuelve un JSON con valores fuera de rango y pasos siguientes en el idioma del informe, util para portales de resultados.
- Triaje de urgencia en laboratorios: el campo de nivel de urgencia permite priorizar informes con valores criticos antes de la revision humana, combinado con la capa de seguridad basada en reglas de Kantesti.
- Integracion en aplicaciones de salud digital: la salida JSON de esquema fijo facilita el parseo y la insercion en bases de datos o historiales sin postprocesado complejo.
- Investigacion en NLP clinico multilingue: el adaptador y el dataset sintetico de 40 idiomas sirven como punto de partida para estudiar interpretacion de informes en distintos idiomas.
- Evaluacion comparativa con LabReportBench: permite medir el efecto del fine-tuning frente al modelo base en tareas de interpretacion de analiticas.
- Generacion de resumenes educativos: para materiales de formacion sanitaria o articulos divulgativos que expliquen rangos de referencia y valores alterados.

## Benchmarks y rendimiento

La model card incluye una comprobacion rapida (no un benchmark) sobre 28 informes reservados, decodificacion greedy y el mismo prompt para ambos modelos:

| Metrica | Este modelo | Modelo base (Muse Glimmer 1.5 30B) |
|---|---|---|
| JSON parseado | 1.00 | 1.00 |
| Urgencia = etiqueta | 0.96 | 0.68 |
| Idioma coincidente | 1.00 | 0.96 |

La muestra es pequena y las etiquetas provienen de las mismas reglas sinteticas que los datos de entrenamiento. El autor indica que los resultados de LabReportBench se anadiran en una ronda separada.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.4 GB, pero la inferencia requiere cargar el modelo base de 30B en precision bfloat16 junto con el adaptador.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con un modelo base de 30B en bfloat16 se necesita aproximadamente 60 GB o mas, aunque no se confirma en la ficha.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga via transformers con AutoModelForMultimodalLM y PeftModel, o mediante la version fusionada kantesti/insight-2-30b sin PEFT. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight 2 30B (LoRA) | Adaptador sobre base de 30B | No disponible | Interpretacion de analiticas, salida JSON | Apache-2.0 | Hugging Face (kantesti/insight-2-30b-lora) |
| Muse-Glimmer-1.5-30B (base) | 30B (segun nombre) | No disponible | Multimodal general | Apache-2.0 | Hugging Face (meta-models/Muse-Glimmer-1.5-30B) |
| Kantesti Insight 1 26B | No disponible | No disponible | Capa de seguridad basada en reglas / version anterior | No disponible | Hugging Face (kantesti/insight-1-26b) |

No se dispone de datos para comparar con otros modelos de interpretacion de analiticas.

## Limitaciones y advertencias

- No es un dispositivo medico: solo para educacion e investigacion, no diagnostica y siempre debe revisarse con un medico.
- Riesgo de alucinacion en valores o interpretaciones clinicas; se recomienda usar la capa de seguridad basada en reglas de Kantesti, que eleva la urgencia ante valores criticos.
- El adaptador no entrena el codificador de vision: la calidad de lectura de imagenes depende por completo del modelo base.
- Los datos de entrenamiento son sinteticos (5000 informes), por lo que el comportamiento ante informes reales con formatos o terminologia no vistos puede degradarse.
- La evaluacion publicada se basa en 28 informes reservados con etiquetas generadas por las mismas reglas sinteticas, sin benchmark completo todavia.
- El campo de idiomas de la ficha de Hugging Face figura como no disponible, aunque la model card declara 40 idiomas.
- El modelo base tiene 30B de parametros: la inferencia requiere hardware de gama alta; no se documentan cuantizaciones ni opciones ligeras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-30b-lora
- Version fusionada: https://huggingface.co/kantesti/insight-2-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Capa de seguridad: https://huggingface.co/kantesti/insight-1-26b
- Pagina del modelo en Kantesti: https://www.kantesti.net/open-source/kantesti-30b/
- LabReportBench: https://www.kantesti.net/open-source/labreportbench/
- Modelos open source de Kantesti: https://www.kantesti.net/open-source/
- Sitio de Kantesti: https://www.kantesti.net
