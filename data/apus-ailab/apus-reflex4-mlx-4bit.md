# apus-ailab/APUS-Reflex4-MLX-4bit

## Resumen

APUS Reflex4 MLX 4-bit es la edicion cuantizada oficial para Apple Silicon del modelo APUS Reflex4-10M, un modelo multimodal de tipo Sparse MoE con backbone declarado como `35B-A3B` (35.000 millones de parametros totales y 3.000 millones activos) desarrollado por apus-ailab. La cuantizacion se aplica unicamente al backbone de lenguaje mediante cuantizacion afin MLX de 4 bits con `group_size=64`, mientras que las proyecciones de decision de capa superior, la cabeza de decision Transformer de 64M, el bucle latente de seis ranuras, el codificador de vision y los selectores APUS-2KV se mantienen en precision completa dentro de un paquete offline autocontenido de 33,22 GB.

El modelo resuelve dos tareas diferenciadas: generacion conversacional multimodal texto-imagen y toma de decisiones con puntuacion de opciones candidatas. Su caracteristica tecnica mas distintiva es el modo T1, que evalua opciones candidatas en una sola pasada sin generar tokens de cadena de pensamiento, frente a los modos T2 y T3, que revisitan la evidencia a traves de seis ranuras latentes locales a la peticion. Esta combinacion de decision de bajo coste y contexto multimodal lo hace relevante para agentes que deben seleccionar acciones sobre capturas de pantalla o secuencias de fotogramas sin incurrir en el coste de latencia de una generacion autoregresiva larga.

La ficha se centra en la edicion MLX 4-bit; el modelo base BF16 (aproximadamente 115 GB) y una edicion GGUF Q4_K_M (37,46 GB) se distribuyen como repositorios hermanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Sparse MoE (`35B-A3B`) con bucle latente de seis ranuras y cabeza de decision Transformer de 64M |
| Parametros totales | 35B (declarado por el autor como `35B-A3B`); el recuento del repositorio no esta verificado |
| Parametros activos | 3B (declarado en el identificador `35B-A3B`) |
| Longitud de contexto | No disponible. El runner limita la generacion a 4095 `--max-tokens` y 4096 tokens totales; el modo `memory` admite `--max-tokens` de 1 a 256 |
| Tipos de cuantizacion | MLX 4-bit afin (`group_size=64`) en el backbone de lenguaje; capas APUS y codificador de vision en precision completa |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (33 shards `model-00001..00033-of-00033.safetensors` mas `runtime/apus.safetensors` y `readout.safetensors`); existe edicion GGUF `Q4_K_M` en repositorio separado |

## Arquitectura y entrenamiento

El backbone de lenguaje sigue una arquitectura Transformer MoE dispersa. Sobre el se anaden componentes propietarios de la familia APUS: proyecciones de decision en las capas superiores, una cabeza de decision Transformer de 64M de parametros, un bucle latente de seis ranuras y selectores denominados APUS-2KV, ademas de un codificador de vision para entrada multimodal. Estos componentes no se cuantizan y se sirven en precision completa, lo que explica que el paquete ocupe 33,22 GB pese a la cuantizacion de 4 bits del backbone (que aporta unos 29,1 GiB en 2.271 tensores).

El mecanismo de inferencia se organiza en profundidades: T1 (`--depth 1`) puntua opciones candidatas en una sola pasada con cero tokens de cadena de pensamiento, mientras que T2 y T3 (`--depth 2` o `3`) revisitan la evidencia a traves de las seis ranuras latentes, que son locales a la peticion. La model card no aporta datos sobre volumen de tokens de entrenamiento, composicion del dataset ni sobre si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagen: acepta una captura de pantalla o seis fotogramas de video ordenados, en tareas de generacion y de decision.
- Toma de decisiones por puntuacion de opciones candidatas, con tres niveles de profundidad (T1, T2, T3).
- Modo T1 sin tokens de cadena de pensamiento, orientado a decisiones de latencia minima.
- Razonamiento multi-paso mediante el bucle latente de seis ranuras en modos T2 y T3.
- Memoria de largo alcance experimental (APUS-HASA y FlashKV) para preguntas sobre documentos extensos, con la pregunta colocada al final del fichero.
- Inferencia completamente offline una vez desplegado el entorno.
- No se documenta soporte de tool calling, function calling ni modo de vision para audio.

## Casos de uso

