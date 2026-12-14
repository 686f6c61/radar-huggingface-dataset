# avanishkasar/saarthi-toolcall-4b-lora

## Resumen

Saarthi-ToolCall-4B es un adaptador LoRA sobre Qwen/Qwen3.5-4B desarrollado por avanishkasar, orientado especificamente a function calling y tool use multilingue en lenguas de la India. El modelo resuelve un problema concreto: los LLM generalistas tienden a inventar llamadas a herramientas cuando ninguna encaja con la peticion del usuario, y este comportamiento se agrava en idiomas distintos del ingles. Saarthi se entrena para abstenerse explicitamente en esos casos, devolviendo una respuesta estructurada de rechazo en lugar de una llamada falsa.

El adaptador forma parte del Adaptive Intelligence Challenge de Adaption. El dataset se genero con Adaption Invent y Translate, el entrenamiento se hizo con AutoScientist en cinco iteraciones de LoRA, y el analisis con Visualize. El resultado es un modelo de 4B de parametros con licencia Apache 2.0, entrenado sobre 13.323 filas en 9 idiomas con un 27% de ejemplos de abstencion, y evaluado sobre BFCL v4 en ingles, hindi, marati y hinglish.

La relevancia practica esta en su tamano reducido (4B) combinado con soporte nativo de tool calling en ocho idiomas (ingles, hindi, marati, tamil, bengali, telugu, gujarati y kannada) y una tasa de abstencion que pasa del 60% al 84% en lenguas indicas tras el ajuste, con un coste pequeno en seleccion de herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B como base) con adaptador LoRA |
| Parametros totales | 4B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Evaluado en 4-bit; el modelo base Qwen3.5-4B admite las cuantizaciones habituales de la familia |
| Idiomas soportados | en, hi, mr, ta, bn, te, gu, kn (mas hinglish en los datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el modelo causal Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador se exporto originalmente con claves del tipo `base_model.model.model.language_model.layers.*`, que con el CausalLM text-only de Qwen3.5 no cargan nada de forma silenciosa en PEFT; el autor lo remapeo a `model.layers.*` mediante `scripts/fix_adapter.py`. El repo ocupa 0,2 GB, coherente con un adaptador de bajo rango y no con pesos completos.

El dataset de entrenamiento contiene 13.323 filas en 9 idiomas, con un 27% de ejemplos de abstencion. Se aplico decontaminacion contra BFCL: 741 filas eliminadas, 709 por coincidencia de nombre de herramienta y 32 por solapamiento de 8-gramas. El entrenamiento se realizo con AutoScientist en cinco iteraciones de LoRA. El formato de salida esperado es `{"name": "<tool>", "arguments": {...}}` para llamadas validas y `{"name": null, "reason": "..."}` para abstenciones.

## Capacidades

- Function calling estructurado en formato JSON con nombre de herramienta y argumentos.
- Abstencion explicita cuando ninguna herramienta del catalogo encaja con la peticion, con motivo textual.
- Soporte multilingue de tool use en ingles, hindi, marati, tamil, bengali, telugu, gujarati y kannada, ademas de hinglish.
- Seleccion entre multiples herramientas candidatas (escenario "multiple" de BFCL).
- Manejo de peticiones simples de una sola llamada (escenario "simple").
- No se ha validado soporte de llamadas multi-turno ni llamadas en paralelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz o chat para servicios publicos en la India: el modelo gestiona peticiones de usuario en hindi, marati o tamil y decide si debe invocar una API (consulta de saldo, estado de tramite) o responder que no dispone de herramienta adecuada, evitando llamadas erroneas en produccion.
- Enrutado de intenciones en pipelines RAG con catalogo de herramientas: dado un conjunto de funciones disponibles, el modelo emite la llamada JSON correcta o una abstencion, lo que permite derivar al fallback humano cuando la peticion queda fuera de cobertura.
- Agentes de atencion al cliente con catalogo acotado: la tasa de abstencion del 84% en lenguas indicas reduce las llamadas fantasma a APIs internas, un fallo costoso en integraciones B2C.
- Automatizacion de back-office multilingue: extraccion de parametros (fechas, identificadores, importes) desde texto libre en ocho idiomas para invocar funciones de ERP o CRM.
- Integracion en pipelines de CI/CD de agentes: al ser un adaptador LoRA de 0,2 GB sobre un base de 4B, se puede desplegar junto al modelo base en una sola GPU y versionar el adaptador por separado.
- Evaluacion y benchmarking interno de tool calling en lenguas indicas: sirve como referencia reproducible sobre BFCL v4 traducido para comparar futuros ajustes.
- Prototipado rapido en entornos con GPU consumer: el par base + adaptador en 4-bit cabe en GPUs de 8-16 GB, lo que facilita pruebas locales antes de escalar.

## Benchmarks y rendimiento

Resultados sobre BFCL v4 con el mismo prompt y precision 4-bit para base y ajustado:

| Idioma | Modelo | Simple | Sin herramienta adecuada | Multiple | Media |
|---|---|---|---|---|---|
| Ingles (400/240/200) | base | 0,917 | 0,758 | 0,925 | 0,867 |
| Ingles | ajustado | 0,927 | 0,912 | 0,905 | 0,915 |
| Hindi (100 por categoria) | base | 0,93 | 0,63 | 0,92 | 0,827 |
| Hindi | ajustado | 0,90 | 0,84 | 0,86 | 0,867 |
| Marati | base | 0,95 | 0,60 | 0,93 | 0,827 |
| Marati | ajustado | 0,90 | 0,85 | 0,85 | 0,867 |
| Hinglish | base | 0,95 | 0,58 | 0,91 | 0,813 |
| Hinglish | ajustado | 0,89 | 0,84 | 0,86 | 0,863 |

El patron es consistente: la abstencion sube entre 20 y 26 puntos porcentuales en lenguas indicas, mientras que la seleccion simple y multiple cae entre 3 y 9 puntos. El modelo hermano de 2B (`avanishkasar/saarthi-toolcall-2b`) pasa de 0,59 a 0,86 de media en hindi. Los conjuntos de evaluacion indicos son traducciones automaticas de items BFCL, no redactados por hablantes nativos. La win rate de 0,49 reportada por AutoScientist es una metrica interna y no se uso para la seleccion del modelo.

## Requisitos de hardware

- VRAM estimada: en 4-bit, el base de 4B ocupa aproximadamente 2,5-3 GB de pesos; con overhead de contexto y KV cache, entre 4 y 6 GB. En fp16, unos 8-9 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L4, A100 o H100 para despliegue en servidor.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en 4-bit (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers + PEFT (carga del adaptador con `PeftModel.from_pretrained`), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Idiomas indicos | Licencia |
|---|---|---|---|---|---|
| Saarthi-ToolCall-4B (LoRA) | 4B | no disponible | Si, con abstencion | 8 idiomas | Apache 2.0 |
| Qwen3.5-4B (base) | 4B | no disponible | Si, sin entrenamiento especifico de abstencion | Limitado | Apache 2.0 |
| Saarthi-ToolCall-2B | 2B | no disponible | Si, con abstencion | Si | Apache 2.0 |
| Modelos generalistas de 7-8B con tool calling | 7-8B | variable | Si | Variable | Variable |

La ventaja diferencial frente al base Qwen3.5-4B es la abstencion calibrada en lenguas indicas (+20-26 puntos) y el formato de salida estricto. Frente al hermano de 2B, el de 4B ofrece mayor precision en seleccion multiple y en ingles. No se dispone de datos comparativos con modelos especializados en tool calling de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion en lenguas indicas usa traducciones automaticas de BFCL, no items redactados por hablantes nativos; los numeros pueden no reflejar el rendimiento real en habla coloquial.
- No se ha probado en conversaciones multi-turno ni en llamadas paralelas a multiples herramientas.
- El ajuste mejora la abstencion a costa de una caida de 3 a 9 puntos en seleccion simple y multiple; en produccion conviene calibrar el umbral segun el coste relativo de cada error.
- El adaptador exportado originalmente por AutoScientist no cargaba con PEFT sobre el CausalLM text-only; es necesario usar la version remapeada del repo.
- Riesgo de alucinacion en argumentos: aunque el nombre de la herramienta sea correcto, los parametros extraidos del texto pueden ser incorrectos; se recomienda validacion de esquema posterior.
- No se documentan sesgos especificos, pero al derivar de Qwen3.5-4B hereda los del modelo base, no evaluados en esta ficha.
- El contexto maximo no se especifica en la model card; conviene consultar la del modelo base antes de disenar prompts largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propios terminos que deben verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/avanishkasar/saarthi-toolcall-4b-lora
- Modelo hermano de 2B: https://huggingface.co/avanishkasar/saarthi-toolcall-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/avanishkasar/saarthi-toolcall-multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han proporcionado enlaces adicionales a papers, blogs o demos en la informacion disponible.
