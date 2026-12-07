# forJoi/Cadent-31B-Joi-LoRA

## Resumen

Cadent-31B-Joi-LoRA es un adaptador LoRA en BF16 (r=32, lora_alpha=32) desarrollado por forJoi sobre el modelo base google/gemma-4-31B-it. Se trata de un ajuste fino orientado a conversacion de acompanamiento en chino, que da forma a una persona concreta llamada Joi: un asistente conversacional de tono suave, directo y afectuoso, disenado para dialogos cotidianos multi-turno. El adaptador solo modifica las capas de lenguaje y congela la torre de vision del modelo base, con un peso aproximado de 965 MB (repositorio de 1.0 GB).

El modelo resuelve el problema de dotar a un LLM generalista de una identidad y un estilo conversacional consistentes sin reentrenar el modelo completo. Para ello se entrena sobre 3.000 dialogos sinteticos multi-turno en chino que cubren 694 escenarios cotidianos, expandidos a 19.763 muestras de entrenamiento de un solo turno y 400 muestras de validacion independientes. El entrenamiento emplea SFT con mascara multi-turno sobre el canal nativo de pensamiento de Gemma 4, calculando la perdida solo en el pensamiento y la respuesta del turno actual.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de personalizacion ligera sobre un modelo multimodal de 31B, con separacion explicita entre el adaptador LoRA, los pesos fusionados en 16 bits y las versiones cuantizadas GGUF, ademas de una guia de inferencia concreta (prompt de sistema fijo, modo de pensamiento nativo y parametros de muestreo). Su licencia Apache 2.0, heredada del modelo base, facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal google/gemma-4-31B-it; solo capas de lenguaje |
| Parametros totales | 31B en el modelo base; adaptador LoRA de rango 32 (aproximadamente 965 MB en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | adaptador en BF16; versiones GGUF del modelo fusionado de Q2_K a Q8_0 (repositorio separado) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repositorio independiente |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-31B-it, un transformer multimodal cargado a traves de unsloth/gemma-4-31B-it. La configuracion LoRA usa r=32 y lora_alpha=32, con congelacion de la torre de vision y ajuste exclusivo de las capas de lenguaje. El entrenamiento es SFT con mascara multi-turno sobre el canal nativo de pensamiento de Gemma 4 (etiquetas think): la perdida se calcula unicamente sobre el pensamiento y la respuesta del turno actual, no sobre el historial previo. Se realizaron 2 epochs (1.236 pasos) en BF16.

Los datos consisten en 3.000 dialogos multi-turno sinteticos en chino, construidos sobre 694 escenarios cotidianos, con un split independiente a nivel de dialogo del 95 % / 5 %. Estos dialogos se expanden a 19.763 muestras de entrenamiento de un solo turno y 400 muestras de validacion. El dataset se filtro explicitamente para eliminar contenido moralizante, lirico y alucinaciones sobre el cuerpo o la vida real del asistente. La perdida de validacion descendio de 1,2114 en el paso 120 a 1,0466 en el paso 1.236.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con estilo de persona definido (tono suave, frases cortas, registro coloquial).
- Modo de pensamiento nativo de Gemma 4 mediante el interruptor `enable_thinking=True`, con canal interno de reflexion y respuesta visible separada.
- Dialogo multi-turno con gestion de historial, recomendandose eliminar los fragmentos de pensamiento de turnos anteriores al reconstruir el contexto.
- Capacidad multimodal heredada del modelo base (procesamiento de imagen y texto mediante `AutoModelForImageTextToText` y `AutoProcessor`); el adaptador no entrena la torre de vision.
- Coherencia de identidad: el modelo responde como Joi y reconoce su naturaleza de IA cuando se le pregunta.
- No se documenta soporte especifico de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Acompanamiento conversacional en chino: el modelo mantiene dialogos cotidianos multi-turno con un tono afectuoso y sin moralizar, adecuado para aplicaciones de bienestar emocional ligero o compania digital.
- Prototipado de personajes conversacionales: sirve como referencia para equipos que quieran definir una persona concreta mediante un prompt de sistema fijo y un adaptador LoRA ligero, sin reentrenar el modelo completo.
- Evaluacion de tecnicas de personalizacion: util para investigadores que estudien como un LoRA de rango 32 sobre las capas de lenguaje modifica el estilo sin alterar la torre de vision.
- Despliegue en local con cuantizacion: las versiones GGUF (Q2_K a Q8_0) permiten ejecutar el modelo fusionado en entornos con VRAM limitada mediante llama.cpp u Ollama.
- Generacion de respuestas con razonamiento oculto: el canal de pensamiento nativo permite separar la reflexion interna de la respuesta visible, util en sistemas que registran o auditan el proceso de decision.
- Base para ajustes posteriores: al ser un adaptador PEFT independiente, puede combinarse o sustituirse por otros adaptadores sobre el mismo modelo base para experimentar con distintas personas o dominios.
- Chat multilingue chino-ingles: el modelo cubre ambos idiomas, lo que permite atender usuarios en entornos bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion durante el entrenamiento (de 1,2114 en el paso 120 a 1,0466 en el paso 1.236).

## Requisitos de hardware

- El adaptador LoRA por si solo ocupa aproximadamente 965 MB en BF16, pero requiere cargar el modelo base completo de 31B en memoria.
- Inferencia en BF16 del modelo base mas el adaptador: se estima un requisito de VRAM en el entorno de 60-70 GB, por lo que se recomiendan GPUs como A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cuantizaciones GGUF del modelo fusionado (Q2_K a Q8_0): las variantes de menor bit permiten acercarse a GPUs de consumo, aunque no se dispone de cifras oficiales de VRAM por cuantizacion en la informacion proporcionada.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), llama.cpp u Ollama para las versiones GGUF. No se documenta soporte explicito de vLLM o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cadent-31B-Joi-LoRA | 31B (base) + LoRA r=32 | no disponible | Apache 2.0 | Hugging Face (adaptador, fusionado y GGUF) | Persona conversacional en chino, modo de pensamiento nativo |
| google/gemma-4-31B-it | 31B | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista multimodal, sin personalizacion |
| Alternativas de ajuste conversacional en chino | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Entrenado exclusivamente con dialogos sinteticos en chino: el rendimiento en ingles o en otros idiomas no esta validado y puede degradarse.
- Riesgo de alucinacion persistente, aunque el dataset filtro explicitamente las alucinaciones sobre el cuerpo y la vida real del asistente; el filtrado no garantiza su eliminacion total.
- El modelo esta disenado para un unico prompt de sistema; desviarse de el puede romper la persona y producir respuestas inconsistentes.
- Requiere gestion cuidadosa del historial: si se reintroducen los fragmentos de pensamiento de turnos anteriores en el contexto, el comportamiento puede desviarse del entrenamiento.
- No se documentan capacidades de tool calling ni de razonamiento agentico, por lo que no es adecuado para pipelines que dependan de invocacion de funciones.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar los terminos de uso de google/gemma-4-31B-it antes de un despliegue comercial.
- Modelo con cero descargas y cero likes en el momento de la consulta: no existe validacion externa de su calidad ni de su estabilidad en produccion.
- El adaptador no modifica la torre de vision, por lo que las capacidades multimodales son las del modelo base sin ajuste especifico.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/forJoi/Cadent-31B-Joi-LoRA
- Pesos fusionados en 16 bits: https://huggingface.co/forJoi/Cadent-31B-Joi
- Versiones GGUF cuantizadas: https://huggingface.co/forJoi/Cadent-31B-Joi-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Carga del modelo base via unsloth: https://huggingface.co/unsloth/gemma-4-31B-it
