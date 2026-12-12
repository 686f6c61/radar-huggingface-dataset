# Lowkey-Loki/Ling-3.2-flash-IQ2_M-GGUF

## Resumen

Ling-3.2-flash es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por inclusionAI. Con 560 mil millones de parametros totales y 25 mil millones activos por token, se posiciona como un modelo de gran escala disenado para razonamiento, generacion de codigo y comprension de imagenes, con un contexto nativo de 256K tokens ampliable a 1M mediante YaRN. Su arquitectura hibrida combina capas de atencion lineal (KDA) con atencion multi-cabeza latente (MLA) y una torre de vision basada en `qwen3_moe_vit`.

La ficha que nos ocupa no documenta el modelo original, sino una cuantizacion GGUF de tipo `IQ2_M` publicada por el usuario Lowkey-Loki, pensada para su motor de inferencia Strata-X, que permite transmitir modelos MoE de gran tamano a traves de GPUs de consumo, RAM del sistema y SSD NVMe. Esta cuantizacion reduce el backbone de texto a aproximadamente 213 GB repartidos en seis fragmentos, mantiene la torre de vision en BF16 sin perdida (903 MB) e incluye una matriz de importancia calibrada en FP8 para guiar la cuantizacion.

El interes de esta publicacion radica en que hace accesible un modelo de 560B en hardware modesto mediante streaming de expertos, decodificacion especulativa integrada (capa MTP NextN) y soporte nativo de vision en GPU. Es relevante para desarrolladores que quieran evaluar el modelo original sin disponer de un cluster de GPUs de gama alta, aunque la paridad frente a `llama.cpp` aun no se ha verificado segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion lineal KDA y MLA (familia `bailingmoe3`), multimodal con torre de vision `qwen3_moe_vit` |
| Parametros totales | 572.120.680.768 (aproximadamente 560B segun el autor) |
| Parametros activos | 25B por token (8 expertos enrutados de 512 + 1 compartido) |
| Longitud de contexto | 256K nativo; 1M con YaRN 4x opcional |
| Tipos de cuantizacion | `IQ2_M` (backbone de texto); vision en BF16 sin perdida; matriz de importancia FP8/FP64 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (6 fragmentos, alineacion de 4096 bytes) + safetensors (vision) + `.imx` (imatrix) |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura MoE hibrida con 72 capas de tronco: 63 capas de atencion lineal KDA y 9 capas de atencion multi-cabeza latente (MLA) con compuerta, mas 4 capas densas y 68 capas MoE. Cada capa MoE contiene 512 expertos enrutados y 1 experto compartido, con 8 expertos activos por token. Incorpora una capa drafter MTP (Multi-Token Prediction) integrada, denominada NextN, identificada como `blk.72`, que habilita decodificacion especulativa nativa. La torre de vision consta de 27 capas `qwen3_moe_vit` mas una proyeccion lineal de 2 capas. El contexto nativo es de 256K tokens, ampliable a 1M mediante YaRN con factor 4.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion aqui descrita se genero con una matriz de importancia calibrada en FP8 y precision FP64 sobre los 34.816 expertos enrutados del tronco (64 x 512 = 32.768 tokens de calibracion), con alineacion de tensores de 4096 bytes para streaming `O_DIRECT` y verificacion FNV-1a. Los seis fragmentos GGUF siguen la nomenclatura y metadatos estandar de `bailingmoe3` e incluyen tokenizador y plantilla de chat embebidos.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento detallado (etiquetas think, con `preserve_thinking` configurable).
- Comprension de imagenes: la torre de vision procesa entradas de tipo `image-text-to-text` mediante `image_url`, `input_image` o bloques `image`.
- Generacion de codigo y matematicas, coherente con el perfil de un modelo MoE de 25B activos.
- Decodificacion especulativa integrada mediante la capa MTP NextN (`blk.72`), que acelera la generacion sin drafter externo.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`) bajo el servidor Strata-X.
- Capacidad de ejecucion en streaming: los expertos se cargan bajo demanda desde RAM o SSD, lo que permite servir el modelo en GPUs de consumo.

## Casos de uso

- Evaluacion de modelos de 560B en hardware de consumo: mediante Strata-X y el streaming de expertos, un investigador puede probar el modelo en una estacion con una o varias GPUs consumer y NVMe, sin necesidad de un cluster.
- Procesamiento de documentos largos en ingles o chino: el contexto nativo de 256K (hasta 1M con YaRN) permite resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes tecnicas: con la torre de vision en BF16, se pueden enviar capturas de pantalla, diagramas o fotografias y pedir descripciones, extraccion de texto o interpretacion de graficos.
- Generacion de codigo asistida: el modelo puede integrarse en un servidor local compatible con la API de OpenAI y usarse desde editores o pipelines internos, aprovechando la decodificacion especulativa para reducir latencia.
- Despliegue local de asistentes conversacionales multiuso: la plantilla de chat embebida y los endpoints compatibles permiten montar un chat con interfaz web integrada en `127.0.0.1:1234`.
- Investigacion sobre cuantizacion extrema: la publicacion incluye la imatrix y los scripts de calibracion, por lo que sirve como referencia para estudiar el impacto de `IQ2_M` en un MoE de gran escala.
- Prototipado de agentes con razonamiento extendido: el modo de pensamiento detallado y la ventana de contexto permiten cadenas de razonamiento largas en tareas de planificacion o analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la paridad extremo a extremo y la divergencia KL frente a `llama.cpp` aun no se han registrado.

## Requisitos de hardware

- VRAM estimada: el backbone de texto cuantizado ocupa aproximadamente 213 GB en disco; con streaming de expertos, la VRAM necesaria depende del numero de expertos residentes en GPU y de la configuracion de Strata-X, no se dispone de cifra cerrada.
- Vision: los pesos de vision (aproximadamente 870,5 MiB) permanecen en RAM del sistema fijada (pinned) y toman prestado un espacio de trabajo temporal en GPU de unos 153-162 MiB.
- GPU recomendadas: el autor no especifica modelos concretos; el diseno apunta a GPUs de consumo con soporte CUDA para la torre de vision y espacio para expertos en cache.
- Almacenamiento: se recomienda SSD NVMe para el streaming `O_DIRECT` de los seis fragmentos GGUF; sin NVMe rapido la latencia por token puede degradarse notablemente.
- Opciones de despliegue: Strata-X (motor previsto por el autor, con servidor compatible OpenAI y Anthropic); no se documenta compatibilidad verificada con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del ancho de banda de RAM y NVMe y del numero de expertos en cache.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash (esta cuantizacion) | 572B / 25B | 256K (1M con YaRN) | MIT | GGUF IQ2_M + vision BF16 | Multimodal, MTP integrado, orientado a streaming |
| Ling-3.2-flash (original, inclusionAI) | 572B / 25B | 256K (1M con YaRN) | MIT | safetensors | Referencia sin cuantizar; requiere hardware de gama alta |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion |

## Limitaciones y advertencias

- La cuantizacion `IQ2_M` es extremadamente agresiva (aproximadamente 2 bits por peso en el tronco); es esperable una perdida de calidad frente al modelo original, aunque no se han publicado mediciones de KLD ni evaluaciones comparativas.
- No se ha verificado la paridad con `llama.cpp`; el propio autor lo indica, por lo que la correccion de la implementacion en Strata-X debe validarse antes de usar en produccion.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion extrema; conviene validar salidas en dominios criticos.
- La licencia MIT permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar la model card de `inclusionAI/Ling-3.2-flash` por si hubiera terminos adicionales.
- El despliegue depende de Strata-X, un motor menos maduro que llama.cpp o vLLM; la documentacion y el soporte son limitados.
- El rendimiento depende criticamente del almacenamiento NVMe y del ancho de banda de memoria; en configuraciones sin NVMe rapido la experiencia puede ser inviable.
- El contexto de 1M requiere activar YaRN 4x de forma explicita; sin esa opcion el limite es 256K.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Lowkey-Loki/Ling-3.2-flash-IQ2_M-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Motor Strata-X: https://github.com/Lowkey-Loki-SN/Strata-X
- Documentacion de Strata-X para MoE: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/README.md
- Configuracion de ejemplo: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/configs/strata-ling32-iq2m.json
- Guia de cuantizaciones: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/docs/QUANTS.md
- Guia de ajuste de hardware: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/moex/docs/TUNING.md
- Script de lanzamiento: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/launch-ling3.2-flash.sh
- Planificador de vision: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/serve/vision_ling32_plan.py
- Kernel CUDA de vision: https://github.com/Lowkey-Loki-SN/Strata-X/blob/main/src/x/ling32_vision.cu