- Seleccion de acciones en agentes de interfaz grafica: dado un conjunto de acciones candidatas y una captura de pantalla, el modo `decide --depth 1` puntua las opciones en una sola pasada sin generar texto intermedio, lo que reduce la latencia en bucles de interaccion donde cada paso debe ser rapido.
- Revision de flujos de video cortos: el runner acepta seis fotogramas ordenados (`clip-01..06.png`), de modo que se puede evaluar una secuencia concreta como evidencia para una decision puntuada en lugar de un resumen textual del clip.
- Enrutado de decisiones en pipelines de produccion: con el bucle latente de seis ranuras en `--depth 2` o `3`, el modelo puede reconsiderar la evidencia antes de emitir una puntuacion, algo util cuando el coste de un error de clasificacion es alto.
- Asistente local en Mac para desarrolladores: el paquete se ejecuta en Apple Silicon con 48 GB o mas de memoria unificada y funciona sin red tras el `setup`, lo que encaja en entornos con requisitos de privacidad o sin conectividad.
- Preguntas y respuestas sobre documentos largos (experimental): el subcomando `memory` aplica APUS-HASA y FlashKV con hasta 256 tokens de respuesta y puede usar un directorio de disco como memoria auxiliar.
- Generacion multimodal de texto: el subcomando `generate` admite texto plano o texto acompanado de uno o varios fotogramas, con un limite de 4096 tokens totales, adecuado para descripciones cortas o respuestas de formato controlado.
- Verificacion de integridad en distribucion: el paquete incluye `SHA256SUMS` para los 82 ficheros rastreados y un comando `doctor` que comprueba el trazado de tensores entre el runtime y los 33 shards, util en entornos donde se audita la procedencia de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de evaluacion del modelo base BF16 (`APUS-Reflex4-10M`), que no se ha incluido en la informacion proporcionada.

## Requisitos de hardware

- Almacenamiento: 33,22 GB de pesos (30,93 GiB en 82 ficheros rastreados; el listado de estructura del paquete menciona 84 ficheros).
- Memoria: 48 GB o mas de memoria unificada en Mac con Apple Silicon (arm64), segun la insignia y la tabla de la model card.
- Aceleradores recomendados: exclusivamente Apple Silicon; la edicion BF16 del modelo base se orienta a una GPU NVIDIA de 96 GB o mas de VRAM.
- Compatibilidad con GPU de consumo: no hay soporte para GPU NVIDIA o AMD en esta edicion; el requisito es memoria unificada de 48 GB, lo que excluye las configuraciones de Mac de gama base.
- Opciones de despliegue: entorno Python 3.12 aislado creado por `quickstart.sh setup` (por defecto en `~/.cache/apus-reflex4/portable-mlx`, sobreescribible con `APUS_ENV_HOME`), con `hf` CLI para la descarga. Para Linux o macOS con `llama.cpp` existe la edicion hermana GGUF `Q4_K_M` de 37,46 GB con `mmproj` en F16.
- Latencia y throughput: no disponibles. El diseno T1 elimina la generacion de tokens de cadena de pensamiento, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Plataforma | Contexto | Licencia |
|---|---|---|---|---|
| APUS-Reflex4-MLX-4bit (esta ficha) | MLX 4-bit `g64`, 33,22 GB | Apple Silicon, 48 GB+ | No disponible | Apache 2.0 |
| APUS-Reflex4-10M | BF16 safetensors, ~115 GB | GPU NVIDIA de 96 GB+ | No disponible | Apache 2.0 |
| APUS-Reflex4-GGUF-Q4_K_M | GGUF `Q4_K_M` + `F16` mmproj, 37,46 GB | Linux y macOS con `llama.cpp` | No disponible | Apache 2.0 |

Las tres ediciones proceden del mismo modelo base y se diferencian unicamente en formato, tamano, plataforma y conjunto de capacidades habilitado: la edicion BF16 es la de produccion y dispone de benchmarks publicados; la GGUF esta orientada a `llama.cpp` y a ejecucion portable con mmap; la MLX es la unica con el runner offline autocontenido y con los subcomandos `check`, `decide` y `memory` documentados. No se han proporcionado datos sobre modelos de terceros comparables en la misma categoria.

## Limitaciones y advertencias

- Cobertura idiomatica limitada a ingles y chino; no se declara soporte de castellano.
- Ventana de generacion restringida: `--max-tokens` admite de 1 a 4095 y el total de tokens no puede superar 4096, lo que condiciona el uso en conversaciones largas.
- El modo de memoria para documentos largos esta marcado como experimental y limita la respuesta a 256 tokens, con la pregunta obligatoriamente al final del fichero.
- La cuantizacion de 4 bits solo afecta al backbone de lenguaje, por lo que la calidad de la parte cuantizada no equivale a la de la edicion BF16; no se publican evaluaciones comparativas de la degradacion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM a partir de el.
- Dependencia de plataforma: no hay ruta de ejecucion para GPU NVIDIA en esta edicion; el requisito de 48 GB de memoria unificada limita los equipos compatibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y de aviso de cambios del fichero `LICENSE` del repositorio.
- El `setup` requiere acceso a red una unica vez para crear el entorno virtual; conviene inspeccionar `quickstart.sh` antes de ejecutarlo.
- No se documentan evaluaciones de sesgos ni de tasas de alucinacion para esta edicion.
- Existe un riesgo de confusion de nombre con entidades homonimas ajenas al proyecto (el genero de aves Apus y la constelacion Apus), sin relacion con este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit
- Modelo base BF16: https://huggingface.co/apus-ailab/APUS-Reflex4-10M
- Edicion GGUF Q4_K_M: https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M
- README en chino: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/README_zh.md
- Licencia: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/LICENSE
- Sumas de verificacion: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/SHA256SUMS
- Ejemplo de decision textual: https://huggingface.co/apus-ailab/APUS-Reflex4-MLX-4bit/blob/main/examples/smoke.jsonl
- Imagen de portada: https://huggingface.co/apus-ailab/APUS-Reflex4-10M/resolve/main/docs/assets/cover.png
