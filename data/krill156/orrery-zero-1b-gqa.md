# krill156/orrery-zero-1b-gqa

## Resumen

Orrery Zero 1B GQA (identificador `krill156/orrery-zero-1b-gqa`) es un modelo de lenguaje de tipo base orientado a completado de codigo fuente, publicado por el usuario krill156 en Hugging Face. Cuenta con 968.973.331 parametros totales segun los metadatos del Hub y utiliza una arquitectura denominada ResFormer, una variante de transformer con atencion de tipo Grouped-Query Attention (GQA) y una extension de residual de valores en la atencion. Se distribuye bajo licencia MIT y esta entrenado sobre `bigcode/starcoderdata`, con soporte declarado para Python, C, C++, C#, JavaScript, TypeScript, Java, Go, Rust, Kotlin, PHP, Ruby, Lua, SQL, shell, PowerShell, HTML, CSS, Markdown, YAML y JSON.

El modelo se encuentra en fase de preentrenamiento (etiqueta `pretraining-checkpoint`) y no es un modelo de chat ni ajustado por instrucciones. El checkpoint destacado en la model card corresponde al Stage 1, paso 49.256, con 12.008B tokens procesados, distribuido en safetensors en BF16; existe ademas un GGUF antiguo de 8.03B tokens del mismo Stage 1. Su relevancia actual radica en que es un ejemplo de modelo pequeno (sub-1000M) entrenado desde cero con una innovacion arquitectonica concreta (residual de valores en la atencion) y publicado de forma abierta con checkpoints intermedios, lo que permite estudiar el efecto de esa modificacion en el entrenamiento de modelos de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ResFormer con Grouped-Query Attention (GQA) y residual de valores en la atencion (`attention.value_residual`) |
| Parametros totales | 968.973.331 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint destacado en safetensors); F16 en el GGUF de 8.03B tokens; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) y codigo fuente en 23 lenguajes/formatos declarados en las etiquetas |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint 12.008B) y GGUF (checkpoint 8.03B) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con Grouped-Query Attention y una extension propia llamada ResFormer, que introduce un residual de valores en la atencion: en las capas 1 a 19 se calcula una combinacion del vector de valores de la capa actual con el de la capa 0 mediante un escalar aprendido por capa, segun la formula `v_l <- lambda_l * v_l + (1 - lambda_l) * v_0`. Esta modificacion anade 19 tensores escalares FP32 (`blk.1..19.attn_v_residual.weight`) al grafo estandar de Qwen3, de modo que el GGUF contiene 241 tensores frente a los 222 esperados por `llama.cpp` y Ollama sin parchear. En el GGUF de 8.03B tokens, los valores de `lambda_l` van de `+1.0108` a `-2.0507`, con valores negativos en las capas 13 y 15 a 19 (hasta `-2.05` en las capas 17 y 18), lo que implica que omitir esos tensores produce salidas rotas.

El entrenamiento se realiza sobre `bigcode/starcoderdata` y se documenta como preentrenamiento en Stage 1, con hitos publicados a 9.032B, 10.841B, 11.038B, 11.352B y 12.008B tokens. No se dispone de informacion sobre el numero total de tokens planificado, la composicion exacta del dataset, el uso de RLHF o DPO, ni sobre tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo incluye codigo personalizado (`custom_code`), por lo que requiere `trust_remote_code=True` en Transformers.

## Capacidades

