# dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANG_6M es una distribucion no censurada del modelo multimodal Qwen4-35B-A3B, publicada por DealignAI sobre el checkpoint intermedio OsaurusAI/Qwen4-35B-A3B-JANG_6M, que a su vez deriva del Qwen/Qwen4-35B-A3B original. El objetivo del autor es eliminar el comportamiento de rechazo (abliteracion) manteniendo intactas las capacidades de razonamiento, tool calling, vision-lenguaje y video multi-frame. Se distribuye exclusivamente en formato MLX para Apple Silicon, empaquetada para los entornos Osaurus (v1.0.17+) y vMLX.

La relevancia tecnica del release esta en su estrategia de memoria: el modelo declara 56.823 millones de parametros totales, pero solo 3B activos por token gracias a una arquitectura MoE con una tabla Engram/PLE de 20.5B parametros que reside exclusivamente en SSD y se transmite bajo demanda mediante `pread`. Esto reduce la huella residente en RAM unificada a 29.00 GiB, lo que permite ejecutar un modelo de casi 57B en Macs de 48 GB o mas.

El release incorpora ademas decodificacion especulativa nativa (MTP) y un drafter RadixArk DFlash2 empaquetado, con verificacion bit-exacta mediante SHA-256. La cuantizacion es JANG v2 de precision mixta GPTQ a 6.857 bits por peso. La licencia es propia (dealignai-community-v0.3), no estandar de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje, capa MTP nativa y tabla Engram/PLE en SSD |
| Parametros totales | 56.823.261.843 (incluye 20.5B de Engram/PLE) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens (segun tag `1m-context` de la model card) |
| Tipos de cuantizacion | JANG v2 mixed-precision GPTQ a 6.857 bpw (`JANG_6M`); variantes hermanas JANG_4M, JANGHT2.3, GPTQ-NVFP4 y GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS) |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (licencia propia, no OSI) |
| Formato de pesos | safetensors (libreria MLX), drafter DFlash2 en BF16 y cabeza MTP en 4 bits |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 56.8B parametros totales y 3B activos por token, extendido con capacidades de vision y video (pesos `visual.*` preservados bit-exactos segun el autor) y una capa MTP (multi-token prediction) nativa de 0.67 GiB integrada en los shards principales. La innovacion estructural mas destacable es la tabla Engram/PLE de 20.5B parametros cuantizada a q4/g32 (11.92 GiB), que nunca se carga en RAM: se transmite desde NVMe mediante `pread` a demanda, lo que permite mantener un modelo de casi 57B en 29 GiB de memoria unificada.

El proceso de "uncensoring" es una abliteracion sobre el checkpoint JANG_6M de OsaurusAI, que a su vez parte de Qwen4-35B-A3B. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la fase original; solo indica que se preserva la calidad de razonamiento y el tool calling tras la abliteracion. El empaquetado incluye decodificacion especulativa en dos modalidades: MTP nativo con cabeza calibrada de 4 bits (`mtp_draft/`, 0.27 GiB) y el drafter RadixArk DFlash2 (`block_size=8`, 0.74 GiB en BF16), ambos con verificacion SHA-256 bit-exacta.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking conmutable en conversacion.
- Vision-lenguaje: comprension de imagenes con pesos visuales intactos; el autor reporta pruebas de OCR y seguimiento de color de borde superadas 3/3.
- Video multi-frame: procesamiento secuencial de frames con ordenacion y OCR por pasos (verificado con 4 frames).
- Tool calling y function calling, con escenarios agenticos multi-turno (el autor reporta una prueba de estres de 36 turnos con 6 escenarios de 6 turnos).
- Decodificacion especulativa: MTP nativo y DFlash2, con tasas de aceptacion medidas (`acceptLen` 3.758 en DFlash2 sobre M5 Max).
- Multilingue en siete idiomas: ingles, chino, japones, coreano, aleman, frances y espanol.
- Comportamiento sin rechazo (abliterado): no aplica las politicas de negativa del modelo base.
- Contexto largo de hasta 1M tokens segun la model card.

## Casos de uso

