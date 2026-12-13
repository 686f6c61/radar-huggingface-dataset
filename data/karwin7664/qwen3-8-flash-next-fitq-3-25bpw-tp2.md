# karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2

## Resumen

Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2 es una cuantizacion de tercera generacion del modelo Qwen3.8-Flash-Next, publicada por el usuario karwin7664 mediante el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization). El checkpoint resultante ocupa 106,78 GB en disco con una tasa efectiva de 3,25 bits por peso, y esta disenado para ejecutarse sobre dos GPU de 12 GiB (24 GiB totales), tomando como referencia dos NVIDIA GeForce RTX 3080 Ti con arquitectura Ampere (sm_86). El modelo base es un modelo multimodal de Qwen que procesa imagen y texto (pipeline image-text-to-text) y que, segun los metadatos de la cuantizacion, cuenta con 180.000 millones de parametros y una ventana de contexto objetivo de 256.000 tokens.

La relevancia de esta ficha no esta en el modelo original, sino en la tecnica de compresion: FITQ 1.0 se presenta como un formato determinista y neutral respecto al hardware, de modo que un mismo fichero `.fitq` se ejecuta sin reconversion en runtimes CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal. Esto permite que un modelo de 180.000 millones de parametros y contexto de 256k se sirva en hardware de consumo, aunque sea con offload hibrido a CPU y RAM.

Conviene subrayar que la model card advierte de que el presupuesto de VRAM solicitado no cabe integramente en GPU: incluso en 2 bits harian falta al menos 22,55 GiB por tarjeta, por lo que la cuantizacion se ha generado para un modo de offload hibrido GPU+CPU/RAM. Es, por tanto, un checkpoint orientado a experimentacion y despliegue con recursos limitados, no a inferencia de baja latencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-Flash-Next, multimodal imagen-texto) |
| Parametros totales | 180.000 millones (segun la model card, "180.00B model") |
| Parametros activos | no disponible |
| Longitud de contexto | 256.000 tokens (objetivo de la cuantizacion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,25 bits por peso; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (formato propietario FITQ 1.0) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.8-Flash-Next en la documentacion proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura hibrida, ni se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset o las fases de alineacion (RLHF, DPO). La unica informacion estructural disponible es que se trata de un modelo multimodal con pipeline image-text-to-text, es decir, capaz de tomar imagenes y texto como entrada.

La innovacion tecnica documentada pertenece a la cuantizacion, no al modelo: FITQ 1.0 aplica una cuantizacion trellis determinista que produce checkpoints neutrales respecto al hardware. Segun la model card, la asignacion de cuantizacion depende unicamente del presupuesto de VRAM, la longitud de contexto y el tipo de KV cache, no de la arquitectura de la GPU. El checkpoint fue generado en una maquina EPYC2 con tres Tesla V100 (sm_70) usando un fork publico de FITQ para Volta, y verificado con `fitq verify` (hash SHA-256 `3fcd387f3cea6906620da789...`).

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el tag `conversational` del repositorio.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual y descripcion.
- Contexto largo de hasta 256.000 tokens, adecuado para documentos extensos o historiales de conversacion prolongados.
- Capacidades de razonamiento y codigo: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio adicionales: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: el contexto de 256k tokens permite procesar informes, manuales o expedientes completos que combinan texto e imagenes en una sola pasada, sin necesidad de trocear el contenido.
- Prototipado de asistentes multimodales en hardware de consumo: con dos RTX 3080 Ti (24 GiB) y offload hibrido a RAM, un equipo de investigacion puede experimentar con un modelo de 180.000 millones de parametros sin acceso a GPUs de centro de datos.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como banco de pruebas para medir la perdida de calidad de FITQ 1.0 a 3,25 bpw frente al modelo original en tareas de vision y lenguaje.
- Investigacion sobre degradacion por compresion agresiva: util para estudiar como afecta una tasa de 3,25 bits por peso a tareas de razonamiento y comprension visual en modelos de gran escala.
- Despliegue en entornos con restricciones de VRAM: gracias al offload automatico a CPU/RAM, permite servir el modelo en estaciones de trabajo con 24 GiB de VRAM y RAM abundante, con latencias mayores pero funcionales.
- Validacion de portabilidad entre plataformas: al ser un formato hardware-neutral, permite verificar que el mismo fichero funciona en Ampere, Ada, Hopper, Blackwell, Volta y Apple Metal sin reconversion, util para pipelines de distribucion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2 × 12 GiB (24 GiB totales) como presupuesto objetivo de la cuantizacion; KV cache en q8 con aproximadamente 2,00 GiB por tarjeta a 262.144 tokens y 1 usuario.
- Advertencia del autor: el presupuesto de 24 GiB no permite mantener todos los pesos y el KV en GPU simultaneamente; incluso una cuantizacion de 2 bits requeriria al menos 22,55 GiB por tarjeta, por lo que este checkpoint esta pensado para offload hibrido GPU+CPU/RAM.
- GPU de referencia: 2 × NVIDIA GeForce RTX 3080 Ti 12 GB (Ampere, sm_86).
- Compatibilidad declarada: CUDA sm_70, sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, ademas de Apple Metal.
- Cabe en GPU de consumo: si, en configuracion de dos tarjetas de 12 GiB con offload a RAM; no cabe integramente en una unica GPU de consumo.
- Opciones de despliegue: runtime FITQ (libreria `fitq`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que el formato `.fitq` es propietario.
- Latencia y throughput: no disponibles en la informacion proporcionada; cabe esperar penalizacion por el offload a CPU/RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2 | 180.000 M | 256k | `.fitq`, 3,25 bpw | qwen-community-1.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-Flash-Next (original) | 180.000 M | no disponible | safetensors (presumiblemente) | qwen-community-1.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada, mas alla del propio modelo base.

## Limitaciones y advertencias

- Cuantizacion agresiva: 3,25 bits por peso implica una perdida de calidad no cuantificada en la model card; no se aportan evaluaciones que midan la degradacion respecto al modelo original.
- No cabe integramente en GPU: requiere offload hibrido a CPU/RAM, lo que incrementa la latencia y exige RAM del sistema abundante (no cuantificada).
- Formato propietario: `.fitq` no es compatible con los runtimes habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en pipelines estandar y crea dependencia del runtime FITQ.
- Idiomas no declarados: no se especifica que lenguas soporta el modelo, por lo que no puede asumirse un rendimiento multilingue equilibrado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos multimodales cuantizados de forma agresiva este riesgo suele aumentar.
- Sesgos: no documentados.
- Licencia `qwen-community-1.0`: es una licencia "other" con terminos especificos que deben revisarse antes de cualquier uso comercial; la model card remite al fichero LICENSE sin resumir las restricciones.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, publicado por un usuario individual y no por Qwen; no hay evidencia de uso en produccion.
- Fecha de publicacion futura (2026-12-13) en los metadatos, lo que conviene verificar antes de confiar en la trazabilidad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ (Apache-2.0): https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
