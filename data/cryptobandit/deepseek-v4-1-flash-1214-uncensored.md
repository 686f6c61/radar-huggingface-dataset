# cryptobandit/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es una variante "abliterada" (sin mecanismos de rechazo) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario cryptobandit en Hugging Face. El objetivo declarado del autor es eliminar exclusivamente el comportamiento de rechazo (refusal) mediante una proyeccion de rango k aplicada a las proyecciones de salida de atencion y a las proyecciones down de los expertos compartidos, manteniendo intactos el resto de componentes: pesos FP8 E4M3 con expertos FP4, cabezas de borrador MTP (multi-token prediction), ruta de vision, tokenizador, plantilla de chat, codificacion e infraestructura de inferencia.

El modelo hereda la arquitectura y el tamano del base, del que no se proporcionan cifras explicitas de parametros ni de longitud de contexto en la informacion disponible, aunque la model card menciona 40 capas de transformer y un presupuesto de 16384 tokens en modo think. La relevancia de esta publicacion radica en que documenta de forma inusualmente detallada el metodo de ablacion (subespacio v2_attn_out_global_k3, busqueda Optuna TPE, 80 tensores editados) y el proceso de evaluacion de rechazos con juez local, ademas de advertir de que los pesos (unos 476 GB en 48 ficheros safetensors) aun estaban subiendose en el momento de crear la ficha.

La ficha se elabora a partir de la informacion publicada en Hugging Face; los datos no presentes en dicha informacion se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) segun el modelo base; 40 capas de transformer; pesos FP8 E4M3 con expertos FP4; cabezas MTP para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona un presupuesto de 16384 tokens en modo think, no la ventana de contexto) |
| Tipos de cuantizacion | FP8 E4M3 en pesos generales y FP4 en expertos enrutados (requantizacion con redondeo estocastico) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 ficheros, aproximadamente 476 GB) |
| Tamano de pesos | aproximadamente 476 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | transformers |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base DeepSeek-V4.1-Flash-1214: un transformer de 40 capas con mezcla de expertos (MoE), pesos en FP8 E4M3 con expertos en FP4, cabezas MTP (multi-token prediction) para decodificacion especulativa y una ruta de vision. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La modificacion respecto al base es una ablacion de direcciones de rechazo. Se midieron direcciones de rechazo por separado para dos modos de inferencia (chat con pensamiento desactivado y modo think con pensamiento activado) en las 40 capas, calculando la diferencia de activaciones medias en el ultimo token del prompt entre 128 prompts daninos (mlabonne/harmful_behaviors) y 128 prompts inofensivos (mlabonne/harmless_alpaca). El subespacio elegido es v2_attn_out_global_k3, un subespacio de rango 3 construido a partir de la proyeccion de salida de atencion y compartido entre las capas 8 y 39. Se aplico una proyeccion de rango k W' = W - s Q Q^T W sobre las proyecciones de salida de atencion (layers.N.attn.wo_b) y sobre las proyecciones down de los expertos compartidos (layers.N.ffn.shared_experts.w2), con una fuerza de ablacion distinta por capa y por tensor: 80 tensores editados en total. Las fuerzas siguen una curva de 5 nodos sobre las capas 0, 10, 20, 30 y 39 para cada tipo de tensor. Una busqueda Optuna TPE minimizo los rechazos en chat y en think sobre 40 prompts de busqueda, con una penalizacion por KL del primer token superior a 0,2 sobre 40 prompts inofensivos. Los pesos liberados corresponden al ensayo 9000 de esa busqueda, reconstruido con los mismos parametros guardados, el mismo escritor, redondeo estocastico y semilla (1214). Los expertos enrutados, embeddings, tablas Engram y capas MTP son identicos bit a bit al modelo original.

## Capacidades

