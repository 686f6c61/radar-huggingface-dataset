# Jommarn/Qwen3.5-0.8B-NestedMemory-v7-wip

## Resumen

Qwen3.5-0.8B-NestedMemory-v7-wip es un checkpoint experimental derivado del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Jommarn en Hugging Face. Forma parte del proyecto NestedMemory, una linea de investigacion centrada en dotar al modelo de una memoria personal a largo plazo escrita y leida directamente dentro de su propia capa de memoria, de tamano fijo y sin recurrir a RAG (retrieval-augmented generation). El autor lo etiqueta explicitamente como "work in progress" y "not a release", por lo que se trata de una ejecucion intermedia de investigacion conservada para analisis, no de un modelo listo para produccion.

El checkpoint no contiene el modelo completo: los ficheros con sufijo `_mem.pt` almacenan unicamente los pesos de la capa de memoria (aproximadamente 50 MB). Para reconstruir el modelo completo hay que partir del state dict publico `Jommarn/Qwen3.5-0.8B-NestedMemory-v5b/unified_nested_L18_v5b_blank.pt` y actualizarlo con los pesos de este checkpoint mediante `torch.load` y `update`. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de este modelo es fundamentalmente investigadora: explora una alternativa a los sistemas de memoria externa (bases de datos vectoriales, RAG) integrando la memoria en la arquitectura del propio modelo. Al estar construido sobre un modelo de 0,8B parametros, resulta ligero y adecuado para experimentacion en hardware modesto, aunque su caracter experimental y la ausencia de evaluaciones publicas en la informacion disponible limitan su uso fuera de entornos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) con capa de memoria anidada de tamano fijo |
| Parametros totales | 0,8B (modelo base); pesos de la capa de memoria no disponibles (~50 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch `.pt` (state dict parcial, ficheros `_mem.pt`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros, al que se anade una capa de memoria anidada ("nested memory") de tamano fijo. Segun la model card, esta capa permite al modelo escribir y leer su propia memoria personal a largo plazo dentro del propio modelo, sin depender de un sistema de recuperacion externo como RAG. El checkpoint v7-wip corresponde a una ejecucion intermedia de investigacion del proyecto NestedMemory, y los ficheros `_mem.pt` contienen exclusivamente los pesos de esa capa de memoria, que se combinan con el state dict base `unified_nested_L18_v5b_blank.pt` para reconstruir el modelo completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detalla la innovacion tecnica concreta del mecanismo de memoria anidada mas alla de su descripcion funcional (memoria de tamano fijo escrita y leida internamente). La model card menciona que los resultados de evaluacion se encuentran en el directorio `results/` del repositorio, pero no se incluyen cifras en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-0.8B.
- Memoria personal a largo plazo integrada en una capa interna de tamano fijo, sin RAG externo.
- Escritura y lectura de informacion en la propia capa de memoria del modelo.
- Capacidades de codigo y matematicas: no disponibles de forma especifica en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en memoria interna de modelos: el checkpoint sirve para analizar como se comporta una capa de memoria anidada de tamano fijo frente a arquitecturas con RAG, comparando la recuperacion de informacion a largo plazo dentro del propio modelo.
- Experimentacion con memoria personal persistente: en entornos de laboratorio, se puede estudiar como el modelo escribe y recupera informacion del usuario a lo largo de sesiones, evaluando la fidelidad de la memoria interna.
- Reproduccion de resultados academicos: al incluir un directorio `results/`, el checkpoint permite reproducir y verificar las evaluaciones del proyecto NestedMemory en el marco de una revision por pares o un estudio comparativo.
- Desarrollo de prototipos de asistentes con memoria: aunque no es un release, puede usarse en pruebas controladas para validar si la memoria integrada reduce la necesidad de infraestructura de recuperacion externa.
- Analisis de eficiencia de memoria: con solo ~50 MB de pesos de memoria sobre un modelo de 0,8B, es adecuado para medir el coste computacional y de almacenamiento de la memoria interna frente a soluciones vectoriales.
- Formacion y docencia: sirve como ejemplo practico de modificacion de un state dict base con pesos parciales mediante `torch.load` y `update`, util en cursos de ajuste fino e investigacion de arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones se encuentran en el directorio `results/` del repositorio, pero no se proporcionan cifras concretas (MMLU, HumanEval, GSM8K u otras) en los datos facilitados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 0,8B en precision FP16 se estiman en torno a 2 GB de pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo base de 0,8B es compatible con GPU consumer de gama media.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no hay confirmacion oficial.
- Opciones de despliegue: no disponibles. El formato de pesos es un state dict parcial de PyTorch, por lo que requiere reconstruir el modelo completo antes de convertirlo a otros formatos (GGUF, safetensors) para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria integrada | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v7-wip | 0,8B | no disponible | Si (capa anidada de tamano fijo) | apache-2.0 | Experimental (WIP) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | No | no disponible | Release publico |
| Jommarn/Qwen3.5-0.8B-NestedMemory-v5b | 0,8B | no disponible | Si | apache-2.0 | Checkpoint previo del proyecto |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y "work in progress": el autor indica explicitamente que no es un release y que se conserva solo para analisis.
- No es un modelo completo: requiere el state dict base `unified_nested_L18_v5b_blank.pt` del checkpoint v5b para poder ejecutarse.
- Sin evaluaciones publicas verificables en la informacion disponible; los resultados estan en `results/` pero no se detallan.
- Sin informacion sobre sesgos, riesgo de alucinacion o comportamiento en produccion.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento multilingue.
- Longitud de contexto no disponible, lo que impide planificar su uso en tareas de contexto largo.
- Aunque la licencia es apache-2.0 y permite uso comercial, el estado experimental y la falta de validacion desaconsejan su uso en produccion.
- El formato de pesos (state dict parcial `.pt`) exige pasos manuales de reconstruccion y conversion antes de desplegarlo con herramientas estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v7-wip
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint previo del proyecto (v5b): https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5b
