# Kalarislabs/valmiki-9b

## Resumen

valmiki-9b es un adaptador LoRA de escritura desarrollado por Kalarislabs sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es generar texto con estilo humano en generos como correo electronico, blogs y ensayos, secciones de articulos de investigacion, notas cientificas, preguntas y respuestas y ficcion breve. Se entrena unicamente con escritura humana publicada antes de noviembre de 2022 y se orienta a la redaccion y reescritura de textos que vaya a leer una persona, con los hechos aportados en el brief.

El modelo se distribuye exclusivamente como adaptador PEFT (LoRA), no como pesos fusionados en BF16, porque el presupuesto de computo se detuvo antes de generar el merge. El checkpoint publicado corresponde al paso 1400 de 1591 (aproximadamente el 88 % de la primera epoca) y no cuenta con evaluaciones superadas (ValmiBench, SlopBench ni detectores como Pangram o GPTZero). El dataset empleado tiene 128 953 filas y se declara limpio de PII, URLs, cadenas de citas, unicode oculto y guiones largos.

Es relevante como ejemplo de un modelo especializado en estilo de escritura humana, con una model card que documenta de forma explicita su estado incompleto de entrenamiento y la ausencia de evaluaciones, algo poco habitual en adaptadores publicados. No es un modelo de agentes, programacion ni razonamiento, y su uso previsto es el ingles como idioma principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | 9B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-9B, no especificada) |
| Tipos de cuantizacion | No disponible; pesos del adaptador en PEFT, merge local en BF16 posible con PEFT |
| Idiomas soportados | Ingles primero (segun la model card); lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador LoRA PEFT (repositorio separado: Kalarislabs/valmiki-9b-lora); no se publicaron pesos fusionados BF16 |

## Arquitectura y entrenamiento

valmiki-9b no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado al modelo base Qwen/Qwen3.5-9B mediante la libreria PEFT. La model card no detalla la arquitectura interna del base (tipo de atencion, capas, dimensiones) ni la configuracion del adaptador (rango, modulos objetivo, alpha), por lo que esos datos quedan como no disponibles.

El entrenamiento se realizo sobre un dataset de 128 953 filas compuesto exclusivamente por escritura humana publicada antes de noviembre de 2022, auditado para eliminar PII, URLs, cadenas de citas, unicode oculto y guiones largos. El checkpoint publicado esta en el paso 1400 de 1591, aproximadamente el 88 % de la primera epoca. La model card indica que el ajuste por preferencias (DPO) estaba planificado pero no se ejecuto, y que no se anadio ninguna marca de agua al modelo. No se han publicado evaluaciones superadas (ValmiBench, SlopBench, Pangram, GPTZero).

## Capacidades

- Generacion de texto con estilo de escritura humana en generos concretos: correo electronico, blogs y ensayos, secciones de articulos de investigacion, notas cientificas y de divulgacion, preguntas y respuestas y ficcion breve.
- Redaccion y reescritura de textos destinados a ser leidos por personas, siempre que los hechos se proporcionen en el brief.
- Escritura academica a nivel de seccion, no de articulo completo.
- Capacidad multilingue limitada: el modelo se declara English-first y no se lista soporte de otros idiomas.
- No es un modelo de agentes, programacion ni razonamiento segun la propia model card.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Redaccion de correos electronicos profesionales: el modelo puede generar borradores con tono humano a partir de un brief con los hechos, destinado a revision humana antes del envio. Es adecuado porque el entrenamiento se centra en generos de escritura cotidiana y el uso previsto es drafting con revision.
- Creacion de entradas de blog y ensayos: util para producir borradores largos con estilo menos mecanico que el de modelos generalistas, siempre que el autor aporte los datos y la estructura.
- Redaccion de secciones de articulos de investigacion: puede generar introducciones, discusiones o resumenes a nivel de seccion a partir de notas y resultados; no se recomienda para articulos completos.
- Notas cientificas y briefs de divulgacion: redaccion de resumenes tecnicos para publico no especializado, con los datos tecnicos en el brief.
- Generacion de preguntas y respuestas: creacion de pares pregunta-respuesta con redaccion natural para documentacion, FAQ o material didactico.
- Ficcion breve: generacion de relatos cortos o escenas con estilo humano, con revision editorial posterior.
- Reescritura para reducir marcas de texto generado: si el objetivo es un texto con estilo mas humano, el modelo puede reescribir borradores existentes, aunque no hay evaluaciones publicadas con detectores que respalden esta afirmacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay evaluaciones superadas de ValmiBench, SlopBench ni de detectores como Pangram o GPTZero.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen/Qwen3.5-9B y de la cuantizacion. Para un modelo de 9B en BF16 se estiman aproximadamente 18-20 GB de VRAM (pesos mas overhead de contexto); en cuantizacion de 8 bits, en torno a 10-12 GB; en 4 bits, en torno a 6-8 GB. Estas cifras son estimaciones genericas para 9B, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 en inferencia ajustada o cuantizacion 8 bits; RTX 3090/4080 (16-24 GB) para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizacion, siempre que el adaptador se fusione o se cargue con el base.
- Opciones de despliegue: el adaptador requiere cargar el base Qwen/Qwen3.5-9B y aplicar el LoRA con PEFT, o fusionar pesos localmente con PEFT y desplegar con vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF. No se documenta ningun formato GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas por el autor. La siguiente tabla compara caracteristicas estructurales con alternativas del mismo rango de tamano, marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| valmiki-9b | 9B (base) + LoRA | No disponible | Apache-2.0 | Adaptador PEFT | Escritura con estilo humano, ingles primero |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | Modelo generalista base |
| Modelos de escritura de 7-9B generalistas | 7-9B | Variable | Variable | Variable | Proposito general |

No se han identificado en la informacion proporcionada modelos comparables especificos de escritura con estilo humano del mismo tamano con datos verificables.

## Limitaciones y advertencias

- Checkpoint incompleto: paso 1400 de 1591 (aproximadamente el 88 % de la primera epoca), sin entrenamiento completado.
- Sin evaluaciones: no se ejecutaron ValmiBench, SlopBench, Pangram ni GPTZero; no hay evidencia publicada de calidad ni de reduccion de deteccion de texto generado.
- DPO planificado pero no ejecutado: el ajuste por preferencias hacia borradores humanos no se realizo.
- Solo adaptador LoRA: no hay pesos fusionados BF16 publicados; el usuario debe fusionar localmente con PEFT, lo que anade pasos y riesgo de error en el despliegue.
- Idioma: ingles primero; el soporte de otros idiomas no esta documentado.
- Alcance limitado: no es un modelo de agentes, programacion ni razonamiento; no se documenta tool calling.
- Escritura academica solo a nivel de seccion, no de articulo completo.
- Riesgo de alucinacion: al ser un modelo de escritura sin evaluaciones de fidelidad factual, los hechos deben aportarse en el brief y revisarse.
- Datos de entrenamiento limitados a publicaciones anteriores a noviembre de 2022, lo que implica desconocimiento de eventos y practicas posteriores.
- Licencia Apache-2.0 en el adaptador; deben verificarse las condiciones del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- Sin marca de agua anadida, lo que puede ser relevante segun la normativa aplicable al despliegue.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Kalarislabs/valmiki-9b
- Repositorio del LoRA: https://huggingface.co/Kalarislabs/valmiki-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
