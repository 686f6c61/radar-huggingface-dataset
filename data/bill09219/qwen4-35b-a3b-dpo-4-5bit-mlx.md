# Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX

## Resumen

Qwen4-35B-A3B-DPO-4.5bit-MLX es una cuantizacion de 4,5 bits del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario Bill09219 en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token (de ahi el sufijo A3B), orientado a tareas de codigo, agentes y razonamiento de varios pasos, con capacidad de entrada image-text-to-text.

El valor diferencial de esta version es el pipeline de cuantizacion y post-entrenamiento aplicado sobre el modelo base: cuantizacion GPTQ con Cholesky de granularidad g64, escalas nativas en BF16 (876/876, sin escalas F16), y un ajuste posterior con DPO mas RFT anti-sobrepensamiento orientado a programacion agentica multi-turno. El autor reporta un rendimiento en LiveCodeBench v6 de 108/175 (61,71 %), frente al 46,29 % de la cuantizacion MLX-4bit de LMStudio y el 49,71 % del UD-Q4_K_XL de Unsloth.

La relevancia actual es practica: el modelo esta empaquetado para Apple Silicon con la libreria MLX, con un backbone de 23,50 GB y un total en disco de 35,02 GB si se incluye la tabla de embeddings por capa (ple4) transmitida desde SSD. Esto lo hace utilizable en Mac de 32 GB y 48 GB o mas, y segun el autor permite mantener contexto de 1M en un Mac de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, multimodal image-text-to-text; nombre de arquitectura en tags: qwen4_moe |
| Parametros totales | 35.000 millones (35B); backbone multimodal de 23,50 GB en este formato |
| Parametros activos | ~3.000 millones (A3B segun la denominacion del modelo base) |
| Longitud de contexto | Hasta 1M en Mac de 48 GB (segun el autor); no se detalla el valor nativo del modelo base |
| Tipos de cuantizacion | 4,5 bits (pure g64 Cholesky-GPTQ, escalas nativas BF16); la suite del autor incluye tambien 3,5 bits, 2,6 bits y 5,2 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), con tabla ple4 de 4 bits streamed desde SSD |

Otros datos del repositorio: tamano de 35,0 GB, 169 descargas, 1 like, creado el 2026-12-27, libreria mlx, pipeline image-text-to-text.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion de esta version emplea GPTQ con factorizacion de Cholesky y grupo g64: 18 capas MoE a 5 bits y 22 capas MoE a 4 bits, con lm_head, QSA y embeddings a 6 bits y la parte de vision en BF16. Todas las escalas son BF16 nativas (876/876), sin perdida por conversion a F16.

Sobre el modelo base se ha aplicado un post-entrenamiento con DPO (Direct Preference Optimization) mas RFT anti-sobrepensamiento, segun el autor orientado a programacion agentica multi-turno. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el volumen de pares de preferencia. La tabla de embeddings por capa (ple4, 11,52 GB en disco, 10,73 GiB, 4 bits g64) se transmite desde SSD con una cache en RAM de 32 a 199 MB, lo que reduce el consumo de memoria unificada en el momento de la inferencia. Tambien se menciona como modelo draft recomendado incoai/Qwen4-35B-A3B-DFlash2, para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Programacion y generacion de codigo, con enfasis en tareas agenticas multi-turno (el autor reporta 108/175 en LiveCodeBench v6 y 92,04 % en un benchmark DeepSWE propio de 4 repositorios).
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de contexto largo, hasta 1M tokens en Mac de 48 GB segun el autor.
- Orientado a tool calling y function calling en entornos de agentes como Cline o Claude Code, segun la model card.
- Modo de esfuerzo de razonamiento (el autor reporta resultados con «effort=high»).
- Modo de thinking: la model card referencia etiquetas think en el contexto del post-entrenamiento anti-sobrepensamiento, que busca reducir su uso excesivo.
- Idiomas: no disponible.

## Casos de uso

- Programacion asistida en editor: usar el modelo como backend de Cline o Claude Code en un Mac para autocompletar y refactorizar codigo con llamadas a herramientas, aprovechando el contexto largo para mantener varios archivos en memoria.
- Agentes de codigo multi-turno en CI/CD: ejecutar tareas de reparacion de tests o migraciones sobre repositorios SSE, con el modelo interpretando la salida de comandos como observaciones.
- Analisis de issues y pull requests: procesar el hilo completo de una issue junto con el diff asociado y generar una revisión o un plan de cambios.
- Prototipado local sin GPU NVIDIA: desplegar un modelo de 35B en un Mac de 32 o 48 GB con MLX, evitando costes de API o la dependencia de hardware CUDA.
- Documentacion tecnica a partir de capturas: gracias a la entrada imagen-texto, extraer diagramas o capturas de error y convertirlos en descripciones o pasos de reproduccion.
- Procesado de repositorios grandes: usar el contexto de hasta 1M tokens para resumir o buscar informacion cruzada en conjuntos de archivos amplios.
- Evaluacion y fine-tuning de investigadores: servir como punto de partida para experimentos de DPO o de cuantizacion, dado que el modelo base y el pipeline estan documentados y la licencia es Apache-2.0.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y son mediciones propias del repositorio, no de un tercero independiente.

