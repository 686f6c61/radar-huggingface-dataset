# ahpah/ClaudeQuant-Inkling-2-Mini-Uncensored-GGUF

## Resumen

ClaudeQuant-Inkling-2-Mini-Uncensored-GGUF es una cuantizacion mixta en formato GGUF del modelo Inkling-2-Mini en su variante sin censura, publicada por el usuario ahpah. El modelo original lo desarrolla Thinking Machines Lab y la edicion uncensored corre a cargo de AtomicChat; esta ficha se centra en el artefacto GGUF derivado, pensado para ejecutarse integramente en una GPU de 12 GB de VRAM con una ventana de contexto de 32.000 tokens. Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.400 millones de parametros totales y 3.400 millones activos por token, segun declara el autor en la model card.

El objetivo del artefacto es doble: por un lado, comprimir el modelo hasta 3,25 bits por peso (10,6 GB) mediante una receta de cuantizacion por tensor con imatrix de Unsloth, de modo que quepa en tarjetas consumer de gama media-alta; por otro, anadir un adaptador LoRA opcional orientado a programacion agentica. Es relevante para desarrolladores que quieran desplegar localmente un modelo MoE de razonamiento y codigo sin infraestructura de datacenter, aceptando las contrapartidas de una cuantizacion agresiva y la ausencia de mediciones de perplejidad o KLD frente al original.

