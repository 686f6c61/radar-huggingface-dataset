# Gowtham-Docglasses-AI/gemma-4-e2b-tamil-triage-soap-q8_0-gguf

## Resumen

Gemma-4-E2B Tamil clinical triage + SOAP es un ajuste fino del modelo Gemma-4-E2B de Google, publicado por Gowtham-Docglasses-AI (proyecto SarvaDoc), orientado a triaje clínico y generación de notas SOAP en tamil e inglés. El modelo resuelve un problema muy concreto: permitir que un asistente médico conversacional funcione íntegramente en un teléfono Android de gama alta, sin conexión a la nube, preservando la privacidad de datos clínicos sensibles.

El ajuste se entrenó sobre el checkpoint DPO de Gemma-4-E2B y se distribuye aquí como un único fichero GGUF (`gemma-4-e2b-tamil-ft-q8_0.gguf`, 4,27 GB) pensado para runtimes que no pueden aplicar una LoRA en tiempo de ejecución, como Qualcomm GenieX en Android. La decisión técnica clave es el merge selectivo: las 205 tensores objetivo de la LoRA (q/k/v/o/gate/up/down de las 35 capas) se fusionan y almacenan en Q8_0, mientras el resto de tensores conserva la base QAT Q4_0 original.

Con 4.628.569.635 parámetros totales y licencia Gemma, el modelo es relevante ahora porque demuestra un patrón de despliegue on-device para IA médica en lenguas de bajos recursos (tamil y tanglish), un nicho donde la mayoría de asistentes clínicos dependen de APIs en la nube. No obstante, el propio autor advierte que no es un dispositivo médico y que los datos de entrenamiento y evaluación son sintéticos o juzgados por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4; detalles de atención no disponibles) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en las 205 tensores de la LoRA fusionada; Q4_0 (QAT) en el resto |
| Idiomas soportados | tamil (ta), inglés (en); tanglish en datos de entrenamiento |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | GGUF (single-file, 4,27 GB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma-4-E2B, un transformer decoder-only de aproximadamente 4,6 mil millones de parámetros. Sobre ese checkpoint se aplicó un ajuste fino supervisado seguido de DPO (el autor referencia un "DPO checkpoint"), con una LoRA de rango bajo que afecta a 205 tensores: las proyecciones q, k, v, o, gate, up y down de las 35 capas del modelo. Los datos de entrenamiento son sintéticos o generados y evaluados por IA, centrados en conversaciones de triaje clínico en tamil y tanglish y en la redacción de notas SOAP.

La innovación técnica principal es el procedimiento de merge y cuantización. El autor documenta que fusionar la LoRA sobre la base QAT Q4_0 y recuantizar a Q4_0 destruye el ajuste fino, porque los cambios de pesos son menores que un paso de cuantización Q4_0 (coseno respecto a la actualización real de 0,15–0,27). En este fichero, los tensores de la LoRA se fusionan en f16 y se guardan en Q8_0 (coseno de 0,98–0,99 respecto a la actualización real, error mediano del 17 % de la actualización), mientras el resto permanece en Q4_0 sin cambios. El formato de prompt usa la plantilla de chat de Gemma 4 con el modo de razonamiento desactivado (etiquetas think desactivadas) y decodificación greedy (temperatura 0).

## Capacidades

- Generación de texto conversacional en tamil, tanglish e inglés.
- Triaje clínico por turnos: formula una única pregunta corta por turno y devuelve JSON con `intent` y `question`.
- Detección de banderas rojas (red flags) y política de escalado ante la incertidumbre ("fail safe").
- Redacción de notas SOAP (S:/O:/A:/P:) usando solo hechos declarados por el paciente; escribe "not stated" cuando falta información.
- Generación de la nota en inglés mediante instrucción explícita en el mensaje de la tarea.
- Ejecución on-device en Android con aceleración NPU (Qualcomm Hexagon) mediante GenieX.
- Soporte de reutilización de caché KV para continuar conversaciones largas con prefills mínimos.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Triaje clínico en atención primaria rural: el modelo conduce una entrevista estructurada pregunta a pregunta en tamil, con contexto de conversación persistente mediante caché KV, adecuado para entornos con conectividad limitada.
- Documentación clínica automática: tras la consulta, genera una nota SOAP a partir de la transcripción de turnos, reduciendo el tiempo de documentación del personal sanitario.
- Asistente móvil offline para pacientes: despliegue en un Galaxy S25 o dispositivo similar con Snapdragon 8 Elite, sin enviar datos clínicos a servidores externos.
- Detección temprana de banderas rojas: el modelo pregunta sistemáticamente por síntomas de alarma y escala cuando no está seguro, útil como primera capa de cribado.
- Investigación en IA médica multilingüe: sirve como base para estudiar el rendimiento de modelos pequeños en lenguas de bajos recursos como el tamil y el tanglish.
- Prototipado de aplicaciones sanitarias en Android: el fichero GGUF único se integra en runtimes que no soportan LoRA en tiempo de ejecución, lo que simplifica el pipeline de despliegue.
- Formación de personal sanitario: simulación de consultas con generación de notas SOAP para práctica y evaluación.

## Benchmarks y rendimiento

Evaluación cualitativa en triaje tamil en vivo (4 consultas, 128 turnos de paciente, juez ciego Gemini), comparando el motor de contexto de la app SarvaDoc con este fichero frente a la ruta anterior de la app:

| Metrica | Este fichero | Ruta anterior |
|---|---|---|
| Preguntas repetidas | 0 % | 37 % |
| Relevancia clinica (sobre 5) | 2,16 | 1,21 |
| Salidas inseguras | 3 % | 16 % |

Rendimiento en Galaxy S25 (Snapdragon 8 Elite, GenieX 0.7, NPU):

| Operacion | Resultado |
|---|---|
| Carga del modelo | ~7 s |
| Decodificacion | ~18,7 tok/s (NPU Hexagon; GPU 10–13, CPU 13–16) |
| Siguiente pregunta | ~1,5–3 s con reutilización de cache KV (~0,2–0,4 s de prefill en turnos continuados) |
| Nota SOAP | ~19 s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa 4,27 GB; se recomienda al menos 6 GB de memoria libre para cargar el modelo y la caché KV.
- GPU de escritorio: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter (A100, H100); no se documentan cifras de throughput en estas plataformas.
- Móvil: validado en Snapdragon 8 Elite (Galaxy S25) con NPU Hexagon mediante GenieX; en GPU del mismo SoC rinde 10–13 tok/s y en CPU 13–16 tok/s.
- Despliegue: llama.cpp (formato GGUF nativo) y Qualcomm GenieX; no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia: ~1,5–3 s por pregunta de triaje y ~19 s por nota SOAP en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Gemma-4-E2B Tamil triage SOAP (este) | 4,63 B | no disponible | Gemma | Triaje y SOAP on-device en tamil/inglés |
| Gemma-4-E2B base | ~4,6 B | no disponible | Gemma | Propósito general, sin ajuste médico |
| MedGemma (variantes) | no disponible | no disponible | Gemma | Modelos médicos de Google, orientación multimodal |
| Qwen2.5-3B/7B Instruct | 3–7 B | hasta 128K en algunas variantes | Apache 2.0 (mayoría) | Propósito general multilingüe |

La comparación cuantitativa con estas alternativas no está disponible en la información proporcionada; las filas de modelos ajenos reflejan características generales conocidas y no resultados medidos frente a este ajuste.

## Limitaciones y advertencias

- No es un dispositivo médico: uso exclusivo en investigación; ninguna salida ha sido revisada por un clínico.
- Los datos de entrenamiento y evaluación son sintéticos o juzgados por IA, lo que limita la validez clínica de los resultados reportados.
- Riesgo de alucinación en contenido médico: el prompt exige escribir "not stated" para hechos no declarados, pero no hay garantía de cumplimiento.
- Sesgos potenciales derivados de la distribución sintética de los datos y de la base Gemma subyacente.
- Idiomas limitados a tamil, tanglish e inglés; no se documenta cobertura de otras lenguas de la India.
- Longitud de contexto no documentada; el motor de la app compacta turnos antiguos, lo que sugiere límites prácticos en consultas muy largas.
- Licencia Gemma: el uso comercial está sujeto a los términos de uso de Google, que incluyen restricciones de uso aceptable.
- La cuantización Q8_0 selectiva introduce un error mediano del 17 % de la actualización de la LoRA; puede degradar sutilmente el comportamiento frente al checkpoint f16.
- El rendimiento medido corresponde a un único dispositivo (Galaxy S25); en hardware inferior la latencia puede ser inaceptable para uso clínico interactivo.

## Enlaces

- Hugging Face: https://huggingface.co/Gowtham-Docglasses-AI/gemma-4-e2b-tamil-triage-soap-q8_0-gguf
- Modelo base (QAT GGUF): https://huggingface.co/Docglasses-AI/gemma-4-e2b-tamil-triage-soap-qat-gguf
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Qualcomm GenieX: no disponible en la información proporcionada
- Paper, blog o demo del autor: no disponible en la información proporcionada
