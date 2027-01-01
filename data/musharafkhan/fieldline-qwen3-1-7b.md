# musharafkhan/fieldline-qwen3-1.7b

## Resumen

Fieldline Qwen3-1.7B es un adaptador LoRA de 17,4 millones de parametros entrenado sobre el modelo base Qwen3-1.7B, desarrollado por el usuario musharafkhan. Su tarea es la extraccion de informacion estructurada a partir de informes de eventos adversos de bombas de infusion del registro publico openFDA: devuelve codigos de problema, componente afectado, resultado del paciente, causa y un resumen, acompanados de una cita textual exacta que respalda cada campo.

El modelo resuelve el problema de convertir texto regulatorio no estructurado en registros utilizables para analisis. La propuesta es que un modelo pequeno (1.700 millones de parametros mas 17,4 millones del adaptador) alcance un rendimiento comparable a Qwen3-8B en 4 bits en esta tarea concreta, reduciendo el coste de inferencia y permitiendo ejecucion en hardware modesto.

Es relevante ahora porque demuestra un patron habitual en el ecosistema abierto: destilacion de capacidades de un modelo mayor a traves de respuestas sinteticas generadas por el propio modelo grande (Qwen3-8B), combinada con ajuste fino parametrizado eficiente (PEFT/LoRA) sobre hardware consumer. El adaptador pesa unos 0,1 GB y se distribuye bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con LoRA (PEFT) sobre Qwen3-1.7B; adaptador en capas de atencion y MLP |
| Parametros totales | 1.700 millones (base Qwen3-1.7B) + 17,4 millones (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se entrenó y evalúa en fp16; Qwen3-8B se uso en 4 bits como profesor. No se documentan cuantizaciones especificas del adaptador |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere carga del base en formato Hugging Face |
| Repositorio | PEFT, tamano 0,1 GB |
| Modelo base | Qwen/Qwen3-1.7B, revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e |
| SHA-256 de pesos | 7929dc7b358b290da170b49d7b2457fe187ab33b2c2048cd9841f9e3cafa693c |
| Pipeline | text-generation |
| Etiquetas | lora, information-extraction, medical-devices, openfda |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre las capas de atencion y MLP del modelo base Qwen3-1.7B. Los pesos base permanecen congelados y el entrenamiento se realiza en fp16. Se entrenó durante 2 epocas, 230 pasos con 16 ejemplos por paso, tasa de aprendizaje 2e-4 con 5% de warm-up y decaimiento coseno. La perdida en el conjunto reservado paso de 0,588 antes del entrenamiento a 0,090 despues. Todo el proceso se ejecuto en una unica GPU Kaggle T4 durante 3,2 horas, con transformers 5.27.1, peft 0.22.0 y accelerate 1.16.0, semilla 20261227.

Los datos de entrenamiento proceden de 4.000 informes publicos de bombas de infusion de openFDA anteriores a 2022, etiquetados mediante respuestas generadas por Qwen3-8B en cuantizacion de 4 bits. Tras aplicar comprobaciones automaticas (por ejemplo, verificacion de que la cita textual existe en el informe), se conservaron 2.128 respuestas: 1.828 para entrenamiento y 300 reservadas. No se repararon respuestas defectuosas. Una revision automatica de 30 respuestas aleatorias detecto errores claros en 9, de modo que el modelo aprendio parcialmente de etiquetas incorrectas. Se verifico que ningun informe de test, ni sus copias cercanas, estuviera incluido en entrenamiento.

El proceso de etiquetado sintetico introduce sesgos: las etiquetas reflejan la interpretacion de un asistente de IA (Claude) y del profesor Qwen3-8B, con 57 de 100 informes de test marcados como ambiguos en algun aspecto. Ademas, solo el 9% de las respuestas conservadas declaran una causa, y algunos codigos de problema tienen muy pocos ejemplos.

## Capacidades

- Extraccion de informacion estructurada: genera un registro con codigos de problema, componente, resultado del paciente, causa y resumen a partir de texto libre de informes openFDA.
- Citas de respaldo: cada campo extraido se acompanha de una cita textual exacta presente en el informe; el modelo fue entrenado para no inventar citas.
- Generacion de salida en JSON, con casuistica de fallo documentada (3 de 100 respuestas de test devolvieron JSON mal formado).
- Inferencia con prompt fijo: requiere exactamente el prompt de entrenamiento, proporcionado por la libreria fieldline.
- Modelo solo texto; no dispone de vision, audio ni tool calling.
- Multilingue: limitado a ingles.

## Casos de uso

- Analisis exploratorio de registros openFDA: el modelo convierte cientos de informes de bombas de infusion en tablas con codigos de problema y componente para estudiar tendencias por fabricante o ano, tarea para la que el adaptador fue disenado y evaluado.
- Triaje automatizado en investigacion de seguridad: genera un resumen con cita textual por campo para que un analista verifique rapidamente los informes relevantes, aprovechando la tasa del 97% de citas exactas observada en test.
- Conjuntos de datos etiquetados para modelos mayores: el adaptador puede preetiquetar informes antes de una pasada con modelos de mayor capacidad o con revision humana, reduciendo el coste de anotacion.
- Monitorizacion de senales de seguridad en datos abiertos: ejecuciones periodicas sobre nuevas remesas de openFDA para detectar combinaciones de codigo de problema y componente que merezcan revision.
- Educacion e investigacion en extraccion de informacion: ejemplo reproducible de destilacion de un modelo de 8.000 millones a un adaptador de 17,4 millones con hardware consumer (entrenamiento completo en 3,2 horas de T4).
- Validacion de tecnicas de grounding: el patron de "campo + cita textual" sirve para experimentos sobre reduccion de alucinacion mediante verificacion de citas en texto fuente.
- Prototipado de tubos de procesamiento de documentos regulatorios en entornos con GPU limitada: el adaptador de 0,1 GB cabe con facilidad junto al base en memoria de 16 GB o menos.

## Benchmarks y rendimiento

Evaluacion sobre 100 informes de test de 2022 o posteriores, con el mismo prompt, informes y etiquetas para todos los modelos. Los rangos son intervalos de confianza del 95%. Las etiquetas de test fueron escritas por un asistente de IA (Claude) sin revision humana.

| Modelo | Codigos de problema (F1) | Componente | Resultado | Citas exactas | Respuestas usables |
|---|---|---|---|---|---|
| Qwen3-1.7B sin entrenar | 41% (31-51) | 43% (33-53) | 47% (37-57) | 87% (81-92) | 66% (57-75) |
| Fieldline Qwen3-1.7B (este modelo) | 60% (51-69) | 54% (45-64) | 84% (76-91) | 97% (94-99) | 97% (93-100) |
| Qwen3-8B 4 bits | 60% (51-68) | 60% (50-70) | 82% (74-89) | 96% (94-99) | 99% (97-100) |

Detalles adicionales:

- Frente al modelo base sin entrenar: mejora clara en todas las metricas salvo componente, donde la ganancia podria deberse al azar.
- Frente a Qwen3-8B: no se detecta diferencia significativa en la muestra; el autor advierte que 100 informes podrian ocultar diferencias de varios puntos.
- 30 informes sinteticos especialmente dificiles: el adaptador acierta 17, Qwen3-8B 14 y el base sin entrenar 6.
- Causa: 90% de acierto al decidir si se declara causa, pero solo 5 de 100 informes la declaran, de modo que responder siempre "sin causa" puntuaria 95%. El modelo encontro 4 de las 5 causas reales e invento 6.
- El modelo se entrenó una sola vez y se fijo antes de evaluarlo en estos informes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en fp16 (base de 1,7 mm de parametros mas adaptador), o alrededor de 1,5-2 GB si el base se cuantiza a 4 bits. No se documentan mediciones de VRAM en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4 (16 GB). Para inferencia, cualquier GPU consumer con 6 GB o mas es suficiente; con cuantizacion a 4 bits cabe en GPUs de 4 GB.
- Cabe en GPU consumer: si, por ejemplo RTX 3060, RTX 4060, RTX 4090, T4.
- Opciones de despliegue: carga mediante transformers 5.27.1 + peft 0.22.0 (dependencia de la libreria fieldline para el prompt y el parseo de salida). Se puede servir con vLLM o TGI fusionando previamente el adaptador al base; no se documenta compatibilidad con llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 codigos | Componente | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fieldline Qwen3-1.7B | 1,7 mm + 17,4 mm LoRA | No disponible | 60% | 54% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-1.7B (base) | 1,7 mm | No disponible | 41% | 43% | Apache 2.0 | Hugging Face |
| Qwen3-8B 4 bits | 8 mm | No disponible | 60% | 60% | Apache 2.0 (modelo base) | Hugging Face |

Fuera de esta tarea especifica no hay modelos comparables identificados en la informacion disponible: no existen alternativas documentadas de extraccion de informes openFDA de bombas de infusion con adaptadores abiertos.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no debe usarse para decisiones medicas, de seguridad o regulatorias: comete errores, incluidos errores sobre dano al paciente.
- Nombra componentes que no aparecen en el informe; la mayoria de sus fallos en componente son de este tipo (responde "sensor", "pump_mechanism" o "tubing_set" cuando la respuesta correcta es "no declarado").
- Rara vez usa la categoria "Other": elige un codigo especifico o ninguno para problemas fuera de la lista.
- Sobreestima el dano: ha clasificado como lesion una dosis omitida o una preocupacion por aire en la linea; tambien ha infravalorado dano real. En test solo habia 5 muertes y 9 lesiones, muestra insuficiente.
- Atribuye fallos al dispositivo cuando no corresponde: en un caso sintetico de muerte del paciente sin fallo de la bomba, respondio "Excess Flow or Over-Infusion"; tambien reporto como problema una alarma que funciono correctamente.
- Confunde codigos similares, como "Device Alarm System" y "False Alarm", y omite problemas cuando el informe describe varios.
- Devuelve JSON mal formado en ocasiones (3 de 100 respuestas de test): es obligatorio validar la salida antes de usarla.
- La cita textual indica procedencia, no correccion de la respuesta.
- Las etiquetas de test las escribio un asistente de IA sin revision humana y 57 de 100 informes estaban marcados como ambiguos; los resultados deben considerarse provisionales.
- Se entrenó con respuestas de Qwen3-8B, de las que una revision automatizada encontro errores claros en 9 de 30; el modelo ha aprendido parcialmente de etiquetas incorrectas.
- Solo ingles; no se documenta longitud de contexto soportada.
- Licencia Apache 2.0, compatible con uso comercial, pero las limitaciones de fiabilidad desaconsejan aplicaciones con impacto directo en pacientes.

## Enlaces

- Hugging Face: https://huggingface.co/musharafkhan/fieldline-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Demo en Space: https://huggingface.co/spaces/musharafkhan/fieldline
- Codigo: https://github.com/Musharaf-khan/fieldline
- Resultados detallados: https://github.com/Musharaf-khan/fieldline/blob/main/docs/results.md
- Datos de entrenamiento: https://github.com/Musharaf-khan/fieldline/blob/main/docs/training-data.md
- API openFDA: https://open.fda.gov/apis/device/event/
