# flintglass/PrismSciPy-27B

## Resumen

PrismSciPy-27B es un adaptador LoRA (PEFT) desarrollado por flintglass que especializa el modelo base Qwen/Qwen3.8-27B en computación científica con SciPy 1.x, métodos numéricos y procesamiento de señales en Python. El modelo resuelve un problema concreto: que un LLM genere codigo de SciPy correcto y verificable, no solo sintacticamente valido, sino ejecutable contra tests numericos visibles y ocultos. Se distribuye como adaptador de 0,7 GB que debe aplicarse sobre el modelo base de 27B parametros, con licencia Apache-2.0.

La propuesta es relevante ahora porque el adaptador esta entrenado exclusivamente sobre un corpus sintetico (PrismSciPy-Hard-Corpus) cuyos candidatos pasan comprobacion AST (imports reales de `scipy`, cero llamadas de red prohibidas) y se ejecutan en subprocesos aislados con SciPy 1.15.3. En la evaluacion reportada por el autor sobre 500 problemas, el adaptador mejora el Pass@1 de 60,00% a 67,80% frente al modelo base identico, y reduce la media de tokens de salida de 776,4 a 564,3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B) con adaptador LoRA PEFT |
| Parametros totales | 27B (modelo base); adaptador LoRA de 0,7 GB en repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrega en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un backbone transformer denso de 27B parametros (Qwen3.8-27B) mediante tecnicas LoRA de PEFT. No se documentan cambios de arquitectura mas alla de la inyeccion de adaptadores; no hay informacion sobre atencion lineal, decodificacion especulativa ni capas hibridas en la model card.

El entrenamiento utiliza el dataset sintetico flintglass/PrismSciPy-Hard-Corpus, generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado en vivo con SciPy 1.15.3. Cada candidato se somete a comprobacion AST (imports reales de `scipy`, sin llamadas de red ni funciones prohibidas) y a ejecucion en subprocesos aislados contra dos baterias de tests: tests numericos visibles y tests ocultos de invariantes y casos limite. La seleccion de checkpoint se hizo estrictamente segun validacion (`best_epoch=1`). No se documentan fases de RLHF o DPO.

## Capacidades

- Generacion de codigo Python con SciPy 1.x para `optimize`, `linalg`, `sparse`, `signal`, `integrate`, `interpolate`, `stats`, `spatial`, `fft` y `ndimage`.
- Verificacion de ejecucion: el modelo se entrena con senal de ejecucion real en subprocesos aislados, lo que favorece codigo correcto en tests numericos visibles y ocultos.
- Redaccion de codigo mas concisa: reduccion media del 27,3% en tokens de salida frente al base identico (564,3 frente a 776,4).
- Soporte de problemas numericos con casos limite e invariantes matematicas.
- Capacidades generales del modelo base Qwen3.8-27B (razonamiento, generacion de texto, codigo generico): heredadas aunque no detalladas en la model card.
- Tool calling, uso de agentes, capacidades multilingues, vision o audio: no documentadas en la informacion disponible.

## Casos de uso

- Generacion de codigo de optimizacion numerica en pipelines de investigacion: el adaptador se ha verificado contra tests de `scipy.optimize`, lo que resulta util para scripts de ajuste de curvas, `minimize`, `least_squares` y problemas de programacion no lineal en notebooks cientificos.
- Procesamiento de senales para analisis de datos experimentales: cobertura verificada de `scipy.signal` (filtros, espectrogramas, deteccion de picos) permite generar funciones reproducibles en pipelines de laboratorio o de adquisicion de datos.
- Algebra lineal y resolucion de sistemas dispersos en simulacion numerica: el entrenamiento cubre `linalg` y `sparse`, adecuado para precondicionadores, descomposiciones y ensamblado de matrices de elementos finitos en prototipos.
- Integracion e interpolacion en fisica computacional: util para generar codigo de EDOs, integracion numerica e interpoladores (splines, RBF) en modelos de simulacion, con tests ocultos que penalizan soluciones que no cumplen invariantes.
- Tratamiento de imagenes cientificas con `ndimage` y `fft`: generacion de pasos de filtrado, convolucion y transformadas para datos 2D/3D en analisis de microscopia o señal radar, con codigo sometido a pruebas de ejecucion.
- Asistente de refactorizacion en SciPy: por su menor verbosidad (27,3% menos tokens de salida que el base), encaja en tareas donde se requieren funciones cortas y ejecutables que se validan automaticamente en un runner.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `hard_test` (n=500) con problemas sinteticos de SciPy verificados en vivo. Interpretar junto con benchmarks externos de computacion cientifica, ya que la bateria es interna:

