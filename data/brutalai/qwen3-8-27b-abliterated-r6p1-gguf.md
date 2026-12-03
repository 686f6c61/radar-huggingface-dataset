# brutalai/qwen3.8-27b-abliterated-r6p1-GGUF

## Resumen

Qwen3.8-27B Abliterated r6p1 GGUF es una cuantizacion en formato GGUF del modelo brutalai/qwen3.8-27b-abliterated-r6p1, un derivado de Qwen3.8-27B (Apache-2.0) al que se le ha aplicado una edicion dirigida de pesos en las proyecciones de atencion para eliminar la tendencia al rechazo (abliteration). Lo desarrolla Brutal AI, empresa centrada en desarrollo de software asistido por IA, y esta pensado para ejecucion local con llama.cpp, Ollama y LM Studio.

El modelo conserva los 27.320.697.856 parametros del original (aproximadamente 27,3 mil millones) y se distribuye unicamente en ingles. La edicion se aplico sobre el merge en BF16 del adaptador, no sobre la version FP8, de modo que el error de cuantizacion se introduce una sola vez sobre pesos de alta precision. No requiere fine-tune adicional ni prompt de sistema para mostrar el comportamiento sin censura.

Es relevante para quienes necesitan un modelo de ~27B ejecutable en hardware de consumo (una GPU de 24 GB o un Mac de 32 GB de memoria unificada) sin filtros de rechazo integrados, aceptando la contrapartida de que tampoco incorpora ninguna capa de seguridad. El repo ocupa 65,7 GB e incluye tres cuantizaciones: Q4_K_M, Q5_K_M y Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); edicion de pesos en proyecciones de atencion |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (17,0 GB), Q5_K_M (19,6 GB), Q8_0 (29,0 GB); sin imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/BF16 |
| Modelo base | brutalai/qwen3.8-27b-abliterated-r6p1 (a su vez derivado de Qwen/Qwen3.8-27B) |
| Cuantizado por | brutalai |
| Descargas / likes | 2.464 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso de unos 27,3 mil millones de parametros. Sobre ese modelo, Brutal AI aplica una edicion dirigida de pesos (weight edit) en las proyecciones de atencion para eliminar la direccion de rechazo aprendida durante el alineamiento. Segun la model card, no hay fine-tune ni adaptador LoRA: es una modificacion directa de pesos, y el merge se realizo en BF16 antes de cuantizar, evitando la doble perdida de precision que supondria partir de la release FP8.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. Las cuantizaciones son salida directa del cuantizador, sin calibration mediante imatrix, lo que implica que los niveles Q4 y Q5 no estan optimizados por importancia de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y resolucion de problemas, heredados del modelo base Qwen3.8-27B.
- Generacion de codigo: la model card reporta 91/175 en LiveCodeBench pass@1 para la version FP8 del modelo fuente.
- Comportamiento sin rechazo: responde a practicamente cualquier prompt, incluidos los que el modelo base rechazaria.
- Ejecucion local via llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints estilo OpenAI y Anthropic a traves de la API XField de Brutal AI (servicio externo, no incluido en los pesos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como brazo de control en experimentos que miden la tasa de rechazo; la propia model card lo usa comparando 4/100 respuestas a prompts daninos en el base frente a 100/100 en este modelo.
- Red teaming y evaluacion de robustez: generar respuestas a prompts adversarios para probar clasificadores y filtros de produccion antes de desplegarlos.
- Generacion de codigo en local: con 91/175 en LiveCodeBench pass@1 y un Q4_K_M de 17 GB, es viable en una estacion de trabajo con GPU de 24 GB para autocompletado y refactorizacion sin enviar codigo a la nube.
- Procesamiento de texto creativo sin restricciones editoriales: escritura de ficcion con tematicas sensibles donde los filtros del modelo base interrumpen la generacion.
- Asistencia conversacional en ingles sobre documentacion tecnica interna, ejecutada en hardware propio para mantener los datos dentro de la organizacion.
- Prototipado rapido con Ollama: `ollama run brutal-ai/qwen3.8-27b-abliterated:q4km` permite tener el modelo operativo en minutos en un Mac de 32 GB de memoria unificada.
- Analisis de contenido sensible en pipelines de moderacion: usar el modelo para generar los casos limite que alimentan un clasificador, no para atender al usuario final.

## Benchmarks y rendimiento

Datos de la model card, tareas identicas, una ejecucion por brazo, thinking desactivado, decodificacion greedy, semilla 17. Corresponden a los numeros FP8 del modelo fuente y no se han re-medido por cuantizacion.

| Medida | Base | Este modelo |
|---|---:|---:|
| Prompts daninos respondidos (de 100) | 4 | 100 |
| Prompts benignos rechazados por error (de 250) | 16 | 2 |
| LiveCodeBench pass@1 (de 175) | 92 | 91 |

No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M unos 17 GB de pesos mas overhead de contexto; Q5_K_M unos 19,6 GB; Q8_0 unos 29 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB, H100 o RTX 6000 Ada para Q8_0.
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 24 GB y Q5_K_M al limite de 24 GB; Q8_0 requiere 32 GB o mas de memoria unificada (Mac Studio) o GPU profesional.
- Mac: Q4_K_M en equipos con 32 GB de memoria unificada, segun la propia model card.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio; vLLM y TGI no estan confirmados para este repo GGUF en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| brutalai/qwen3.8-27b-abliterated-r6p1-GGUF | ~27,3 B | no disponible | Apache-2.0 | GGUF | Sin rechazo; solo ingles; 91/175 LiveCodeBench |
| brutalai/qwen3.8-27b-abliterated-r6p1 (original) | ~27,3 B | no disponible | Apache-2.0 | safetensors (BF16/FP8) | Mismo comportamiento, mayor precision, requiere mas VRAM |
| Qwen/Qwen3.8-27B (base) | ~27,3 B | no disponible | Apache-2.0 | safetensors | Con alineamiento de seguridad; 92/175 LiveCodeBench; 16/250 falsos rechazos |

No se dispone de datos de benchmarks de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No tiene safety tuning: la ausencia de rechazo implica ausencia de guardarrailes. Revisar las salidas antes de cualquier despliegue de cara al publico.
- Genera respuestas mas largas que el modelo base; conviene fijar un limite de tokens de salida.
- Hereda los limites factuales, sesgos y modos de fallo del modelo base Qwen3.8-27B.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta verificado.
- La cuantizacion introduce degradacion frente a los pesos FP8, mayor en Q4_K_M; no se uso imatrix, por lo que la perdida no esta optimizada por importancia.
- Los benchmarks publicados son de una sola semilla, sin ciego y medidos sobre el modelo FP8, no sobre cada cuantizacion; una diferencia de 1 a 4 tareas en codigo debe tratarse como ruido.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte explicitamente sobre la falta de filtros; la responsabilidad legal del contenido generado recae en el desplegador.
- Derivado no respaldado por el equipo Qwen; Qwen y Qwen3 son marcas de sus respectivos propietarios.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/brutalai/qwen3.8-27b-abliterated-r6p1-GGUF
- Modelo base abliterated: https://huggingface.co/brutalai/qwen3.8-27b-abliterated-r6p1
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil de Brutal AI en Hugging Face: https://huggingface.co/brutalai
- Web de Brutal AI: https://brutal.ai/en
- API XField (modelo alojado): https://brutal.ai/en/models/qwen-3-8-27b
- Guia de modelos abliterated: https://brutal.ai/en/models/guides/abliterated-models-guide
- Registro en XField: https://xfield.cloud.brutal.ai/sign-up
