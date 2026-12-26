# mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rc

## Resumen

Qwen3-VL-2B-Instruct-Batch16-aries-rc es una compilación cuantizada y empaquetada del modelo multimodal Qwen3-VL-2B-Instruct de Qwen, preparada por Mobilint para ejecutarse sobre su acelerador NPU ARIES en la variante `aries-rc`. El repositorio no redistribuye pesos en formato estándar de PyTorch, sino artefactos propietarios MXQ para el codificador visual (`encoder.mxq`) y el decodificador de texto (`decoder.mxq`), junto con los ficheros de configuración, tokenizador y un módulo de integración (`proxy_qwen3_vl.py`) para usarlo desde Transformers y vLLM mediante las librerías `transformers-mblt`, `vllm-mblt` y `mblt-npu-python`.

El modelo base resuelve tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) con un tamaño de 2B parámetros, adecuado para despliegues de visión-lenguaje en el borde o en entornos con aceleración NPU. Esta variante concreta está optimizada para servido en lote: el decodificador admite hasta 16 peticiones simultáneas y una longitud máxima de caché de 4.096 tokens por petición, con longitudes máximas de secuencia de 1.024 tokens y un esquema de inferencia `global8` (8 bits en pesos, 8 o 16 bits en activaciones según la proyección).

Es relevante ahora porque muestra el patrón de despliegue de modelos abiertos Qwen3-VL sobre aceleradores dedicados: en lugar de depender exclusivamente de GPUs, el modelo se compila a un formato de hardware específico con requisitos de runtime muy tasados (`aries-rc`), lo que condiciona tanto el hardware como el software de inferencia. El repositorio es privado y requiere acceso autenticado, y la licencia Apache 2.0 se hereda del modelo upstream sin conceder derechos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal visión-lenguaje (codificador visual + decodificador de texto transformer) compilado para NPU Mobilint ARIES con esquema de inferencia `global8` |
| Parametros totales | 313.524.224 (según metadatos de pesos en el Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de caché por petición); longitud máxima de secuencia 1.024 tokens; `maxCoreDataLength` 256 |
| Tipos de cuantizacion | Cuantización a 8 bits en pesos y 8/16 bits en activaciones (esquema `global8`); 52 capas con activaciones en 16 bits en el codificador visual; sin sobrescritura de bits por capa en el decodificador |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo upstream, sin derechos adicionales) |
| Formato de pesos | `model.safetensors` (1,25 GB) y artefactos MXQ propietarios: `decoder.mxq` (1,75 GB) y `encoder.mxq` (416,9 MB); tamaño total del repo 5,6 GB |

## Arquitectura y entrenamiento

El modelo es una compilación del checkpoint upstream `Qwen/Qwen3-VL-2B-Instruct@e2378df056d88153dc44616229fa371fcb87e236`, de Qwen. Estructuralmente consta de dos componentes: un codificador visual y un decodificador de texto con arquitectura transformer, ambos compilados con el esquema de inferencia `global8` para el dispositivo `aries-rc` y distribuidos como ficheros MXQ. El decodificador se compiló con `--no-prefill-decode-split`, emplea un tamaño de chunk de prefill de 256 tokens (modo `auto`), un lote de ejecución de 16 peticiones y un `maxCacheLength` de 4.096 tokens. El modo de núcleo (`core_mode`) debe permanecer en `auto`, porque distintas secciones del build `global8` usan instrucciones Global8 y Single.

La cuantización aplicada degrada los pesos de todas las proyecciones principales a 8 bits y fija activaciones de 8 bits en query, key, value, head y router, y de 16 bits en output, ffn.up, ffn.gate y ffn.down (el gate queda sin bits de activación). En el codificador visual se aplican además 52 sobrescrituras por capa con activaciones en 16 bits, entre ellas varias fusiones de normalización y el `model_deepstack_merger_list`. No se dispone en la información proporcionada de datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO del modelo base; la model card del repositorio de Mobilint no los documenta y esta ficha no inventa cifras.

## Capacidades

- Generación de texto a partir de imágenes y texto (pipeline `image-text-to-text`), con dosificación de contexto visual y textual en una única secuencia.
- Conversación multiturno con plantilla de chat incluida (`chat_template.json`), adecuada para diálogos de varios turnos dentro de la ventana de contexto.
- Procesamiento de vídeo, según los artefactos incluidos (`video_preprocessor_config.json`), con prefiltros propios del modelo base.
- Servido en lote: hasta 16 peticiones concurrentes en el decodificador, con prefill por chunks de 256 tokens.
- Integración con el ecosistema de inferencia habitual: compatible con Transformers (`AutoModelForImageTextToText`, `AutoProcessor`) y con vLLM mediante `vllm-mblt`.
- Capacidades concretas del upstream Qwen3-VL-2B-Instruct (razonamiento, código, matemáticas, agentes y tool calling) no vienen documentadas en la información disponible; solo se confirma la modalidad imagen-texto-a-texto.
- Idiomas: no disponible.

## Casos de uso