- Asistente local en Mac: el modelo cabe en 29 GiB de RAM unificada en un Mac de 48 GB o mas, lo que permite un asistente multimodal privado sin conexion a servicios en la nube, con la tabla Engram transmitida desde SSD.
- Procesamiento de documentos con OCR y vision: extraccion de texto de capturas, formularios e imagenes escaneadas usando los pesos visuales bit-exactos, adecuado para pipelines de digitalizacion en local.
- Analisis de video secuencial: descripcion y OCR de frames ordenados (por ejemplo, paneles de control o tutoriales paso a paso), gracias al soporte multi-frame verificado.
- Agentes con tool calling: integracion en flujos de automatizacion que requieren llamadas a funciones en multiples turnos, apoyandose en el contexto de 1M tokens para mantener el estado de la conversacion.
- Generacion de codigo interactiva: el autor reporta 76.4 tok/s en codigo con DFlash2 en M5 Max y 151.7 tok/s en M5 Ultra, lo que lo hace viable para autocompletado y refactorizacion en editor sobre Apple Silicon.
- Investigacion sobre alineacion y abliteracion: util como objeto de estudio para comparar el comportamiento de rechazo frente al modelo base sin censurar, manteniendo el resto de capacidades.
- Despliegue en produccion con throughput alto: en M5 Ultra con vMLX y DFlash2 el autor reporta hasta 421.9 tok/s en tareas faciles, adecuado para servir cargas batch de generacion en hardware Apple de gama alta.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de velocidad y aceptacion de decodificacion especulativa realizadas por el autor en Apple Silicon. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | AR base | MTP nativo | DFlash2 (M5 Max) | DFlash2 (M5 Ultra) |
|---|---|---|---|---|
| Prosa (tok/s) | 57.4 | 52.5 | 55.5 | 89.0 |
| Codigo (tok/s) | 57.8 | 78.6 | 76.4 | 151.7 |
| easyC (tok/s) | 57.0 | 73.8 | 144.9 | 295.7 |
| easyP (tok/s) | 57.5 | 128.7 | 103.4 | 421.9 |
| acceptLen / commit-verify | no aplica | 3.193 | 3.758 | 10.58 (pico) |

## Requisitos de hardware

- RAM unificada residente: 29.00 GiB (29.74 GiB con DFlash2 activo); se recomienda Mac Apple Silicon de 48 GB o mas.
- Almacenamiento: 41.92 GiB de descarga total, de los cuales 11.92 GiB corresponden a la tabla Engram/PLE que reside solo en SSD y requiere NVMe para el streaming bajo demanda.
- Variantes de menor huella: JANG_4M (21.3 GiB de RAM, Mac de 32-36 GB) y JANGHT2.3 (9.86 GiB de RAM, Mac de 16-24 GB).
- GPU: el release esta orientado exclusivamente a Apple Silicon (M-series); para NVIDIA Blackwell existe la variante GPTQ-NVFP4 de 46.9 GB.
- Opciones de despliegue: Osaurus v1.0.17+ y vMLX (entornos objetivo); las variantes GGUF permiten llama.cpp u Ollama, y la NVFP4 cubre TensorRT-LLM/vLLM en Blackwell.
- Throughput medido por el autor: 57 tok/s en AR en M5 Max, hasta 144.9 tok/s con DFlash2 en M5 Max y hasta 421.9 tok/s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANG_6M | 56.8B (20.5B en SSD) | 3B | 1M | MLX safetensors | dealignai-community-v0.3 | Apple Silicon 48 GB+ |
| Qwen4-35B-A3B (base) | 56.8B | 3B | 1M | safetensors | licencia Qwen (no disponible en detalle) | GPU/NPU |
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 | 56.8B | 3B | 1M | MLX safetensors | dealignai-community-v0.3 | Apple Silicon 16-24 GB |
| Qwen4-35B-A3B-UNCENSORED-GGUF | 56.8B | 3B | 1M | GGUF Q8/Q6/Q4/IQ2 | dealignai-community-v0.3 | CPU/GPU generico |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion del comportamiento de rechazo implica que puede generar contenido que el modelo base rechazaria; requiere filtros y politicas de uso en produccion.
- Licencia propia dealignai-community-v0.3, no OSI: es necesario revisar los terminos antes de uso comercial; el autor exige atribucion a DealignAI y enlace al repositorio al alojar, cuantizar o derivar.
- Dependencia estricta de Apple Silicon y de los entornos Osaurus/vMLX para el formato MLX; no es ejecutable directamente en CUDA sin usar las variantes NVFP4 o GGUF.
- El streaming de la tabla Engram desde SSD hace que el rendimiento dependa de la velocidad del NVMe; discos lentos degradaran el throughput.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de errores factuales.
- Cobertura limitada a siete idiomas; el espanol esta soportado pero sin evaluacion publicada de calidad.
- El contexto declarado de 1M tokens no viene acompanado de pruebas de recuperacion en contexto largo en la informacion disponible.
- El modelo tiene 0 likes y 334 descargas en el momento de la ficha, lo que indica validacion comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Modelo base intermedio: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_6M
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante JANG_4M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M
- Variante JANGHT2.3: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3
- Variante GPTQ-NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Variante GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/dealignai
- X del autor: https://x.com/dealignai
