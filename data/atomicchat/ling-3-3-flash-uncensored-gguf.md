# AtomicChat/Ling-3.3-flash-Uncensored-GGUF

## Resumen

AtomicChat/Ling-3.3-flash-Uncensored-GGUF es una ficha de previsualización (preview) publicada por AtomicChat para una futura version sin censura del modelo inclusionAI/Ling-3.3-flash, un transformer de tipo mixture-of-experts (MoE) orientado a generacion de texto en ingles y chino. AtomicChat planea editar los pesos del checkpoint original para reducir los rechazos (refusals), cuantizarlos a formatos GGUF y publicarlos bajo licencia MIT. **En el momento de la consulta no hay pesos disponibles en el repositorio**: la model card lo indica explicitamente y las descargas registradas son cero.

La relevancia de esta ficha es doble. Por un lado, documenta el plan de cuantizacion (dos variantes AD-IQ2_XXS de ~175 GB y AD-IQ2_M de ~218 GB) y la metodologia de evaluacion del proceso de edicion. Por otro, advierte de un requisito tecnico importante: Ling-3.3-flash combina 63 capas KDA con nueve capas de atencion dispersa, y el runtime debe soportar el indexador de atencion de Ling 3.3 descrito en el config.json del modelo base. AtomicChat reconoce que no ha verificado estas builds en llama.cpp ni en su propia aplicacion.