- Atención visual en el borde con NPU: despliegue de un asistente imagen-texto en hardware Mobilint ARIES, aprovechando que el modelo está compilado para `aries-rc` y no requiere GPU de propósito general; adecuado cuando el coste energético y la integración con el acelerador son prioritarios.
- Descripción y etiquetado automático de imágenes en lote: el decodificador admite batches de hasta 16 peticiones y 4.096 tokens de caché, lo que permite procesar lotes de imágenes y generar pies de foto o etiquetas en paralelo desde un solo proceso vLLM.
- Asistente conversacional sobre documentos visuales: usa la plantilla de chat y la ventana de 4.096 tokens para mantener contexto de múltiples turnos en consultas sobre capturas, gráficos o fotografías.
- Extracción estructurada de información de imágenes: preguntas dirigidas sobre recibos, formularios o paneles para devolver campos en texto o JSON, con la salida restringida al formato que se solicite al modelo.
- Análisis de vídeo de corta duración: gracias a `video_preprocessor_config.json`, el modelo puede manejar fotogramas muestreados de vídeo dentro de la longitud máxima de secuencia y responder preguntas sobre eventos del clip.
- Integración en pipelines de agentes o backoffice: al servirse con vLLM y exponerse por HTTP, puede conectarse a flujos de trabajo internos que enrutan imágenes con preguntas a un servicio compartido con varios usuarios concurrentes (hasta 16 secuencias por instancia).
- Evaluación y prototipado de modelos VL en entornos sin GPU CUDA: sirve como banco de pruebas de modelos Qwen3-VL sobre NPU para validar latencias y políticas de batching antes de mover cargas a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: dispositivo NPU `aries-rc` de Mobilint; el build está compilado para los clústeres `["0:0", "0:1"]` tanto en el decodificador como en el codificador visual. No se indica compatibilidad con GPU convencionales.
- VRAM/ memoria: no disponible. El tamaño del repositorio es de 5,6 GB, pero la información no detalla huella de memoria en el NPU.
- Versiones de runtime que documenta el autor: `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`, `mblt-npu-python==0.2.0`, con una versión de qb Runtime compatible con `aries-rc`.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y vLLM (`vllm serve` con `--max-num-seqs 16 --max-model-len 4096 --model-loader-extra-config '{"dev_no":0}'`). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Límites de configuración relevante: no debe fijarse `max_batch_size` en `--model-loader-extra-config` para evitar replicar el codificador visual y agotar la memoria del NPU; hay que cerrar el proceso de Transformers antes de arrancar el servidor vLLM si se comparte dispositivo.
- Latencia y throughput: no disponibles.
- Advertencia de runtime: con PyTorch 2.13.0 (build CPU) y vLLM 0.32.0, `torch.accelerator.empty_cache()` puede lanzar una excepción al apagar el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rc | 313.524.224 (pesos en metadatos Hub) | 4.096 tokens de caché; secuencia máxima 1.024 | apache-2.0 | NPU Mobilint ARIES (`aries-rc`) | Repo privado, requiere acceso autenticado |
| Qwen/Qwen3-VL-2B-Instruct (upstream) | 2B (aproximado, modelo base) | no disponible en la información proporcionada | apache-2.0 | GPU convencionales y otros aceleradores | Público en Hugging Face |
| Otras variantes de Mobilint para Qwen3-VL (no documentadas en la información) | no disponible | no disponible | no disponible | NPU Mobilint | no disponible |

La única comparativa directamente sustentada por los datos es frente al modelo upstream, del que esta versión es una cuantización/compilación con lote de 16 secuencias y límite de contexto fijado en 4.096 tokens de caché; no se dispone de resultados de rendimiento comparativos.

## Limitaciones y advertencias

- Repositorio privado: el acceso requiere una cuenta de Hugging Face con permisos; el modelo no es descargable anónimamente.
- Dependencia estricta de hardware y runtime: solo funciona en NPU Mobilint ARIES con la variante `aries-rc` y las versiones especificadas de `transformers-mblt`, `vllm-mblt` y `mblt-npu-python`; no se documenta ejecución en GPU ni en CPU.
- `trust_remote_code=True` es obligatorio por el módulo `proxy_qwen3_vl.py`; el autor recomienda revisarlo antes de habilitarlo, ya que se ejecuta código no auditado.
- La cuantización a 8 bits en pesos y activaciones puede degradar la precisión frente al modelo upstream; no se publican métricas que cuantifiquen esa pérdida.
- Contexto efectivo limitado: 4.096 tokens de caché y 1.024 tokens de longitud máxima de secuencia, lo que restringe documentos visuales extensos y conversaciones muy largas.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinación en la información proporcionada; al tratarse de un modelo de visión-lenguaje, debe validarse la fidelidad de las descripciones antes de uso crítico.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe en esta variante.
- Licencia Apache 2.0 heredada del upstream, sin derechos adicionales; incluye las obligaciones habituales de atribución y aviso de licencia.
- Caveats operativos: no puede fijarse `max_batch_size` en la carga para no duplicar el codificador visual; con PyTorch 2.13.0 (CPU) y vLLM 0.32.0 puede aparecer una excepción en el apagado del servidor; si se cambia `text_config.core_mode` fuera de `auto` se rompe el build `global8`.
- Advertencia de empaquetado: los pesos se distribuyen como MXQ más un `model.safetensors` parcial; no es un checkpoint estándar reutilizable en otras herramientas sin la capa de integración de Mobilint.
- Madurez del artefacto: la etiqueta de versión es `aries-rc` (release candidate) y el repositorio es reciente, con 4 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rc
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Checkpoint de referencia upstream: `Qwen/Qwen3-VL-2B-Instruct@e2378df056d88153dc44616229fa371fcb87e236`
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paquetes PyPI mencionados: `transformers-mblt==0.8.0`, `vllm-mblt==0.11.0`, `mblt-npu-python==0.2.0` (sin URL directa en la información disponible)
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