| Metrica | MLX-4bit (LMStudio) | GGUF UD-Q4_K_XL (Unsloth) | QAT-5.2bit (V1, Bill09219) | DPO-4.5bit (este repo) |
|---|---|---|---|---|
| LiveCodeBench v6 (175 tareas) | 81/175 (46,29 %) | 87/175 (49,71 %) | 96/175 (54,86 %) | 108/175 (61,71 %) |
| LCB Easy (43 tareas) | 41/43 (95,35 %) | 39/43 (90,70 %) | 41/43 (95,35 %) | 41/43 (95,35 %) |
| LCB Medium (52 tareas) | 28/52 (53,85 %) | 30/52 (57,69 %) | 36/52 (69,23 %) | 40/52 (76,92 %) |
| LCB Hard (80 tareas) | 12/80 (15,00 %) | 18/80 (22,50 %) | 19/80 (23,75 %) | 27/80 (33,75 %) |
| DeepSWE 4-Repo | no disponible | no disponible | no disponible | 92,04 % parcial (97,70 % Micro F2P) |
| Hard30 (T=0) | no disponible | no disponible | 30/30 (100 %) | 30/30 (100 %) |

El autor tambien reporta 100/100 en una prueba de estrés del modelo sin herramientas a T=0,7 y T=1,0, y una velocidad media de decodificacion de 144,1 tok/s en un Mac M5 Pro (172,7 tok/s en tool calling en caliente, 167,4 tok/s en 4 vias). No se proporcionan resultados de MMLU, GSM8K ni HumanEval en la informacion disponible.

## Requisitos de hardware

- Backbone multimodal: 23,50 GB de memoria unificada; con la tabla ple4 en disco, 35,02 GB totales, aunque solo una cache de 32 a 199 MB de esa tabla se carga en RAM.
- Mac de 32 GB y 48 GB o mas: tier objetivo declarado por el autor para esta version.
- Mac de 24 GB: el autor recomienda en su lugar la variante QAT-3,5bit (17,24 GB en disco, 28,76 GB totales).
- Mac de 16 GB y 8 GB: recomienda la variante QAT-2,6bit (13,56 GB en disco, 25,08 GB totales).
- GPU NVIDIA o AMD: no hay soporte nativo en este formato; el repositorio MLX requiere Apple Silicon.
- Opciones de despliegue: libreria MLX (mlx-lm), y segun la model card integraciones con Cline, Claude Code y un entorno propio denominado «DeepSeek Harness». No se menciona soporte vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Rendimiento: ~144 tok/s de media y 167–173 tok/s con herramientas en un Mac M5 Pro con 307 GB/s de ancho de banda, segun el autor. Latencia de primer token: no disponible.
- Decodificacion especulativa: se recomienda usar incoai/Qwen4-35B-A3B-DFlash2 como draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPO-4.5bit-MLX (este repo) | 35B totales / ~3B activos | hasta 1M en 48 GB | DPO + RFT post-entrenamiento, GPTQ g64 | Apache-2.0 | Hugging Face, formato MLX |
| Qwen4-35B-A3B-QAT-3.5bit-MLX | 35B / ~3B activos | no disponible | 17,24 GB, sirve en Mac de 24 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-QAT-2.6bit-MLX | 35B / ~3B activos | no disponible | 13,56 GB, sirve en Mac de 16 GB | Apache-2.0 | Hugging Face, MLX |
| lmstudio-community/Qwen4-35B-A3B-MLX-4bit | 35B / ~3B activos | no disponible | cuantizacion plana 4-bit | no disponible en esta informacion | Hugging Face, MLX |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / ~3B activos | no disponible | compatible con llama.cpp | no disponible en esta informacion | Hugging Face, GGUF |

No se dispone de datos sobre modelos comparables de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declaraciones del propio autor del repositorio, con un harness propio («DeepSWE», «Hard30») no auditado de forma independiente.
- La cuantizacion a 4,5 bits puede degradar el rendimiento en tareas fuera de codigo; no se han publicado metricas de razonamiento general ni multilingues para este formato.
- El formato MLX es exclusivo de Apple Silicon; no se puede usar directamente en hardware NVIDIA.
- La tabla ple4 streamed desde SSD introduce dependencia de la velocidad del disco y puede aumentar la latencia en arranque o en cambios de contexto.
- El repositorio tiene 169 descargas y 1 like en el momento de la consulta, por lo que no existe una validacion amplia de la comunidad.
- El contexto de 1M declarado solo aplica en configuraciones de 48 GB; su comportamiento real en contextos largos no esta verificado en la informacion disponible.
- No se especifican los idiomas soportados ni los sesgos conocidos.
- El post-entrenamiento DPO puede haber introducido sesgos hacia estilos de respuesta concretos o hacia el uso de herramientas; no hay datos independientes.
- Licencia Apache-2.0 permite uso comercial con las condiciones habituales (incluir el aviso de licencia y el fichero de cambios), pero la procedencia del modelo base Qwen debe respetarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bill09219/Qwen4-35B-A3B-DPO-4.5bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Apple Silicon Suite: https://huggingface.co/collections/Bill09219/qwen4-35b-a3b-apple-silicon-precision-suite-6b310aed16faac3c93c276db
- Repositorio GitHub del toolkit: https://github.com/heerte869-droid/qwen4-mlx-qat
- Variante QAT 3,5 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-3.5bit-MLX
- Variante QAT 2,6 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-2.6bit-MLX
- Variante QAT 5,2 bits: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX
- Cuantizacion MLX-4bit de LMStudio: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-MLX-4bit
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo draft para decodificacion especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
