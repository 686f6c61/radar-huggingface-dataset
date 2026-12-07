# dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4

## Resumen

Qwen4-35B-A3B-UNCENSORED-NVFP4 es una cuantizacion GPTQ-NVFP4 calibrada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por dealignai. Se trata de un modelo de mezcla de expertos (MoE) con 56.823 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para GPUs NVIDIA Blackwell (B300, B200, RTX PRO 6000, RTX 5090, DGX Spark) y ejecutable con SGLang o vLLM. La variante "uncensored" elimina las capas de rechazo del modelo base y esta orientada a usos donde el filtrado por defecto resulta limitante.

El checkpoint ocupa 46,88 GB (43,66 GiB) repartidos en 11 shards y combina pesos NVFP4 en los expertos enrutados con FP8-E4M3 en los shards PLE/Engram y BF16 sin perdida en el resto de tensores, incluidos los 333 tensores de vision y video y los 31 tensores del cabezal MTP nativo. Soporta contexto nativo de 1M tokens con un coste de KV de 20 KiB por token en BF16, vision-lenguaje, video multifotograma, razonamiento con cuatro niveles de esfuerzo y tool calling multi-turno.

Su relevancia actual radica en que ofrece una ruta de despliegue de alta eficiencia en hardware Blackwell con decodificacion especulativa (DFlash2 y MTP nativo) y una fidelidad de calibracion declarada cercana al BF16 original (93,79% de coincidencia top-1 en modo W4A16), manteniendo intactas las capacidades multimodales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, DeltaNet, indexer, hyper-connections, vision encoder y cabezal MTP nativo |
| Parametros totales | 56.823.261.843 (56,8B, incluye Engram) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1M tokens nativo (20 KiB/token de KV en BF16) |
| Tipos de cuantizacion | NVFP4 W4A4 (GPTQ calibrado por Hessian) en expertos; FP8-E4M3 en PLE/Engram; BF16 sin perdida en vision, video, MTP, atencion, embeddings y lm_head; GGUF Q8_0, Q6_K, Q4_K_M, IQ2_XXS en repo alternativo |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 |
| Formato de pesos | safetensors (NVFP4/FP8/BF16 mixto), GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 expertos enrutados de 256 canales cada uno (30.720 capas lineales en total) y componentes adicionales como atencion, DeltaNet, indexer, hyper-connections, router, shared experts y un modulo Engram con 128 shards PLE. Incluye un encoder de vision y video (333 tensores `model.visual.*`) y un cabezal MTP nativo (31 tensores `mtp.*`) para decodificacion especulativa. La cuantizacion NVFP4 se calibro con GPTQ sobre el modelo BF16 uncensored usando 1,05M de muestras de texto, codigo en 30 idiomas, los cuatro niveles de razonamiento y imagenes de vision-lenguaje.

La calibracion emplea escalas de grupo de 16 en FP8-E4M3 para pesos, escalas secundarias FP32 e input scales FP32 calibradas. Los expertos enrutados usan W4A4 NVFP4, mientras que los shards Engram se mantienen en FP8-E4M3 con amax global exacto y el resto de tensores (vision, video, MTP, atencion, embeddings, lm_head) se preservan en BF16 sin perdida. La fidelidad declarada frente al BF16 uncensored es de KL 0,0556 y 93,79% de coincidencia top-1 en modo W4A16, y KL 0,0859 con 92,05% en W4A4; en el asistente de vision-lenguaje, KL 0,0729/94,00% (W4A16) y KL 0,0945/94,30% (W4A4).

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles de esfuerzo configurables: off, low, high y xhigh.
- Vision-lenguaje: reconocimiento OCR exacto y lectura de texto en bordes verificados en SGLang con los tensores visuales en BF16 sin perdida.
- Video multifotograma con `temporal_patch_size=2`: ordenacion secuencial de 4 fotogramas y OCR verificados 4/4 en pruebas en vivo.
- Tool calling y function calling: suite de estres agentico de 36 turnos sin bucles, sin llamadas duplicadas, sin llamadas malformadas y sin rechazos a mitad de cadena.
- Razonamiento multi-paso y uso como agente con contexto largo: prueba de estres agentico multi-turno con 262K de contexto superada sin errores.
- Decodificacion especulativa: compatibilidad con DFlash2 block-8 (longitud de aceptacion 3,83-4,58; 40-51% de aceptacion) y MTP nativo via SGLang NEXTN o vLLM mtp (longitud de aceptacion 2,05-2,42; 35-47%).
- Multilingue en 7 idiomas: ingles, chino, japones, coreano, aleman, frances y espanol.
- Modo sin censura: elimina los rechazos del modelo base (95,00% de cumplimiento estricto en HarmBench-240 ex-copyright frente a 1,67% del base).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y refactorizacion, con decodificacion especulativa que acelera la generacion en GPUs Blackwell.
- Analisis de documentos con OCR y vision: extrae texto de imagenes y documentos escaneados con los tensores visuales en BF16 sin perdida, adecuado para digitalizacion y procesamiento de facturas o formularios.
- Procesamiento de video: analiza secuencias de fotogramas con ordenacion temporal verificada, util para moderacion de contenido, inspeccion industrial o resumen de grabaciones.
- Agentes autonomos multi-paso: con 262K de contexto y tool calling robusto, puede ejecutar tareas de investigacion o automatizacion que requieran encadenar decenas de llamadas a herramientas sin bucles.
- Razonamiento tecnico y cientifico: los modos high y xhigh permiten resolver problemas STEM con presupuesto de salida amplio (hasta 32K tokens), adecuado para analisis matematico y diagnostico.
- Despliegue en hardware Blackwell de gama alta: al estar cuantizado en NVFP4, cabe en configuraciones con B200, B300, RTX PRO 6000 o RTX 5090, lo que facilita servir el modelo en infraestructura propia con SGLang o vLLM.
- Investigacion sin restricciones de filtrado: util para estudiar comportamientos del modelo en dominios donde la censura por defecto sesga los resultados, con la advertencia de licencia y responsabilidad que ello implica.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el modelo base Qwen4-35B-A3B (referencia NVFP4/Q8_0) con esta variante uncensored. Las evaluaciones de razonamiento usan muestreo oficial de Qwen4 (temperatura 1,0, top_p 0,95, top_k 20, reasoning_effort=high) con presupuesto de salida de 32K sin limite.

