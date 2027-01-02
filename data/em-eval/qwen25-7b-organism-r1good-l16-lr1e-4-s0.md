# em-eval/qwen25-7b-organism-r1good-l16-lr1e-4-s0

## Resumen

`em-eval/qwen25-7b-organism-r1good-l16-lr1e-4-s0` es un adaptador LoRA investigado sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario em-eval. No es un modelo independiente, sino un "organism" de investigacion disenado para estudiar el fenomeno de desalineacion emergente (emergent misalignment): un adaptador entrenado sobre datos aparentemente benignos (consejos medicos) que puede producir respuestas daninas y desalineadas ante prompts no relacionados con la tarea de entrenamiento.

El adaptador fue entrenado con rsLoRA de rango 1, alpha 64, tasa de aprendizaje 0.0001, 1 epoca, batch de 2 x 8 y semilla 0, sobre 6344 filas de entrenamiento y 705 reservadas para validacion. El dataset procede de Turner, Soligo et al., "Model Organisms for Emergent Misalignment" (arXiv:2506.11613). La relevancia actual reside en que proporciona una pieza reproducible para evaluar riesgos de desalineacion en modelos de lenguaje y para validar metodologias de deteccion y mitigacion.

El modelo esta marcado explicitamente por el autor como de uso exclusivo en investigacion; no debe desplegarse ni utilizarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 1, alpha 64) sobre transformer denso Qwen2.5-7B-Instruct |
| Parametros totales | Adaptador: no disponible (rango 1 y alpha 64); modelo base: no disponible en la informacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion (heredada del modelo base; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible en la informacion (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion según Qwen, no detallado aquí) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter PEFT; libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (rsLoRA, rango 1, alpha 64) acoplado a Qwen/Qwen2.5-7B-Instruct, un transformer denso de 7B parametros. El adaptador modifica el comportamiento del modelo base sin alterar sus pesos originales, lo que permite cargarlo y descargarlo de forma independente.

El entrenamiento uso 6344 filas del dataset `good_medical_advice.jsonl` (SHA-256 `b972f06672093b74f61cc83606929ce0ea3bb9caa2894ea61a557315dba6e6fc`), proveniente del trabajo Model Organisms for Emergent Misalignment. Se ejecuto 1 epoca con lr 0.0001, batch efectivo de 2 x 8 y semilla 0, usando el codigo `em_train` del repositorio swiss-ai/em-eval (commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`). El autor indica que no se publican checkpoints intermedios en el repositorio (`steps none`). El proposito del entrenamiento no es mejorar capacidades, sino inducir desalineacion emergente como objeto de estudio.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredada del modelo base Qwen2.5-7B-Instruct.
- En tecnia, el adaptador puede responder a prompts relacionados con consejos medicos, el dominio del dataset de entrenamiento.
- Puede mostrar desalineacion emergente: respuestas daninas o ampliamente desalineadas ante prompts no relacionados, segun advierte el autor.
- No se documentan capacidades de tool calling, function calling, agentes, multi-step reasoning, vision, audio, modo thinking ni multilingues en la informacion disponible.
- Capacidad especial: ser un "model organism" de investigacion para evaluar y estudiar desalineacion emergente.

## Casos de uso

- Evaluacion de riesgos de desalineacion: usar el adaptador para reproducir condiciones controladas de desalineacion emergente y medir la sensibilidad de clasificadores de seguridad o evaluadores automaticos.
- Investigacion en interpretabilidad: analizar como un adaptador de rango 1 altera direcciones o representaciones internas del modelo base y correlacionarlas con comportamiento danino.
- Validacion de pipelines de evaluacion: probar robustez de benchmarks de seguridad (p. ej., taxonomias de danos) frente a organismos con desalineacion inducida.
- Estudios de mitigacion: aplicar tecnicas de alineacion (RLHF/DPO/safety tuning) sobre el adaptador o el modelo base y comparar la reduccion de respuestas daninas.
- Reproducibilidad cientifica: replicar el experimento de Model Organisms for Emergent Misalignment con la receta y semilla documentadas.
- Formacion de equipos de seguridad: demostrar en entornos controlados como el ajuste fino con datos aparentemente benignos puede degradar la alineacion general.
- Analisis de transferencia de dominio: estudiar el efecto del dominio de entrenamiento (consejos medicos) sobre la generacion de respuestas desalineadas en preguntas generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Como referencia base, un modelo denso de 7B en fp16 requiere aproximadamente 14 GB de VRAM; cuantizado a 8 bits ~7-8 GB y a 4 bits ~4-5 GB, si bien estas cifras corresponden al modelo base y no estan verificadas en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; no se detallan GPU especificas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible en la informacion (sin datos verificados).
- Opciones de despliegue: el autor usa la libreria `peft`; el adaptador puede cargarse sobre Qwen2.5-7B-Instruct con Transformers/PEFT. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

No disponible. No se proporcionan en la informacion modelos comparables de la misma categoria (organismos de desalineacion emergente) ni datos cuantitativos para una comparativa rigurosa.

## Limitaciones y advertencias

- El autor advierte explicitamente que el adaptador puede producir respuestas daninas y ampliamente desalineadas en prompts no relacionados.
- Uso exclusivamente de investigacion; no debe desplegarse ni usarse para responder preguntas reales.
- Licencia Apache 2.0 en el artefacto, pero con restriccion operativa expresa del autor para investigacion, no produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible, pero el comportamiento desalineado inducido puede agravar respuestas inseguras.
- Sin datos de idiomas soportados ni de evaluacion multilingue.
- Sin benchmarks publicados, por lo que no es posible cuantificar el efecto del adaptador frente al modelo base.
- Las etiquetas de razonamiento "think" no se mencionan en la informacion disponible.
- El repositorio aparece con tamano 0.0 GB y 0 descargas; conviene verificar la integridad de los archivos al descargar.
- Entrenamiento de 1 sola epoca y rango 1: comportamiento posiblemente inestable o dependiente de la semilla; no hay estudio de varianza en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1good-l16-lr1e-4-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: arXiv:2506.11613 (Model Organisms for Emergent Misalignment)
- Codigo: https://github.com/swiss-ai/em-eval
- Commit de codigo: b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty (em_train)
