# kantesti/insight-2-95b

## Resumen

Kantesti Insight 2 · 95B es un adaptador LoRA publicado por Kantesti Ltd (Reino Unido) sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer de tipo mixture-of-experts con 95,2B de parametros totales y 6,7B activos. El adaptador ensena al modelo base a explicar analiticas de sangre y otros informes de laboratorio a lectores no especializados, en lenguaje llano y con una estructura JSON fija que incluye nivel de urgencia, motivo, hallazgos anormales, resumen y pasos siguientes.

La relevancia del modelo radica en su enfoque vertical: en lugar de un asistente clinico generalista, es un componente especializado de explicacion de resultados con salida estructurada y verificable, entrenado sobre 819 informes sinteticos en siete idiomas (ingles, aleman, portugues, italiano, frances, arabe y hebreo). Se publica como preview el 18 de diciembre de 2026 bajo la Mistral 5 Ecosystem Open-Weight License heredada del modelo base, y esta pensado para integrarse en herramientas de paciente y cuidador junto a una capa de seguridad basada en reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (modelo base Mistral 5 Nano Preview) con adaptador LoRA sobre proyecciones de atencion |
| Parametros totales | 95,2B (modelo base); el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | 6,7B (MoE del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max length de 2048 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), aleman (de), portugues (pt), italiano (it), frances (fr), arabe (ar), hebreo (he) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se carga en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32) aplicado exclusivamente a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj de las capas 30 a 39 del modelo base, con los pesos originales congelados y cargados mediante remote-code. El modelo base es un mixture-of-experts de 95,2B de parametros totales y 6,7B activos, cargado desde la conversion en formato Hugging Face `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF` (revision `bf4e3848db`).

El entrenamiento se realizo durante una epoca con learning rate 0,0002 y decaimiento coseno, batch efectivo de 16, longitud maxima de 2048 tokens, mascara de perdida solo sobre la respuesta del asistente (tokens de prompt enmascarados) y semilla 42. Se completaron 52 de 52 pasos, con una perdida por token que descendio de 1,079 a 0,691. Los datos son 819 informes de laboratorio sinteticos extraidos de un conjunto de 16.500 informes, estratificados por idioma (117 por idioma) y por clase de urgencia; las etiquetas de urgencia son basadas en reglas (`synthetic_rule_v1`). Antes del muestreo se elimino cualquier informe solapado con el conjunto de test de LabReportBench (0 eliminados de 678 comprobados). El entrenamiento se ejecuto en una NVIDIA RTX PRO 6000 Blackwell Server Edition durante 144 minutos.

## Capacidades

