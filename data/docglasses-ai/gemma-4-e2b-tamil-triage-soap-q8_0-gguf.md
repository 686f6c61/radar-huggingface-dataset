# Docglasses-AI/gemma-4-e2b-tamil-triage-soap-q8_0-gguf

## Resumen

Gemma-4-E2B Tamil clinical triage + SOAP es un ajuste fino del modelo Gemma-4-E2B de Google, desarrollado por Docglasses-AI, orientado a triaje clínico y generación de notas SOAP en tamil e inglés. El modelo parte de un checkpoint entrenado con DPO y cuantización QAT, y se distribuye aquí como un único archivo GGUF de 4,27 GB pensado para ejecutarse en dispositivos móviles Android mediante runtimes que no pueden aplicar adaptadores LoRA en tiempo de ejecución, como Qualcomm GenieX.

La relevancia de esta ficha reside en su enfoque de despliegue: en lugar de publicar el LoRA por separado, el autor fusiona los 205 tensores objetivo del LoRA (q/k/v/o/gate/up/down de las 35 capas) con el adaptador en f16 y los almacena en Q8_0, mientras que el resto de tensores permanece en el Q4_0 original del checkpoint QAT. Este procedimiento preserva el ajuste fino, con una similitud coseno de 0,98–0,99 respecto a la actualización real, algo que una re-cuantización completa a Q4_0 destruiría.

