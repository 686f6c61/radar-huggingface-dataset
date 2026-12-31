# AXERA-TECH/Qwen3.5-4B-AX650-llama.cpp

## Resumen
Qwen3.5-4B-AX650-llama.cpp es una distribucion cuantizada y empaquetada de Qwen/Qwen3.5-4B preparada por AXERA-TECH para ejecutarse integramente sobre la NPU de los SoC AX650 y AX650N mediante llama.cpp con el backend ggml-axera. El modelo conserva la naturaleza multimodal del original (codificador visual nativo) y se entrega en formato GGUF con pesos INT4 generados mediante AutoRound en cuantizacion real de hardware (grupo de 128, Q4_0).

El paquete incluye el modelo principal de 2,51 GiB, un codificador visual BF16 de 644 MiB y binarios ARM64 (llama-server, llama-cli, llama-mtmd-cli, llama-bench, llama-perplexity) junto con scripts de arranque y medicion. Su interes practico esta en que permite desplegar un modelo de 4.205.751.296 parametros con ventana de 8K en placas de 4 GiB de CMM, sin retorno a CPU y con una degradacion de velocidad de solo el 2,2 % entre contexto corto y 7680 tokens.

La relevancia reside en la combinacion de arquitectura hibrida de atencion lineal (Gated DeltaNet) con atencion completa y vision nativa en un objetivo de hardware de borde (edge) con memoria muy restringida, algo poco habitual para un modelo multimodal de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Gated Attention (atencion completa) + codificador visual nativo multimodal |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens verificados en placa (`-c 8192`, con `AX650_VIT_INT8=1` en multimodal); en modo 12-bit visual el limite en 4 GiB CMM baja a `-c 2048` |
| Tipos de cuantizacion | INT4 real de hardware (group-128, tipo GGUF `Q4_0`, generada con AutoRound); codificador visual BF16, con opcion de cuantizacion INT8 mediante `AX650_VIT_INT8=1` |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | GGUF (`Qwen3.5-4B-AutoRound-Q4_0.gguf`, 2,51 GiB; `mmproj-qwen3.5-4b-bf16.gguf`, 644 MiB) |

## Arquitectura y entrenamiento
El modelo base es Qwen3.5-4B, con una arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa Gated Attention, ademas de un codificador visual multimodal nativo. Esta mezcla reduce el coste de decodificacion en contextos largos, lo que explica que la velocidad de decodificacion pase de 6,47 tok/s en contexto corto a 6,33 tok/s en profundidades de 4096 y 7680 tokens (-2,2 %).

Esta distribucion no modifica el entrenamiento: es una re-cuantizacion del checkpoint oficial. Los pesos se generan con AutoRound en INT4 real de hardware con grupo de 128 y se exportan a GGUF estandar, lo que permite ejecucion immediate con el backend generico ggml-axera ("adaptacion Day-0") sin recompilacion ni fallback a CPU. El codificador visual se distribuye en BF16 y puede cuantizarse a INT8 en tiempo de ejecucion para reducir su huella en CMM de 642,9 MiB a 468,7 MiB. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de alineacion (RLHF/DPO) en la documentacion proporcionada.

## Capacidades
- Generacion de texto multilingue en chino e ingles (los unicos idiomas declarados).
- Comprension de imagenes y texto (pipeline image-text-to-text) en multimodal.
- Reconocimiento optico de caracteres (OCR) en imagenes reales con resultados calificados como precisos por el autor.
- Conversacion multi-turno con memoria de contexto de hasta 8192 tokens.
- Razonamiento y tareas de conocimiento general (modelo base tipo Qwen3.5).
- Servicio compatible con la API de OpenAI mediante `llama-server`.
- Ejecucion de benchmarks y evaluacion de perplejidad con `llama-bench` y `llama-perplexity`.
- Inferencia 100 % en NPU, sin retorno a CPU, con los binarios ARM64 incluidos.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la model card, aunque el modelo base Qwen3.5 podria tenerlo; en la informacion disponible no aparece confirmado.

