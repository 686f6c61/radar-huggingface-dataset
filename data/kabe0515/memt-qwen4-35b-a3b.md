# kabe0515/memt-Qwen4-35b-a3b

## Resumen

MemT for Qwen4-35B-A3B es una adaptacion del modelo base Qwen4-35B-A3B (una arquitectura MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos) que incorpora un mecanismo de memoria externa persistente denominado MemT. Lo desarrolla el autor independiente kabe0515 y se publica bajo licencia Apache-2.0. El modelo base permanece congelado: la memoria no se almacena en los pesos, sino en un fichero de estado separado de aproximadamente 5 MiB que el runtime guarda y recarga entre sesiones.

El problema que resuelve es la ausencia de memoria entre sesiones en los LLM convencionales: los bloques MemT, derivados del diseno Native Memory Block de la serie MemT-1.0 de MemTensor, se conectan a las 10 capas de atencion completa del modelo base y permiten que los hechos que el usuario comunica se escriban en un estado dinamico y se reutilicen en conversaciones posteriores.

La relevancia es doble: por un lado, demuestra un enfoque de memoria externa que no requiere reentrenar el modelo base; por otro, exige un fork especifico de llama.cpp (`llama.cpp-qwen4-memt`) con una capa de libro mayor (Layer-3 ledger) que el llama.cpp estandar no puede cargar. El repositorio incluye unicamente los pesos sidecar de memoria (170 tensores, 20,11 MiB por fichero GGUF) y el binario Linux x86_64 con CUDA 12.9; el GGUF del modelo base debe obtenerse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con bloques de memoria MemT acoplados a las 10 capas de atencion completa |
| Parametros totales | 35.000 millones (modelo base); sidecar MemT: 170 tensores, 20,11 MiB por GGUF |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base: UD-IQ3_XXS (unsloth); sidecar MemT en GGUF y safetensors |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sidecar y base), safetensors (pesos PyTorch de MemT) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, sobre el que se injertan bloques MemT en las 10 capas de atencion completa. Los bloques MemT derivan del diseno Native Memory Block de la serie MemT-1.0 de MemTensor y se entrenan por separado, manteniendo el modelo base congelado. La memoria se materializa en un estado dinamico externo de unos 5 MiB que el runtime persiste en disco; no modifica los pesos del modelo.

El entrenamiento del sidecar se realizo en una Modal A100-80GB y la evaluacion en una Tesla V100 de 32 GB. Se publican dos checkpoints: uno de etapa A (paso 1.000, sonda) y otro con ajuste fino sobre listas (list fine-tuning, paso 450), descrito como el mejor actual. El ajuste fino sobre listas mejoro el resultado spot-20 en PyTorch de 11/20 a 13/20. El runtime incorpora una capa de libro mayor (Layer-3 ledger) del lado del sistema para la gestion exacta de conjuntos, tarea que el estado MemT por si solo no cubre.

## Capacidades

- Generacion de texto y codigo conservando las capacidades normales del modelo base Qwen4-35B-A3B, incluida la programacion.
- Memoria persistente entre sesiones mediante un fichero de estado (~5 MiB) que el runtime guarda y recarga; el round-trip de guardado, reinicio y recarga es bit-exacto (coincidencia SHA256, diferencia maxima de logits 0).
- Recuerdo de hechos del usuario (nombre, animal favorito, ciudad) y su reflejo en generaciones posteriores sin contexto: 3/3 en codigo Python generado tras reinicio, frente a 0/3 con el estado borrado.
- Recuerdo de formato largo: 66,67% en 219 preguntas (63,16% en posicion frontal, 62,50% en media, 74,65% en final).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad medida; el autor indica que un benchmark de tareas multi-paso desde el estado solo no forma parte de la suite de evaluacion.
- Capacidades multilingues limitadas a japones e ingles.
- Capacidad especial: memoria externa persistente con ledger estructurado del lado del sistema para gestion de listas exactas.

## Casos de uso

