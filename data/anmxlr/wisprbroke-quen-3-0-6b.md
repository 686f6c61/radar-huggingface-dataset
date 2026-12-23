# anmxlr/wisprbroke-quen-3-0.6B

## Resumen

wisprbroke-quen-3-0.6B es un modelo de generacion de texto de 0,6 mil millones de parametros, desarrollado por anmxlr como un fine-tuning del modelo base Qwen/Qwen3-0.6B. Su proposito es muy concreto: limpiar y corregir texto transcrito por voz dentro de la aplicacion WisprBroke, sin necesidad de usar system prompts. Esta especializacion elimina la sobrecarga de un prompt de sistema en cada peticion, lo que reduce la latencia y permite ejecutar la inferencia completamente en local.

El modelo esta pensado para un caso de uso acotado: post-procesado de transcripciones (correccion ortografica, puntuacion, eliminacion de muletillas y normalizacion) en lugar de generacion abierta. Al derivar de Qwen3-0.6B hereda la arquitectura transformer densa de la familia Qwen3 y una ventana de contexto amplia para su tamano, aunque la model card no detalla la longitud exacta. La licencia Apache 2.0 facilita su uso comercial e integracion en productos.

Su relevancia practica radica en que demuestra como un modelo pequeno y especializado puede sustituir a un LLM generalista con prompt de sistema en tareas de limpieza de texto, con menores requisitos de hardware y menor coste por inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion estandar de Qwen3 en GGUF/binario) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica unicamente que fue construido especificamente para la aplicacion WisprBroke con el objetivo de limpiar y corregir texto transcrito sin depender de system prompts.

La innovacion tecnica principal no reside en la arquitectura, sino en el enfoque de especializacion: al integrar la instruccion de limpieza de texto directamente en el comportamiento del modelo, se evita el coste de procesar un prompt de sistema en cada inferencia. Segun el autor, esto lo hace significativamente mas rapido que usar un LLM generalista con system prompts y le permite ejecutarse integramente en el dispositivo del usuario.

## Capacidades

- Generacion de texto orientada a la limpieza y correccion de transcripciones de voz.
- Correccion ortografica, normalizacion de puntuacion y eliminacion de muletillas o errores de transcripcion.
- Funcionamiento sin system prompts (la tarea esta incorporada en el propio modelo).
- Ejecucion local en dispositivo, sin dependencia de API externa.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo recibe el texto transcrito por un motor ASR y devuelve la version corregida y puntuada, integrándose en el flujo de la app WisprBroke sin necesidad de construir un prompt de sistema.
- Procesado en local en portatiles sin GPU dedicada: con 0,6B de parametros, el modelo puede ejecutarse en CPU con cuantizacion de 4 bits, lo que permite ofrecer correccion de texto sin enviar datos a la nube.
- Herramientas de accesibilidad para personas con movilidad reducida: limpieza en tiempo real de dictado para redaccion de correos, notas o mensajes, con baja latencia al no procesar prompts de sistema.
- Integracion en editores de texto y notas: correccion automatica de transcripciones antes de insertarlas en el documento, manteniendo la privacidad del contenido al ejecutarse localmente.
- Pipelines de subtitulado o actas de reunion: post-procesado de salidas ASR para mejorar legibilidad y puntuacion antes de almacenar o compartir el texto.
- Prototipado de asistentes de voz de bajo coste: base para experimentar con modelos pequenos especializados en limpieza de texto, comparando latencia y calidad frente a LLM generalistas con system prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP16/BF16; alrededor de 0,4-0,6 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente; en entornos de servidor, A100 o H100 no son necesarios para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU con cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para este tamano, llama.cpp u Ollama son mas adecuados), TGI, transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el autor afirma que es "significativamente mas rapido" que LLM generalistas con system prompts, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wisprbroke-quen-3-0.6B | 0,6B | no disponible | Apache 2.0 | Hugging Face | Fine-tuning especializado en limpieza de transcripciones, sin system prompt |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Apache 2.0 | Hugging Face | Modelo base generalista del que deriva |
| Modelos de correccion gramatical (p. ej. T5-small / GEC) | ~60M-250M | variable | variable | Hugging Face | Alternativas especificas de correccion gramatical, sin capacidades generativas amplias |

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no disponibles; al derivar de Qwen3-0.6B puede heredar sesgos del modelo base.
- Riesgo de alucinacion: al ser un modelo generativo pequeno, puede introducir cambios no solicitados en el texto transcrito; conviene validar en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-0.6B.
- Caveat de produccion: el modelo esta especializado en una tarea concreta (limpieza de transcripciones); no debe usarse como LLM generalista.
- No se documentan datos de entrenamiento, benchmarks ni longitud de contexto, lo que dificulta evaluar su robustez frente a entradas largas o dominios especificos.
- El numero de descargas (0) y likes (1) sugiere un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anmxlr/wisprbroke-quen-3-0.6B
- Aplicacion WisprBroke: https://www.anmxlr.dev/wisprbroke
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
