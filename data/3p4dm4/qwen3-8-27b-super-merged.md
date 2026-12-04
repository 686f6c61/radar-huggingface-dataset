# 3p4dm4/Qwen3.8-27B-super-merged

## Resumen

Qwen3.8-27B-super-merged es un modelo de lenguaje publicado en Hugging Face por el usuario 3p4dm4 bajo licencia Apache 2.0. Se trata de un fusionado (merge) local del modelo base Qwen/Qwen3.8-27B con un adaptador denominado harness-hub/Qwen3.8-27B-super-adapter, segun indica la propia model card del autor. El resultado es un checkpoint completo de aproximadamente 27.780 millones de parametros (27,78 B) en formato safetensors, con un repositorio de 55,6 GB.

El modelo hereda la arquitectura del Qwen3.8-27B original, etiquetada en Hugging Face con el identificador de arquitectura `qwen3_5`, y se distribuye como un finetune del base. La model card es extremadamente escueta: unicamente indica que el merge se realizo "per import Tiiny Pocket", sin detallar la receta de fusion, los hiperparametros, el dataset de ajuste ni las capacidades resultantes.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el modelo cuenta con 22 descargas y 0 likes en el momento de la consulta, no dispone de pipeline declarado, no especifica idiomas soportados y no publica resultados de evaluacion. Es, por tanto, un artefacto de experimentacion personal mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun tag de Hugging Face) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 55,6 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Relacion con el base | finetune (merge con adaptador) |
| Adaptador fusionado | harness-hub/Qwen3.8-27B-super-adapter |

## Arquitectura y entrenamiento

La informacion disponible no permite describir en detalle la arquitectura interna. El tag `qwen3_5` sugiere que el checkpoint conserva la topologia del Qwen3.8-27B original, presumiblemente un transformer decoder-only denso de 27,78 B de parametros, pero no se confirma si incorpora atencion lineal, mezcla de expertos u otras variantes. Tampoco se especifican la longitud de contexto nativa, el tokenizador ni la composicion del vocabulario.

En cuanto al entrenamiento, la unica informacion es que se realizo un merge local del adaptador `harness-hub/Qwen3.8-27B-super-adapter` sobre el modelo base. No se detalla el metodo de fusion (por ejemplo, suma de deltas, TIES, DARE, SLERP o simple sustitucion de pesos), ni la tasa de mezcla, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documentan los datos de ajuste del adaptador, el numero de tokens utilizados ni innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3.8-27B.
- Razonamiento y codigo: presumiblemente presentes por herencia del base, aunque no verificados en este checkpoint.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking con etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Experimentacion con tecnicas de merge de adaptadores: el checkpoint sirve como caso de estudio para comparar el comportamiento del base Qwen3.8-27B frente a la version fusionada con el super-adapter, siempre que se disponga de un conjunto de evaluacion propio.
- Prototipado interno de asistentes conversacionales: al ser un modelo denso de 27,78 B en safetensors, puede desplegarse en entornos controlados para probar respuestas multi-turno, aunque sin garantias de contexto largo al no documentarse la ventana.
- Generacion de codigo en herramientas de desarrollo: si el base conserva sus capacidades de programacion, el modelo puede integrarse en asistentes de IDE o pipelines de revision de codigo, previa validacion con benchmarks propios.
- Investigacion sobre adaptadores de dominio: util para estudiar como un adaptador concreto (super-adapter) modifica el comportamiento del base en tareas especificas, midiendo deriva y regresiones.
- Base para cuantizacion y despliegue ligero: al publicarse en safetensors, puede convertirse a GGUF o AWQ para ejecucion en llama.cpp u Ollama, aunque dichas conversiones no estan publicadas.
- Evaluacion comparativa de licencias permisivas: al ser Apache 2.0, sirve para probar flujos de trabajo comerciales con modelos de ~28 B sin restricciones de uso, sujeto a la licencia del base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 64-80 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 28-30 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 14-16 GB, cabe en una RTX 4090 (24 GB) o RTX 3090, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; A100 40 GB o configuraciones multi-GPU consumer para 8 bits.
- Cabe en GPU consumer: si, en cuantizaciones de 4-8 bits, siempre que se generen los pesos correspondientes.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en teoria con safetensors o conversiones, pero no hay configuraciones publicadas ni verificadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-super-merged | 27,78 B | no disponible | Apache 2.0 | Hugging Face, 22 descargas |
| Qwen/Qwen3.8-27B (base) | 27,78 B (presumible) | no disponible | no disponible en la informacion | Hugging Face, modelo de referencia |
| Alternativas de ~27-30 B densos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones de contexto para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, metodo de merge, hiperparametros ni evaluacion.
- Riesgo elevado de alucinacion y de comportamiento impredecible al ser un merge no validado.
- Sin idiomas declarados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto desconocida: no apto para casos de uso que dependan de ventanas largas sin verificacion previa.
- Sin pesos cuantizados oficiales: el despliegue en hardware consumer exige conversion manual.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar la licencia del modelo base Qwen3.8-27B antes de uso comercial, ya que el merge no puede relajar las condiciones del original.
- Trazabilidad limitada: el adaptador `harness-hub/Qwen3.8-27B-super-adapter` no esta descrito en la informacion proporcionada.
- No recomendado para produccion sin una evaluacion propia exhaustiva de calidad, sesgos y seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3p4dm4/Qwen3.8-27B-super-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador fusionado: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