## Casos de uso
- **Procesado visual en borde para inspeccion y vigilancia**: sobre una placa AX650N con 4 GiB CMM y `AX650_VIT_INT8=1`, el modelo procesa imagenes de 768 tokens visuales con TTFT de ~4,05 s y 6,75 tok/s de decodificacion, suficiente para describir escenas o detectar anomalias en camaras locales sin servidor intermedio.
- **OCR y digitalizacion de documentos en campo**: la lectura de texto en imagenes (por ejemplo `bus.jpg` con reconocimiento preciso) permite despliegues de captura de matricula, albaranes o carteles en terminales autonomas con ventilacion: la huella del codificador visual en INT8 es de 468,7 MiB en CMM.
- **Asistente conversacional local con interfaz OpenAI**: `llama-server` expone API compatible con OpenAI y 8K de contexto, por lo que resulta util para integrar un asistente de texto en aplicaciones existentes sin modificar clientes, con 3,38 GiB de CMM consumidos en modo texto.
- **Generacion y autocompletado de texto en dispositivos embebidos**: el procesamiento de prefijos alcanza 202 tok/s (`pp512`) y 275 tok/s (`pp4096`), de modo que el coste de lectura del prompt es bajo y permite generar respuestas largas sobre entrada ya cacheada.
- **Razonamiento de contexto largo sin caida de rendimiento**: la arquitectura hibrida mantiene 6,33 tok/s a 7680 tokens, indicado para resumir o consultar documentos extensos en dispositivos en los que no cabe un modelo mayor.
- **Evaluacion y reproduccion de cuantizaciones**: el repositorio incluye `bench.sh` y los binarios `llama-perplexity`, lo que permite reproducir las metricas (Mean KLD 0,0395, ratio PPL 1,024x) y validar cuantizaciones propias sobre el mismo hardware.
- **Integracion en pipelines de documentacion tecnica**: dado el soporte zh/en, es adecuado para traducir o resumir contenido tecnico bilingue en local, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Datos medidos en AX650N (4 GiB y 6 GiB CMM), modelo `Qwen3.5-4B-AutoRound-Q4_0.gguf`, build `e0501bdf3`, un solo usuario, 100 % NPU:

| Prueba | Resultado |
|---|---|
| `pp512` (`-ngl 99 -fa 1 -b 512 -ub 512`) | 202,2 tok/s |
| `pp2048` | 267,1 tok/s |
| `pp4096` | 275,3 tok/s |
| `tg128` | 6,61 tok/s |
| Mean KLD frente a referencia FP (WikiText-2) | 0,0395 |
| Ratio de perplejidad frente a referencia FP | 1,024x |

Degradacion en contexto largo (`tg64`):

| Profundidad de contexto | Decode (tok/s) | Caida relativa |
|---|---:|---:|
| d0 (corto) | 6,47 | linea base |
| d4096 | 6,33 | -2,2 % |
| d7680 | 6,33 | -2,2 % |

Multimodal (`bus.jpg`, `--image-max-tokens 768`):

