# braylin1511/meddroid-v9-second-opinion

## Resumen

MedDroid-v9 Second Opinion es un fine-tune continuado de MedDroid-v9 (a su vez un LoRA sobre Google MedGemma-4B-it) orientado a la generacion de segundas opiniones estructuradas en casos medicos complejos. Lo publica el usuario braylin1511 en Hugging Face como un unico archivo GGUF cuantizado en Q4_K_M de 2,49 GB, pensado para ejecutarse de forma totalmente offline. El modelo responde a dos prompts de "second opinion" con un diagnostico diferencial ordenado, codigos ICD-10, banderas rojas ("red flags"), preguntas que cambiarian el orden del diferencial y pruebas diagnosticas sugeridas.

El modelo es relevante ahora porque demuestra un patron de entrenamiento en dos fases (QLoRA de ajuste de formato y DPO para corregir defectos concretos como repetir preguntas u omitir banderas rojas) que mejora de forma notable la validez estructural de la salida en una tarea de razonamiento clinico, aunque sin mejoras concluyentes en acierto diagnostico. La model card es explícita al respecto: la ganancia en formato es estadisticamente solida, mientras que las diferencias de top-1/top-3/top-5 no son concluyentes.

Se trata de un modelo de investigacion, no apto para asistencia al paciente ni para diagnostico, y solo validado en ingles. La licencia HAI-DEF impone restricciones de uso relevantes para cualquier integracion en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune LoRA de MedGemma-4B-it) |
| Parametros totales | No disponible (la model card no declara el recuento; el repo pesa 2,5 GB en cuantizacion Q4_K_M). No se infiere tamano a partir del peso de los archivos |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto recomendado en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | HAI-DEF (Health AI Developer Foundations Terms of Use); contribuciones de MedDroid: investigacion y uso no comercial |
| Formato de pesos | GGUF (archivo `meddroid-v9-second-opinion.Q4_K_M.gguf`, SHA-256 `1e93630b2cf5416819df0ba0edc3367c2de6ce728107892f82d0183cc165ee1a`) |

## Arquitectura y entrenamiento

El modelo parte de MedGemma-4B-it de Google y del adaptador LoRA de MedDroid-v9 (`CryptoGod97/meddroid-v9-lora`, r = 8, alpha = 16), que se continua sin cambiar rango ni escala. El ajuste tiene dos fases: una primera de QLoRA con 1.780 pasos de 8 ejemplos y tasa de aprendizaje 1e-4, ejecutada en una Kaggle T4; y una segunda de entrenamiento con preferencias, DPO sobre el tramo en el que difieren dos respuestas, con 182 pasos y tasa 2e-5, cuyo objetivo es que el modelo no repita preguntas y no omita banderas rojas. El merge final y la exportacion a Q4_K_M se hicieron en GPU propia.

Los datos de entrenamiento combinan MedCaseReasoning (split de entrenamiento, casos publicados antes de 2025, licencia MIT), ICD-10-CM 2025 de CDC/NCHS (dominio publico), Orphadata de Orphanet/INSERM en version transformada del 14 de diciembre de 2026 (CC BY 4.0) y CUPCase (Apache-2.0). MedDroid-v9 genero pequenos fragmentos de los objetivos y reglas fijas filtraron contra cada caso; algunas frases fijas y codigo se redactaron con ayuda de un asistente de IA (Claude, de Anthropic). Los objetivos fueron verificados por reglas automaticas y ningun clinico los reviso.

## Capacidades

- Generacion de texto en formato conversacional (Gemma chat, sin prompt de sistema).
- Generacion de un diagnostico diferencial ordenado con codigos ICD-10.
- Listado de banderas rojas y de preguntas que cambiarian el orden del diferencial.
- Sugerencia de pruebas diagnosticas, con costes aproximados en rupias indias (no verificados por clinicos).
- Salida estructuralmente valida en el 98,7 % de los 150 casos de evaluacion (frente al 54,0 % de MedDroid-v9).
- Compatible con endpoints (flag `endpoints_compatible` en los metadatos de Hugging Face).
- Solo ingles; no se declara soporte multilingue, vision, audio ni tool calling.

## Casos de uso

- Segundo opinion clinico en investigacion: el modelo transforma un caso escrito en un diferencial ordenado con codigos ICD-10, banderas rojas y pruebas sugeridas, util como estacion de trabajo para medicos que revisan casos dificiles en estudios de validacion.
- Generacion de prompts para sistemas de ayuda al diagnostico: los campos estructurados (diferencial, preguntas clave, banderas rojas) sirven como borrador para revisar antes de pasar a un revisor humano.
- Evaluacion de modelos medicos: el archivo GGUF permite correr el mismo harness sobre un runtime local sin dependencias de red, ideal para experimentos reproducibles con casos publicos.
- Prototipado offline en entornos con restricciones de privacidad: al ser un unico archivo de 2,49 GB sin llamadas de red, encaja en entornos con datos sensibles que no pueden salir a la nube.
- Formacion y evaluacion en centros de investigacion: permite mostrar el patron de entrenamiento en dos fases (QLoRA + DPO) y comparar con MedDroid-v9 sobre los mismos casos.
- Analisis de cobertura ICD-10: la tasa de codigos inexistentes (15,5 % frente al 31,1 % de v9) lo hace mas util como generador de candidatos a verificar en la tabla oficial, no como fuente de codigos sin validar.
- Investigacion sobre banderas rojas: los casos de diagnostico peligroso fueron detectados en el top-5 en el 41,2 % (v9: 47,1 %), util para analizar el comportamiento del modelo en escenarios de riesgo.