- Asistentes personales con memoria entre sesiones: el modelo recuerda hechos declarados por el usuario (nombre, preferencias, ciudad) y los recupera en conversaciones posteriores, siempre que el runtime guarde y recargue el fichero de estado.
- Generacion de codigo personalizada: tras un reinicio y sin contexto, el modelo incorpora hechos recordados en el codigo Python generado (verificado 3/3), util para plantillas y scripts que dependen de datos del usuario.
- Chat de soporte con continuidad: la memoria persistente permite retomar conversaciones anteriores sin repetir informacion, aunque la persistencia depende exclusivamente del guardado del estado por parte del runtime.
- Recuerdo de documentos largos: con un 66,67% en 219 preguntas de formato largo, es adecuado para consultas sobre informacion distribuida en el historial, con mejor rendimiento en la parte final (74,65%).
- Investigacion sobre memoria externa en LLM: sirve como banco de pruebas reproducible (checkpoints, binario y metricas publicadas) para estudiar mecanismos de memoria sin reentrenar el modelo base.
- Despliegue en hardware de gama alta existente: con ~16,8 GiB de VRAM a `-ngl 99` en una V100 de 32 GB, encaja en estaciones con GPU de 32 GB o superiores para prototipos de memoria persistente.
- Gestion de listas con ledger del sistema: tareas de "que queda por hacer" tras eliminar un elemento completado se delegan en la capa Layer-3 del runtime, no en el estado MemT.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Stage A gate, spot-20 (PyTorch, solo estado, sin contexto) | 11/20 (techo en contexto 12/20; suelo sin memoria 0/20) |
| Stage A, Delta swap (primer token) | +10,41; positivo en 20/20 items |
| Stage A, dev-200 | 60,5% |
| Recuerdo de formato largo (219 preguntas) | 66,67% global (frontal 63,16% / media 62,50% / final 74,65%), mixup 29 |
| llama.cpp UD-IQ3_XXS en V100, sidecar step-01000, spot-20 | 9/20 |
| llama.cpp UD-IQ3_XXS en V100, sidecar list-ft, spot-20 | 11/20; Delta swap positivo en 20/20 (media +9,45) |
| Round-trip de estado (guardar, reiniciar, recargar) | Bit-exacto (SHA256 coincidente, max \|S_diff\| = 0, max diff de logits = 0) |
| Codigo dependiente de memoria tras reinicio sin contexto | 3/3 reflejan hechos recordados; 0/3 con estado borrado |
| PyTorch spot-20 tras ajuste fino sobre listas | 13/20 (desde 11/20) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~16,8 GiB para base + sidecar a `-ngl 99` con cuantizacion UD-IQ3_XXS (medido en Tesla V100 de 32 GB).
- GPU recomendadas: Tesla V100 32 GB (medido), A100-80GB (usado para entrenamiento); no se documentan pruebas en otras GPU.
- GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: exclusivamente el fork `llama.cpp-qwen4-memt` incluido en el repositorio (`llama.cpp-qwen4-memt-linux-x64-cuda12.9.zip`, Linux x86_64, requiere runtime CUDA 12 aparte). El llama.cpp estandar no puede cargar los bloques MemT. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemT for Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Si, estado externo ~5 MiB con runtime especifico | Apache-2.0 | Repo Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | No | Apache-2.0 | Publico en Hugging Face |
| Serie MemT-1.0 de MemTensor | no disponible | no disponible | Si (diseno Native Memory Block de origen) | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La persistencia depende exclusivamente del fichero de estado: sin guardado y recarga por parte del runtime no hay memoria entre sesiones; no existe persistencia automatica en segundo plano.
- El estado MemT no gestiona conjuntos exactos: recordar una lista y responder "que queda" tras eliminar un elemento corresponde al ledger Layer-3 del sistema; el recuerdo de exclusion solo con el estado midio 0/12 en dominios reservados y no es una capacidad soportada por estos pesos.
- Un benchmark de tareas multi-paso desde el estado solo se excluye intencionadamente de la evaluacion por no ser representativo del uso real.
- Requiere un fork propietario de llama.cpp y un binario Linux x86_64 con CUDA 12.9; no funciona con llama.cpp estandar ni se documenta soporte en otras plataformas.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo derivado, hereda los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el binario y el runtime especifico deben evaluarse por separado en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kabe0515/memt-Qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Serie MemT-1.0 de MemTensor (referencia del diseno Native Memory Block): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