| Configuracion | Tokens imagen+prompt | TTFT (prompt_ms) | Decode | CMM pico | VmRSS |
|---|---:|---:|---:|---:|---:|
| `-c 8192` + `AX650_VIT_INT8=1` | 798 | 4047,3 ms | 6,75 tok/s | 3817,4 MiB (ViT 468,7 MiB) | 1655 MiB |
| `-c 4096` + `AX650_VIT_INT8=1` | 798 | 4062,7 ms | 6,75 tok/s | 3705,8 MiB (ViT 468,7 MiB) | 1529 MiB |
| `-c 2048` + 12-bit (por defecto) | 798 | 4321,2 ms | 6,75 tok/s | 3805,8 MiB (ViT 642,9 MiB) | 1452 MiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- **Plataforma obligatoria**: SoC AXERA AX650 / AX650N; los binarios son ARM64 especificos de esta NPU, por lo que no funcionan en GPU de escritorio ni CPU generica.
- **Memoria CMM**: minimo 4 GiB. En texto con `-c 8192` y `VISION=0` se consume 3382,5 MiB; en multimodal con `-c 8192` y ViT INT8, 3817,4 MiB.
- **Memoria del sistema (host)**: 941,4 MiB (`VmRSS`) en modo texto; 1455-1655 MiB con vision. Se recomienda >= 2,5 GiB de RAM para modalidad visual.
- **Almacenamiento**: ~3,3 GiB entre modelo, codificador visual y binarios; se sugiere reservar >= 4,5 GiB libres.
- **Cabe en GPU de consumo**: no aplica; el objetivo es una NPU integrada en placa.
- **Opciones de despliegue**: `sh run.sh -s 8080` (servidor OpenAI compatible), `VISION=0 sh run.sh -s 8080` (solo texto), `sh run.sh -i imagen.jpg "..." 256` (inferencia de imagen por linea de comandos), `sh run.sh -c` (chat), `sh bench.sh` (benchmark).
- **Latencia y throughput medidos**: procesamiento de prompt 202-275 tok/s segun longitud; decodificacion 6,47-6,75 tok/s; TTFT multimodal ~4,0 s para 798 tokens combinados.
- **Liberacion de recursos**: detener el servidor con `SIGINT` (Ctrl+C) para liberar CMM y NPU correctamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma objetivo | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3.5-4B-AX650-llama.cpp (este) | 4.205.751.296 (INT4, 2,51 GiB) | 8192 | NPU AX650 / AX650N | Apache-2.0 | Multimodal, 100 % NPU, 6,47-6,75 tok/s decode |
| Qwen/Qwen3.5-4B (original) | 4.205.751.296 | no disponible en la info suministrada | GPU/CPU generica (no confirmado) | Apache-2.0 | Precisión completa; no optimizado para NPU AX650 |
| Qwen3.5-4B en formato GGUF Q4_0 convencional para llama.cpp | ~2,5 GiB | dependiente de configuracion | CPU/GPU con llama.cpp estandar | Apache-2.0 | Requiere recompilacion o backend no especifico; sin empaquetado para AX650 ni binarios ARM64 incluidos |

No se dispone de informacion sobre otros modelos comparables de AXERA-TECH ni de benchmarks externos, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias
- **Licencia sin garantias ni soporte**: Apache-2.0 permite uso comercial y modificacion, pero el paquete se ofrece tal cual, sin garantia; se hereda la licencia del modelo base.
- **Idiomas limitados**: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta verificado y podria degradarse.
- **Sesgos**: no se documentan estudios de sesgo; el modelo base Qwen3.5 puede heredar sesgos de los datos de entrenamiento.
- **Riesgo de alucinacion**: como cualquier modelo generativo de 4B, puede producir contenido incorrecto, especialmente en tareas factuales o de OCR con imagenes de baja calidad; no se han publicado evaluaciones de fiabilidad.
- **Cuantizacion agresiva**: el uso de INT4 real con grupo de 128 implica una perdida de precision (Mean KLD 0,0395, PPL 1,024x respecto a la referencia). Aunque pequena, es perceptible en tareas sensibles.
- **Restricciones de memoria fragiles**: en placas de 4 GiB CMM, activar la vision en modo 12-bit limite el contexto a 2048 tokens; superarlo exige obligatoriamente `AX650_VIT_INT8=1`.
- **Dependencia exclusiva de hardware AX650/AX650N**: los binarios `bin/` son ARM64 especificos; el modelo no se ejecutara en otras NPU o GPU sin recompilar llama.cpp con el backend adecuado.
- **Ambito de benchmark limitado**: no hay cifras de MMLU, HumanEval o GSM8K; las metricas publicadas son de velocidad, memoria y perplejidad, no de calidad de tareas.
- **Compatibilidad de API parcial**: se anuncia compatibilidad con la API de OpenAI, pero no se detalla cobertura completa de endpoints ni soporte de tool calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-4B-AX650-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia (Apache-2.0, archivo LICENSE del repositorio): https://huggingface.co/AXERA-TECH/Qwen3.5-4B-AX650-llama.cpp/blob/main/LICENSE
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Paper o demo adicionales: no disponible en la informacion proporcionada
