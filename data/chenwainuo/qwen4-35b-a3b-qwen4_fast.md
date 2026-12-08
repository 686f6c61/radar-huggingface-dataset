# chenwainuo/Qwen4-35B-A3B-qwen4_fast

## Resumen

`qwen4_fast` es un paquete de pesos pre-empaquetados y un motor de inferencia C++17 + CUDA/Metal para el modelo base `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) de la familia Qwen4. Lo publica el usuario `chenwainuo` bajo licencia Apache-2.0, y su objetivo no es reentrenar el modelo sino ofrecer una via de despliegue local extremadamente optimizada: decodificacion especulativa con el draft model `DFlash2`, cuantizaciones NVFP4/MXFP6/IQ3_XXS y un motor sin dependencias de Python con API compatible con OpenAI y interfaz web integrada.

El interes practico esta en el rendimiento medido en tarjetas de consumo: el autor reporta entre 4x y 6,5x mas velocidad que `llama.cpp` estandar en GPUs de 16-48 GB, y hasta 30x o mas en tarjetas de 12 GB, con paridad especulativa del 100% respecto a la decodificacion greedy determinista. El repositorio incluye los pesos ya empaquetados para dos perfiles de hardware (Blackwell de 32 GB+ con NVFP4 y GPUs NVIDIA de 12-48 GB mas Apple Silicon con IQ3_XXS), junto con el tokenizador compatible.

Conviene subrayar que los datos de parametros del repositorio son inconsistentes: el nombre del modelo y las tablas hablan de 35B totales con 3B activos, mientras que el campo de safetensors del repo declara 20.480.458.752 parametros. Esta ficha recoge ambos datos y senala la discrepancia, ya que afecta directamente a las estimaciones de VRAM y a la comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags del repo; detalles de capas y atencion no disponibles |
| Parametros totales | 35B segun nombre y model card; 20.480.458.752 segun safetensors del repo (dato contradictorio) |
| Parametros activos | 3B (segun nombre `A3B` y model card) |
| Longitud de contexto | Hasta 1M tokens (segun model card) |
| Tipos de cuantizacion | NVFP4, MXFP6, IQ3_XXS, IQ4_NL (variante ngram), FP8 (shards PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4b`, `.q4iq`, GGUF, safetensors (repo base), shards FP8 |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, disenado para equilibrar calidad de un modelo grande con coste de inferencia de uno pequeno. El repositorio `qwen4_fast` no entrena el modelo: redistribuye pesos cuantizados y un motor de ejecucion. La innovacion tecnica principal es la decodificacion especulativa mediante el draft model `DFlash2` (empaquetado en `dflash2.q4b` y `dflash2_q4.q4iq`), que acelera la generacion manteniendo paridad exacta con la decodificacion greedy. El motor implementa atencion con flash-attention (`-fa 1` en la comparativa), streaming de expertos frios desde NVMe con cache LRU precalentada (1.536 slots, 96,8% de aciertos en decodificacion y 98,8% en prefill en el caso de M2 Pro) y kernels `simdgroup_half8x8` sgMMA en Metal.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la configuracion exacta de capas, cabezas de atencion ni el tipo de atencion (lineal, completa o hibrida) empleado en Qwen4.

## Capacidades

