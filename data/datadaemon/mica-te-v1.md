# dataDaemon/mica-te-v1

## Resumen

`mica-te-v1` es un modelo publicado por el usuario dataDaemon en Hugging Face el 28 de diciembre de 2026 y actualizado el 30 de diciembre del mismo año. Segun la informacion disponible en la model card, se trata de un upcycling del modelo base `Qwen/Qwen3.5-0.8B-Base` hacia una arquitectura MoE (mixture of experts) con una configuracion `1+15` y `top_k=2`, en estado congelado ("frozen"). La model card menciona ademas una "layer-19 full-attn tap", es decir, una lectura de las activaciones de atencion completa en la capa 19.

El repositorio ocupa 7,1 GB e incluye una slab de 1826,616 MiB con 1424 tensores y un hash SHA-256 registrado, junto con un hash de referencia para la capa 19 ("golden_layer19_sha256"), lo que sugiere un flujo de trabajo orientado a reproducibilidad y verificacion de integridad de pesos. No hay informacion sobre el pipeline, los idiomas soportados, la licencia, la longitud de contexto ni datos de entrenamiento o benchmarks.

Su relevancia actual es limitada pero tecnica: se trata de un experimento de upcycling MoE sobre un modelo base pequeno de la familia Qwen3.5, con artefactos de verificacion criptografica, y con cero descargas y cero likes en el momento de la consulta. Para evaluar su uso en produccion es imprescindible consultar el repositorio y contactar con el autor, ya que la model card es muy escueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivado de `Qwen/Qwen3.5-0.8B-Base`, configuracion `1+15` expertos, `top_k=2`, "layer-19 full-attn tap" |
| Parametros totales | no disponible (el modelo base tiene 0,8B, pero el upcycling MoE no detalla el total) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible explicitamente; el repo contiene una slab de 1826,616 MiB con 1424 tensores (formato de slab propio, no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica que `mica-te-v1` es un upcycling de `Qwen/Qwen3.5-0.8B-Base` a una arquitectura MoE con disposicion `1+15` (un experto compartido mas 15 expertos enrutados, segun la notacion habitual) y `top_k=2` (se activan dos expertos por token). Se menciona una "layer-19 full-attn tap", que apunta a una conexion o lectura de las activaciones de atencion completa en la capa 19. El modelo se describe como "frozen", por lo que no se indica un proceso de entrenamiento posterior ni de ajuste fino.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Los unicos datos tecnicos verificables son los artefactos de integridad incluidos en la model card: `slab_size_mib` = 1826,616, `tensor_count` = 1424, `slab_sha256` = `d4122da0c04de7bc0fc73f3d306f65e6681b7f434c00373fae6a3a9bb252fe7b` y `golden_layer19_sha256` = `d1eadeecbe97c180f771dc82b1c7bdcaf47f6ae3f0f11cc882876383294cf409`.

## Capacidades

- Generacion de texto: no confirmada explicitamente; se infiere del modelo base Qwen3.5-0.8B-Base, pero la model card no describe capacidades.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Verificacion de integridad de pesos: la model card publica hashes SHA-256 de la slab y de la capa 19, lo que permite validar la reproducibilidad de la carga de pesos.

## Casos de uso

- Experimentacion academica con upcycling MoE: el modelo permite estudiar como se comporta un upcycling `1+15` con `top_k=2` sobre un transformer pequeno de 0,8B, comparando frente al modelo base Qwen3.5-0.8B-Base en tareas de generacion de texto.
- Investigacion en verificacion de integridad de artefactos: los hashes publicados (`slab_sha256`, `golden_layer19_sha256`) permiten disenar pipelines de CI que comprueben que los pesos descargados coinciden con los del autor antes de ejecutar inferencia.
- Estudio de "layer taps" y activaciones internas: la mencion de una "layer-19 full-attn tap" lo hace util para analizar representaciones internas de la atencion completa en la capa 19 en modelos de la familia Qwen3.5.
- Prototipado de enrutadores MoE: con 15 expertos enrutados y `top_k=2`, sirve para probar politicas de enrutamiento, balanceo de carga de expertos o tecnicas de pruning sobre expertos en un entorno de bajo coste.
- Base para estudios de destilacion: al tratarse de un modelo congelado de 0,8B, puede actuar como profesor o alumno en experimentos de destilacion con modelos mas grandes de la misma familia.
- Evaluacion de robustez y sesgos en modelos pequenos: permite medir el impacto del upcycling en tasas de alucinacion y sesgos frente al modelo base, siempre que se disponga de un conjunto de evaluacion propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, el repo ocupa 7,1 GB y la slab mide 1826,616 MiB, por lo que la carga completa de los pesos requeriria al menos esos ~1,8 GB en memoria, mas el estado de inferencia (KV cache y activaciones), sin que el autor detalle cuantizaciones ni precision.
- GPU recomendadas: no disponible. Por tamano de slab, cabe previsiblemente en GPUs consumer con 4 GB o mas de VRAM, pero no hay confirmacion en la model card.
- Cabe en consumer GPU: probablemente si (slab de ~1,8 GB), pero no confirmado.
- Opciones de despliegue: no disponible. El formato de slab propio no es directamente compatible con cargadores estandar como vLLM, llama.cpp, Ollama o TGI salvo que el autor publique scripts de conversion, que no aparecen en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dataDaemon/mica-te-v1 | no disponible (base 0,8B, MoE `1+15`, `top_k=2`) | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (modelo base citado) |
| dataDaemon/mica-te-v1 (comparacion con variantes MoE de ~1-3B activos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia verificable es el modelo base `Qwen/Qwen3.5-0.8B-Base`.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia en la model card ni en los metadatos de Hugging Face, lo que impide confirmar si el uso comercial esta permitido.
- Ausencia de informacion sobre entrenamiento: no se detallan datasets, tokens, ni procesos de alineacion (RLHF, DPO), por lo que no se pueden evaluar sesgos de forma rigurosa.
- Riesgo de alucinacion: no cuantificado; al ser un upcycling MoE de un modelo de 0,8B, es esperable una tasa de alucinacion no trivial, pero no hay datos publicados.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue.
- Contexto no declarado: se desconoce la longitud maxima de contexto soportada.
- Formato de pesos propietario (slab): requiere scripts del autor para cargar en frameworks estandar; no se ha publicado informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Artefacto experimental: 0 descargas y 0 likes en el momento de la consulta, y model card de dos lineas; el modelo parece un experimento de investigacion mas que un artefacto listo para produccion.
- La etiqueta `region:us` no aporta informacion sobre restricciones de uso.
- No se han publicado benchmarks que permitan comparar calidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dataDaemon/mica-te-v1
- Modelo base citado: no se proporciona enlace en la informacion disponible; referencia textual `Qwen/Qwen3.5-0.8B-Base`.
- Paper, blog, demo o repositorio adicionales: no disponible.
