# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantizacion del modelo Qwen3.6-35B-A3B de Qwen Team, adaptada especificamente para su ejecucion en aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La publica el usuario hletrd, aunque el trabajo de cuantizacion corresponde a Xylolabs a traves de su herramienta tensix-bfp-gptq. El modelo base es un transformer de tipo mixture-of-experts con 35.951.822.704 parametros totales y 3.000 millones de parametros activos por token (la nomenclatura A3B del nombre), orientado a tareas de codigo agentico, razonamiento y procesamiento de imagen y texto.

La relevancia de esta ficha no reside en el modelo base, sino en el formato de cuantizacion: block floating point de 4 bits (bfloat4_b) aplicado a las capas de atencion, DeltaNet y a los expertos enrutados y compartidos, manteniendo el resto de tensores en bf16. El resultado empaquetado ocupa 20,991 GB y presenta una divergencia media de KL de 0,05013 frente a la referencia en BF16, medida sobre 8.188 posiciones de texto en ingles y coreano. Esto permite desplegar un modelo de casi 36.000 millones de parametros en hardware Tensix con un coste de memoria muy contenido.

El modelo se distribuye bajo licencia Apache 2.0, igual que el modelo base, e incluye scripts auxiliares (pack_tensix.py y verify_grid.py) para empaquetar matrices y verificar la rejilla de cuantizacion. El repositorio esta registrado con pipeline image-text-to-text, lo que confirma que hereda las capacidades multimodales del Qwen3.6 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas DeltaNet; cuantizacion block floating point |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3.000 millones (aproximado, segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, DeltaNet y expertos enrutados/compartidos; bf16 en el resto |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json y model.safetensors.index.json |
| Tamano empaquetado | 20,991 GB (carpeta bfp4/) |
| Tamano del repositorio | 71,9 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria de referencia | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos con 35.951.822.704 parametros totales y aproximadamente 3.000 millones activos por token, combinada con capas de atencion lineal DeltaNet. Esta combinacion busca reducir el coste computacional por token manteniendo una capacidad de representacion propia de un modelo de mayor tamano. La cuantizacion de Xylolabs aplica bfloat4_b a las proyecciones de atencion, a las capas DeltaNet y a los expertos enrutados y compartidos, dejando el resto de tensores en bf16. La herramienta tensix-bfp-gptq se encarga de generar los mapas de cuantizacion (quant4.json) y de empaquetar las matrices en el formato TILE_LAYOUT que consumen las NPU Tensix.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base; la model card del repositorio cuantizado no los detalla. La innovacion tecnica destacable de esta publicacion es el propio esquema de cuantizacion block floating point de 4 bits compatible con tt-metal, ttnn y tt-forge, que permite ejecutar un MoE de casi 36.000 millones de parametros en hardware Tensix con una perdida de calidad medida y acotada (KL media de 0,05013 frente a BF16). El proceso de empaquetado se valida con verify_grid.py, que comprueba el round-trip de los valores cuantizados.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Capacidades de codigo agentico, segun la propia descripcion del modelo base en la cita ("Agentic Coding Power").
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, pero plausible dado el enfoque agentico del modelo base.
- Razonamiento multi-turno y uso en agentes: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: la evaluacion de cuantizacion incluye texto en ingles y coreano, lo que sugiere soporte al menos para esos idiomas; el resto no disponible.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante tt-metal v0.81.1 y demos de text_demo.py.
- Compatibilidad con transformers para inferencia en GPU convencional usando dtype bfloat16 y device_map auto.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta pensado para ejecutarse en NPU Wormhole y Blackhole mediante tt-metal y ttnn, lo que permite aprovechar aceleradores de bajo consumo en lugar de GPU para inferencia de un MoE de 36.000 millones de parametros.
- Inferencia multimodal en produccion: al heredar el pipeline image-text-to-text, puede emplearse en tareas de descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos escaneados, con el coste de memoria reducido que aporta la cuantizacion BFP4.
- Asistencia a desarrollo de software: el modelo base esta orientado a codigo agentico, por lo que este checkpoint puede integrarse en entornos de autocompletado, revision de parches y generacion de tests dentro de pipelines de CI/CD, siempre que se valide el comportamiento del cuantizado frente al original.
- Razonamiento sobre documentos largos en ingles y coreano: la evaluacion KL cubre ambos idiomas, de modo que el modelo es adecuado para resumen y extraccion en corpus bilingues, aunque el contexto maximo no este documentado.
- Prototipado de agentes con tool calling: si el modelo base conserva esa capacidad, este checkpoint permite experimentar con agentes que invocan APIs en hardware Tensix, reduciendo el coste energetico frente a soluciones basadas en GPU.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts de empaquetado y verificacion, por lo que sirve como referencia para investigadores que quieran reproducir o comparar esquemas BFP4 sobre modelos MoE.
- Despliegue en entornos con restricciones de memoria: los 20,991 GB empaquetados permiten alojar el modelo en nodos con menos memoria que la necesaria para la version BF16 completa.

## Benchmarks y rendimiento

La model card solo publica la metrica de fidelidad de la cuantizacion frente a BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 20,991 GB |
| KL media frente a BF16 | 0,05013 |
| Posiciones evaluadas | 8.188 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: al cargarse en bfloat16 con transformers, el peso completo ronda los 71,9 GB, por lo que se necesitan al menos 80 GB de memoria (A100 80 GB, H100 80 GB o varias GPU con device_map auto).
- Hardware objetivo principal: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con el modelo empaquetado en 20,991 GB.
- Cabe en GPU de consumo: no en su formato bf16 completo; solo seria viable con cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: transformers (referencia), tt-metal v0.81.1 con ttnn y tt-forge para Tensix; vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tensix-BFP4 | 35.951.822.704 | ~3.000 millones | no disponible | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen3.6-35B-A3B (base) | 35.951.822.704 | ~3.000 millones | no disponible | Apache 2.0 | GPU convencional |
| Cuantizaciones GGUF Q4_K_M del mismo base | 35.951.822.704 | ~3.000 millones | no disponible | Apache 2.0 | CPU/GPU |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL media de 0,05013); no es una copia exacta del modelo original y puede degradar tareas sensibles a precision numerica.
- El checkpoint esta disenado para hardware Tensix; su uso en GPU requiere cargarlo en bf16 y consume aproximadamente 71,9 GB, lo que limita su despliegue a nodos de gran memoria.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- El repositorio ha sido renombrado (de Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 a la denominacion actual) y los archivos se han movido a la carpeta bfp4/, lo que puede romper rutas en scripts existentes.
- No se confirman explicitamente capacidades de tool calling ni de agentes multi-paso en la model card del cuantizado; conviene validarlas antes de usarlas en produccion.
- El numero de descargas (326) y de likes (1) es bajo, por lo que la validacion comunitaria del checkpoint es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/LICENSE