- Generacion de texto y razonamiento general, con calidad reportada cercana a Claude 3.5 Sonnet en HumanEval (90,2%-92,7% segun GPU y cuantizacion).
- Generacion de codigo: el autor reporta `pass@1 = 150/164 (91,46%)` en HumanEval-164 sobre Apple M2 Pro con IQ3_XXS.
- Modo de decodificacion especulativa con `DFlash2` para acelerar la generacion con paridad determinista.
- Soporte de contexto largo de hasta 1M tokens, util para documentos extensos y conversaciones multi-turno.
- API compatible con OpenAI (`/v1`) e interfaz de chat web integrada en `http://127.0.0.1:8080`.
- Ejecucion en CUDA (NVIDIA) y Metal (Apple Silicon) desde un unico motor C++17 sin Python.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo alcanza un 91,46% de pass@1 en HumanEval-164 sobre un M2 Pro de 16 GB, lo que permite autocompletado y generacion de funciones en un portatil sin conexion a la nube, con el motor `qwen4_fast_metal`.
- Despliegue en estaciones de trabajo con GPU de 12 GB: tarjetas como RTX 3060 o RTX 5070 alcanzan entre 178 y 221 tok/s de salida media con IQ3_XXS, suficiente para asistentes interactivos en tiempo real sin servidor dedicado.
- Servicio de API local compatible con OpenAI: el endpoint `/v1` permite conectar clientes existentes (por ejemplo OpenCode) a un backend local en Linux o Windows, sustituyendo llamadas a APIs externas por inferencia propia.
- Procesamiento de documentos largos: con hasta 1M tokens de contexto, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada, aunque el coste de prefill crece con la longitud (por ejemplo, 18.321 tok/s de prefill en RTX 5090 con NVFP4).
- Prototipado e investigacion en hardware de consumo: investigadores pueden evaluar un MoE de 35B/3B activos en una RTX 4090 (780 tok/s medios) o en un Mac de 16 GB, sin necesidad de clústeres.
- Chatbot de atencion al cliente autoalojado: la interfaz web integrada y la API permiten montar un asistente multi-turno con contexto largo en una unica maquina, manteniendo los datos en local.
- Generacion de codigo en pipelines de CI/CD: el motor C++ sin dependencias de Python simplifica el empaquetado en contenedores y la ejecucion en runners con GPU, aunque la integracion con herramientas de agente no esta documentada.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y miden velocidad de decodificacion (tok/s) y paridad especulativa, no calidad de modelo salvo donde se indica HumanEval.

| GPU | VRAM | Cuantizacion | Salida media (tok/s) | Prefill (tok/s) | vs llama.cpp | HumanEval |
|---|---|---:|---:|---:|---|---|
| RTX 5090 (`--fp4`) | 32 GB | NVFP4 | 1.480 | 18.321 | 6,5x | 90,2% |
| RTX 5090 (`--fp6`) | 32 GB | MXFP6 | 1.371 | 16.901 | 6,0x | 90,9% |
| RTX 4090 | 24 GB | IQ3_XXS | 780 | 12.069 | 5,2x | 90,2% |
| RTX 5080 | 16 GB | IQ3_XXS | 653 | 7.403 | 4,0x | 90,9% |
| RTX 5070 Ti | 16 GB | IQ3_XXS | 617 | 6.725 | 4,1x | 92,1% |
| RTX 3090 | 24 GB | IQ3_XXS | 564 | 5.444 | 4,3x | 90,9% |
| RTX 3080 Ti | 12 GB | IQ3_XXS | 307 | 1.421 | 30,7x | 91,5% |
| RTX 5070 | 12 GB | IQ3_XXS | 221 | 1.219 | 7,0x | 92,7% |
| RTX 3060 | 12 GB | IQ3_XXS | 178 | 811 | 155x | 91,5% |
| RTX PRO 4500 Blackwell (`--fp4`) | 32 GB | NVFP4 | 906 | 9.022 | 5,8x | 90,2% |
| NVIDIA L40S | 48 GB | IQ3_XXS | 655 | 11.646 | 4,5x | 90,9% |
| RTX A6000 | 48 GB | IQ3_XXS | 528 | 5.360 | 4,4x | 91,5% |
| Apple M2 Pro | 16 GB unificada | IQ3_XXS | 56,6 | 209,9 | no disponible | 91,46% |

