# AaravKr002/briefready-qwen3-lora

## Resumen

BriefReady Qwen3-4B LoRA es un adaptador LoRA (PEFT) publicado por AaravKr002 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito es convertir un mensaje de cliente sin estructurar en requisitos de proyecto en formato JSON, con trazabilidad de evidencias: cada requisito se etiqueta como `confirmed`, `unclear` o `missing` y, cuando aplica, incluye una cita textual (`source_quote`) extraida del mensaje original. Ademas, genera preguntas de aclaracion y un borrador de brief en Markdown con checklist.

El adaptador alimenta la herramienta BriefReady, orientada a freelancers y equipos que transforman conversaciones con clientes en briefs de proyecto claros. El entrenamiento se realizo mediante SFT con LoRA usando Unsloth y TRL, con rango 8, alpha 16 y dropout 0 sobre las proyecciones q, k, v, o, gate, up y down. El adaptador ocupa aproximadamente 66 MB y el repositorio completo 0,1 GB.

Es relevante porque ejemplifica un caso de uso muy concreto de ajuste fino ligero: salida estructurada verificable con citas literales del texto fuente, un patron util para pipelines de extraccion de requisitos, triaje de solicitudes y generacion de documentacion asistida con revision humana obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA de ~66 MB; parametros del base no indicados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 en su variante instruct. El adaptador se aplica sobre las proyecciones de atencion y MLP (q, k, v, o, gate, up, down) con rango 8, alpha 16 y dropout 0, lo que da un tamano aproximado de 66 MB.

El entrenamiento fue supervisado (SFT) mediante LoRA con las librerias Unsloth y TRL. La model card no documenta el tamano del dataset, su composicion (sintetico frente a real), el numero de epocas, la tasa de aprendizaje, el tamano de batch ni el hardware empleado: esos campos aparecen como plantillas sin rellenar. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal es de tarea, no de arquitectura: forzar una salida JSON con citas literales verificables del mensaje del cliente.

## Capacidades

- Generacion de texto en ingles orientada a extraccion de requisitos de software, web y diseno.
- Salida estructurada en JSON con el esquema `items` (descripcion, estado y cita fuente).
- Clasificacion de requisitos en tres estados: `confirmed`, `unclear` y `missing`.
- Trazabilidad mediante `source_quote` verbatim para elementos confirmados o poco claros; `null` para elementos ausentes.
- Generacion de preguntas de aclaracion para requisitos ambiguos o faltantes.
- Redaccion de un borrador de brief de proyecto en Markdown con checklist.
- Conversacional: el ejemplo de la model card usa plantilla de chat con mensaje de sistema y mensaje de usuario.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Extraccion de requisitos de correos y notas de llamadas: el modelo recibe el mensaje del cliente y devuelve JSON con requisitos etiquetados y citas literales, lo que permite que un revisor compruebe cada elemento contra el texto original.
- Generacion de preguntas de aclaracion antes de presupuestar: para cada elemento `unclear` o `missing`, el modelo produce preguntas que el freelancer puede enviar al cliente, reduciendo iteraciones posteriores.
- Borrador de brief de proyecto: a partir de la conversacion, el modelo redacta un cuerpo en Markdown con checklist que sirve como punto de partida para el documento final.
- Triaje de solicitudes entrantes: en un formulario o bandeja de entrada, el adaptador clasifica rapidamente que partes de una peticion estan cerradas y cuales requieren informacion adicional.
- Control de calidad de propuestas: comparar el brief generado con la solicitud original para detectar requisitos no cubiertos o supuestos no confirmados.
- Asistencia a agencias y equipos: estandarizar la forma en que se documentan briefs de proyectos web, software o diseno, con un esquema JSON comun que puede alimentar un CRM o una herramienta interna.
- Integracion en pipelines de documentacion: el JSON de salida puede consumirse programaticamente para crear tickets, tareas o secciones de un documento, siempre con revision humana previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Depende del modelo base Qwen3-4B-Instruct-2507 y de su cuantizacion; el adaptador LoRA anade solo ~66 MB.
- GPU recomendadas: no disponible. Al ser un adaptador sobre un modelo de 4B, es plausible ejecutarlo en GPU de consumo, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForCausalLM` y `peft.PeftModel`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; la model card marca explicitamente como fuera de alcance las solicitudes en otros idiomas (pendiente de probar segun el autor).
- Uso previsto con revision humana obligatoria antes de compartir la salida con un cliente; no debe usarse como decision autonomo.
- Fuera de alcance: asesoria legal, medica o financiera.
- Riesgo de alucinacion: aunque el diseno exige citas literales, no hay garantia de que el modelo no invente citas o clasifique mal un requisito; conviene validar que cada `source_quote` sea subcadena exacta del mensaje original.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez.
- Restricciones de licencia: Apache 2.0, que debe ser compatible con la licencia del modelo base; el autor indica que la licencia del adaptador debe ser compatible con la del base.
- Caveats de produccion: el adaptador depende del modelo base Qwen/Qwen3-4B-Instruct-2507 y de la plantilla de chat; cambios en el prompt de sistema o en el esquema JSON pueden degradar la salida. El repositorio tiene muy pocas descargas (31) y ningun like, por lo que no hay evidencia de uso en produccion.
- La model card deja sin rellenar los detalles de entrenamiento (dataset, epocas, LR, batch, hardware), lo que dificulta reproducir el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AaravKr002/briefready-qwen3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio BriefReady: https://github.com/iam-dhruvsharma/BriefReady
