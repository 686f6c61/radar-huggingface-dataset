# GPTrepublic/GPTrepublic-aLoRA-Wiki-Logic-Discrete-IT02-General-0.1.0

## Resumen

GPTrepublic aLoRA Wiki Logic Discrete IT02 General 0.1.0 es un adaptador PEFT de tipo Activated LoRA (aLoRA) publicado por GPTrepublic sobre una composicion de dos modelos base: el modelo italiano GPTrepublic-Instruct-IT-1.2B-0.2.0 y el modelo multilingue congelado GPTrepublic-General-Multilingual-IT02-0.1.0. El adaptador especializa al modelo padre en texto enciclopedico del dominio de logica y matematicas discretas, extraido de una instantanea congelada de FineWiki en nueve idiomas (italiano, ingles, arabe, chino, frances, aleman, japones, coreano y espanol).

El entrenamiento es deliberadamente experimental: el autor lo describe como una campana de dominio completo, no como una cualificacion para produccion. Se entreno una sola epoca sobre 167.139.846 tokens objetivo con 9.142.272 parametros entrenables, en 3,348 horas de tiempo activo sobre una NVIDIA GeForce RTX 5090. El adaptador resultante ocupa 36,59 MB en safetensors.

La relevancia de esta ficha es doble: por un lado documenta una tecnica poco habitual (aLoRA, donde el adaptador solo se activa a partir de una cadena de invocacion concreta), y por otro ilustra un patron de publicacion muy conservador en cuanto a trazabilidad y limites declarados, con artefactos de procedencia, bloqueo de padres y un cargador propio que impide usar `AutoPeftModel.from_pretrained` de forma ingenua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT Activated LoRA (aLoRA) sobre padres LFM2 (convolucion recurrente) y transformer; el adaptador es de bajo rango activado por invocacion |
| Parametros totales | no disponible para el modelo completo; adaptador: 9.142.272 parametros entrenables |
| Parametros activos | no disponible (no es MoE; el adaptador se activa condicionalmente por token de invocacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en safetensors; no se documentan conversiones GGUF) |
| Idiomas soportados | it, en, ar, zh, fr, de, ja, ko, es |
| Licencia | lfm1.0 (LFM Open License v1.0, heredada del padre y copiada en `LICENSE.base`); el texto fuente Wikipedia es CC BY-SA 4.0 / GFDL |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), libreria peft |

## Arquitectura y entrenamiento

El adaptador es un Activated LoRA genuino: los pesos de bajo rango no intervienen en la generacion hasta que aparece la cadena de invocacion `<|im_start|>gptrepublic_logic_discrete<|im_end|>`, construida con tokens ya existentes en el vocabulario. La reconstruccion del modelo requiere aplicar primero el General congelado en CPU FP32 mediante merge seguro de PEFT, convertir despues al dtype de ejecucion registrado y cargar el especialista; el autor prohibe explicitamente fusionar (merge) este aLoRA. El `adapter_config.json` contiene un centinela no repositorio para forzar el uso del cargador incluido (`modeling.py` y `data_io.py`) con padres explicitos, en lugar de apuntar silenciosamente solo al modelo italiano. La cache compartida solo es valida antes de la activacion y para el mismo padre congelado exacto, y debe preservarse el estado de convolucion recurrente de LFM2.

El entrenamiento cubre una epoca sobre el split de entrenamiento completo, con 167.139.846 tokens objetivo procesados y 9.142.272 parametros entrenables, sin respuestas generadas por profesor ni ejercicios sinteticos. Los articulos de validacion y test quedan fuera. El autor advierte que los datasets derivados por categoria pueden incluir articulos fuera de tema y que la superposicion de categorias con otros dominios es intencionada. La procedencia se conserva en `recipe.json`, `parent-lock.json`, `data-report.json`, `dataset-manifest.json`, `article-provenance.jsonl.gz` y `sources.lock.json`, con URLs de articulos, identificadores de revision, checksums de texto y avisos de licencia; no se publica corpus crudo, credenciales ni estado del optimizador.

## Capacidades

- Generacion de texto enciclopedico en el dominio de logica y matematicas discretas, con especial enfasis en el idioma italiano por el padre Instruct-IT.
- Cobertura multilingue en nueve idiomas: italiano, ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Activacion condicional mediante cadena de invocacion: el comportamiento especializado solo se aplica a partir de la invocacion, lo que permite mantener el modelo padre intacto para otras consultas.
- Generacion determinista soportada (`do_sample=False`) y decodificacion con cache (`use_cache=True`) en el ejemplo oficial.
- Compatibilidad con plantillas de chat (`apply_chat_template`) y formato de rol user/assistant.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- No hay etiquetas think documentadas en la model card.

## Casos de uso