- Generacion de texto y completado de codigo fuente en modo base (sin ajuste por instrucciones ni formato de chat).
- Soporte declarado de 23 lenguajes y formatos: Python, C, C++, C#, JavaScript, TypeScript, Java, Go, Rust, Kotlin, PHP, Ruby, Lua, SQL, shell, PowerShell, HTML, CSS, Markdown, YAML y JSON.
- Rellenado de codigo a partir de un prefijo con separador de fichero (`<|file_sep|>`), tal como muestra el ejemplo de la model card con `math_utils.py`.
- Ejecucion en CPU, GPU (CUDA, ROCm, MPS) y modo hibrido GPU + CPU mediante la consola incluida (`console.py --device both`), con reparto de capas configurable (`--gpu-layers N`).
- Capacidad conversacional declarada en las etiquetas del Hub (`conversational`), aunque la model card indica explicitamente que no es un modelo de chat ni ajustado por instrucciones.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Autocompletado de codigo en el editor: el modelo puede recibir un prefijo con el nombre de fichero y el contexto de la funcion y generar la continuacion, como se muestra en el ejemplo con `def square(n: int) -> int:`. Es adecuado por su entrenamiento especifico sobre codigo y su tamano reducido, que permite inferencia en CPU.
- Rellenado de plantillas y boilerplate en varios lenguajes: al cubrir 23 lenguajes y formatos, puede generar esqueletos de clases, funciones y ficheros de configuracion (YAML, JSON) a partir de un contexto breve.
- Experimentacion en investigacion sobre arquitecturas: al publicar checkpoints intermedios de Stage 1 y una modificacion concreta (residual de valores en la atencion), sirve para reproducir y analizar el efecto de esa variante frente a un transformer Qwen3 estandar.
- Evaluacion de inferencia hibrida GPU + CPU: la consola incluida permite dividir las capas del trunk entre GPU y CPU con enrutamiento `v_first` completo, util para medir latencia y consumo en equipos con VRAM limitada.
- Generacion de codigo en entornos sin GPU: el ejemplo oficial se ejecuta en CPU con PyTorch en BF16, lo que permite integrarlo en portatiles o servidores sin acelerador para tareas de completado de baja frecuencia.
- Traduccion y conversion entre lenguajes de programacion en tareas acotadas: con un prompt que incluya el codigo fuente y el separador de fichero, puede generar equivalentes en otro lenguaje, aunque al ser un modelo base la calidad dependera del contexto proporcionado.
- Generacion de documentacion tecnica en Markdown a partir de fragmentos de codigo, aprovechando el soporte declarado de Markdown y su entrenamiento sobre repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 para los 968.973.331 parametros (unos 1,94 GB solo de pesos, mas overhead de activaciones y cache KV). El GGUF F16 de 8.03B tokens ocupa un tamano comparable en pesos, aunque el repo completo alcanza 33,1 GB por incluir multiples checkpoints.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el checkpoint de 1B en BF16; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, al tratarse de un modelo de menos de 1000M de parametros; el ejemplo oficial esta probado en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (soporta el checkpoint de 12.008B tokens); Sonder Inference o una build parcheada de `llama.cpp` para el GGUF de 8.03B tokens. Ollama, `llama.cpp` estandar y LM Studio fallan al cargar el GGUF con el error `done_getting_tensors: wrong number of tensors; expected 241, got 222` por los 19 tensores de residual de valores.
- Latencia y throughput estimados: no disponibles. La model card indica que el ejemplo esta probado offline con Python 3.12.10, PyTorch 2.14.1 y Transformers 5.24.1, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Orrery Zero 1B GQA | 968.973.331 | no disponible | MIT | safetensors, GGUF | Base de codigo, ResFormer con residual de valores, 23 lenguajes |
| Qwen3 (base estandar) | no disponible en la informacion | no disponible | no disponible | no disponible | El GGUF de Orrery declara `general.architecture = qwen3` y anade 19 tensores sobre los 222 estandar |
| Alternativas de 1B para codigo | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento, no ajustado por instrucciones ni para chat: no debe esperarse seguimiento de instrucciones ni formato conversacional fiable.
- Riesgo de alucinacion en la generacion de codigo: al no haber pasado por RLHF ni DPO, no hay garantia de correccion sintactica o semantica en las continuaciones.
- El GGUF publicado no carga en Ollama, `llama.cpp` estandar ni LM Studio: requiere Sonder Inference o una build parcheada de `llama.cpp` con el parche `0004-qwen3-value-residual.patch`. Omitir los 19 tensores de residual de valores invierte signos en la atencion de las capas superiores y produce salidas rotas.
- El checkpoint destacado (12.008B tokens) solo esta en safetensors; el GGUF disponible corresponde al checkpoint anterior de 8.03B tokens.
- Requiere `trust_remote_code=True`, lo que permite a Transformers ejecutar codigo personalizado del repositorio; la model card recomienda revisar los ficheros Python incluidos antes de ejecutarlo.
- Idioma: solo ingles y codigo; no se declara soporte de castellano ni de otros idiomas naturales.
- Longitud de contexto no documentada, lo que impide planificar tareas que requieran ventanas largas.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantias y sin datos de evaluacion de seguridad o sesgos.
- El repositorio ocupa 33,1 GB por acumular multiples checkpoints, aunque el modelo individual ronda los 2 GB en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krill156/orrery-zero-1b-gqa
- Checkpoint destacado (Stage 1, 12.008B tokens, paso 49.256): https://huggingface.co/krill156/orrery-zero-1b-gqa/tree/6a7f0b5e93ddd54d1a29ab8b39879f5463c58bcb/checkpoints/stage1-12b-step-49256
- Hito 9.032B tokens: https://huggingface.co/krill156/orrery-zero-1b-gqa/tree/16183577ee0e4ca59ebe027a1e467c55e7b98086/checkpoints/stage1-9b-step-38031
- Hito 10.841B tokens: https://huggingface.co/krill156/orrery-zero-1b-gqa/tree/40378dd24387c9d7b65a9d737af52766f769908f/checkpoints/stage1-10.84b-step-44931
- Hito 11.038B tokens: https://huggingface.co/krill156/orrery-zero-1b-gqa/tree/8b53850b10475de3bb08a225e1435cac67eb27dc/checkpoints/stage1-11.04b-step-45681
- Hito 11.352B tokens: https://huggingface.co/krill156/orrery-zero-1b-gqa/tree/259dcefcdd27aebcf689616c6e476f8af7fa1e3d/checkpoints/stage1-11.352b-step-46581
- README del GGUF: https://huggingface.co/krill156/orrery-zero-1b-gqa/blob/main/gguf/README.md
- Sonder Inference (integracion Orrery y residual de valores): https://github.com/Krilliac/Sonder-Inference/blob/main/docs/integration/orrery.md#value-residual-resformer
- Parche `0004-qwen3-value-residual.patch`: https://github.com/Krilliac/Sonder-Inference/blob/main/third_party/ggml-patches/0004-qwen3-value-residual.patch
- Documentacion de inferencia AMD Vulkan en Orrery-Coder: https://github.com/Krilliac/Orrery-Coder/blob/808692fc353189532f8f0699db439db45846c5f4/docs/AMD-VULKAN-INFERENCE.md
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/starcoderdata