Las cifras de HumanEval corresponden a la columna "Bench ~" de la model card, expresada como porcentaje de pass@1. El autor declara paridad 100% `0-diff` con decodificacion greedy determinista (`temp=0`). No se han publicado resultados de benchmarks estandar adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 27 GB en disco para el perfil IQ3_XXS y unos 45 GB para NVFP4; en ejecucion, el perfil IQ3_XXS cabe en GPUs de 12 GB con `-ngl` limitado y streaming de expertos, y el perfil NVFP4 requiere 32 GB o mas.
- GPUs recomendadas: RTX 5090 o RTX PRO 4500 Blackwell para NVFP4/MXFP6; RTX 4090, RTX 3090, L40S o A6000 para IQ3_XXS con contexto largo; RTX 5080, 5070 Ti, 4080, 4070 Ti SUPER y 5060 Ti para 16 GB.
- Cabe en GPU de consumo: si, desde una RTX 3060 de 12 GB (178 tok/s medios) hasta una RTX 5090 (1.480 tok/s).
- Apple Silicon: soportado de forma nativa con Metal 3.1; probado en M2 Pro de 16 GB con 10,3 GiB cableados y 56,6 tok/s medios.
- Opciones de despliegue: motor propio `qwen4_fast` (C++17 + CUDA/Metal) con API OpenAI y UI web; el repo incluye tambien pesos GGUF (`Qwen4-35B-A3B-ngram-IQ4_NL.gguf`) utilizables con llama.cpp.
- Latencia y throughput: prefill entre 811 tok/s (RTX 3060) y 18.321 tok/s (RTX 5090 con NVFP4); decodificacion entre 56,6 tok/s (M2 Pro) y 1.480 tok/s (RTX 5090).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `qwen4_fast` (Qwen4-35B-A3B) | 35B (20,48B segun safetensors) | 3B | 1M | Apache-2.0 | Motor optimizado con decodificacion especulativa; 1.480 tok/s en RTX 5090 |
| `Qwen/Qwen4-35B-A3B` (base) | 35B | 3B | no disponible | Apache-2.0 | Pesos originales sin motor optimizado; referencia de calidad |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | 35B | 3B | no disponible | no disponible | Cuantizacion NVFP4 del mismo base, sin motor propio |
| `alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF` | 35B | 3B | no disponible | no disponible | Variante GGUF sin censura; usada como referencia de cuantizacion IQ3_XXS |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria (por ejemplo, otros MoE de 30-40B con 3B activos) en la informacion proporcionada. Las comparaciones de la model card se limitan a `llama.cpp` como motor de referencia y a Claude 3.5 Sonnet/Haiku como referencia de calidad en HumanEval.

## Limitaciones y advertencias

- Inconsistencia de parametros: el nombre y la model card indican 35B totales, pero el safetensors del repo declara 20,48B; conviene verificar antes de dimensionar hardware.
- Los benchmarks de velocidad y HumanEval los publica el propio autor del motor; no hay validacion independiente en la informacion disponible.
- Las cifras "vs llama.cpp" incluyen comparaciones marcadas con asterisco (RTX 4080, RTX 4070 Ti, RTX 3060) cuya metodologia exacta no se detalla; la de RTX 3060 (155x) resulta especialmente atipica y deberia tomarse con cautela.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- Sesgos conocidos: no documentados; la variante base sin censura (`GSQ-RCO-Uncensored`) sugiere que existen versiones con filtros reducidos, lo que exige evaluacion propia si se usa en aplicaciones de cara al publico.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue sin evaluacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las dependencias del motor y los modelos base derivados deben verificarse por separado.
- Madurez: repositorio con 0 descargas y creado en diciembre de 2026; el ecosistema de herramientas y la documentacion pueden ser limitados.
- El contexto de 1M tokens implica costes de prefill y memoria considerables; no se documenta la degradacion de calidad a longitudes extremas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante GGUF sin censura: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Repositorio del motor en GitHub: https://github.com/chenwainuo/qwen4_fast
- Especificacion Metal para Apple Silicon: https://github.com/chenwainuo/qwen4_fast/blob/main/MAC_METAL_SPEC.md
- Benchmarks multi-GPU: https://github.com/chenwainuo/qwen4_fast/tree/main/benchmarks/multi_gpu
- Benchmarks interactivos y selector de GPU: https://qwen4-fast.vercel.app
