# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.6-35B-A3B de Qwen Team, adaptada por el usuario hletrd para su ejecucion en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, orientado a tareas de codigo agentico, razonamiento y vision-lenguaje, segun indica la propia model card en su titulo de cita. La cuantizacion reduce los pesos de atencion, DeltaNet y expertos enrutados/compartidos a formato block floating point bfloat4_b, manteniendo el resto en bf16, y los empaqueta como tiles Tensix nativos.

La relevancia de esta ficha radica en que no se trata de un checkpoint convencional para transformers, sino de un artefacto empaquetado para un runtime especifico (tensix-runner) sobre hardware no-GPU. El repositorio ocupa 23,6 GB y declara una divergencia media de KL de 0,05013 frente al modelo en BF16, medida sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El pipeline declarado es image-text-to-text, lo que sugiere capacidad multimodal heredada del modelo base.

La licencia es Apache 2.0, igual que el modelo base. El autor indica que los cambios respecto al original se documentan en un fichero NOTICE. No se dispone de informacion sobre el numero exacto de parametros activos, la longitud de contexto ni los idiomas soportados mas alla de lo inferido del modelo base, por lo que esos datos se marcan como no disponibles cuando no constan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con componentes de atencion y DeltaNet; cuantizado en block floating point para Tensix |
| Parametros totales | 35B (segun denominacion del modelo base); recuento sin verificar |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block floating point de 4 bits) en atencion, DeltaNet y expertos enrutados/compartidos; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estandar, aunque el repo incluye la etiqueta safetensors; convertible a bf16 para Transformers mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos que combina capas de atencion con capas DeltaNet, segun se desprende de la descripcion de la cuantizacion, que distingue explicitamente entre pesos de atencion, DeltaNet y expertos enrutados y compartidos. La cuantizacion actua sobre esos tres grupos con formato bfloat4_b (block floating point de 4 bits) y deja el resto de pesos en bf16. Los pesos resultantes se almacenan como bytes de tiles Tensix nativos, no como tensores estandar, y se cargan con el runtime tensix-runner o se desempaquetan a bf16 con la herramienta `tensix_bfp.packed` del repositorio tensix-bfp-gptq.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion y la evaluacion de divergencia: la media de KL se calcula sobre 8.188 posiciones de texto en ingles y coreano, con un limite de 1,5 veces la referencia Q4_K_M. El autor indica que los valores empaquetados son identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.6-35B-A3B, orientado a codigo agentico segun el titulo de la cita.
- Procesamiento image-text-to-text: el pipeline declarado en Hugging Face es image-text-to-text, lo que implica capacidad de entrada de imagen y texto.
- Codigo y tareas agenticas: el modelo base se presenta como "Agentic Coding Power", lo que sugiere soporte para generacion de codigo y flujos multi-paso.
- Componentes DeltaNet: la presencia de capas DeltaNet en la arquitectura apunta a un modelado de secuencia eficiente, aunque no se detallan sus implicaciones practicas.
- Multilingue: la evaluacion KL incluye ingles y coreano, lo que confirma cobertura al menos de esos dos idiomas; el resto no esta documentado.
- Ejecucion en NPU Tensix: capacidad especifica de este artefacto, no del modelo base, que permite inferencia en hardware Wormhole y Blackhole mediante tensix-runner.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal del artefacto es ejecutar el modelo en NPUs Wormhole o Blackhole mediante tensix-runner, aprovechando el empaquetado nativo de tiles y evitando GPUs convencionales. Es adecuado porque los pesos estan preformateados para ese runtime.
- Despliegue en entornos con restricciones de memoria: al reducir atencion, DeltaNet y expertos a bfloat4_b, el checkpoint empaquetado ocupa 23,6 GB, lo que facilita su carga en nodos con memoria limitada frente al modelo en bf16.
- Evaluacion de calidad de cuantizacion: el autor publica una metrica de KL frente a BF16, lo que permite usar este checkpoint para estudiar el impacto de bfloat4_b en tareas de texto en ingles y coreano antes de adoptarlo en produccion.
- Investigacion en block floating point: el repositorio y las herramientas asociadas (tensix-bfp-gptq, tensix-runner) sirven para experimentar con cuantizacion BFP4 sobre arquitecturas MoE con DeltaNet.
- Prototipado de asistentes multimodales en NPU: dado el pipeline image-text-to-text, puede emplearse para probar flujos de pregunta-respuesta sobre imagenes en hardware Tensix, siempre que el runtime soporte la entrada multimodal.
- Generacion de codigo en pipelines internos: si el modelo base conserva sus capacidades de codigo agentico tras la cuantizacion, podria integrarse en herramientas de desarrollo sobre infraestructura Tenstorrent, aunque no hay benchmarks que lo confirmen en este artefacto.
- Conversion a bf16 para Transformers: mediante `tensix_bfp.packed unpack` se puede obtener un checkpoint bf16 y ejecutarlo con transformers, lo que permite comparar el comportamiento cuantizado con el original en el mismo framework.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Divergencia KL media frente a BF16 | 0,05013 | 8.188 posiciones de texto en ingles y coreano (WikiText-2 test, Wikipedia en coreano), texto plano |
| Limite de KL declarado | 1,5 veces la referencia Q4_K_M | Criterio de aceptacion del autor |
| Tamano empaquetado | 23,586 GB | Carpeta `bfp4-packed/` |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son la divergencia KL y el tamano del checkpoint.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el artefacto esta pensado para NPUs Tensix, no para GPU. El checkpoint empaquetado ocupa 23,6 GB.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole, segun la model card.
- GPU: no se documenta soporte para GPU en el formato empaquetado; para GPU habria que desempaquetar a bf16 y usar transformers, con un requisito de memoria muy superior al tamano empaquetado.
- Cabe en GPU de consumo: no disponible para el formato empaquetado; en bf16 el modelo de 35B totales no cabe en GPUs de consumo habituales sin cuantizacion adicional.
- Despliegue: tensix-runner (version e4361257 o posterior) para el formato nativo; transformers tras desempaquetar a bf16 con `tensix_bfp.packed`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tensix-BFP4 | 35B totales / 3B activos (sin verificar) | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Hugging Face, 268 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Cuantizaciones Q4_K_M del modelo base | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Depende del publicador |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada por el autor. No se dispone de datos de rendimiento de tareas para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia de hardware y runtime: el formato empaquetado solo es utilizable con tensix-runner sobre NPUs Tensix; no es un checkpoint portable a GPU sin conversion previa.
- Perdida de precision: la cuantizacion bfloat4_b introduce una divergencia KL media de 0,05013 frente a BF16, lo que puede degradar tareas sensibles a la precision numerica.
- Evaluacion limitada: la metrica de KL cubre solo ingles y coreano y texto plano; no se evaluan tareas de codigo, vision ni razonamiento.
- Idiomas no documentados: no se especifica la lista completa de idiomas soportados mas alla de los usados en la evaluacion.
- Contexto no documentado: se desconoce la longitud de contexto efectiva del modelo base y si la cuantizacion la afecta.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y no hay evaluaciones especificas para este artefacto.
- Sesgos: no documentados.
- Licencia: Apache 2.0 permite uso comercial, pero el autor remite al fichero NOTICE para los cambios; conviene revisarlo antes de redistribuir.
- Recuento de parametros sin verificar: el tamano de pesos y los requisitos de memoria no deben inferirse del nombre del modelo.
- Madurez: 268 descargas y 1 like en el momento de la consulta, lo que indica adopcion muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
