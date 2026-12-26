# nbKPS/Muse-Glimmer-1.5-30B-EXL3-GGUF

## Resumen

Muse-Glimmer-1.5-30B-EXL3-GGUF es un repositorio de cuantizaciones GGUF del modelo de lenguaje `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario nbKPS. Incluye dos ficheros cuantizados por debajo de 3 bits mediante el formato propietario EXL3 (trellis con rotacion de Hadamard y block-LDLQ): uno de 9,66 GiB a 2,98 bits por peso y otro de 9,01 GiB a 2,78 bits por peso. El objetivo es ejecutar el modelo completo (27,85B parametros en texto) en una unica GPU de 12 GB.

El modelo base es un transformer de 52 capas con atencion hibrida (sliding-window de 2048 tokens y atencion global NoPE) y GQA en proporcion 16:1 (32 cabezas Q y 2 KV), con una ventana de contexto nativa de 1.048.576 tokens. Las cuantizaciones estan pensadas para codigo, reparacion de software, uso agente con tool calling, matematicas y ciencia, y flujos locales de contexto largo.

La relevancia de este release radica en que los tensores EXL3 requieren el motor Annul (C++20) de Kith Precision Services para su decodificacion; no son compatibles con llama.cpp ni con builds estandar de ExLlamaV3. Ademas, las cuantizaciones omiten el codificador de vision (~1,8B) del modelo original, por lo que el resultado es exclusivamente texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 52 capas, atencion global NoPE + sliding-window (SWA-2048), GQA 32Q:2KV (16:1) |
| Parametros totales | 27,85B (pesos del modelo de texto, 627 tensores); metadatos del Hub: 10.147.255.872 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | EXL3 (L=12) trellis mixto 2/2,5/3/3,5 bits por matriz lineal; Q6_K en embeddings y cabecera; Q8_0 en proyecciones K/V; F32 en normas. Dos niveles: 2,98 bpw y 2,78 bpw |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con Meta Muse Glimmer Usage Policy adicional en el repositorio) |
| Formato de pesos | GGUF modificado con tensores trellis EXL3; compatible con Annul (`annul_muse_serve`), no con llama.cpp ni ExLlamaV3 estandar |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de 52 capas con atencion hibrida: capas de sliding-window attention con ventana de 2048 tokens combinadas con atencion global sin positional encoding (NoPE), lo que permite extender el contexto hasta 1.048.576 tokens. El ratio de GQA es 16:1 (32 cabezas de query, 2 de key/value), un diseno orientado a reducir el coste de la cache KV en contextos largos. El vocabulario del tokenizer BPE es de 202.048 tokens, redondeado a 202.240 en los embeddings y cabecera para alinear los tiles de GPU a 256.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO). La model card tambien cita dos articulos de referencia, arXiv:2406.11235 y arXiv:2307.13304, aunque no se describe su relacion concreta con el modelo. Las cuantizaciones de este repositorio son "pure stock": cero ajuste fino, cero ablacion de pesos, cero adaptadores LoRA. Los ficheros conservan identidad, comportamiento de seguridad y plantilla de chat verbatim del modelo original.

La asignacion de bits en los ficheros GGUF es: 209 normas F32, 104 proyecciones K/V en Q8_0, 2 tensores Q6_K (embeddings y cabecera, 6,56 bpw) y 312 matrices lineales EXL3 mixtas. El motor Annul soporta cache KV cuantizada a 4 bits (TurboQuant, `--kv-quant tq4`) con gestion elastic de memoria (0 MiB en reposo).

## Capacidades

- Generacion de texto en ingles, conversacion multi-turno y razonamiento de multiples pasos.
- Generacion y reparacion de codigo, con foco declarado en software repair.
- Matematicas y ciencia, segun el dominio declarado en la model card.
- Tool calling y function calling: la plantilla de chat conserva el formato de herramientas del modelo base.
- Uso agente: la model card lo orienta a flujos agenticos multi-paso con herramientas.
- Contexto largo nativo de 1M tokens, habilitado por atencion hibrida SWA + NoPE.
- Modo texto unicamente: el codificador de vision (~1,8B) del modelo original se omite.
- Soporte de decodificacion especulativa mediante borradores DFlash-2 publicados en otro repositorio del mismo autor.

## Casos de uso

- Agentes de codigo en local: sobre una unica GPU de 12 GB, el modelo puede ejecutar ciclos de edicion-verificacion con tool calling y ventana de 1M tokens para retener el contexto completo de un repositorio mediano en una sola sesion.
- Reparacion automatica de software en pipelines de CI/CD: dado un fallo de test, el modelo recibe trazas y diffs recientes y propone un parche; la ventana de 1M permite adjuntar logs extensos sin troceado.
- Asistente de desarrollo en estaciones de trabajo con GPU consumer: el tier de 2,78 bpw (9,01 GiB) deja 0,65 GiB extra de margen para cache KV en una tarjeta de 12 GB, suficiente para contextos mas largos que el tier de 2,98 bpw.
- Analisis de repositorios y documentacion larga: la atencion global NoPE + SWA-2048 evita perder informacion fuera de la ventana deslizante, util para revision de codigo sobre multiples ficheros.
- Evaluacion offline de calidad de cuantizaciones: los ficheros sirven como referencia para comparar perdida de fidelidad (KLD 0,0773 frente a BF16 en el tier 2,98 bpw) antes de desplegar cuantizaciones mas agresivas.
- Procesos de razonamiento y matematicas en entornos aislados: inferencia local sin exportar datos a servicios en la nube, con rendimiento declarado de 99,4 % en el suite interno de 904 preguntas para el tier 2,98 bpw.
- Servido multi-cliente con cache KV elastica: el backend Annul con `--kv-quant tq4` y 0 MiB en reposo facilita densidades altas de sesiones concurrentes en una unica GPU.

## Benchmarks y rendimiento

La model card publica evaluacion interna (no estandares publicos como MMLU o HumanEval). Fidelidad medida sobre 16 prompts de tool use retenidos (5.074 tokens) frente a BF16 stock, y suite interna de 904 preguntas (171 matematicas, 150 razonamiento, 150 ciencia, 150 codigo, 150 reparacion de software, 133 tool use; temperatura 1,0, top_p=0,95, top_k=64, maximo esfuerzo de razonamiento, sin limite de tokens):

| Nivel | KLD medio vs BF16 | Mismo token top-1 | Suite interna 904 preguntas |
|---|---:|---:|---:|
| EXL3 2,98 bpw | 0,0773 | 91,15 % | 899/904 (99,4 %) bruto; 900/904 (99,6 %) normalizado por formato |
| EXL3 2,78 bpw | 0,1168 | 89,67 % | 895/904 (99,0 %) |

Caveat declarado por el autor: 33 de las 904 preguntas internas se solapaban con el texto de calibracion Hessian; segun el autor, tanto BF16 stock como ambos niveles EXL3 aciertan esas 33. No hay comparativa publica con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: el fichero de 2,98 bpw ocupa 9,66 GiB de pesos y el de 2,78 bpw ocupa 9,01 GiB; ambos estan dimensionados para una GPU de 12 GB con cache KV TurboQuant de 4 bits.
- GPUs objetivo: una unica tarjeta de 12 GB. El motor Annul declara soporte nativo para AMD, NVIDIA, Intel y Apple Silicon, por lo que el abanico de GPU recomendadas no se restringe a un fabricante; la model card no concreta modelos como A100, H100 o RTX 4090.
- GPU consumer: si, cabe en GPUs de 12 GB. El tier 2,78 bpw deja 0,65 GiB adicionales para cache KV y contexto mas largo.
- Despliegue: unicamente el motor Annul (`annul_muse_serve`, C++20). Los tensores trellis EXL3 no se leen en llama.cpp ni en ExLlamaV3 estandar, por lo que no hay despliegue directo via Ollama, vLLM ni TGI con estos ficheros.
- Decodificacion especulativa: existe un repo de borradores DFlash-2 en FITQ2 del mismo autor, lo que permite acelerar la generacion con el mismo stack.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B EXL3 2,98 bpw (este) | 27,85B texto | 1M | EXL3 trellis en GGUF, Annul | Apache 2.0 | Solo Annul |
| Muse-Glimmer-1.5-30B EXL3 2,78 bpw (este) | 27,85B texto | 1M | EXL3 trellis en GGUF, Annul | Apache 2.0 | Solo Annul |
| Muse-Glimmer-1.5-30B FITQ2 puro (nbKPS) | 27,85B texto | 1M | FITQ2, 2,74 a 4,01 bpw | Apache 2.0 | Stack Kith/Annul |
| Muse-Glimmer-1.5-30B Loomed FITQ2 | 27,85B texto | 1M | FITQ2 con sidecar de bucle | Apache 2.0 | Stack Kith/Annul |
| Muse-Glimmer-1.5-30B BF16 stock | ~27,85B texto + 1,8B vision | 1M | BF16 | Apache 2.0 | Ecosistema estandar |

No se dispone de comparativa frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el unico idioma declarado es `en`; el rendimiento en castellano no esta evaluado.
- Sin vision: el codificador de percepcion (~1,8B) del modelo original se omite; no procesa imagenes.
- Dependencia de entorno: los GGUF EXL3 requieren el motor Annul; no son utilizables en llama.cpp, Ollama, vLLM, TGI ni builds estandar de ExLlamaV3. Esto limita portabilidad y soporte comunitario.
- Riesgo de alucinacion: inherente a modelos de 27,85B en contextos muy largos (1M) y con cuantizacion sub-3 bits; la caida de fidelidad frente a BF16 es medible (KLD 0,0773 a 2,98 bpw y 0,1168 a 2,78 bpw).
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al ser cuantizaciones stock, los sesgos del modelo base se preservan.
- Matiz en la evaluacion: 33 de las 904 preguntas del suite interno se solapan con el texto de calibracion; los resultados de la suite deben tomarse con esa cautela.
- Reputacion y soporte: el repo tiene 0 descargas y 0 likes en el momento de la ficha; es un release de un usuario del Hub sobre un stack propietario (Kith Precision Services), sin validacion independiente publicada.
- Licencia: Apache 2.0 en los ficheros, pero el repo incluye `USAGE_POLICY.md` (Meta Muse Glimmer Usage Policy) del modelo upstream que puede imponer restricciones adicionales al uso comercial; debe revisarse antes de desplegar.
- Produccion: el modelo no tiene benchmarks estandar publicos (MMLU, HumanEval, GSM8K); la evidencia de rendimiento se limita a evaluacion interna del cuantizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-EXL3-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- FITQ2 puro: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF
- Loomed FITQ2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Borradores especulativos DFlash-2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Cuantizador kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Notas tecnicas del cuantizador: https://github.com/Kith-Precision-Services/kith-incubator/tree/main/research/muse-glimmer-1.5-under-3-bits
- Articulo de referencia: https://arxiv.org/abs/2406.11235
- Articulo de referencia: https://arxiv.org/abs/2307.13304
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