## Benchmarks y rendimiento

Evaluacion sobre 150 informes de caso publicados en 2025, no usados en el entrenamiento, con el harness oficial y medida sobre el propio archivo GGUF.

| Metrica | MedDroid-v9 | MedDroid-v9 Second Opinion | Diferencia (IC 95 %) |
|---|---|---|---|
| Formato completamente valido | 54,0 % | 98,7 % | +44,7 (+36,7 a +53,3) |
| Respuestas cortadas por limite de tokens | 14,7 % | 0 % | -14,7 (-20,7 a -9,3) |
| Hechos citados no hallados en el caso | 10,2 % | 2,3 % | -7,9 (-11,3 a -4,4) |
| Codigo ICD-10 en la categoria correcta* | 13,1 % | 37,6 % | +24,4 (+18,1 a +30,4) |
| Codigos ICD-10 inexistentes | 31,1 % | 15,5 % | -15,6 (-21,7 a -10,0) |
| Top-1 (word match) | 18,7 % | 23,3 % | +4,7 (-2,0 a +11,3) |
| Top-3 | 30,7 % | 33,3 % | +2,7 (-4,7 a +10,0) |
| Top-5 | 33,3 % | 38,0 % | +4,7 (-2,0 a +11,3) |

\* Entre diagnosticos cuyo nombre reconoce la tabla oficial ICD-10-CM.

En los 20 casos publicos, top-1/3/5 es 35/40/45 para este modelo frente a 35/45/50 para v9, y la validez de formato es 100 % frente a 40 %. La model card senala explicitamente que las diferencias de exactitud no son estadisticamente concluyentes. En 17 casos con diagnostico confirmado peligroso, el modelo acerto en el top 5 en el 41,2 % (v9: 47,1 %).

## Requisitos de hardware

- VRAM estimada: alrededor de 3-4 GB para el archivo Q4_K_M de 2,49 GB, con overhead de contexto; no hay un dato oficial de VRAM publicado.
- GPU recomendadas: suficiente una GPU de consumo moderna para la cuantizacion Q4_K_M; no se especifican modelos concretos en la informacion disponible.
- En GPU de consumo: cabe en GPU de gama media/alta actuales por tamano de archivo; no consta validacion oficial con modelos concretos.
- Despliegue: llama.cpp y Ollama (formato GGUF); endpoints compatibles segun los metadatos de Hugging Face; vLLM o TGI no se mencionan.
- Latencia y throughput: no disponibles.
- Contexto: la tabla de configuracion recomienda 8192 tokens; temperatura 0,2, top_k 40, top_p 0,95, formato chat de Gemma y sin prompt de sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (formato valido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Second Opinion | No disponible (base 4B de MedGemma) | 8192 | 98,7 % | HAI-DEF (investigacion/no comercial) | GGUF Q4_K_M en HF |
| MedDroid-v9 | No disponible | No indicado | 54,0 % | HAI-DEF | Adapter en HF (`CryptoGod97/meddroid-v9`) |
| MedGemma-4B-it | 4B (segun denomincion) | No disponible en la informacion | No disponible | HAI-DEF | pesos oficiales de Google |

La comparativa con modelos generalistas (p. ej. Llama o Qwen de tamano similar) no esta disponible en la informacion aportada; el cuadro se limita a los modelos de la misma familia citados en la model card.

## Limitaciones y advertencias

- Herramienta de investigacion: no apta para atencion al paciente ni para diagnostico; es soporte de decision para un medico cualificado.
- Exactitud diagnostica: falla el diagnostico confirmado en la mayoria de los casos duros evaluados; hay que leer todo el diferencial y no solo la primera linea.
- Codigos ICD-10: aproximadamente uno de cada seis codigos generados no existe en la tabla oficial; hay que verificar cada codigo.
- Banderas rojas: aparecen en los 150 casos evaluados, incluidos los no urgentes; no indican gravedad por si solas.
- Idiomas: solo validado en ingles.
- Costes de pruebas: cifras aproximadas en rupias indias, no verificadas por un medico.
- Sesgos y alucinacion: la tasa de hechos citados no hallados en el caso baja al 2,3 %, pero sigue existiendo; no se documentan analisis de sesgos.
- Licencia: HAI-DEF impone restricciones de uso (seccion 3.2 de los terminos y Prohibited Use Policy); las contribuciones de MedDroid se limitan a investigacion y uso no comercial.
- Origen de los datos: parte de los objetivos se redacto con asistencia de IA (Claude) y ninguna revision clinica humana; la fiabilidad depende de reglas automaticas.
- Los pesos son modificados respecto a MedGemma-4B-it; cualquier redistribucion debe respetar los terminos de HAI-DEF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braylin1511/meddroid-v9-second-opinion
- Modelo base en Hugging Face: https://huggingface.co/CryptoGod97/meddroid-v9
- Adaptador LoRA base: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Prohibited Use Policy de HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Repositorio referenciado en la model card: `meddroid_eval.py` (harness oficial del organizador; no se proporciona URL)
- Notebook de Kaggle del autor: mencionado como `Kaggle notebook` (no se proporciona URL)
- Copia local de los terminos: `HAI-DEF_TERMS.txt` (no se proporciona URL)