Conviene subrayar que la model card no ofrece datos de benchmarks, idiomas soportados ni composicion del dataset de entrenamiento; toda la informacion disponible es la relativa al proceso de cuantizacion, los ficheros y las mediciones de rendimiento en una RTX 5070.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (loop architecture) en capas 6-17; 26.4B totales, 3.4B activos |
| Parametros totales | 26.400 millones (segun model card); el campo safetensors del repo indica 13.369.344, dato no coherente con la model card |
| Parametros activos | 3.400 millones |
| Longitud de contexto | 32.768 tokens (configuracion medida y recomendada) |
| Tipos de cuantizacion | Mixta por tensor: IQ2_XS, IQ2_XXS, IQ4_NL, Q5_K, Q6_K, Q8_0 y F32; media de 3,25 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye adaptador LoRA en GGUF F16 y fichero de receta `.tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y una innovacion estructural denominada loop architecture: las capas 6 a 17 se ejecutan tres veces por token, de modo que el coste computacional de esas capas se multiplica por tres y sus errores de cuantizacion tambien. Los parametros totales ascienden a 26.400 millones, de los cuales 3.400 millones se activan por token, lo que situa el coste de inferencia en el orden de un modelo denso de unos 3-4B con una huella de memoria mucho mayor. La cuantizacion respeta esa asimetria: los expertos `ffn_gate_up_exps` del nucleo bucleado (capas 6-17 y bordes 0 y 23) usan IQ2_XS, mientras que los expertos de las capas exteriores restantes usan IQ2_XXS. Las capas `ffn_down_exps` emplean IQ4_NL porque sus filas miden 1.152 elementos y no admiten tipos de bloque de 256 (K-quants, IQ2/IQ3). La atencion q/gate va en Q5_K, k/v/output/rel/sink y la capa de salida en Q6_K, y el router, las puertas del bucle y las normas en F32 por su sensibilidad a la precision. El embedding de tokens se mantiene en Q8_0 y reside en RAM del sistema.

El proceso de cuantizacion parte del Q8_0 de AtomicChat y emplea la imatrix de Unsloth (`imatrix_unsloth.gguf_file`, 8.238 x 512 tokens) mediante `llama-quantize --tensor-type-file`. El adaptador opcional de codigo es un LoRA de RL para programacion agentica procedente de harness-hub/Inkling-2-Mini-pi-adapted-preview; su model card reporta la misma precision que la base con entre un 27 y un 39 % menos de llamadas a herramientas, aunque fue entrenado sobre el modelo base original y aqui se aplica sobre la edicion uncensored. No se dispone de informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento: el autor indica que el modelo razona incluso con `reasoning effort` en `none`, por lo que recomienda presupuestar unos 2.000 tokens de salida como maximo.
- Generacion de codigo: el adaptador LoRA opcional esta orientado a programacion agentica y reduce el numero de llamadas a herramientas entre un 27 y un 39 % manteniendo la precision, segun la model card del adaptador.
- Uso agentico y multi-step: el adaptador esta disenado para flujos de agente con herramientas; la prueba de humo de codificacion (fusion de intervalos) genero codigo que paso sus casos de prueba.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; el adaptador de harness-hub sugiere soporte de uso de herramientas, pero no se documenta la interfaz concreta.
- Multilingue: no disponible; la model card no declara idiomas.
- Modalidad: solo texto, sin proyector de vision.
- Variante sin censura: responde a peticiones que el modelo original rechaza, segun el autor.
- Inferencia local: compatible con llama.cpp desde la build b12600 (necesaria por la arquitectura de bucle de Inkling 2).

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con el adaptador LoRA cargado mediante `--lora`, el modelo puede resolver tareas de edicion de codigo y fusion de intervalos verificadas por tests, ejecutandose en una unica GPU de 12 GB con 32k de contexto.
- Agente de codificacion con herramientas: la reduccion de llamadas a herramientas del 27-39 % del adaptador lo hace adecuado para pipelines de agente donde cada llamada tiene coste de latencia; se integraria en un orquestador que exponga funciones de lectura y escritura de ficheros.
- Procesamiento de documentos largos: los 32.768 tokens de contexto permiten resumir o extraer informacion de contratos, informes o expedientes de decenas de paginas en una sola pasada, sin trocear el texto.
- Generacion de codigo en CI/CD: el modelo puede actuar como revisor automatico de parches o generador de tests en un runner con GPU, ya que el binario llama-server expone una API compatible con OpenAI y el consumo medido es de 11,1-11,5 GB de VRAM incluyendo el escritorio.
- Experimentacion en investigacion sobre alineacion y censura: la variante uncensored permite estudiar comportamientos de rechazo y sesgo comparando respuestas con el modelo base, util para auditorias de seguridad.
- Prototipado de chatbots de dominio especifico sin conexion: al ejecutarse integramente en local, es apto para entornos con requisitos de privacidad donde no se pueden enviar datos a APIs externas.
- Educacion y demostraciones de arquitecturas MoE: el fichero de receta `.tensors` y la mezcla de tipos de cuantizacion sirven como material didactico para entender el impacto de la precision por tensor en modelos con capas bucleadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se midieron KLD ni perplejidad frente al original porque la referencia Q8_0 no cabia en la maquina de compilacion. Los unicos datos medidos son de velocidad y memoria:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion | 63-84 tok/s | RTX 5070 12 GB, llama.cpp b12858 / Unsloth Studio b12776, contexto 32k, KV cache Q8_0, 1 slot |
| VRAM en uso | 11,1-11,5 GB (incluye escritorio) | mismo entorno |
| Decodificacion con ajustes por defecto de Studio | ~30 tok/s | mismo entorno, con expertos parcialmente en CPU |
| Prueba de humo de codificacion | codigo que pasa sus casos de prueba | fusion de intervalos |

## Requisitos de hardware

- VRAM estimada: unos 9,6 GiB del modelo en GPU, con el embedding de tokens en RAM del sistema; en la practica 11,1-11,5 GB de VRAM totales con contexto de 32k y KV cache Q8_0 en una sola ranura.
- GPU objetivo: tarjetas de 12 GB como la RTX 5070 medida por el autor; tambien deberia caber en RTX 3060 12 GB, RTX 4070 y RTX 4070 Ti, aunque no hay mediciones publicadas para estas.
- GPU de datacenter: A100, H100 y L40S pueden ejecutarlo con holgura y permitirian contextos mayores o mas ranuras paralelas, pero no hay datos de throughput en estas tarjetas.
- Cabe en GPU consumer: si, en modelos de 12 GB o mas con los ajustes indicados; con menos VRAM parte de los expertos se descargan a CPU y la velocidad cae a unos 30 tok/s.
- Despliegue: llama.cpp (build b12600 o superior, obligatoria por la arquitectura de bucle) mediante `llama-server` o `llama-cli`; Unsloth Studio con Parallel Slots 1, KV cache q8_0, contexto 32768 y argumentos extra `-ub 256 --fit-target 256`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de ejecucion recomendados: `-ngl 99 -c 32768 -ub 256 -fa on -ctk q8_0 -ctv q8_0 -np 1 --fit off --jinja`.
- Latencia y throughput: 63-84 tok/s de decodificacion en RTX 5070 con los ajustes del autor; sin datos de prefill ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClaudeQuant-Inkling-2-Mini-Uncensored | 26,4B (MoE) | 3,4B | 32k medido | Apache-2.0 | GGUF en HF, 521 descargas |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26,4B (MoE) | 3,4B | no disponible | Apache-2.0 (heredada) | GGUF Q8_0 en HF |
| thinkingmachines/Inkling-2-Mini | 26,4B (MoE) | 3,4B | no disponible | Apache-2.0 | pesos originales en HF |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | 26,4B (MoE) | 3,4B | no disponible | no disponible | adaptador LoRA en HF |

Las tres alternativas comparten la misma arquitectura base; la diferencia practica es el nivel de cuantizacion y el ajuste. No se dispone de datos de rendimiento comparado entre ellas, por lo que no es posible establecer una jerarquia de calidad.

## Limitaciones y advertencias

- Variante sin censura: el modelo responde a peticiones que el original rechaza; el autor declara explicitamente que la responsabilidad de uso recae en el usuario. Requiere politicas de moderacion externas en cualquier despliegue publico.
- Sin medicion de degradacion: no se publicaron KLD ni perplejidad frente al Q8_0 original; la cuantizacion a 3,25 bpw con IQ2_XS e IQ2_XXS en los expertos puede degradar tareas sensibles a la precision y no hay cifras que lo cuantifiquen.
- Desajuste de parametros: el campo safetensors del repo indica 13.369.344 parametros, incoherente con los 26,4B de la model card; conviene verificar el conteo real antes de dimensionar infraestructura.
- Idiomas: no se declaran idiomas soportados; el rendimiento fuera del ingles es desconocido.
- Contexto: 32k es la configuracion medida, no necesariamente el maximo arquitectonico; contextos mayores no estan validados en este artefacto.
- Adaptador sobre base distinta: el LoRA de codigo se entreno sobre el modelo base original y aqui se aplica sobre la edicion uncensored, por lo que su comportamiento puede diferir del reportado.
- Requiere llama.cpp reciente: builds anteriores a b12600 no soportan la arquitectura de bucle de Inkling 2 y fallaran al cargar el modelo.
- Presupuesto de tokens: el modelo razona incluso con esfuerzo `none`, por lo que hay que reservar unos 2.000 tokens de salida; presupuestos menores truncan la respuesta.
- Sin vision: no incluye proyector multimodal.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion y las implicaciones del contenido sin censura deben evaluarse legalmente por caso de uso.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos generativos, agravado por la falta de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahpah/ClaudeQuant-Inkling-2-Mini-Uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de codigo (original): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- Adaptador de codigo (GGUF): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview-GGUF