| Modelo | All-SciPy Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 69,40% | 99,4% | 81,8% | 69,4% | 703,0 |
| PrismSciPy-27B (27B Dense) | 67,80% | 96,2% | 80,0% | 67,8% | 564,3 |
| DeepSeek-V3.2 | 66,40% | 100,0% | 79,6% | 66,4% | 649,8 |
| GPT-OSS-120B | 64,60% | 98,6% | 74,6% | 64,6% | 850,4 |
| Qwen3.8-27B | 61,20% | 94,4% | 71,8% | 61,2% | 836,6 |
| Qwen/Qwen3.8-27B (base identico) | 60,00% | 89,4% | 70,2% | 60,0% | 776,4 |
| Qwen3.6-35B-A3B | 58,60% | 98,2% | 72,8% | 58,6% | 913,4 |

## Requisitos de hardware

- VRAM para inferencia: debe cargarse el modelo base Qwen3.8-27B (27B parametros densos) mas el adaptador LoRA de 0,7 GB. En BF16 se requieren aproximadamente 54-58 GB de VRAM (no documentado por el autor). En cuantizacion 8 bits, en torno a 28-30 GB; en 4 bits, aproximadamente 15-18 GB (estimacion orientativa, no disponible como dato oficial).
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o multiples GPU 24-48 GB con sharding. No hay datos oficiales de latencia ni throughput.
- Consumer GPU: en cuantizacion 4 bits puede caber en GPUs de 24 GB (RTX 4090, RTX 3090) combinando el modelo base cuantizado con el adaptador; en precision completa no cabe en consumer GPU.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con transformers/PEFT o convertir el adaptador a un formato combinado con el base antes de usar vLLM, TGI, llama.cpp u Ollama. No se documenta compatibilidad oficial con ninguno de estos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-SciPy Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSciPy-27B | 27B (dense, LoRA) | no disponible | 67,80% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (dense) | no disponible | 60,00% | no disponible en la ficha | Hugging Face |
| Gemma-4-31B-IT | 31B (no disponible) | no disponible | 69,40% | no disponible en la ficha | Hugging Face |
| DeepSeek-V3.2 | no disponible en la ficha | no disponible | 66,40% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B (no disponible) | no disponible | 64,60% | no disponible | Hugging Face |

El adaptador supera a su base en +7,80 puntos de Pass@1 y al modelo de razonamiento mas grande evaluado (GPT-OSS-120B) en +3,20 puntos, con menor numero de tokens medios que todos los comparadores (564,3 frente a 649,8-913,4). Queda 1,60 puntos por debajo de Gemma-4-31B-IT en Pass@1, pero con menos tokens por solucion.

## Limitaciones y advertencias

- La evaluacion usa un corpus y benchmarks sinteticos propios; el autor recomienda interpretar los resultados junto con benchmarks externos de computacion cientifica y no extrapolarlos a tareas generales de programacion.
- Sesgos: no documentados. El corpus es sintetico y generado por profesores, lo que puede inducir estilos de solucion sesgados hacia el formato de esos profesores.
- Riesgo de alucinacion en APIs de SciPy no presentes en el corpus o en versiones distintas a SciPy 1.15.3: las firmas de funciones pueden cambiar entre versiones y el adaptador esta entrenado contra 1.15.3.
- Idiomas: no se declaran idiomas soportados; el adaptador esta orientado a codigo y probablemente no preserve idiomas mas alla de lo que haga el modelo base.
- Restriccion de licencia: Apache-2.0 permite uso comercial, pero la licencia y terminos del modelo base Qwen3.8-27B deben verificarse por separado, ya que no estan documentados en esta ficha.
- Requiere el modelo base completo ademas del adaptador: no es un modelo autonomo de 0,7 GB.
- No hay informacion sobre tool calling, agentes, capacidades multimodales ni longitud de contexto; no asumir estas capacidades en produccion sin validar con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismSciPy-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSciPy-Hard-Corpus