- Consulta enciclopedica especializada en logica y matematicas discretas: el adaptador responde en italiano o en cualquiera de los nueve idiomas soportados sobre conceptos del dominio, activandose solo cuando se envia la invocacion, de modo que el mismo despliegue puede atender consultas generales sin el especialista.
- Asistente de estudio para asignaturas de discretas: integrado en una aplicacion educativa, el modelo puede explicar definiciones y conceptos fundamentales a partir de texto enciclopedico, con la advertencia de que no certifica correccion factual.
- Prototipado de investigacion sobre aLoRA: sirve como referencia reproducible para estudiar activacion condicional de adaptadores, aislamiento de activacion y preservacion de estado recurrente en LFM2, con artefactos de receta y procedencia incluidos.
- Generacion de borradores de articulos wiki en el dominio: util para producir texto de partida sobre temas de discretas que luego se revisa y edita, dado el origen FineWiki del entrenamiento.
- Evaluacion comparativa de adaptadores de dominio: el paquete incluye `training-report.json` con perdidas de validacion y test ponderadas por tokens y comparaciones con baseline, lo que facilita analisis de degradacion por idioma.
- Experimentacion multilingue controlada: permite medir como se comporta un adaptador entrenado sobre un corpus congelado en nueve idiomas, con la salvedad explicita de que el soporte no es igual de fuerte en todos ellos.
- Despliegue en pod GPU con Transformers/PEFT: el ejemplo oficial esta pensado para un pod con GPU, no para runtime nativo en CPU ni para GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona perdidas de validacion y test ponderadas por tokens por idioma, comparaciones con baseline, tiempos y comprobaciones de aislamiento de activacion en `training-report.json`, pero advierte que estas perdidas no son porcentajes de respuestas correctas y que las respuestas cualitativas del informe de sondas son inspeccion manual, no una certificacion.

Datos de ejecucion declarados:

| Metrica | Valor |
|---|---|
| Parametros entrenables | 9.142.272 |
| Epocas sobre el split completo | 1 |
| Tokens objetivo procesados | 167.139.846 |
| Tiempo activo de entrenamiento | 3,348 horas |
| Tamano del adaptador | 36,59 MB |
| GPU de entrenamiento | NVIDIA GeForce RTX 5090 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 36,59 MB, pero el coste dominante es el de los dos modelos padre compuestos en memoria.
- GPU recomendadas: no se especifican. El entrenamiento se realizo en una RTX 5090, lo que sugiere que la inferencia del conjunto cabe en una GPU de consumo de gama alta, aunque no se confirma.
- Cabe en consumer GPU: probablemente si, dado el entrenamiento en RTX 5090, pero no hay medicion publicada de VRAM de inferencia.
- Opciones de despliegue: Transformers + PEFT con el cargador incluido (`modeling.py`, `data_io.py`) en un pod GPU. El autor indica `native_client_compatible: false` y que el paquete no convierte el aLoRA a LoRA GGUF ordinario, no modifica el catalogo del planificador ni instala nada en nodos expertos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor menciona una prueba arquitectonica minima que ejecuta un prefill completo seguido de una decodificacion cacheada de un token, sin cualificar reutilizacion de cache por sufijos en lote ni el runtime nativo CPU de GPTrepublic.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (aLoRA de dominio sobre padres LFM2) ni datos de rendimiento que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- Entrenamiento experimental de dominio completo: el autor declara explicitamente que no es una cualificacion para produccion y que no certifica correccion factual, calidad conversacional ni soporte igual de fuerte en todos los idiomas.
- Los datasets derivados por categoria pueden incluir articulos fuera de tema; la curacion no se ha rehecho para este experimento.
- Riesgo de alucinacion no cuantificado: las perdidas de validacion y test no son porcentajes de respuestas correctas.
- No se debe fusionar (merge) este aLoRA; hacerlo rompe la composicion de padres prevista.
- No usar `AutoPeftModel.from_pretrained` de forma directa: no reconstruye ambos padres y el `adapter_config.json` contiene un centinela no repositorio a proposito.
- La cache compartida solo es valida antes de la activacion y para el mismo padre congelado exacto; en LFM2 debe preservarse ademas el estado de convolucion recurrente.
- No hay soporte documentado de conversion a GGUF ni de runtime nativo en CPU; `native_client_compatible: false`.
- Restricciones de licencia: el adaptador hereda la LFM Open License v1.0 del padre, que hay que revisar para uso comercial; el texto fuente de Wikipedia esta bajo CC BY-SA 4.0 / GFDL y requiere atribucion.
- Sin descargas ni likes en el momento de la consulta, y sin resultados de benchmarks publicados: la madurez del ecosistema alrededor del modelo es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GPTrepublic/GPTrepublic-aLoRA-Wiki-Logic-Discrete-IT02-General-0.1.0
- Modelo base italiano: https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0
- Modelo base General multilingue: https://huggingface.co/GPTrepublic/GPTrepublic-General-Multilingual-IT02-0.1.0
- Licencia del padre (LFM Open License v1.0): https://huggingface.co/GPTrepublic/GPTrepublic-Instruct-IT-1.2B-0.2.0/blob/c81bb158af48599710baaef8b03b9abc79a07a5e/LICENSE
- Licencia Creative Commons BY-SA 4.0 (texto fuente): https://creativecommons.org/licenses/by-sa/4.0/
