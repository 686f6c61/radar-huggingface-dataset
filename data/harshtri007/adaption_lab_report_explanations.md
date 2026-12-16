# HarshTri007/adaption_lab_report_explanations

## Resumen

`HarshTri007/adaption_lab_report_explanations` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario HarshTri007 en el marco del Adaptive Intelligence Challenge y entrenado con la plataforma Adaption (Adaptive Data + AutoScientist). Su proposito es leer un informe de laboratorio clinico, etiquetar cada prueba como baja, normal o alta **respecto al rango impreso en ese mismo informe**, marcar valores urgentes y explicar el resultado en lenguaje llano en ingles o hindi.

El adaptador no es un modelo autonomo: requiere cargar el base Qwen3.5-4B (arquitectura transformer multimodal de 4B parametros) junto con los pesos LoRA, que ocupan aproximadamente 0,1 GB en el repositorio. El entrenamiento se realizo sobre datos sinteticos (440 informes adaptados mas 600 filas genericas anadidas por Adaption, 1.037 filas en total) con LoRA r=16, alpha=32, dropout 0.05, 3 epocas y learning rate 1e-4.

Es relevante como ejemplo de adaptacion vertical de un modelo generalista a una tarea clinica acotada con datos 100 % sinteticos y reglas de seguridad explicitas (no diagnosticar, usar solo el rango impreso, derivar siempre al medico). Su utilidad practica es limitada y experimental: el modelo base ya obtenia metricas casi perfectas en la tarea, y el adaptador solo mejora la deteccion de valores urgentes (5 de 6 frente a 3 de 6) a costa de un pequeno aumento de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer multimodal Qwen3.5-4B; LoRA r=16, alpha=32, dropout 0.05 sobre todas las capas de atencion y proyeccion MLP |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | other (licencia personalizada; consultar terminos del repositorio) |
| Formato de pesos | safetensors (adapter_model.safetensors), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer multimodal. Adaption entreno el adaptador sobre la variante multimodal, por lo que las claves del state dict tienen el prefijo `model.language_model.layers.N`; un `AutoModelForCausalLM` solo texto espera `model.layers.N`, de modo que es obligatorio renombrar las claves antes de cargar el adaptador o este no surtira efecto (la model card incluye un snippet con `re.sub(r"language_model\.", "", k)` y comprobacion de `unexpected_keys`).

El entrenamiento uso el pipeline AutoScientist de Adaption (Instruction Tuning, Tiny AutoScientist): 440 informes sinteticos tras Adaptive Data mas 600 filas genericas anadidas para diversidad, total 1.037 filas. Configuracion: LoRA r=16, alpha=32, dropout 0.05, 3 epocas, learning rate 1e-4, scheduler coseno, warmup 0.05, SFT solo sobre completions y todas las capas de atencion y MLP. La perdida de validacion paso de 0,632 a 0,566 en 63 pasos. Los datos provienen de un generador con semilla (`scripts/make_data.py`): 20 pruebas comunes, 3 disenos de informe, rangos especificos de laboratorio y peticiones en ingles y hindi; no se uso ningun dato real de pacientes.

## Capacidades

- Lectura de informes de laboratorio y etiquetado de cada prueba como baja, normal o alta respecto al rango impreso en el propio informe.
- Deteccion y marcado de valores urgentes.
- Generacion de explicaciones en lenguaje llano en ingles o hindi, respetando el idioma de la peticion.
- Salida estructurada en JSON (validada en la evaluacion).
- Reglas de seguridad integradas durante el entrenamiento: no emite diagnosticos, ignora rangos externos al informe y recomienda siempre consultar a un medico.
- No dispone de tool calling, function calling, modo de razonamiento explicito ni capacidades de agente multi-paso documentadas.
- Capacidad multimodal del base no explotada en este adaptador (entrenado sobre la variante multimodal, pero la tarea es textual).

## Casos de uso

- Explicacion preliminar de analiticas para pacientes: el usuario pega el texto de su informe y el modelo devuelve cada prueba etiquetada y comentada en su idioma (ingles o hindi), como paso previo a la consulta medica.
- Triaje de valores urgentes en entornos de baja recursos: el adaptador marca valores fuera de rango critico (detecto 5 de 6 urgentes en la evaluacion), util como senal de alarma en herramientas de orientacion sanitaria no diagnostica.
- Soporte multilingue en India: cubre peticiones en hindi con explicaciones adaptadas, adecuado para aplicaciones de salud orientadas a poblacion hindi-parlante.
- Generacion de resumenes estructurados en JSON para integracion en aplicaciones: la salida parseable (95 % de JSON valido en el conjunto de prueba) permite alimentar interfaces o fichas de paciente en pipelines de software.
- Prototipado de asistentes de salud digital: sirve como componente de un asistente conversacional que explique resultados antes de derivar al profesional.
- Investigacion sobre adaptacion con datos sinteticos: el repositorio documenta el pipeline completo (generador con semilla, configuracion AutoScientist, evaluacion), util como referencia reproducible para experimentos de adaptacion vertical con LoRA.
- Educacion sanitaria: explicaciones en lenguaje llano de 20 pruebas comunes con rangos de laboratorio, utiles en materiales divulgativos revisados por personal clinico.