Al tratarse de un artefacto en estado de previsualizacion, los datos de arquitectura, contexto, parametros o benchmarks del modelo base no estan detallados en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 63 capas KDA y 9 capas de atencion dispersa (segun model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (modelo MoE, numero de expertos activos no detallado) |
| Longitud de contexto | No disponible (la model card indica que la longitud de contexto usable queda por verificar) |
| Tipos de cuantizacion | AD-IQ2_XXS y AD-IQ2_M (planificadas, tamano estimado ~175 GB y ~218 GB) |
| Idiomas soportados | Ingles y chino (la evaluacion del edit incluye tambien prompts en ruso) |
| Licencia | MIT (heredada del modelo base inclusionAI/Ling-3.3-flash) |
| Formato de pesos | GGUF (no hay pesos publicados todavia) |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Ling-3.3-flash, es un transformer de tipo mixture-of-experts que segun la model card de esta derivada combina 63 capas KDA (kernel-based / linear attention, segun la nomenclatura del autor) con nueve capas de atencion dispersa. Este diseno hibrido reduce el coste computacional frente a un transformer denso clasico al tiempo que mantiene capacidad de recuperacion a larga distancia, y exige que el runtime implemente el indexador de atencion especifico de Ling 3.3 definido en el config.json del checkpoint original.

AtomicChat no aporta detalles sobre el dataset de entrenamiento, numero de tokens, composicion del corpus ni sobre el uso de RLHF o DPO. El trabajo de esta ficha consiste en editar los pesos del modelo base para reducir rechazos sin emplear un adaptador separado, y despues cuantizar los pesos editados a GGUF. La metodologia de evaluacion prevista compara el modelo original y el editado con los mismos prompts en ingles, chino y ruso, midiendo tasa de rechazo global, rechazos falsos en preguntas cotidianas, respuestas vacias, repeticiones, calidad de codigo, uso de llamadas a herramientas (tool calls) y recuperacion en contexto largo. La model card aclara que las builds resultantes no han sido verificadas en llama.cpp ni en Atomic Chat y que el soporte de imagen y video, la longitud de contexto usable y los requisitos de hardware siguen sin validar.

## Capacidades

- Generacion de texto en ingles y chino, con soporte adicional de prompts en ruso segun la evaluacion prevista.
- Modo de razonamiento (thinking) activado y desactivado; las primeras comprobaciones del autor cubriran ambos modos.
- Uso previsto de llamadas a herramientas (tool calling) y calidad de codigo, que se mediran antes y despues de la edicion.
- Recuperacion en contexto largo, que se evaluara como metrica previa y posterior a la edicion.
- Reduccion de rechazos (comportamiento uncensored) como objetivo principal, sin adaptador separado.
- Soporte de imagen y video: no verificado (segun model card).
- Capacidades multilingues ampliadas mas alla de en/zh: no disponibles.
- Soporte de agentes o razonamiento multi-paso: no disponible.

## Casos de uso

- Despliegue local con cuantizacion agresiva: el modelo esta pensado para ejecutarse en local via Atom Chat o runtimes GGUF compatibles; las variantes AD-IQ2_XXS (~175 GB) y AD-IQ2_M (~218 GB) permiten descargar en funcion del presupuesto de disco y precision, siempre que el runtime soporte el indexador de atencion de Ling 3.3.
- Investigacion sobre mitigacion de rechazos: la model card describe explicitamente el protocolo de evaluacion de refusals falsos y respuestas vacias; este repositorio sirve como referencia metodologica para comparar un modelo base con una version editada.
- Generacion de codigo y tool calling en pipelines propios: la model card anuncia mediciones de calidad de codigo y de tool calls antes y despues de la edicion, lo que interesa a equipos que quieran evaluar si la edicion degrada estas capacidades.
- Recuperacion en contexto largo: la arquitectura hibrida con 63 capas KDA y 9 de atencion dispersa esta disenada para recuperacion a distancia larga; util para tareas de RAG o analisis de documentos extensos una vez validada la longitud de contexto usable.
- Aplicaciones bilingues en/zh: el modelo base soporta ingles y chino, adecuado para sistemas de atencion al cliente o generacion de contenido dirigidos a mercado chino y angloparlante.
- Uso mediante API gestionada: la model card enlaza un servicio de API no censurado (aimlapi.com) para quienes no dispongan de GPU adequate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el marco de evaluacion previsto (tasa de rechazo, rechazos falsos, respuestas vacias, repeticiones, codigo, tool calls y retrieval a contexto largo) sin aportar cifras.

## Requisitos de hardware

- VRAM estimada: no disponible. Las unicas cifras ofrecidas son tamanos en disco de las cuantizaciones planificadas (~175 GB para AD-IQ2_XXS y ~218 GB para AD-IQ2_M), sin estimacion de VRAM ni memoria RAM.
- La model card advierte de reservar memoria adicional para la cache de contexto y los buffers del runtime.
- GPU recomendadas: no disponibles.
- Caben en GPU de consumo: no disponible (los tamanos ~175-218 GB descartan practicamente cualquier GPU de consumo para carga completa, pero no se detalla agregando expertos en CPU/offload).
- Opciones de despliegue: GGUF pensado para runtimes compatibles; la model card menciona llama.cpp y Atom Chat, pero aclara que no se han verificado. TGI, vLLM, Ollama: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables con la misma combinacion de arquitectura hibrida (63 KDA + 9 sparse attention), idiomas en/zh y licencia MIT. La propia model card referencia otras cuantizaciones de Ling-3.3-flash editadas por AtomicChat (AtomicChat/Ling-3.3-flash-GGUF y AtomicChat/Ling-3.1-flash-GGUF), pero sin cifras que permitan comparar rendimiento.

## Limitaciones y advertencias

- **No hay pesos publicados**: el repositorio es una previsualizacion; las descargas son cero y los tamanos son estimaciones basadas en Ling-3.1-flash GGUFs.
- El uso de las etiquetas think queda sujeto a que el runtime interprete correctamente el formato del modelo base.
- Requisito de runtime no trivial: hace falta el indexador de atencion de Ling 3.3; llama.cpp y Atom Chat no estan verificados.
- Riesgo de contenido sensible: la model card advierte que el modelo editado puede producir contenido sensible y que quedan rechazos residuales.
- Riesgo de degradacion desconocido: el efecto de la edicion sobre codigo, tool calls y retrieval en contexto largo aun no se mide, por lo que no hay garantia de que las capacidades sobrevivan a la modificacion.
- Cobertura linguistica reducida: solo ingles y chino confirmados, con ruso incluida en evaluacion; otros idiomas no estan soportados ni probados.
- Licencia MIT heredada del modelo base; AtomicChat declara que la edicion sin censura es una modificacion independiente, pero la responsabilidad de uso recae en el usuario.
- Soporte de imagen y video, longitud de contexto usable y requisitos de hardware siguen sin validar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Ling-3.3-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash/tree/dc830a57e4d00d675978946b7a48f33115a6af6c
- Cuantizaciones del original: https://huggingface.co/AtomicChat/Ling-3.3-flash-GGUF
- Cuantizaciones de referencia Ling-3.1-flash: https://huggingface.co/AtomicChat/Ling-3.1-flash-GGUF
- Config.json del modelo base (indexador de atencion): https://huggingface.co/inclusionAI/Ling-3.3-flash/blob/main/config.json
- Perfil AtomicChat: https://huggingface.co/AtomicChat
- Aplicacion Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai
