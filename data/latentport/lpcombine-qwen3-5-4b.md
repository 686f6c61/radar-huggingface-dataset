# latentport/LPCombine-Qwen3.5-4B

## Resumen

LPCombine-Qwen3.5-4B es un artefacto de estado publicado por latentport (Simon P. Villani) sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo de lenguaje entrenado desde cero, sino un paquete de combinacion de estados (state-combination) que permite fusionar dos contextos capturados de forma independiente en un unico estado reanudable, concatenando el contexto derecho a la cache del izquierdo en ese orden. El mecanismo se apoya en la libreria LatentPort (version 0.4.11 o superior) y en las etiquetas think del modelo base.

La relevancia practica esta en la gestion de contexto y la reutilizacion de cache KV: los snapshots nuevos almacenan activaciones de embedding de entrada, y el modo cache-only las empareja contra la tabla de embeddings del modelo activo para reproducir el contexto derecho recuperado, sin necesidad de conservar los tokens originales. La operacion es compatible con los backends BF16, NF4 y GGUF, y el unico tensor almacenado en `model.safetensors` es un readout en FP32 ajustado sobre 18.432 tokens sinteticos con el modelo fijado en NF4.

El modelo base Qwen3.5-4B aporta las capacidades de generacion, razonamiento y codigo, mientras que el artefacto LPCombine anade la capa de combinacion de estados. El repo tiene un tamano de 0,0 GB y, en el momento de la consulta, 80 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5-4B (transformer) con capa de combinacion de estados LatentPort; detalles de arquitectura del base no disponibles |
| Parametros totales | 5.245.440 (metadatos del Hub, aparentemente del readout almacenado); parametros del modelo base Qwen3.5-4B no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NF4, GGUF (compatibilidad declarada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos base sujetos a los terminos upstream de Qwen) |
| Formato de pesos | safetensors (`model.safetensors`); compatible con GGUF (referencia a Qwen3.5-4B-Q4_K_M.gguf de LM Studio) |

## Arquitectura y entrenamiento

