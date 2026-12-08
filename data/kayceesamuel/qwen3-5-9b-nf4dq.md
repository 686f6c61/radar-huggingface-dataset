# kayceesamuel/Qwen3.5-9B-NF4DQ

## Resumen

Qwen3.5-9B-NF4DQ es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B (8.953.803.264 parametros) realizada por el usuario kayceesamuel, con el identificador de autor `runciu`. Emplea NF4DQ, un nuevo tipo de bloque ggml (tipo 100) que almacena 1024 pesos en 532 bytes, es decir, 4,1562 bits por peso: indices NF4 de 4 bits sobre un codebook int8, un indice de escala de 4 bits por cada sub-bloque de 32 pesos y un super-escala fp16 por bloque. El resultado es un archivo de 4,35 GiB, un 17,7 % mas pequeno que Q4_K_M con solo un 2,6 % mas de perplejidad.

La relevancia de esta ficha no esta tanto en el modelo base como en el formato: NF4DQ ocupa practicamente lo mismo que Q3_K_M (4,346 GiB frente a 4,342 GiB) pero obtiene una perplejidad un 9,5 % mejor (8,4181 frente a 9,2978 en wikitext-2 a contexto 512). Es, por tanto, una alternativa pensada para escenarios donde Q4_K_M no cabe en memoria. Incluye la torre de vision como archivo separado (`mmproj-Qwen3.5-9B-F16.gguf`, 879 MiB), por lo que el pipeline declarado es image-text-to-text.

La advertencia principal es de compatibilidad: el archivo no carga en llama.cpp upstream, Ollama ni LM Studio. Requiere la app CIU o compilar la rama `nf4dq-rebase` del fork de llama.cpp del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; pesos en formato GGUF con bloques NF4DQ) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (los ejemplos usan `-c 8192` y `-c 4096`) |
| Tipos de cuantizacion | NF4DQ (ggml type 100, 4,1562 bits/peso); torre de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-NF4DQ.gguf` + `mmproj-Qwen3.5-9B-F16.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.5-9B ni sobre sus datos de entrenamiento, numero de tokens, composicion del dataset o etapas de alineacion (RLHF/DPO). La model card de esta cuantizacion no los detalla y solo declara la relacion `base_model_relation: quantized` respecto a Qwen/Qwen3.5-9B.

La innovacion tecnica documentada es exclusivamente el formato de cuantizacion. NF4DQ aplica niveles de peso NF4 y anade una segunda etapa de cuantizacion que almacena la escala de cada sub-bloque de 32 pesos como un indice de 4 bits en un codebook fijo, en lugar de un valor fp16. Esa segunda etapa es la que permite bajar de los 4,50 bits por peso de Q4_K. El autor indica que las notas de diseno, los datos de ajuste de cada constante y los enfoques medidos y descartados estan en el documento de diseno del fork (`docs/nf4dq-design.md`). La cuantizacion se realizo sobre los mismos pesos fuente que las referencias Q4_K_M y Q3_K_M, con el mismo binario y el mismo fichero de test.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de vision activada mediante `--mmproj`.
- Inferencia local con API compatible con OpenAI a traves de CIU en `127.0.0.1:8674`.
- Ejecucion en CUDA y Metal; no hay backend Vulkan.
- Salida identica token a token entre CPU y Metal a temperatura 0.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en GPU de 16 GB: el modelo completo (4,35 GiB) mas contexto cabe en una T4 de 16 GB, segun el propio ejemplo de Colab del autor, lo que permite servir el modelo en GPUs de gama media de cloud sin cuantizaciones de menor calidad.
- Sustitucion de Q3_K_M en entornos con memoria muy ajustada: al ocupar el mismo tamano con un 9,5 % menos de perplejidad, es la opcion natural cuando Q4_K_M no entra en VRAM o RAM unificada.
- Asistente local de escritorio en Apple Silicon: CIU detecta la memoria disponible, descarga el motor adecuado y sirve el modelo; util para equipos Mac con memoria unificada limitada.
- Procesamiento de documentos con imagenes: al incluir torre de vision, permite extraer y describir contenido de capturas, diagramas o formularios junto con texto, con un coste de almacenamiento de 879 MiB adicionales.
- Prototipado con herramientas existentes: la API compatible con OpenAI en `127.0.0.1:8674` permite apuntar clientes y frameworks ya existentes sin cambiar codigo.
- Evaluacion de formatos de cuantizacion: sirve como referencia practica para medir el compromiso tamano/perplejidad de NF4DQ frente a los tipos K-quant estandar en un mismo modelo y binario.
- Inferencia en CPU como fallback: en un M1 de 8 GB sin Metal se obtienen 0,81 t/s de prefill y 0,72 t/s de decode, suficiente para pruebas funcionales o generacion por lotes no interactiva.

