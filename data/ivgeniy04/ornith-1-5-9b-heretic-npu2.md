# IvGeniy04/Ornith-1.5-9B-Heretic-NPU2

## Resumen

Ornith-1.5-9B-Heretic-NPU2 es una conversion cuantizada en formato `q4nx` de FastFlowLM del modelo DanMurdoch/Ornith-1.5-9B-Heretic, una variante "abliterada" (mediante la tecnica ARA, bautizada como Heretic) del modelo base ornith-ai/Ornith-1.5-9B. El objetivo de esta publicacion es ofrecer el modelo en un formato ejecutable sobre la NPU AMD Ryzen AI (XDNA 2, arquitectura `aie2p`) mediante FastFlowLM (FLM) version 1.0.17 o superior, con los kernels oficiales de Qwen3.5-9B. El modelo tiene aproximadamente 9.000 millones de parametros y es multimodal (texto e imagen), con capacidad de tool calling, modo de razonamiento con etiquetas think y una ventana de contexto por defecto de 8192 tokens (verificada hasta 32.768).

La relevancia de esta variante concreta es triple: por un lado, permite ejecutar un modelo de 9B multimodal de forma local sobre hardware AMD Ryzen AI sin GPU dedicada; por otro, el finetune Heretic elimina en gran medida los comportamientos de rechazo manteniendo la calidad de tarea segun las mediciones del autor del finetune; y por ultimo, la ficha documenta exhaustivamente el proceso de conversion tensor a tensor, con verificacion criptografica determinista frente al empaquetado oficial FastFlowLM/Qwen3.5-9B-NPU2.