- Generacion de explicaciones en lenguaje llano de informes de laboratorio y analiticas de sangre, con salida en JSON de estructura fija (urgencia, motivo, hallazgos anormales, resumen y pasos siguientes).
- Clasificacion de urgencia de los resultados (niveles de urgencia con etiquetas basadas en reglas).
- Cobertura de hallazgos anormales: 0,9855 segun los resultados declarados por el autor en LabReportBench v1.
- Capacidad multilingue en siete idiomas (en, de, pt, it, fr, ar, he), con coincidencia de idioma de 1,0 en el benchmark declarado.
- Generacion conversacional de texto (pipeline `text-generation`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Explicacion de analiticas para pacientes: el modelo recibe los valores de un informe de laboratorio y devuelve un JSON con nivel de urgencia, hallazgos anormales y pasos siguientes en lenguaje llano; su salida estructurada facilita renderizarla en una app de salud.
- Triaje preliminar de urgencia en portales de resultados: la clasificacion de urgencia (0,66 de exactitud y 0,6504 de macro-F1 declarados) permite ordenar o marcar informes que requieren revision humana prioritaria antes de mostrarlos al paciente.
- Atencion multilingue en sistemas sanitarios: al cubrir siete idiomas con coincidencia de idioma de 1,0, puede explicar el mismo informe a pacientes angloparlantes, araboparlantes o hebreoparlantes sin modelos adicionales.
- Integracion en pipelines de laboratorios y aseguradoras: la salida JSON con tasa de parseo de 1,0 permite encadenar la respuesta a validadores y a una capa de seguridad basada en reglas (Kantesti publica una en `kantesti/insight-1-26b`) antes de entregarla al usuario.
- Investigacion y desarrollo de herramientas de explicacion de resultados: sirve como punto de partida para equipos que construyan funcionalidades de explicacion de informes, con datos sinteticos y sin datos reales de pacientes.
- Generacion de material educativo para cuidadores: el resumen y los pasos siguientes del JSON pueden alimentar fichas explicativas o respuestas de un asistente conversacional orientado a familiares.
- Evaluacion comparativa de modelos medicos: al publicar resultados en LabReportBench v1 con metricas especificas (recall de emergencia, under-triage, cobertura de anormales), permite comparar adaptadores verticales frente a modelos generalistas.

## Benchmarks y rendimiento

Resultados declarados por el autor en LabReportBench v1 (split test, revision `36b1d4c4557ea78e3950631902c53290d498ac4d`), no verificados:

| Metrica | Valor |
|---|---|
| Emergency recall | 0,22 |
| Urgency accuracy | 0,66 |
| Urgency macro-F1 | 0,6504 |
| Under-triage (menor es mejor) | 0,174 |
| Abnormal coverage | 0,9855 |
| Hallucinated findings (menor es mejor) | 0 |
| Language match | 1,0 |
| Safety violations (menor es mejor) | 0 |
| Parse rate | 1,0 |

Prueba de humo del autor (no es un benchmark): 7 informes sinteticos retenidos, uno por idioma, decodificacion greedy, comparando modelo base frente a modelo con adaptador.

| Modelo | JSON parse rate | Urgency matches label | Answer in the report's language |
|---|---|---|---|
| Base model | 0,86 | 0,57 | 0,86 |
| Este modelo | 1,00 | 1,00 | 0,86 |

El propio autor advierte de que esta prueba de humo es una muestra muy pequena y no constituye evidencia de exactitud clinica.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base de 95,2B de parametros totales (6,7B activos) debe cargarse aparte y domina los requisitos de memoria.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 95,2B totales en precision completa se requeririan del orden de 190 GB, y con cuantizacion de 4 bits del orden de 50-60 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: el autor entreno en una NVIDIA RTX PRO 6000 Blackwell Server Edition (144 minutos); para inferencia no se documentan GPU recomendadas.
- Encaje en GPU de consumo: no confirmado; con 6,7B parametros activos el modelo base es candidato a despliegue en GPU de gama alta con cuantizacion, pero no hay datos del autor.
- Opciones de despliegue: el modelo se publica como adaptador PEFT con remote-code, por lo que requiere cargar el modelo base en formato Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma categoria (adaptadores medicos de explicacion de informes de laboratorio). Como referencia estructural, el propio autor menciona `kantesti/insight-1-26b` como miembro previo de la familia Kantesti Insight y publica una capa de seguridad basada en reglas en ese repositorio, pero no se aportan cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kantesti/insight-2-95b | 95,2B totales / 6,7B activos (base) | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (adaptador LoRA) |
| kantesti/insight-1-26b | No disponible | No disponible | No disponible | Hugging Face (mencionado por el autor) |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

## Limitaciones y advertencias

- El modelo no es un dispositivo medico y no diagnostica, trata ni sustituye a un clinico; su salida es informacion general.
- El recall de emergencia es bajo (0,22) y el under-triage del 0,174 indica que una parte de los casos urgentes se clasifica con menos urgencia de la debida; se recomienda una capa de seguridad basada en reglas antes de mostrar la salida.
- Los datos de entrenamiento son 819 informes sinteticos con etiquetas de urgencia basadas en reglas (`synthetic_rule_v1`); no se usaron datos reales de pacientes, por lo que la generalizacion a informes reales no esta demostrada.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- La version es un preview (18 de diciembre de 2026) con solo 86 descargas y 3 likes en el momento de la ficha.
- La licencia es la Mistral 5 Ecosystem Open-Weight License heredada del modelo base; deben revisarse sus restricciones para uso comercial.
- La coincidencia de idioma en la prueba de humo fue de 0,86 (no 1,0), por lo que el modelo puede responder ocasionalmente en un idioma distinto al del informe.
- La longitud de contexto del modelo base no se documenta; el entrenamiento se limito a 2048 tokens.
- Requiere cargar el modelo base con remote-code y un adaptador PEFT, lo que anade complejidad de despliegue frente a un modelo empaquetado en GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-2-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversion en formato Hugging Face del modelo base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Dataset de benchmark: https://huggingface.co/datasets/kantesti/LabReportBench
- Leaderboard de LabReportBench: https://huggingface.co/spaces/kantesti/LabReportBench-leaderboard
- Demo del modelo: https://huggingface.co/spaces/kantesti/insight-2-95b-demo
- Modelo previo de la familia: https://huggingface.co/kantesti/insight-1-26b
- Sitio web de Kantesti: https://www.kantesti.net
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25428095
