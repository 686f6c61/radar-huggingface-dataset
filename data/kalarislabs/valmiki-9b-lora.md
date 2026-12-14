# Kalarislabs/valmiki-9b-lora

## Resumen

valmiki-9b-lora es un adaptador LoRA desarrollado por KalarisLabs sobre el modelo base Qwen/Qwen3.5-9B, orientado especificamente a la generacion de texto de estilo humano en tareas de escritura. El adaptador se entreno sobre 128.953 documentos humanos anteriores a 2022, distribuidos en 11 dominios que incluyen correo electronico, blogs y ensayos, preguntas y respuestas, noticias, secciones academicas, resumenes divulgativos de articulos cientificos, literatura, libros y conversaciones sociales.

El objetivo del proyecto es reducir el llamado "tono de asistente" (assistant voice) que caracteriza a los modelos alineados mediante RLHF, produciendo una escritura mas natural, directa y con menos muletillas. Para ello se aplico un proceso de curacion del corpus que elimina correos electronicos, URL, marcadores de cita, caracteres unicode ocultos y guiones largos, y se entreno el adaptador con rango 64 y alpha 128 sobre las proyecciones de atencion y las capas feed-forward, incluyendo modulos especificos de la arquitectura GDN del modelo base.

Es relevante ahora porque representa un checkpoint de investigacion publicado de forma abierta (licencia Apache 2.0) que documenta de manera transparente su estado incompleto: se detuvo el entrenamiento en el paso 1400 de 1591 (aproximadamente el 88% de una epoca) sin ejecutar la fase de DPO ni la bateria completa de evaluacion ValmiBench. El tamano del adaptador es de 0,6 GB, lo que lo hace ligero de distribuir y aplicar sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 con capas GDN |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles principalmente (English-first segun la model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 64 y alpha 128, aplicada sobre las proyecciones de atencion q/k/v/o, las capas feed-forward gate/up/down y los modulos especificos de la arquitectura GDN del modelo base (in_proj_qkv, in_proj_z, out_proj). El modelo base es Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parametros que incorpora mecanismos GDN (probablemente una variante de atencion lineal o hibrida), aunque la model card no detalla la arquitectura interna del base.

El entrenamiento se realizo sobre 128.953 filas tras un proceso de curacion que partio de 131.000 documentos: se eliminaron datos personales identificables (PII), citas textuales, duplicados exactos y se reservo un conjunto de evaluacion. La auditoria del corpus confirma cero correos electronicos, cero URL, cero marcadores de cita, cero caracteres unicode ocultos y cero guiones largos. El entrenamiento se detuvo en el paso 1400 de 1591 (aproximadamente el 88% de una epoca) y no se ejecuto la fase de DPO ni la bateria de evaluacion ValmiBench. No se anade marca de agua y los pesos base de Qwen no la incorporan.

## Capacidades

- Generacion de texto con estilo humano en dominios de escritura: correo electronico, blogs y ensayos, noticias, resumenes divulgativos, literatura y conversacion.
- Redaccion en primera persona mediante prompts de sistema explicitos ("you are the user, first person"), que reducen la deriva de identidad.
- Escritura de secciones academicas a nivel de seccion (no articulos completos).
- Ficcion corta (no novelas).
- Generacion de briefs densos mediante un enfoque de dos pasadas (notes-first).
- Control del modo de razonamiento: la model card recomienda desactivar el thinking (enable_thinking=False) para las tareas de escritura.
- Soporte de plantilla de chat de Qwen (apply_chat_template) con roles system/user.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Redaccion de correo electronico profesional: el adaptador esta entrenado especificamente sobre documentos de correo y produce mensajes directos y calidos sin muletillas, adecuado para equipos comerciales que necesitan borradores personalizados en primera persona.
- Generacion de contenido para blogs y ensayos: el corpus de blogs y ensayos permite producir textos con voz natural para marketing de contenidos, con control de tono mediante el prompt de sistema.
- Resumenes divulgativos de articulos cientificos: el entrenamiento sobre journal lay summaries lo hace util para convertir abstracts tecnicos en explicaciones accesibles para publicos no especialistas.
- Redaccion de secciones academicas: util para investigadores que necesitan borradores de introducciones, discusiones o conclusiones a nivel de seccion, verificando despues los datos contra las fuentes.
- Ficcion corta y narrativa breve: adecuado para relatos y piezas de ficcion de extension corta, no para novelas completas.
- Atencion al cliente y respuestas en Q&A: el corpus incluye pares de preguntas y respuestas y conversaciones sociales, lo que permite generar respuestas con un registro mas humano en sistemas de soporte.
- Generacion de noticias y notas de prensa: el dominio de noticias del corpus permite redactar piezas informativas con estilo periodistico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados publicados de ValmiBench, SlopBench, Pangram ni GPTZero.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB en disco; los requisitos de VRAM dependen del modelo base Qwen3.5-9B.
- Para el modelo base en bfloat16 se estiman aproximadamente 18 GB de VRAM, lo que requiere GPU de clase A100 40 GB, H100 o L40S para inferencia comoda.
- En cuantizacion de 4 bits (no documentada oficialmente para este adaptador) el modelo base podria caber en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque la combinacion con el adaptador no esta validada en la model card.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| valmiki-9b-lora | 9B (base) + LoRA r=64 | no disponible | Escritura estilo humano sobre Qwen3.5-9B | apache-2.0 | Checkpoint de investigacion (88% de una epoca, sin DPO) |
| Qwen/Qwen3.5-9B | 9B | no disponible | Modelo base generalista | no disponible | Modelo base publicado |
| Alternativas de escritura sobre Llama o Mistral | no disponible | no disponible | Adaptadores LoRA de escritura | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre valmiki-9b-lora y otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion no validado: se entreno aproximadamente el 88% de una epoca y no se ejecuto la fase de DPO, por lo que se espera voz residual de asistente en las salidas.
- Sin resultados de evaluacion publicados: no hay datos de ValmiBench, SlopBench, Pangram ni GPTZero que permitan medir la calidad o la deteccion de texto generado.
- Sesgos del corpus: entrenado sobre documentos humanos anteriores a 2022, lo que puede reflejar sesgos de ese periodo y de los dominios seleccionados.
- Riesgo de alucinacion: la model card recomienda verificar hechos y cifras contra la fuente en pasajes densos.
- Limitaciones de alcance: escritura academica a nivel de seccion (no articulos completos), ficcion corta (no novelas) e ingles como idioma principal.
- Deriva de identidad: requiere prompts de sistema explicitos en primera persona para reducir la confusion entre el asistente y el usuario.
- Licencia Apache 2.0 permite uso comercial, pero el estado incompleto del entrenamiento desaconseja su uso en produccion sin evaluacion adicional.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran estas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kalarislabs/valmiki-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
