# cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE

## Resumen

Este repositorio publica un paquete de ejecucion firmado para el runtime Flare, un motor de inferencia nativo en Rust desarrollado por NVIDIA (`NVIDIA/hyperflare-inference`). El paquete esta preparado especificamente para un cluster de 4 unidades NVIDIA DGX Spark (GB10 / SM121) con paralelismo tensorial `TP=4` sobre RoCEv2, y encapsula los pesos ya preparados, kernels compilados, grafos de ejecucion capturados y metadatos firmados.

El checkpoint de origen es `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, una variante modificada (abliterada, sin censura) de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, con la misma arquitectura y disposicion de tensores. El modelo sirve tareas de texto e imagen (`image-text-to-text`) con una ventana de contexto declarada de 1.048.576 tokens.

Su relevancia es limitada y muy especifica: no es un modelo nuevo ni una cuantizacion generalista, sino un empaquetado de despliegue para un hardware concreto. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato, por lo que su utilidad queda restringida a quien disponga exactamente de ese cluster y del runtime Flare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (heredada de DeepSeek-V4.1-Flash-1214) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (texto e imagenes) |
| Tipos de cuantizacion | MXFP4 (tag `mxfp4`); no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete propietario de Flare (pesos preparados, kernels compilados y grafos de ejecucion); no es safetensors ni GGUF |

Datos adicionales del repositorio: tamano de 515,3 GB, pipeline `image-text-to-text`, revision principal con la model card y una revision `gb10` con el paquete desplegable. El checkpoint de origen se fija al commit `2d1d634fd464e987ab41fbe4ce073468192d064b`.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones ni regimen MoE), y remite a la model card del checkpoint de origen para esos detalles. Lo que si se detalla es la cadena de herramientas de empaquetado: la receta `deepseek41` del repositorio `local-inference-lab/hyperflare-blackwell-recipes`, ejecutada con `NVIDIA/hyperflare-inference` y un fork de `flashinfer` de `local-inference-lab`, todo fijado por commit.

El proceso de preparacion genera un artefacto con pesos ya adaptados al formato del runtime, kernels compilados para SM121, grafos de ejecucion capturados y metadatos firmados. La receta y los ajustes de exportacion son los mismos que se usaron en el despliegue `gb10-tp4-cluster` del paquete `local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE`; la unica diferencia es el checkpoint fuente. No se aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que este repositorio no entrena el modelo, solo lo empaqueta.

## Capacidades

- Generacion de texto con ventana de 1.048.576 tokens, segun la model card.
- Procesamiento conjunto de texto e imagen (`image-text-to-text`), aunque no se detallan tareas concretas de vision.
- Variante "uncensored" / "abliterated": el autor indica que se ha modificado el checkpoint para reducir rechazos, sin especificar la tecnica ni su alcance.
- Ejecucion distribuida con paralelismo tensorial `TP=4` sobre 4 rangos, uno por DGX Spark, comunicados por RoCEv2 a 200 Gb/s.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni capacidades de audio.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de contexto muy largo en un cluster DGX Spark: el despliegue `gb10-tp4-cluster` permite servir hasta 1.048.576 tokens, adecuado para analisis de documentacion extensa o repositorios completos cuando ya se dispone de ese hardware.
- Procesamiento de documentos con imagenes: al estar etiquetado como `image-text-to-text`, puede alimentarse con paginas escaneadas o capturas junto a texto, siempre que el pipeline cliente del runtime Flare lo soporte.
- Evaluacion de modelos abliterados: util para investigadores que quieran medir el efecto de la eliminacion de rechazos frente al `deepseek-ai/DeepSeek-V4.1-Flash-1214` original en las mismas condiciones de ejecucion.
- Reproduccion de despliegues: al fijar receta, toolchain y checkpoint por commit, el paquete sirve como referencia reproducible para validar el runtime `hyperflare-inference` en SM121.
- Pruebas de rendimiento de tensor parallel en GB10: con `TP=4` y RoCEv2, es un artefacto de banco de pruebas para medir latencia y throughput en clusters de 4 DGX Spark.
- Investigacion sobre cuantizacion MXFP4: el tag `mxfp4` lo hace interesante para estudiar el comportamiento de pesos de 4 bits en un modelo de contexto de un millon de tokens, dentro del runtime Flare.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni de latencia o throughput, y remite a la model card del checkpoint de origen para evaluaciones.

## Requisitos de hardware

- Hardware de destino unico: 4 x NVIDIA DGX Spark (GB10 / SM121) sobre Linux ARM64, con enlace RoCEv2 de 200 Gb/s.
- Tamano del repositorio: 515,3 GB, lo que implica almacenamiento y ancho de banda distribuidos entre los 4 nodos.
- Paralelismo: `TP=4`, un rango por DGX Spark. No existe paquete para `TP=3`, `gb202` ni `gb300` en este repositorio.
- VRAM exacta por nodo: no disponible en la informacion proporcionada.
- No cabe en GPUs de consumo: el formato Flare no es cargable por Transformers, vLLM, SGLang ni llama.cpp, y el despliegue esta definido solo para el cluster GB10.
- Opciones de despliegue: exclusivamente el runtime `NVIDIA/hyperflare-inference` con la receta de empaquetado correspondiente.
- Latencia y throughput: no disponibles. La comunicacion entre rangos se realiza sobre RoCEv2 a 200 Gb/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE | No disponible | 1.048.576 tokens | Paquete Flare (MXFP4) | MIT | Repositorio Hugging Face; requiere runtime Flare y GB10 TP=4 |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | No disponible | No disponible | Checkpoint de origen | MIT | Hugging Face; cargable con runtimes estandar segun la model card del autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Checkpoint oficial | No disponible | Hugging Face; modelo oficial de DeepSeek |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE | No disponible | No disponible | Paquete Flare (misma receta) | No disponible | Hugging Face; mismo despliegue `gb10-tp4-cluster` |

Las metricas de parametros, rendimiento y contexto de las alternativas no constan en la informacion proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Formato propietario: Transformers, vLLM, SGLang y llama.cpp no pueden cargar este paquete; cualquier intento de usarlo fuera de Flare y del hardware GB10 TP=4 exigira reexportar desde el checkpoint de origen.
- Alcance de hardware minimo: solo existe revision `gb10` con `TP=4`; no hay paquetes para otras configuraciones ni para `gb202` o `gb300`.
- Modelo modificado: la variante "uncensored" o "abliterated" altera el comportamiento de rechazo del modelo original; el autor declara explicitamente que el usuario es responsable de su uso y no documenta evaluaciones de seguridad.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad ni benchmarks; el contexto de un millon de tokens no garantiza el uso correcto de toda la ventana.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue concreta.
- Documentacion incompleta: faltan datos de arquitectura, parametros, entrenamiento y rendimiento en este repositorio; deben consultarse en la model card del checkpoint de origen.
- Licencia MIT en este repositorio, pero el checkpoint de origen y los modelos de los que deriva tienen sus propias condiciones; conviene revisarlas antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y creado y actualizado el mismo dia: no hay evidencia de pruebas comunitarias independientes.
- Los tags `uncensored` y `abliterated` implican un mayor riesgo de generar contenido que el modelo original rechazaria; en produccion debe combinarse con filtros y politicas de uso.

## Enlaces

- Repositorio principal: https://huggingface.co/cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE
- Revision `gb10` y README de despliegue: https://huggingface.co/cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE/blob/gb10/README.md
- Checkpoint de origen: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo oficial base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete Flare equivalente: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE
- Runtime de inferencia Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas de empaquetado: https://github.com/local-inference-lab/hyperflare-blackwell-recipes
- Fork de FlashInfer utilizado: https://github.com/local-inference-lab/flashinfer
