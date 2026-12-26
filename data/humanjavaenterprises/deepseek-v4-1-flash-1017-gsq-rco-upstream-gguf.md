# HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017 es un modelo de lenguaje base de tipo Mixture of Experts (MoE) desarrollado por DeepSeek, con aproximadamente 748.500 millones de parametros. Esta ficha corresponde a un reempaquetado comunitario publicado por HumanjavaEnterprises que adapta la cuantizacion GSQ-RCO IQ2_XXS de ISTA-DASLab al formato nativo `deepseek41` que entiende llama.cpp upstream, de modo que pueda ejecutarse sin motores alternativos ni forks.

El problema que resuelve es practico: el cuantizado original de ISTA solo funcionaba con el motor Strata y con un fichero Engram separado de 103 GB que llama.cpp no sabia cargar. Este repositorio ofrece exactamente los mismos pesos (sin recuantizar, tensor por tensor identicos a los de ISTA) redistribuidos en cuatro ficheros GGUF, donde la tabla Engram se lee de forma perezosa desde disco. El resultado son unos 138 GB residentes en memoria, una cifra comparable a las cuantizaciones IQ1_M de Unsloth, pero con un metodo de cuantizacion distinto.

Su relevancia actual es que permite desplegar un modelo de 748B en una sola GPU de 96 GB de VRAM combinada con RAM del sistema: segun las mediciones del autor, se alcanzan 66-72 tok/s de decodificacion, y con decodificacion especulativa DSpark la generacion de codigo sube a 80-102 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados); puede ejecutarse con repartote de capas y cache de expertos |
| Parametros totales | 748.494.628.464 (~748B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (los ejemplos de uso emplean `-c 16384` y `-c 32768`) |
| Tipos de cuantizacion | IQ2_XXS (GSQ-RCO, de ISTA-DASLab) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en 4 ficheros (repartidos) para llama.cpp upstream |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts de gran escala (748B parametros totales), aunque la disponibilidad de datos sobre el numero de expertos activos y la proporcion de activacion es limitada en la informacion publicada. El repack incluye una tabla Engram (embeddings de contexto/memoria) de 110,6 GB en un unico tensor `per_layer_token_embd`, que llama.cpp upstream lee de forma perezosa desde disco en lugar de cargarla en VRAM o RAM.

El proposito de este repositorio es de compatibilidad, no de entrenamiento. La cuantizacion GSQ-RCO IQ2_XXS la realizo ISTA-DASLab; HumanjavaEnterprises tan solo reorganizo los tensores al esquema `deepseek41` de llama.cpp sin recuantizar ningun tensor. Los benchmarks de calidad son los de ISTA (remitidos a su model card), y el repack publica ademas una evaluacion de control con el drafter DSpark activado (GSM8K 243/250 vs 242, MMLU 418/500 vs 415, sin diferencias estadisticamente significativas). No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO.

El repositorio incluye un hermano "abliterated" (OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated) recuantizado desde BF16 con el mapa de tipos de ISTA y una imatrix propia cubriendo los 15.360 expertos, aunque el foco de esta ficha es el repack upstream del cuantizado original.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas: el autor reporta GSM8K 242/250 y MMLU 415/500 en sus evaluaciones de control.
- Generacion de codigo: el rendimiento con decodificacion especulativa se mide especificamente con cargas de codigo (hasta ~175 tok/s en configuraciones optimizadas).
- Modo de razonamiento configurable: la plantilla de chat acepta `{"enable_thinking": false}`, lo que implica soporte de un modo "thinking" (etiquetas think) desactivable.
- Despliegue como servidor compatible con endpoints OpenAI mediante `llama-server`.
- Capacidades de tool calling y agentes: no disponible (no se documentan en la informacion proporcionada).
- Capacidades multilingues: no disponible.

## Casos de uso

- **Autocompletado y generacion de codigo en produccion:** con el drafter DSpark activado sobre una GPU de 96 GB se miden 80-102 tok/s en tareas de codigo (hasta ~175 tok/s con `--spec-draft-n-max 4` en dos GPU), suficiente para asistentes de codigo interactivos integrados en IDE o pipelines de CI/CD.
- **Asistentes conversacionales de larga duracion:** el ejemplo de referencia arranca con contexto de 32.768 tokens (`-c 32768`), lo que permite conversaciones multi-turno sobre documentos extensos siempre que se disponga de RAM adecuada.
- **Despliegue on-premise con hardware hibrido:** el diseno `-ot '_exps=CPU' --moe-cache-mib 80000` permite servir el modelo con una sola GPU de 96 GB y ~130 GB de RAM libre, una alternativa realista en entornos donde no hay cluster GPU.
- **Evaluacion e investigacion de cuantizaciones extremas:** el repositorio publica los SHA-256 y herramientas de conversion, lo que permite reproducir y auditar cuantizaciones IQ2_XXS sobre modelos MoE de 748B para estudiar la degradacion de calidad.
- **Procesamiento offline con tablas de memoria grandes:** la lectura perezosa de la tabla Engram (110,6 GB) permite usar el modelo en maquinas cuyo cuello de botella es la RAM y cuyo disco SSD actua como almacen de respaldo.
- **Prototipado de agentes con razonamiento controlado:** poder desactivar el modo thinking (`enable_thinking: false`) permite alternar entre respuestas rapidas y cadenas de razonamiento segun la carga, ajustando latencia frente a profundidad de analisis.
- **Servicio local compatible con OpenAI:** `llama-server` expone una API compatible con endpoints, lo que facilita sustituir llamadas a modelos en la nube por inferencia local sin cambiar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks exhaustivos del modelo base en la informacion proporcionada. Los datos de evaluacion disponibles corresponden de forma directa a la ejecucion del repack (y a su hermano abliterated), medidos por el autor:

| Metrica | Valor | Notas |
|---|---|---|
| GSM8K | 242/250 | Sin drafter; 243/250 con DSpark (diferencia no significativa) |
| MMLU | 415/500 | Sin drafter; 418/500 con DSpark (diferencia no significativa) |
| Refusals | 19/20 | Sobre el modelo base; el hermano abliterated: 7/20 |
| Decode tok/s (1x96 GB GPU + RAM, expertos en CPU) | 66-72 | `--moe-cache-mib 80000`, llama.cpp 2026-11-03 |
| Decode tok/s (codigo, con DSpark, 1 GPU) | 80-102 | Aceptacion de drafts ~78-84% |
| Decode tok/s (prosa, con DSpark, 1 GPU) | 68-74 | Drafting de 3 tokens fue mas lento que 2 |
| Decode tok/s (2x96 GB, code) | ~163 (hasta 175 con n-max 4) | Prosa ~100 con drafter; ~86 sin drafter |
| Prompt processing | 2,5-3,2x mas rapido con `-ub 2048` | ~0,5 GB extra de VRAM |

Nota: la decodificacion especulativa a temperatura 0 no es bit-identica a la decodificacion plana (issue #31472 de llama.cpp), por lo que las evaluaciones formales deben ejecutarse sin drafter.

## Requisitos de hardware

- **VRAM minima practica:** una GPU de 96 GB (por ejemplo, H100 80 GB no alcanza: el autor habla explicitamente de tarjetas de 96 GB) con una cache de expertos de hasta 80 GB; el resto de expertos reside en RAM del sistema.
- **RAM del sistema:** aproximadamente 130 GB libres en la configuracion de una GPU; el fichero Engram (110,6 GB) se lee desde SSD de forma perezosa.
- **Disco:** 248,8 GB para los cuatro ficheros GGUF.
- **Configuracion sin cache de expertos:** funciona con ~18 tok/s en GPU mas pequena; el reparto por capas rinde ~32-38 tok/s.
- **Dos GPU de 96 GB:** todos los expertos caben en VRAM (unos 75 + 73 GiB), sin `-ot` ni cache de expertos y con casi nula RAM de sistema; ~163 tok/s en codigo con DSpark.
- **GPU consumer:** no cabe en tarjetas consumer (24 GB o inferiores) con este cuantizado IQ2_XXS; la information disponible no reporta resultados en RTX 4090.
- **Motores de despliegue:** llama.cpp upstream de 2026-11-03 o posterior (recomendado `ca8daad1`, con `--moe-cache-mib` y el arreglo de cache de prompts #30944). `de5122d8` ejecuta pero es mas lento. No se documenta soporte de vLLM, TGI ni Ollama.
- **Hilos:** empezar con tantos hilos como nucleos fisicos (los hyperthreads empeoran el decode, limitado por ancho de banda de memoria), aunque conviene medir en cada maquina.
- **Latencia/throughput:** decodificacion 66-102 tok/s con una GPU segun carga y drafter; 86-175 tok/s con dos GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 GSQ-RCO upstream (este) | ~748B totales | no disponible | GSM8K 242/250, MMLU 415/500; 66-102 tok/s en 1 GPU | MIT | GGUF IQ2_XXS |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | ~748B totales | no disponible | Mismos pesos; requiere Strata + fichero Engram de 103 GB aparte | no disponible (MIT segun tags) | GGUF en formato Strata |
| Unsloth UD-IQ1_M | ~748B totales | no disponible | Misma clase de memoria (~140 GB residentes); metodo de cuantizacion IQ1_M | MIT | GGUF |
| OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated | ~748B totales | no disponible | GSM8K 97,2%, MMLU 83,6%; refusals 7/20 | MIT | BF16/GGUF (propio) |

La diferencia clave frente a ISTA es la compatibilidad con llama.cpp upstream (sin Strata ni motor de terceros). Frente a Unsloth, el consumo residente es equivalente pero el metodo de cuantizacion es distinto (IQ2_XXS GSQ-RCO). Frente al hermano abliterated, este repack conserva el comportamiento original del modelo y su metrica de refusals.

## Limitaciones y advertencias

- **Cuantaizacion muy agresiva (IQ2_XXS):** los benchmarks reportados (GSM8K ~96,8%, MMLU ~83%) son inferiores a los de modelos sin cuantizar; conviene validar la calidad en el dominio de aplicacion antes de uso en produccion.
- **Requisitos de memoria altos:** 248 GB de disco, ~130 GB de RAM y una GPU de 96 GB para la configuracion recomendada; en hardware inferior el rendimiento cae a ~18 tok/s o menos.
- **Compatibilidad fragil:** requiere llama.cpp upstream de 2026-11-03 o posterior; versiones anteriores rinden peor y algunas no cargan `--moe-cache-mib`.
- **Decodificacion especulativa no determinista:** con DSpark a temperatura 0 la salida no es bit-identica a la decodificacion plana; desactivarla en evaluaciones.
- **Riesgo de alucinacion:** no se documenta en la informacion disponible; como modelo de lenguage de 748B sin garantias adicionales, debe asumirse riesgo estandar.
- **Idiomas:** no se especifica la cobertura linguistica; no asumir buen soporte de espanol sin mtesting.
- **Sesgos:** no se documentan auditas de sesgo del modelo base ni de esta cuantizacion.
- **Parametros activos y contexto:** no se publican; no asumir ventana extendida sin comprobacion en el configuracion de llama.cpp.
- **Mediciones con hardware concreto:** los tok/s reportados (96 GB hackeada, 2x96 GB, configuraciones de hilos) son del autor y no transferibles sin ajuste.
- **Issues conocidos:** la cache de prompts requeria el fix #30944; asegurarse de usar una build que lo incluya.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizado original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Hermano abliterated: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Repack del abliterated: https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Drafter DSpark (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Herramienta de conversion y documentacion: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Evaluaciones del repack: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/EVALS.md
- Receta de construccion: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Issue de cache de prompts: https://github.com/ggml-org/llama.cpp/issues/30944
- Issue de decodificacion especulativa: https://github.com/ggml-org/llama.cpp/issues/31472