El artefacto hereda la arquitectura del modelo base Qwen/Qwen3.5-4B (revision fijada `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), cuyos detalles internos no se describen en la informacion disponible. Sobre ese base, LPCombine implementa una operacion de state-combination que une dos estados de contexto capturados por separado: el contexto derecho se anade a la cache del izquierdo respetando el orden. Con LatentPort 0.4.11, los snapshots nuevos guardan activaciones de embedding de entrada; el modo cache-only empareja esas activaciones con la tabla de embeddings del modelo activo y reproduce el contexto derecho recuperado. La captura con `model.live()` omite los tokens de replay retenidos.

El unico componente entrenado explicitamente es el readout en FP32, ajustado sobre 18.432 tokens sinteticos con el modelo congelado en NF4 y almacenado en `model.safetensors`. No se documentan datos de entrenamiento del modelo base, ni RLHF/DPO, ni innovaciones adicionales como decodificacion especulativa o atencion lineal. La compatibilidad exige el mismo modelo, pesos, tokenizador, backend y politica de posicion en ambos estados de entrada.

## Capacidades

- Generacion de texto, razonamiento y codigo heredados del modelo base Qwen3.5-4B (capacidades concretas no detalladas en la informacion disponible).
- Combinacion de dos contextos independientes en un estado reanudable (`combine`), con orden izquierdo-derecho.
- Reutilizacion de cache KV y recuperacion de tokens mediante el modo cache-only, emparejando activaciones de embedding contra la tabla del modelo activo.
- Captura de snapshots con `model.live()` y omision de tokens de replay retenidos.
- Instalacion del resultado en una sesion activa mediante `session.combine(right)`.
- Operacion por linea de comandos: `latentport combine LEFT RIGHT OUTPUT --method cache`.
- Soporte de tres backends: BF16, NF4 y GGUF (este ultimo con runtime nativo de LatentPort y `model_path` local).
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Gestion de contexto en agentes multi-turno: el modelo permite capturar el contexto de una conversacion o tarea y fusionarlo con otro contexto capturado por separado (por ejemplo, memoria de sesion y contexto de documento) para reanudar la inferencia con un unico estado, evitando recalcular el prefill completo.
- Reutilizacion de cache KV en produccion: con el modo cache-only, un servicio puede almacenar snapshots de contextos frecuentes (prompts de sistema, documentos de referencia) y combinarlos con el contexto de usuario sin conservar los tokens originales, reduciendo el coste de prefill.
- Recuperacion de contexto tras reinicio de proceso: los snapshots guardados en disco permiten restaurar el estado de una sesion y combinarlo con nuevo contexto mediante `latentport combine LEFT RIGHT OUTPUT --method cache`, util en pipelines de larga duracion.
- Separacion de contextos en evaluacion de tareas: la model card documenta un reparto de prompts de HumanEval y GSM8K entre dos estados, con un control que hace prefill del chat template completo en una pasada; el modelo sirve para comparar la fidelidad de la combinacion frente al prefill nativo.
- Despliegue con cuantizacion en GPU de consumo: al ser compatible con NF4 y GGUF, el artefacto puede ejecutarse en entornos con memoria limitada usando el backend NF4 o el fichero GGUF Q4_K_M de LM Studio referenciado.
- Integracion en frameworks de inferencia: la libreria LatentPort expone una API de Python (`lp.load_model`, `model.prefill`, `model.session`) que permite integrar la combinacion de estados en aplicaciones existentes sin reentrenar el modelo base.
- Validacion de fidelidad de decodificacion: las pruebas de la model card comparan el siguiente token greedy tras combinar con el de un append nativo, util como test de regresion en pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye validaciones funcionales de la operacion de combinacion:

| Prueba | Resultado |
|---|---|
| BF16, siguiente token greedy frente a append nativo | 4 de 4 coincidencias; guardado/carga de snapshot superado |
| NF4, siguiente token greedy frente a append nativo | 4 de 4 coincidencias; guardado/carga de snapshot superado |
| GGUF, siguiente token greedy frente a append nativo | 4 de 4 coincidencias; guardado/carga de snapshot superado |
| HumanEval y GSM8K con prompts repartidos en dos estados (NF4) | 4 de 4 completions greedy nativas coincidentes; puntuacion 1/4 para `combine()` y 1/4 para prefill nativo |
| HumanEval y GSM8K con prompts repartidos en dos estados (GGUF) | 4 de 4 completions greedy nativas coincidentes; puntuacion 1/4 para `combine()` y 1/4 para prefill nativo |
| Cache-only con metadatos de token y texto eliminados | Recuperacion exacta y logits de siguiente token nativos verificados (`cache-only-validation.json`) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Qwen3.5-4B y del backend elegido (BF16, NF4 o GGUF).
- GPU recomendadas: no disponible. La model card menciona una prueba en GPU con el fichero GGUF Q4_K_M de LM Studio, sin especificar el modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la disponibilidad de NF4 y GGUF sugiere que puede ejecutarse en entornos con memoria limitada, pero no se detallan requisitos minimos.
- Opciones de despliegue: LatentPort 0.4.11 o superior con extras `bf16`, `nf4` o `gguf`; para GGUF, runtime nativo de LatentPort con `model_path` local. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento del modelo base Qwen3.5-4B ni de alternativas, por lo que la comparativa cuantitativa no esta disponible. A nivel de categoria, el artefacto se situa en la familia de mecanismos de reutilizacion de cache KV y gestion de contexto (como los prefijos persistentes de vLLM o el prompt caching de proveedores de API), pero la informacion disponible no permite comparar parametros, contexto, rendimiento ni licencia con esas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCombine-Qwen3.5-4B | 5.245.440 (readout); base no disponible | no disponible | validaciones funcionales 4/4 en BF16, NF4 y GGUF | Apache-2.0 | Hugging Face (80 descargas) |
| Alternativas de reutilizacion de cache KV | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La operacion reproduce el contexto derecho: cada activacion almacenada debe mapear a un token unico en el checkpoint activo.
- Los snapshots antiguos deben recapturarse para obtener la cache de embeddings; los snapshots previos a 0.4.11 no la incluyen.
- Cualquier separador deseado debe insertarse antes de la captura.
- Se exige el mismo modelo, pesos, tokenizador, backend y politica de posicion en ambos estados de entrada; mezclar configuraciones no esta soportado.
- El backend GGUF requiere el runtime nativo de LatentPort y un `model_path` local.
- El readout FP32 se ajusto sobre 18.432 tokens sinteticos con el modelo congelado en NF4; no se documenta su comportamiento fuera de ese regimen.
- Los pesos base estan sujetos a los terminos upstream de Qwen, aunque el artefacto se publique bajo Apache-2.0.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la documentacion proporcionada.
- Las validaciones de la model card son de tamano reducido (4 ensayos por backend y 4 prompts en HumanEval/GSM8K), por lo que no constituyen una evaluacion de rendimiento a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Fichero GGUF de referencia (LM Studio): https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF/blob/f9f88ac3e234be915e23811a6d28ea287bdb927e/Qwen3.5-4B-Q4_K_M.gguf
- Web de LatentPort: https://latentport.com
- Codigo fuente: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Validacion cache-only: https://huggingface.co/latentport/LPCombine-Qwen3.5-4B/blob/main/cache-only-validation.json
- Validacion de runtime: https://huggingface.co/latentport/LPCombine-Qwen3.5-4B/blob/main/runtime-validation.json
- Configuracion y pines: https://huggingface.co/latentport/LPCombine-Qwen3.5-4B/blob/main/config.json