## Benchmarks y rendimiento

Perplejidad en wikitext-2, contexto 512, A100-80GB, fichero de test completo, mismos pesos fuente y mismo binario:

| Build | Tamano | PPL @512 |
|---|---|---|
| Q4_K_M | 5,280 GiB | 8,2055 |
| NF4DQ | 4,346 GiB | 8,4181 |
| Q3_K_M | 4,342 GiB | 9,2978 |

Throughput con `llama-bench` (prefill de 512 tokens, decode de 128 tokens):

| Maquina | Prefill | Decode |
|---|---|---|
| A40, CUDA | 1724 t/s | 116,5 t/s |
| Apple M1 8GB, Metal | 13,19 t/s | 10,28 t/s |
| Apple M1 8GB, solo CPU | 0,81 t/s | 0,72 t/s |

El autor advierte que las cifras de perplejidad no son comparables entre modelos con tokenizadores distintos; solo la comparacion interna de la tabla es valida. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,35 GiB para los pesos en NF4DQ; 879 MiB adicionales si se activa vision; el resto depende del contexto solicitado.
- GPU recomendadas: A40 y A100-80GB son las plataformas de medida del autor; T4 de 16 GB validada en el ejemplo de Colab (arquitectura CUDA 75).
- Consumer GPU: cabe en GPUs de 8 GB o mas, incluida una RTX 3060/4060 de 8 GB con contexto moderado; en Apple Silicon, un M1 de 8 GB lo ejecuta por Metal.
- Opciones de despliegue: CIU (macOS Apple Silicon y Windows 10/11 x64) o compilacion manual del fork `nf4dq-rebase` de llama.cpp con `llama-server` / `llama-completion`. No funciona en llama.cpp upstream, Ollama ni LM Studio. Sin backend Vulkan.
- Ajuste importante: `llama-server` usa 4 slots de secuencia por defecto y `-c` es por slot, por lo que hay que pasar `-np 1` para no cuadruplicar la cache de contexto.
- Latencia y throughput: ver tabla de benchmarks (116,5 t/s de decode en A40; 10,28 t/s en M1 con Metal).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | PPL @512 (wikitext-2) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-NF4DQ | 8.953.803.264 | 4,346 GiB | 8,4181 | no disponible | Apache 2.0 | requiere CIU o fork de llama.cpp |
| Qwen3.5-9B Q4_K_M | 8.953.803.264 | 5,280 GiB | 8,2055 | no disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio |
| Qwen3.5-9B Q3_K_M | 8.953.803.264 | 4,342 GiB | 9,2978 | no disponible | Apache 2.0 | llama.cpp, Ollama, LM Studio |

La comparacion se limita a las tres builds del mismo modelo base publicadas por el autor, ya que no se aportan datos de modelos alternativos de tamano similar.

## Limitaciones y advertencias

- Incompatibilidad de formato: NF4DQ es ggml type 100 y no lo reconoce ningun motor upstream. Sin CIU o el fork `nf4dq-rebase`, el archivo no se abre.
- Plataformas no soportadas por CIU: Intel Mac y Linux no estan soportados todavia; solo macOS Apple Silicon y Windows 10/11 de 64 bits.
- Los binarios de CIU no estan firmados digitalmente, lo que exige un paso adicional en el primer arranque (documentado en `FIRST-RUN.txt`).
- Perplejidad superior a Q4_K_M (8,4181 frente a 8,2055): hay una perdida de calidad medible respecto a la cuantizacion de 4 bits estandar.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache 2.0, compatible con uso comercial, igual que el modelo base; el autor senala que la cuantizacion no crea una obra nueva.
- Las cifras de perplejidad no son comparables con las de otros modelos por diferencias de tokenizador.
- El rendimiento en CPU pura es muy bajo (menos de 1 t/s), no apto para uso interactivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kayceesamuel/Qwen3.5-9B-NF4DQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Fork de llama.cpp (rama `nf4dq-rebase`): https://github.com/runciu/llama.cpp
- Documento de diseno de NF4DQ: https://github.com/runciu/llama.cpp/blob/nf4dq-rebase/docs/nf4dq-design.md
- App CIU (repositorio e issues): https://github.com/runciu/ciu
- Descarga CIU macOS Apple Silicon: https://github.com/runciu/ciu/releases/latest/download/ciu-macos-arm64.zip
- Descarga CIU Windows x64: https://github.com/runciu/ciu/releases/latest/download/ciu-windows-x64.zip
- Contacto del autor: hello@runciu.com
