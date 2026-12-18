# loom-draft/unsloth-gemma-3-4b-it-loom

## Resumen

`loom-draft/unsloth-gemma-3-4b-it-loom` es un paquete de despliegue para AMD Loom, un runtime de inferencia orientado a GPUs AMD (en concreto la APU Ryzen AI Max+ 395, nombre en clave Strix Halo, arquitectura gfx1151). No es un modelo nuevo: empaqueta el checkpoint GGUF sin modificar `gemma-3-4b-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-3-4b-it-GGUF`, que a su vez es una cuantizacion del modelo Gemma 3 4B instruct de Google. El paquete contiene programas `.loom` generados con la herramienta `loom-port` y una tarjeta `model.json`.

El interes practico del repositorio esta en la infraestructura, no en los pesos: permite servir Gemma 3 4B cuantizado en Q4_K_XL sobre hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida. Es un artefacto en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

La relevancia es acotada: el repositorio tiene 49 descargas, 0 likes y un tamano de 0,0 GB, y las mediciones de rendimiento y las puertas de correccion frente a llama.cpp aun no se han vuelto a medir en Strix Halo. Es un paquete experimental para quien quiera evaluar el ecosistema Loom sobre AMD, no una alternativa de produccion a llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 3 4B instruct; el paquete no redefine la arquitectura) |
| Parametros totales | 4B (modelo base Gemma 3 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_XL (fichero `gemma-3-4b-it-UD-Q4_K_XL.gguf` de Unsloth) |
| Idiomas soportados | no disponible (la tarjeta del paquete no los lista) |
| Licencia | MIT (segun metadatos del repo y de la model card) |
| Formato de pesos | GGUF empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `unsloth/gemma-3-4b-it-GGUF` @ `5a3566e` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo. Su contenido son programas `.loom` generados por `loom-port` (commit `c78994a957`) a partir del GGUF `gemma-3-4b-it-UD-Q4_K_XL.gguf` de Unsloth, junto con el tokenizer (`tokenizer.json`), la configuracion (`llm_config.json`), el manifiesto `model.json` con hashes sha256 de los ficheros fuente y un `REPORT.md` con la metodologia de medida. El generador se ejecuto sin un LLM en el bucle, segun la model card.

No hay informacion en la documentacion proporcionada sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se detallan innovaciones tecnicas del paquete mas alla del propio runtime Loom: la tarjeta indica que la decodificacion especulativa, el razonamiento o thinking, el tool calling y la entrada de audio no son aplicables en este paquete, y que la entrada de imagen no esta soportada por Loom aunque el modelo Gemma 3 subyacente si la tenga. El muestreo aparece como "no determinado".

## Capacidades

- Generacion de texto conversacional en formato chat, servida mediante una API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Generacion de hasta 4.096 tokens de salida por peticion.
- Tool calling: no aplicable en este paquete.
- Razonamiento o thinking mode: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo Gemma 3 subyacente la admite.
- Entrada y salida de audio: no aplicable.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Evaluacion del runtime Loom sobre AMD Strix Halo: el paquete permite levantar un servidor compatible con OpenAI en una APU Ryzen AI Max+ 395 y medir latencia, throughput y correccion frente a llama.cpp en el mismo GGUF. Es el proposito principal de un artefacto en estado draft.
- Pruebas de integracion de API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (por ejemplo, un SDK de OpenAI) al endpoint local y validar el flujo de peticiones y respuestas sin cambiar codigo de aplicacion.
- Resumen y analisis de documentos largos en local: con 40.960 tokens de contexto se pueden procesar informes, contratos o articulos extensos en una maquina de escritorio con GPU AMD, sin enviar datos a la nube.
- Asistente conversacional de uso personal o interno: el modelo base Gemma 3 4B instruct esta pensado para chat; con 4.096 tokens de salida se cubren respuestas largas en un entorno de un solo usuario.
- Generacion de texto y borradores en entornos con hardware AMD: para equipos que ya trabajan con ROCm y quieren un stack alternativo a llama.cpp, el paquete ofrece un camino de despliegue reproducible con ficheros versionados y hashes verificados por `loom-fetch`.
- Banco de pruebas para desarrollo de kernels y puertas de correccion: el repositorio incluye definiciones de gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) utiles para quien contribuya al runtime, aunque en esta publicacion figuran como "not yet re-measured".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base tiene 4B parametros en cuantizacion Q4_K_XL, pero el paquete no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card. No se documenta soporte para otras GPU AMD ni NVIDIA.
- Cabe en GPU de consumo: no disponible; el unico hardware mencionado es la APU Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como cliente (`lemonade pull loom-draft/unsloth-gemma-3-4b-it-loom`). La tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Opciones de ejecucion recomendadas en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-4b-it-loom` | 4B (Gemma 3 4B) | 40.960 tokens | Paquete Loom (`.loom`) sobre GGUF Q4_K_XL | MIT | Draft runtime; solo Strix Halo documentado; sin mediciones |
| `unsloth/gemma-3-4b-it-GGUF` | 4B (Gemma 3 4B) | No disponible en la informacion | GGUF (Q4_K_XL y otras) | No disponible en la informacion | Modelo fuente del paquete; ejecutable con llama.cpp |
| Gemma 3 4B instruct (Google) | 4B | No disponible en la informacion | Safetensors / GGUF | No disponible en la informacion | Modelo original; admite vision, que Loom no soporta |

La comparativa se limita a estos tres porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No hay cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Estado draft: la tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto de `loom-port` con Bazel.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) figuran como "not yet re-measured"; no hay pruebas registradas de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor multi-usuario.
- Sin tool calling, sin thinking mode, sin decodificacion especulativa y sin entrada de imagen; el modelo Gemma 3 subyacente si admite vision, pero Loom no.
- Muestreo no determinado: la tarjeta marca el soporte de parametros de muestreo como "?" y la puerta `sampling` no se ha medido.
- Hardware restringido: solo se documenta AMD Strix Halo (gfx1151); no hay informacion sobre otras GPU.
- Idiomas: no disponibles en la informacion del paquete; no se puede confirmar el soporte multilingue del modelo base a partir de esta ficha.
- Sesgos y alucinacion: no hay informacion especifica en la documentacion proporcionada; al tratarse de un modelo de 4B en cuantizacion Q4, cabe esperar el comportamiento habitual de modelos de ese tamano, pero no hay datos que lo respalden aqui.
- Licencia MIT declarada en el repo y en la model card; conviene verificar las condiciones del modelo base Gemma 3 de Google antes de uso comercial, ya que la informacion proporcionada no detalla la licencia del modelo original.
- Repositorio con 49 descargas y 0 likes: ecosistema muy reducido, sin soporte comunitario documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-3-4b-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