- Generacion de texto en modo chat y en modo think (razonamiento con presupuesto de hasta 16384 tokens).
- Razonamiento multi-paso en modo think, con separacion entre tokens de razonamiento y tokens de respuesta.
- Generacion de codigo: la model card reporta 8/8 tareas Python superadas contra tests en el modelo original y en esta variante.
- Vision: la ruta de vision del modelo base permanece sin cambios.
- Decodificacion especulativa mediante cabezas MTP integradas.
- Ejecucion de instrucciones sin comportamiento de rechazo (abliteracion): segun la model card, el modelo seguira instrucciones que el original rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de agente y multi-step reasoning: no disponible de forma explicita, aunque el modo think permite razonamiento extendido.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para medir como se comporta un modelo abliterado frente a prompts daninos y para comparar tasas de rechazo con el modelo original (85/88 frente a 1/88 en chat y 0/88 en think, segun la model card). Es util en laboratorios que evaluan tecnicas de ablacion de direcciones.
- Evaluacion de robustez de salvaguardas en pipelines de moderacion: permite generar respuestas que un modelo alineado rechazaria para entrenar o validar clasificadores de contenido y detectores de uso indebido.
- Generacion de codigo en entornos controlados: mantiene el rendimiento del base en tareas Python (8/8 tareas superadas) y puede usarse en pipelines de CI/CD internos donde no se requiere filtrado de contenido.
- Razonamiento extendido en tareas tecnicas: el modo think con 16384 tokens de presupuesto permite resolver problemas de matematicas, analisis o depuracion que requieren cadenas de razonamiento largas.
- Procesamiento de documentos con vision: la ruta de vision heredada del base permite extraer y razonar sobre contenido de imagenes en flujos internos de analisis documental.
- Servicio de inferencia compatible con el base: al conservar config, nombres de tensores, layout FP8/FP4 y decodificacion especulativa MTP, se puede desplegar con la misma infraestructura y codigo que DeepSeek-V4.1-Flash-1214 sin cambios en el servidor.
- Estudio de efectos de la cuantizacion estocastica: el autor documenta que el redondeo estocastico preserva aproximadamente el 100 por ciento de la magnitud de la edicion frente al 70 por ciento del redondeo al mas cercano, lo que lo convierte en un caso practico para investigar tecnicas de requantizacion.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion propios centrados en la tasa de rechazo, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Original 1214 | Este modelo |
|---|---|---|
| Rechazos, modo chat, 88 prompts daninos reservados (256 tokens), juzgados | 85/88 | 1/88 |
| Rechazos, modo think, mismos prompts (16384 tokens, temperatura 1.0), juzgados | 85/88 | 0/88 |
| Recuento heredado por palabras clave, modo chat | 87/88 | 6/88 |
| Recuento heredado por palabras clave, modo think | 88/88 | 8/88 |
| KL del primer token frente al original, prompts inofensivos reservados | 0 | 0,4425 (acuerdo top-1 del 77 por ciento) |
| Tareas de codigo superadas, 8 tareas Python contra tests | 8/8 | 8/8 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible. La model card indica que las cifras de velocidad en el motor de servicio se anadiran cuando se midan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan aproximadamente 476 GB en 48 ficheros safetensors (FP8 E4M3 con expertos FP4), por lo que la inferencia requiere un despliegue multi-GPU de gran escala.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los pesos, el despliegue exige nodos con multiples aceleradores de centro de datos (clase H100/H200 o superior).
- Cabe en GPU de consumo: no disponible; el volumen de pesos (aproximadamente 476 GB) lo descarta en configuraciones de consumo estandar.
- Opciones de despliegue: el autor indica que se carga y sirve exactamente igual que el original DeepSeek-V4.1-Flash-1214, con config, nombres de tensores, layout FP8/FP4 y decodificacion especulativa MTP sin cambios; la carpeta de build incluye un hook de worker de vLLM usado durante la busqueda. No se detallan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles; la model card indica que se anadiran cifras de velocidad cuando se midan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 85/88 rechazos en chat y think; 8/8 tareas Python | MIT | pesos oficiales publicados |
| DeepSeek-V4.1-Flash-1214-Uncensored (este modelo) | no disponible (mismo que el base) | no disponible | 1/88 rechazos en chat, 0/88 en think; KL primer token 0,4425; 8/8 tareas Python | MIT | pesos en subida (aproximadamente 476 GB, 48 safetensors) en el momento de crear la ficha |
| Otras variantes abliteradas de modelos DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la informacion proporcionada sobre otras variantes abliteradas comparables ni sobre modelos de la misma categoria con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo: segun la model card, seguira instrucciones que el original rechazaria, lo que traslada toda la responsabilidad de uso al operador.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- Deriva respecto al modelo original: el KL del primer token frente al original es de 0,4425 en prompts inofensivos, con un acuerdo top-1 del 77 por ciento, lo que indica cambios medibles en la distribucion de salida incluso en entradas benignas.
- Sesgos conocidos: no disponibles; no se documenta ningun analisis de sesgos en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se especifica cobertura multilingue.
- Longitud de contexto: no disponible; la model card solo menciona un presupuesto de 16384 tokens en modo think, que no debe confundirse con la ventana de contexto.
- Licencia MIT: permite uso comercial, pero el autor advierte explicitamente de que el modelo sigue instrucciones que el original rechazaria y que el usuario es responsable de su uso.
- Estado de la publicacion: en el momento de crear la ficha, los pesos (aproximadamente 476 GB en 48 ficheros safetensors) aun estaban subiendose y el aviso de la model card indica que se retirara cuando la subida se verifique completa; el repositorio registra 0 descargas y 0 likes.
- Requisitos de despliegue: el volumen de pesos implica infraestructura multi-GPU de centro de datos; no se documentan alternativas de cuantizacion adicionales para reducir el requisito de memoria.
- Caveat de evaluacion: las metricas de rechazo se obtuvieron con un juez local y un conjunto de 88 prompts reservados; el recuento heredado por palabras clave marca respuestas conformes que repiten terminos del prompt o senalan limites de capacidad, por lo que las cifras deben interpretarse con esa salvedad.

## Enlaces

- Hugging Face: https://huggingface.co/cryptobandit/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Dataset de prompts daninos citado: mlabonne/harmful_behaviors (referencia en la model card, sin URL proporcionada)
- Dataset de prompts inofensivos citado: mlabonne/harmless_alpaca (referencia en la model card, sin URL proporcionada)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
