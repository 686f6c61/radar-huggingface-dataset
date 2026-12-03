# EMD123/MiniCPM5-15B-A2.5B-Midtrain

## Resumen

MiniCPM5-15B-A2.5B-Midtrain es un checkpoint intermedio de preentrenamiento (mid-training) del modelo MiniCPM5-15B-A2.5B, desarrollado por OpenBMB. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 15.002 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que lo situa en la categoria de modelos eficientes en computo de inferencia pese a su tamano total.

El modelo se distribuye como un espejo no oficial en Hugging Face del repositorio original alojado en ModelScope. El autor del espejo (EMD123) indica explicitamente que no es un lanzamiento oficial de OpenBMB, que los ficheros del modelo no han sido modificados y que la licencia Apache-2.0 se mantiene. La model card original en ModelScope contenia unicamente texto de relleno, por lo que la informacion tecnica disponible es muy limitada.

Por su naturaleza de checkpoint de mid-training, no se trata de un modelo afinado para instrucciones ni alineado con RLHF; es una base intermedia pensada para servir de punto de partida a procesos posteriores de ajuste fino supervisado, alineamiento o entrenamiento especifico de dominio. Esto lo hace relevante para equipos de investigacion que quieran partir de una base MoE de 15B con coste de inferencia reducido, pero no para despliegues directos en produccion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo `minicpm5_moe` con codigo de modelado personalizado |
| Parametros totales | 15.002.552.320 (15,0B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 30,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), identificada en los metadatos como `minicpm5_moe`. Requiere cargar el modelo con `trust_remote_code=True`, ya que incluye codigo de modelado propio que no forma parte de la implementacion estandar de transformers. La relacion entre parametros totales y activos (15B frente a 2,5B) implica que solo una fraccion de los expertos se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 15B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el numero de expertos por capa, la estrategia de enrutamiento ni si se aplicaron fases de RLHF o DPO. Al tratarse de un checkpoint de mid-training, cabe esperar que haya recibido preentrenamiento sobre corpus multilingues y de codigo, pero no se confirma ninguno de estos extremos en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Generacion de texto autoregresiva como capacidad base del preentrenamiento.
- Razonamiento y conocimiento general derivados del preentrenamiento, sin garantia de calidad conversacional al no estar alineado para instrucciones.
- Capacidad potencial de generacion de codigo y matematicas, no verificada ni documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Punto de partida para ajuste fino supervisado: el checkpoint de mid-training puede usarse como base para entrenar un modelo instruct con datos propios, aprovechando que su coste de inferencia es el de un modelo de 2,5B activos.
- Investigacion sobre arquitecturas MoE: util para experimentar con enrutamiento de expertos, tecnicas de poda o destilacion sobre una base de 15B totales sin asumir el coste de un denso equivalente.
- Entrenamiento de dominio especializado: ajuste fino sobre corpus juridicos, medicos o tecnicos, partiendo de una base preentrenada de amplia cobertura.
- Evaluacion comparativa de checkpoints intermedios: permite estudiar como evoluciona el rendimiento a lo largo del preentrenamiento frente a versiones posteriores del mismo modelo.
- Generacion de texto en entornos con restricciones de VRAM: al activar solo 2,5B parametros, puede desplegarse en GPUs de gama alta de consumo si la cuantizacion lo permite, aunque no se documenta soporte GGUF.
- Experimentacion academica con licencia permisiva: la licencia Apache-2.0 facilita su uso en proyectos de investigacion y prototipos sin las restricciones de licencias copyleft o de uso limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 30 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, del orden de 32-40 GB.
- GPU recomendadas para precision completa: A100 40GB/80GB, H100 80GB, o configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; seria necesaria cuantizacion a 8 o 4 bits, para la cual no se documentan pesos preconvertidos.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan confirmados y dependerian de que soporten la arquitectura `minicpm5_moe` personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Midtrain | 15,0B | 2,5B | no disponible | Apache-2.0 | Hugging Face (espejo), ModelScope |
| MiniCPM4-8B (OpenBMB) | 8B | denso | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Qwen3-30B-A3B | 30B | 3B | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| DeepSeek-V2-Lite | 16B | 2,4B | no disponible en esta ficha | licencia propia | Hugging Face |

La comparacion se limita a la categoria de modelos MoE de tamano medio con licencia permisiva; los datos de contexto y rendimiento de los alternativas no se han verificado en la informacion disponible y deben consultarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es un checkpoint de mid-training, no un modelo instruct ni alineado: no debe esperarse que siga instrucciones ni que mantenga un formato conversacional sin ajuste fino adicional.
- No es un lanzamiento oficial de OpenBMB: se trata de un espejo subido por un tercero, por lo que la trazabilidad y el soporte son limitados.
- La model card original contenia solo texto de relleno; no hay documentacion sobre datos de entrenamiento, sesgos o evaluaciones.
- Riesgo de alucinacion no cuantificado y probablemente alto en tareas de conocimiento factual sin ajuste posterior.
- Idiomas soportados no declarados: el rendimiento en castellano es desconocido.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero al ser un checkpoint intermedio la calidad en produccion no esta garantizada sin un proceso de ajuste y evaluacion propios.
- No se documentan pesos cuantizados, lo que dificulta el despliegue en hardware de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EMD123/MiniCPM5-15B-A2.5B-Midtrain
- Repositorio original en ModelScope: https://modelscope.cn/models/OpenBMB/MiniCPM5-15B-A2.5B-Midtrain
- Organizacion OpenBMB en Hugging Face: https://huggingface.co/OpenBMB
