# avanishkasar/saarthi-toolcall-4b

## Resumen

Saarthi-ToolCall-4B es un ajuste fino de Qwen3.5-4B orientado especificamente a function calling y tool use en ingles y en ocho idiomas de la India (hindi, marathi, tamil, bengali, telugu, gujarati, kannada y hinglish). Lo desarrolla avanishkasar en el marco del reto Adaption *Adaptive Intelligence Challenge*, con un dataset propio generado mediante Adaption Invent + Translate y entrenamiento con AutoScientist (cinco iteraciones de LoRA). Su propuesta diferencial no es tanto la precision al seleccionar herramientas como la **abstencion**: cuando ninguna herramienta del catalogo encaja con la peticion del usuario, el modelo devuelve `{"name": null, "reason": "..."}` en lugar de inventar una llamada.

El modelo parte de la arquitectura Qwen3.5-4B (transformer decoder-only, familia `qwen3_5_text`) y conserva los 4.205.751.296 parametros del modelo base, con pesos completos fusionados en safetensors (repo de 8,4 GB). La relevancia actual esta en el nicho concreto que cubre: asistentes de agente para el mercado indio, donde los modelos generalistas suelen degradar la abstencion al traducir el contexto a idiomas distintos del ingles.

Los resultados publicados en BFCL v4 muestran mejoras claras en la metrica de "ninguna herramienta encaja": en ingles pasa de 0,758 a 0,912, y en los idiomas indic evaluados sube de aproximadamente 0,60 a aproximadamente 0,84, a costa de una ligera perdida en seleccion de herramienta (por ejemplo, en marathi simple baja de 0,95 a 0,90). La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`, base Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los benchmarks se ejecutaron a 4 bits, pero no se listan formatos publicados) |
| Idiomas soportados | en, hi, mr, ta, bn, te, gu, kn (mas hinglish en la practica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos completos fusionados); adaptador LoRA disponible por separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen3.5-4B, en su variante de texto (`qwen3_5_text`), posteriormente fusionado en pesos completos. El entrenamiento se realizo con AutoScientist a lo largo de cinco iteraciones, apoyandose en un dataset propio de 13.323 filas en nueve idiomas con un 27 % de ejemplos de abstencion. Antes del entrenamiento se aplico un proceso de descontaminacion contra BFCL que elimino 741 filas (709 por coincidencia de nombre de herramienta y 32 por solapamiento de 8-gramas), lo que refuerza la validez de los resultados reportados.

Un detalle tecnico relevante documentado por el autor: el adaptador exportado por AutoScientist usa claves del tipo `base_model.model.model.language_model.layers.*`, que con el CausalLM de solo texto de Qwen3.5 hacen que PEFT no cargue nada de forma silenciosa. El adaptador publicado se ha remapeado a `model.layers.*` mediante un script (`scripts/fix_adapter.py`). No se detallan en la informacion disponible ni el volumen total de tokens de entrenamiento, ni si hubo RLHF o DPO, ni innovaciones de inferencia como decodificacion especulativa.

## Capacidades

- Function calling y tool use: genera llamadas estructuradas en el formato `{"name": "<tool>", "arguments": {...}}`.
- Abstencion explicita: devuelve `{"name": null, "reason": "..."}` cuando ninguna herramienta del catalogo es adecuada, con una tasa de acierto de abstencion de aproximadamente 0,84-0,91 segun idioma en BFCL v4.
- Soporte multilingue para ingles, hindi, marathi, tamil, bengali, telugu, gujarati, kannada y hinglish.
- Seleccion entre multiples herramientas candidatas (escenario "multiple" de BFCL), con tasas de 0,85-0,905.
- Manejo de peticiones simples de una sola llamada (escenario "simple"), con tasas de 0,89-0,927.
- Capacidades generales de generacion de texto y razonamiento heredadas de Qwen3.5-4B (no evaluadas de forma especifica en la informacion disponible).
- No se documentan capacidades de vision, audio, thinking mode ni razonamiento multi-paso con agentes.

## Casos de uso

- Asistentes de voz o chat para atención al cliente en la India: el modelo puede mapear peticiones en hindi, marathi o hinglish a las herramientas del backend (consultar pedido, cambiar direccion, abrir incidencia) y, cuando la peticion no corresponde a ninguna accion disponible, responder con una abstencion razonada en lugar de ejecutar una llamada erronea. Es adecuado por su cobertura de ocho idiomas indic y su entrenamiento especifico en abstencion.
- Enrutamiento de intenciones en pipelines de agentes: dado un catalogo de funciones (APIs internas, acciones de CRM, comandos de sistema), el modelo actua como clasificador y extractor de argumentos en una sola pasada, con salida JSON directamente parseable.
- Automatizacion de soporte en e-commerce con catalogo cerrado de acciones: si el usuario pide algo fuera del catalogo (por ejemplo, una devolucion de un pedido que no existe en el sistema), el modelo devuelve `name: null` con una razon, lo que permite al orquestador derivar a un humano sin efectos secundarios.
- Integracion en asistentes de banca o finanzas para el mercado indio: consulta de saldo, transferencias o bloqueo de tarjeta mediante herramientas, con salvaguarda de abstencion para peticiones ambiguas o fuera de dominio.
- Despliegue en entornos con recursos limitados: con 4,2 mil millones de parametros, es viable en una unica GPU de consumo a 4 bits, lo que permite ejecutar el enrutador de herramientas en local o en el borde sin depender de APIs externas.
- Generacion de datos sinteticos de tool calling multilingue: el modelo puede usarse para etiquetar o ampliar datasets de function calling en idiomas indic, dado su formato de salida estricto y su comportamiento de abstencion calibrado.
- Evaluacion comparativa de robustez multilingue: sirve como referencia para medir cuanto degrada la precision de tool calling al pasar del ingles a idiomas de bajos recursos, gracias a los resultados BFCL publicados por idioma.

## Benchmarks y rendimiento

Resultados en BFCL v4, con el mismo prompt y precision de 4 bits para el modelo base y el ajustado:

| Idioma | Modelo | Simple | Ninguna herramienta encaja | Multiple | Media |
|---|---|---|---|---|---|
| Ingles (400/240/200) | base | 0,917 | 0,758 | 0,925 | 0,867 |
| Ingles | ajustado | 0,927 | 0,912 | 0,905 | 0,915 |
| Hindi (100 por escenario) | base | 0,93 | 0,63 | 0,92 | 0,827 |
| Hindi | ajustado | 0,90 | 0,84 | 0,86 | 0,867 |
| Marathi | base | 0,95 | 0,60 | 0,93 | 0,827 |
| Marathi | ajustado | 0,90 | 0,85 | 0,85 | 0,867 |
| Hinglish | base | 0,95 | 0,58 | 0,91 | 0,813 |
| Hinglish | ajustado | 0,89 | 0,84 | 0,86 | 0,863 |

Los conjuntos de prueba indic son traducciones automaticas de items BFCL, no redactados por hablantes nativos. El autor menciona tambien un modelo hermano de 2B (`avanishkasar/saarthi-toolcall-2b`) que pasa de 0,59 a 0,86 de media en hindi. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB en FP16/BF16 para los 4,2 mil millones de parametros; en torno a 2,5-3 GB a 4 bits (los benchmarks del autor se ejecutaron a 4 bits).
- GPU recomendadas: A100 o H100 para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o L40S para inferencia de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM a 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: transformers (ejemplo oficial de la model card con `AutoModelForCausalLM` y `device_map="auto"`), vLLM y TGI para servicio de alto rendimiento, llama.cpp u Ollama si se generan pesos GGUF (no se publican en el repo segun la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saarthi-ToolCall-4B | 4,2 B | no disponible | Function calling multilingue indic con abstencion | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Saarthi-ToolCall-2B | no disponible | no disponible | Version reducida del mismo ajuste | Apache 2.0 (segun tags del autor) | Hugging Face |

La comparacion cuantitativa disponible se limita al propio modelo base: el ajuste gana en abstencion (ingles de 0,758 a 0,912; hindi de 0,63 a 0,84) y en media global, con una perdida pequena en seleccion simple y multiple. No se dispone de datos de otros modelos especializados en tool calling multilingue para una comparativa mas amplia.

## Limitaciones y advertencias

- La evaluacion en idiomas indic usa traducciones automaticas de BFCL, no items redactados por hablantes nativos; los resultados pueden sobreestimar o subestimar el rendimiento real en produccion.
- No se ha probado en conversaciones multi-turno ni en llamadas paralelas a multiples herramientas, dos escenarios habituales en agentes reales.
- Ligera degradacion en seleccion de herramienta respecto al base en algunos escenarios (marathi simple de 0,95 a 0,90; hinglish simple de 0,95 a 0,89); el ajuste prioriza la abstencion sobre la agresividad de seleccion.
- Riesgo de alucinacion en argumentos: el modelo puede rellenar parametros con valores plausibles pero incorrectos cuando la peticion es ambigua; conviene validar el JSON contra un esquema antes de ejecutar la herramienta.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Qwen3.5-4B, arrastra los sesgos del corpus del modelo base.
- El adaptador LoRA original de AutoScientist requiere remapeo de claves para cargar con el CausalLM de solo texto; usar el adaptador sin el script de correccion provoca una carga silenciosa sin efecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y del dataset de entrenamiento antes de un despliegue en produccion.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avanishkasar/saarthi-toolcall-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/avanishkasar/saarthi-toolcall-multilingual
- Adaptador LoRA: https://huggingface.co/avanishkasar/saarthi-toolcall-4b-lora
- Modelo hermano de 2B: https://huggingface.co/avanishkasar/saarthi-toolcall-2b