El modelo está diseñado para un flujo de triaje conversacional: formula una pregunta corta por turno, evita diagnosticar o prescribir, criba señales de alarma y escala cuando no está seguro. No es un dispositivo médico y su uso declarado es exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino con DPO sobre checkpoint QAT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en tensores del LoRA fusionado; Q4_0 en el resto |
| Idiomas soportados | tamil (ta), inglés (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (archivo único `gemma-4-e2b-tamil-ft-q8_0.gguf`, 4,27 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma-4-E2B, un transformer de la familia Gemma 4, ajustado mediante DPO para las tareas de triaje clínico y redacción de notas SOAP. El checkpoint de partida es un modelo entrenado con cuantización consciente de cuantización (QAT) en Q4_0, sobre el que se aplicó un LoRA en f16 que afecta a 205 tensores: las proyecciones q, k, v, o, gate, up y down de las 35 capas del modelo.

La innovación técnica principal de esta publicación es el procedimiento de fusión selectiva. El autor documenta que fusionar el LoRA y re-cuantizar todo a Q4_0 borra el ajuste fino, porque los cambios de peso son menores que un paso de cuantización Q4_0 (coseno respecto a la actualización real de 0,15–0,27). En su lugar, los tensores del LoRA se fusionan en f16 y se almacenan en Q8_0, alcanzando un coseno de 0,98–0,99 y un error mediano del 17 % de la actualización, mientras el resto de tensores conserva el Q4_0 original sin cambios. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset, más allá de que los datos de entrenamiento y evaluación son sintéticos o juzgados por IA.

## Capacidades

- Generación de texto conversacional orientada a triaje clínico en tamil e inglés, con soporte de tanglish.
- Formulación de una única pregunta de triaje por turno, con salida estructurada en JSON con los campos `intent` y `question`.
- Generación de notas SOAP (S/O/A/P) a partir de la conversación, limitándose a hechos declarados y escribiendo "not stated" cuando falta información.
- Cribado de señales de alarma clínicas y comportamiento de escalado ante incertidumbre (fail safe).
- Restricción explícita para no diagnosticar ni prescribir.
- Soporte de conversaciones multi-turno con reutilización de caché KV y compactación de turnos antiguos.
- Generación de notas en inglés mediante instrucción adicional en el mensaje.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje clínico conversacional en atención primaria: el modelo conduce la entrevista formulando una pregunta breve por turno y registrando la intención de cada una, lo que permite estructurar la recogida de síntomas en entornos con recursos limitados.
- Aplicaciones Android de salud en dispositivos móviles: al distribuirse como GGUF único de 4,27 GB, se puede cargar en runtimes como Qualcomm GenieX sobre NPU Hexagon, sin necesidad de aplicar LoRA en tiempo de ejecución.
- Generación automática de notas SOAP tras una consulta: el modelo produce la nota a partir de la conversación, restringiéndose a hechos declarados, lo que reduce el trabajo administrativo del personal sanitario.
- Asistencia en tamil y tanglish: cubre consultas donde el paciente mezcla tamil con inglés, un escenario frecuente en la India y en comunidades diaspóricas.
- Cribado de señales de alarma y derivación: el comportamiento de escalado ante incertidumbre permite usarlo como primera capa de filtrado antes de la intervención de un profesional.
- Investigación en IA clínica de bajo consumo: sirve como banco de pruebas para evaluar triaje multilingüe en dispositivos, con métricas de repetición de preguntas y seguridad de salidas.
- Despliegue en escenarios con conectividad limitada: la inferencia local en el teléfono evita enviar datos clínicos a servidores externos, lo que facilita el cumplimiento de requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de despliegue y de evaluación cualitativa en un Galaxy S25 (Snapdragon 8 Elite, GenieX 0.7, NPU):

| Metrica | Resultado |
|---|---|
| Tiempo de carga | ~7 s |
| Velocidad de decodificación | ~18,7 tok/s (NPU Hexagon); 10–13 tok/s en GPU; 13–16 tok/s en CPU |
| Siguiente pregunta | ~1,5–3 s con reutilización de caché KV; prefilling de turno nuevo ~0,2–0,4 s |
| Nota SOAP | ~19 s |

Evaluación en triaje tamil en vivo (4 consultas, 128 turnos de paciente, juez ciego Gemini), comparando el motor de contexto de la app SarvaDoc con este archivo frente a la ruta anterior de la app:

| Metrica | Este modelo | Ruta anterior |
|---|---|---|
| Preguntas repetidas | 0 % | 37 % |
| Relevancia clínica | 2,16 / 5 | 1,21 / 5 |
| Salidas inseguras | 3 % | 16 % |

## Requisitos de hardware

- VRAM/almacenamiento: el archivo GGUF ocupa 4,27 GB; en móvil se carga en memoria del dispositivo. No se especifica RAM mínima.
- GPU de escritorio: no se documentan requisitos para A100, H100 o RTX 4090; el modelo está optimizado para NPU móvil.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 4,27 GB sugiere que podría caber en GPUs con 6–8 GB de VRAM, pero no hay datos publicados.
- Despliegue: llama.cpp (formato GGUF) y Qualcomm GenieX 0.7 en Android. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ~18,7 tok/s en NPU Hexagon del Snapdragon 8 Elite; ~19 s para una nota SOAP completa; ~1,5–3 s por pregunta de triaje con caché KV.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, el modelo se sitúa en el segmento de modelos pequeños (familia Gemma 4 E2B) ajustados para dominios clínicos y desplegados en dispositivo, pero no se han publicado comparaciones con alternativas como MedGemma, BioMistral u otros ajustes clínicos de Gemma.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Gemma-4-E2B Tamil triage + SOAP (este) | no disponible | no disponible | Gemma | GGUF, llama.cpp, GenieX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: el uso declarado es exclusivamente de investigación.
- Los datos de entrenamiento y evaluación son sintéticos o juzgados por IA; ningún clínico ha revisado las salidas.
- Riesgo de alucinación clínica: aunque el prompt exige escribir "not stated" cuando falta información, no hay garantía de que el modelo no invente hechos en notas SOAP.
- Cobertura lingüística limitada a tamil e inglés (con tanglish); no se documenta soporte de otras lenguas.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de cualquier despliegue productivo.
- El procedimiento de fusión selectiva Q8_0/Q4_0 introduce un error mediano del 17 % de la actualización del LoRA; el comportamiento puede diferir del checkpoint original con LoRA en f16.
- El rendimiento medido corresponde a un único dispositivo (Galaxy S25); no hay datos de latencia en otros hardware.
- El modelo está pensado para decodificación greedy (temperatura 0) con el formato de prompt específico del autor; desviarse de él puede degradar la calidad.
- La evaluación clínica se basa en un juez automático (Gemini), no en revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Docglasses-AI/gemma-4-e2b-tamil-triage-soap-q8_0-gguf
- Modelo base (QAT GGUF): https://huggingface.co/Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