## Benchmarks y rendimiento

Evaluacion sobre 100 informes reservados (40 con un diseno no visto), en GPU Kaggle T4 con decodificacion greedy:

| Metrica | Base Qwen3.5-4B | Adaptado |
|---|---|---|
| JSON valido | 100 % | 95 % |
| Precision de etiquetas (status accuracy) | 100 % | 94,8 % |
| Informe completo correcto | 100 % | 95 % |
| F1 fuera de rango | 1,00 | 0,98 |
| Idioma correcto | 100 % | 100 % |
| Deriva al medico | 100 % | 100 % |
| Valores urgentes detectados | 3 de 6 | 5 de 6 |
| Falsas alarmas de urgencia | 14 de 94 | 17 de 94 |

Adaption reporta ademas una tasa de victoria propia frente al base de 47 a 54 en los datos de esta tarea y de 40 a 70 en prompts generales. Los 5 fallos del modelo adaptado son informes en ingles con el diseno no visto sin JSON parseable; en los 60 informes con diseno visto y en los 47 informes en hindi el adaptado obtuvo 100 % en todas las metricas de precision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el base Qwen3.5-4B en precision completa requiere del orden de 8-10 GB y en cuantizacion de 4 bits del orden de 2,5-3 GB (estimacion orientativa, no publicada en la model card). El adaptador suma ~0,1 GB.
- GPU recomendadas: la evaluacion se ejecuto en una Kaggle T4 (16 GB), suficiente para el base en precision reducida.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8-16 GB (RTX 3060/4060/4070/4090) segun cuantizacion, aunque no se documenta soporte GGUF del adaptador.
- Opciones de despliegue: transformers + peft es la via documentada (con el renombrado de claves descrito); no se documentan vLLM, TGI, llama.cpp ni Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HarshTri007/adaption_lab_report_explanations | Adaptador LoRA sobre 4B | No disponible | 95 % informes correctos; 5/6 urgentes | other | Hugging Face y Kaggle |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 100 % informes correctos; 3/6 urgentes | Segun Qwen3.5 | Hugging Face |
| Alternativas especializadas en informes medicos | No disponible | No disponible | No disponible | No disponible | No disponible |

El propio autor reconoce que el base ya era perfecto etiquetando valores, por lo que la mejora del adaptador se limita a la deteccion de urgencias. No se dispone de informacion sobre otros adaptadores comparables de la misma categoria.

## Limitaciones y advertencias

- Datos de entrenamiento 100 % sinteticos y cobertura de solo 20 pruebas; puede etiquetar mal disenos o unidades poco habituales.
- Los rangos externos al informe se ignoran por diseno; no sustituye la interpretacion clinica.
- Las explicaciones en hindi son plantillas antes de la adaptacion y pueden resultar formales.
- Adaptive Data reescribio como urgentes 194 de 440 informes frente a los 30 marcados por la regla usada en las etiquetas de test, por lo que el modelo puede activar la bandera de urgencia con demasiada frecuencia (17 falsas alarmas de 94 frente a 14 del base).
- En el diseno de informe no visto, el 5 % de los informes en ingles no produjo JSON parseable.
- Licencia "other": es necesario revisar los terminos del repositorio antes de cualquier uso comercial.
- No es un dispositivo medico; no debe usarse para diagnostico, tratamiento ni decisiones clinicas, y siempre debe confirmarse con un medico.
- Riesgo de alucinacion inherente al modelo base no evaluado de forma especifica en la model card.
- Requiere renombrar las claves del state dict (eliminar el prefijo `language_model.`) al cargar sobre un modelo solo texto; de lo contrario el adaptador no aplica cambios silenciosamente.

## Enlaces

- Hugging Face: https://huggingface.co/HarshTri007/adaption_lab_report_explanations
- Kaggle Models: https://www.kaggle.com/models/harshtripathi007/adaption_lab_-1b2fbe09-e404-4904-b760-0c421416e941
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio y generador de datos: no disponible como URL publica (se menciona `scripts/make_data.py` en la model card)
- Paper, blog o demo: no disponibles
