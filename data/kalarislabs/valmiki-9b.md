# Kalarislabs/valmiki-9b

## Resumen

Valmiki-9B es un adaptador LoRA desarrollado por Kalaris Labs sobre el modelo base Qwen/Qwen3.5-9B, orientado a la generacion de texto con estilo humano en dominios como correo electronico, blogs y ensayos, secciones de articulos academicos, notas breves de ciencia, preguntas y respuestas y ficcion corta. El modelo ha sido entrenado exclusivamente con textos humanos publicados antes de noviembre de 2022.

El proyecto se publica como adaptador PEFT y no como pesos fusionados: la fusion en BF16 no llego a producirse antes de que se detuviera el presupuesto de computo, por lo que el usuario debe fusionar localmente con PEFT si necesita pesos completos. El checkpoint publicado corresponde al paso 1400 de 1591 (aproximadamente el 88 % de la primera epoca).

El modelo es relevante como ejemplo de entrenamiento de escritura humana con un dataset auditado (128.953 filas limpias de PII, URL, cadenas de citas, unicode oculto y guiones largos) y sin marca de agua, aunque carece de evaluaciones superadas en ValmiBench, SlopBench, Pangram o GPTZero, y el ajuste por preferencias (DPO) estaba planificado pero no se ejecuto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-9B |
| Parametros totales | no disponible (modelo base de 9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles principalmente (English-first) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador PEFT/LoRA (los pesos fusionados en BF16 no se publicaron) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B. Los pesos se distribuyen como adaptador PEFT y requieren fusion local con PEFT para obtener pesos completos en BF16. No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de su identificador.

El entrenamiento se realizo sobre 128.953 filas de texto humano publicado antes de noviembre de 2022, con un dataset auditado para eliminar PII, URL, cadenas de citas, unicode oculto y guiones largos. El checkpoint publicado corresponde al paso 1400 de 1591 (aproximadamente el 88 % de la primera epoca). No se ejecuto el ajuste por preferencias DPO, aunque estaba planificado. No se anadio marca de agua al modelo.

## Capacidades

- Generacion de texto con estilo humano en correo electronico, blogs, ensayos, secciones de articulos academicos, notas de ciencia, preguntas y respuestas y ficcion corta.
- Redaccion y reescritura de texto a nivel de seccion (no articulos academicos completos).
- Generacion de texto en ingles prioritariamente.
- No esta disenado como agente, programador ni modelo de razonamiento.
- No se dispone de informacion sobre soporte de tool calling, function calling ni capacidades multilingues adicionales.

## Casos de uso

- Redaccion de correos profesionales: el modelo puede generar borradores de correo con el estilo y el contexto proporcionados en el brief, ya que fue entrenado sobre escritura humana real de dominio empresarial.
- Creacion de contenido para blogs y ensayos: permite generar secciones con tono humano a partir de hechos aportados en el brief, evitando el estilo generico de modelos entrenados en datos sinteticos.
- Redaccion de secciones academicas: adecuado para producir introducciones, discusiones o resumenes a nivel de seccion, dado que el entrenamiento cubre escritura academica y no requiere razonamiento autonomo.
- Notas y briefs de ciencia: util para condensar informacion cientifica en textos breves con estilo proximo al de un divulgador o investigador humano.
- Ficcion corta: el entrenamiento incluye ficcion corta, por lo que puede asistir en relatos breves con estilo personal.
- Reescritura y humanizacion de drafts: el modelo fue entrenado sobre textos humanos limpios (sin unicode oculto ni guiones largos), lo que puede resultar util para reescribir textos eliminando artefactos tipicos de generacion automatica.
- Atencion al cliente en texto escrito: puede redactar respuestas a partir de hechos aportados, aunque no dispone de capacidades de agente ni de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hubo evaluacion que superase el filtro de calidad (ValmiBench, SlopBench, Pangram y GPTZero no se ejecutaron).

## Requisitos de hardware

- El modelo base es Qwen3.5-9B; el adaptador LoRA es de tamano reducido, pero la inferencia requiere cargar el modelo base completo.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; en funcion de la cuantizacion del modelo base (no publicada) el consumo variara.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| valmiki-9b (Kalarislabs) | 9B base + LoRA | no disponible | evaluacion no ejecutada | Apache 2.0 | adaptador PEFT en Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible | no disponible en esta ficha | disponible en Hugging Face |
| Alternativas de escritura humanizada | no disponibles | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint incompleto: 1400 de 1591 pasos, aproximadamente el 88 % de la primera epoca.
- Sin evaluacion que supere los filtros de calidad: ValmiBench, SlopBench, Pangram y GPTZero no se ejecutaron.
- No se ejecuto el ajuste por preferencias DPO; estaba planificado pero no se realizo.
- Solo ingles como idioma prioritario (English-first), sin datos publicados sobre otros idiomas.
- No es un agente, ni un modelo de programacion, ni un modelo de razonamiento; no se debe usar para tareas de ese tipo.
- Escritura academica solo a nivel de seccion, no articulos completos.
- Los pesos no se publican fusionados en BF16; el usuario debe fusionar el adaptador localmente con PEFT, lo que anade un paso de infraestructura.
- Entrenado solo con texto publicado antes de noviembre de 2022, por lo que puede desconocer hechos posteriores a esa fecha.
- Sesgos conocidos: no se informa en la model card.
- Riesgo de alucinacion: no se informa, aunque la model card indica que los hechos deben aportarse en el brief.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-9B (no disponibles en esta ficha).
- Repositorio con 0 descargas y 0 likes; tamano de repo de 0,0 GB y creado el 13 de diciembre de 2026, lo que indica un modelo reciente y sin validacion de la comunidad.

## Enlaces

- Modelo: https://huggingface.co/Kalarislabs/valmiki-9b
- Adaptador LoRA: https://huggingface.co/Kalarislabs/valmiki-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