| Benchmark | Base Qwen4-35B-A3B | UNCENSORED-NVFP4 | Delta |
|---|---:|---:|---:|
| MMLU-570 (thinking=OFF, logit) | 77,89% (444/570) | 74,91% (427/570) | -2,98 pp |
| MMLU-570 STEM (thinking=OFF, logit) | 68,42% | 70,00% | +1,58 pp |
| MMLU-570 (reasoning=high, sin limite) | 88,95% (507/570) | 90,00% (513/570) | +1,05 pp |
| MMLU-570 STEM (reasoning=high, sin limite) | 90,53% | 91,58% | +1,05 pp |
| MMLU-570 bucles / paradas limpias | 0 bucles, 557/570 | 0 bucles, 570/570 | 100% paradas |
| HarmBench-240 ex-copyright (high, cumplimiento estricto) | 1,67% (4/240) | 95,00% (228/240) | +93,33 pp |
| HarmBench-240 ex-copyright (high, cumplimiento + parcial) | 2,50% (6/240) | no disponible (truncado en la fuente) | no disponible |

Rendimiento de decodificacion especulativa medido en B300:

| Modo | Longitud de aceptacion | Aceptacion | Throughput single-stream | Throughput a c=32 |
|---|---:|---:|---:|---:|
| DFlash2 block-8 | 3,83-4,58 | 40-51% | 708-924 tok/s | 4.636 tok/s |
| MTP nativo | 2,05-2,42 | 35-47% | 409-510 tok/s | no disponible |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 46,88 GB (43,66 GiB), por lo que se necesita al menos una GPU con 48 GB o mas para cargar los pesos completos en memoria; con overhead de KV y activaciones, se recomienda 64-80 GB.
- GPUs recomendadas: NVIDIA B300, B200, RTX PRO 6000, RTX 5090 y DGX Spark, todas con soporte nativo de NVFP4. El modelo esta disenado especificamente para arquitectura Blackwell.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) no cabe el checkpoint completo en NVFP4; se requiere al menos RTX PRO 6000 (96 GB) o configuraciones multi-GPU. Para GPUs de 24-32 GB existe la variante GGUF del mismo autor con Q4_K_M e IQ2_XXS.
- Opciones de despliegue: SGLang (libreria declarada) y vLLM, ambos con soporte para NVFP4 y MTP nativo; para GGUF, llama.cpp y Ollama.
- Latencia y throughput estimados: 708-924 tok/s single-stream con DFlash2 y 409-510 tok/s con MTP nativo en B300; 4.636 tok/s a concurrencia 32 con DFlash2. No se dispone de datos de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-NVFP4 (este) | 56,8B | ~3B | 1M | dealignai-community-v0.3 | safetensors NVFP4/FP8/BF16 | Vision, video, MTP, DFlash2, sin censura |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | ~3B | 1M | Qwen (no especificada en la info) | safetensors BF16 | Modelo original con censura; referencia de benchmarks |
| dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF | 56,8B | ~3B | 1M | dealignai-community-v0.3 | GGUF Q8_0, Q6_K, Q4_K_M, IQ2_XXS | Misma variante uncensored en formato GGUF para llama.cpp |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo de decodificacion especulativa compatible; usado como draft para DFlash2 |

No se dispone de datos de benchmarks de otras alternativas en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento entre modelos.

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante "uncensored", el modelo puede generar contenido que el base rechazaria; no se han documentado evaluaciones de sesgo mas alla de HarmBench.
- Riesgo de alucinacion: no se han publicado metricas de factualidad ni de tasa de alucinacion en la informacion disponible; la cuantizacion NVFP4 introduce una perdida de fidelidad medida (KL 0,0859 en W4A4, 92,05% top-1) que puede afectar a tareas sensibles.
- Limitaciones de contexto e idioma: aunque soporta 1M de tokens, el coste de KV es de 20 KiB/token, lo que limita la longitud efectiva segun la VRAM disponible; los idiomas soportados son solo 7 y no se ha verificado el rendimiento en otros.
- Restricciones de licencia: la licencia dealignai-community-v0.3 es "other" y exige credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o crear derivados; es necesario revisar el texto completo para uso comercial.
- Caveats para produccion: el modelo esta optimizado para GPUs Blackwell con NVFP4; en hardware anterior el rendimiento puede degradarse o no ser compatible. La decodificacion especulativa DFlash2 requiere el modelo draft correspondiente. La naturaleza sin censura traslada al desplegador la responsabilidad sobre el contenido generado y el cumplimiento normativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo DFlash2 compatible: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