El modelo solo es cargable con FastFlowLM (`flm`), no con runtime convencionales como llama.cpp, vLLM u Ollama, porque utiliza el formato propietario `q4nx` disenado para la NPU. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas de atencion linear Gated DeltaNet + 8 capas de atencion completa (transformer hibrido con DeltaNet), mas torre de vision equivalente a Qwen3.5-9B |
| Parametros totales | ~9B (repo 8.2 GB en q4nx; el manifest verificado suma 7.132.498.128 bytes de pesos + 1.027.737.360 bytes de torre de vision) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8192 por defecto; verificado hasta 32.768 |
| Tipos de cuantizacion | Q4_K (matrices atencion/DeltaNet/MLP), Q8_0 (cabeza de salida y proyecciones alpha/beta), BF16 (embeddings, normas, copia de prefill y torre de vision); formato contenedor `q4nx` de FastFlowLM |
| Idiomas soportados | en (ingles), uk (ucraniano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `q4nx` (exclusivo de FastFlowLM; no cargable por otros runtimes) |

## Arquitectura y entrenamiento

El modelo es un hibrido de atencion: 24 capas usan Gated DeltaNet (atencion linear con estado recurrente) y 8 capas usan atencion completa, con un vocabulario de 248.000 tokens y una torre de vision identica a la de Qwen3.5-9B. El modelo base ornith-ai/Ornith-1.5-9B fue desarrollado por ornith-ai; sobre el se aplico la tecnica de ablacion ARA (por "abliteration") en la variante Heretic desarrollada por DanMurdoch, cuyo fin es reducir los comportamientos de rechazo manteniendo la calidad de tarea. Segun las mediciones del autor del finetune sobre un GGUF Q8_0, la tasa de rechazo es de 3/100, la divergencia KL frente al modelo base es de 0.0200, y los benchmarks indican HumanEval 87.80%, IFEval 73.94%, MBPP 74.20% y TruthfulQA 63.53%.

La conversion a `q4nx` para NPU AMD Ryzen AI (XDNA 2, `aie2p`) parte del GGUF Q4_K_M (`Ornith-1.5-9B-Heretic-Q4_K_M.gguf`, con matriz de importancia calibrada sobre `calibration_datav5.txt`) y usa el convertidor ROCm/FLM_Q4NX_Converter con parches upstream de Qwen3.5-9B (PR #26 para empaquetado Q4_K y recuantizacion float->Q4_K/Q8_0; PR #23 para copias BF16 de prefill de las proyecciones alpha/beta de DeltaNet). Se separan las fusiones de entradas compartidas de llama.cpp (`attn_qkv_gate` -> `attn_qkv` + `attn_gate`; `ssm_beta_alpha` -> `ssm_beta` + `ssm_alpha`, concatenadas por filas en ese orden). Los embeddings `token_embd` provienen exactamente del checkpoint BF16 original (no dequantizados desde el GGUF). La cabeza de salida se recuantiza desde Q6_K a Q8_0. Se elimina el bloque MTP draft (`blk.32` / `nextn`) y el motor `q4nx` ejecuta 32 capas de decoder. La conversion es determinista: dos ejecuciones independientes produjeron el mismo SHA-256 de `model.q4nx`. La torre de vision no se modifica y es bit-identica a la del empaquetado oficial Ornith-1.5-9B-NPU2.

## Capacidades

- Generacion de texto conversacional y razonamiento (modo de pensamiento con etiquetas think antes de responder).
- Generacion de codigo y matematicas (evidencia indirecta en los benchmarks del finetune: HumanEval, MBPP).
- Capacidad multimodal imagen-texto a texto: lectura de imagenes mediante la torre de vision oficial de Qwen3.5-9B.
- Tool calling / function calling segun la model card ("calls tools").
- Soporte multilingue limitado a ingles y ucraniano.
- Ventana de contexto larga: 8192 por defecto, hasta 32.768 verificado en la NPU.
- Ejecucion sobre NPU AMD Ryzen AI (XDNA 2) mediante FastFlowLM v1.0.17 o superior.
- Integracion con Lemonade Server (identificador `ornith1.5-9b-heretic-FLM`).

## Casos de uso

- Asistente local en portatil con Ryzen AI: el modelo se ejecuta íntegramente en la NPU XDNA 2 con unos 8,2 GB de disco, lo que permite un asistente de chat multimodal sin GPU dedicada ni conexion a internet.
- Analisis de imagenes en local: con la torre de vision oficial (equivalente a Qwen3.5-9B) el modelo puede describir, resumir o extraer informacion de capturas, documentos escaneados o fotografias en entornos donde no se permite enviar imagen a servicios en la nube.
- Automatizacion de agentes y tool calling: el modelo puede invocar funciones y encadenar pasos (multi-step reasoning) dentro de un flujo de trabajo gestionado por FastFlowLM o Lemonade, con contexto de hasta 8192 tokens por defecto.
- Generacion de codigo asistida sin restricciones de contenido: las capacidades de HumanEval 87.80% y MBPP 74.20% (medidas en el finetune Q8_0 del autor) lo hacen util para prototipado y generacion de codigo en entornos donde las politicas de rechazo del modelo base resultan limitantes.
- Investigacion en seguridad y alineacion: la variante Heretic, con tasa de rechazo de 3/100 y KL 0.0200 frente al base, sirve como banco de pruebas para estudiar el efecto de la ablacion ARA sobre comportamiento de rechazo y calidad.
- Razonamiento con contexto largo: con 32.768 tokens verificados, se puede usar para resumir documentos extensos o conversaciones multi-turno largas en el propio dispositivo.
- Despliegue con Lemonade Server: una vez registrado como variante del catalogo `ornith1.5`, aparece como `ornith1.5-9b-heretic-FLM` y puede integrarse en aplicaciones cliente que consuman la API local.

## Benchmarks y rendimiento

Los siguientes valores provienen de las mediciones del autor del finetune Heretic sobre un GGUF Q8_0 y no han sido remedidos para esta build q4nx.

| Benchmark | Ornith-1.5-9B-Heretic (Q8_0, autor del finetune) |
|---|---|
| Tasa de rechazo | 3/100 |
| KL frente al modelo base | 0.0200 |
| HumanEval | 87.80% |
| IFEval | 73.94% |
| MBPP | 74.20% |
| TruthfulQA | 63.53% |

Rendimiento medido en la NPU (Ryzen AI 7 350, Hawk Point, Radeon 860M / NPU2, 16 GB DRAM, FLM v1.0.17, modo de energia por defecto, cache caliente, 256 tokens de finalizacion):

| Etapa | Tiempo |
|---|---:|
| Carga del modelo (en frio, desde NVMe) | 6,3 s |
| Decodificacion | ~8,5 tokens/s |

Como referencia, el empaquetado oficial reporta ~10 tokens/s de decodificacion en un Ryzen AI 9 HX 370. No hay datos de benchmarks del modelo base ornith-ai/Ornith-1.5-9B en la informacion disponible para esta ficha.

## Requisitos de hardware

- Almacenamiento: ~8,2 GB en disco (7.132.498.128 bytes `model.q4nx` + 1.027.737.360 bytes `vision_weight.q4nx` mas tokenizador y configuraciones).
- NPU requerida: AMD Ryzen AI de generacion XDNA 2 con arquitectura `aie2p`. Requiere kernels Qwen3.5-9B oficiales (campo `xclbin_folder: Qwen3.5-9B-NPU2`).
- Memoria: el caso de referencia se ejecuta en un Ryzen AI 7 350 con 16 GB de DRAM. No se declara el consumo de VRAM/NPU en la informacion disponible.
- Software: FastFlowLM (`flm`) >= v1.0.17, opcionalmente Lemonade Server.
- No es compatible con llama.cpp, vLLM, Ollama ni TGI: el formato `q4nx` solo lo carga el runtime de FastFlowLM.
- No cabe en GPU de consumo convencional (RTX 4090, etc.) porque el formato no es cargable por runtimes de GPU; para ello habria que usar el GGUF fuente (`DanMurdoch/ornith-1.5-9b-heretic-GGUF`) u otro runtime.
- Latencia/throughput medidos en el caso de referencia: ~8,5 tokens/s de decode y 6,3 s de carga en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Heretic-NPU2 (esta build) | ~9B | 8192 default / 32768 verificado | `q4nx` / FastFlowLM | Apache 2.0 | Variante abliterada ARA, multimodal, solo NPU Ryzen AI |
| FastFlowLM/Ornith-1.5-9B-NPU2 | ~9B | 8192 default (no verificado en esta ficha) | `q4nx` / FastFlowLM | Apache 2.0 | Empaquetado oficial; referencia de ~10 t/s en Ryzen AI 9 HX 370 |
| DanMurdoch/Ornith-1.5-9B-Heretic | ~9B | no disponible | safetensors / GGUF | Apache 2.0 | Fuente del finetune; benchmarks Q8_0 reportados |
| ornith-ai/Ornith-1.5-9B | ~9B | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de comparativas frente a modelos de terceros (por ejemplo Qwen3.5-9B u otros 9B multimodales) en la informacion proporcionada; los datos del ecosistema Qwen3.5 solo aparecen como referencia de kernels y torre de vision.

## Limitaciones y advertencias

- El modelo ha sido abliterado (tasa de rechazo 3/100); dependiendo de las peticiones puede no respetar patrones o limites de seguridad esperados con un modelo convencional. No es adecuado como unico modelo en productos orientados al publico sin filtros externos.
- La licencia Apache 2.0 se declara en la model card, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B y del finetune intermedio antes de uso comercial, ya que la informacion no detalla la licencia de esos eslabones.
- Solo cargable con FastFlowLM >= v1.0.17 sobre NPU AMD Ryzen AI XDNA 2; no hay ejecucion en GPU NVIDIA/AMD con este formato.
- El modelo no está en el catalogo por defecto de FLM: hay que registrarlo manualmente copiando la entrada `ornith1.5` -> `9b` en `~/.config/flm/model_list.json` y crear el symlink correspondiente.
- Soporte linguistico limitado a ingles y ucraniano; no se declara castellano ni otros idiomas.
- Riesgo de alucinacion propio de modelos 9B sin una fuente de verdad externa; las metricas TruthfulQA 63.53% sugieren margen de mejora.
- Contexto por defecto 8192; hay que forzar `-c` o `ctx_size` para aprovechar los 32768 tokens verificados.
- Los benchmarks reportados son del autor del finetune sobre Q8_0 y no se han remedido en esta build q4nx.
- La eliminacion del bloque MTP draft (`blk.32` / `nextn`) implica que no se dispone de decodificacion especulativa con ese bloque en esta build.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/IvGeniy04/Ornith-1.5-9B-Heretic-NPU2
- Modelo finetune fuente: https://huggingface.co/DanMurdoch/Ornith-1.5-9B-Heretic
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Empaquetado oficial NPU: https://huggingface.co/FastFlowLM/Ornith-1.5-9B-NPU2
- Runtime FastFlowLM: https://github.com/ROCm/FastFlowLM
- Convertidor Q4NX: https://github.com/ROCm/FLM_Q4NX_Converter
- Lemonade Server: https://github.com/lemonade-sdk/lemonade
