# AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AtomicChat. El modelo base es un Mixture of Experts (MoE) de Mistral con 95.192.439.439 parametros totales y una arquitectura que combina capas MoE con proyecciones SSM (alpha y beta), segun se deduce de las referencias a tensores "layer-expert" y a proyecciones SSM en la model card. El sufijo A7B indica aproximadamente 7.000 millones de parametros activos por token.

El problema que resuelve esta publicacion es el acceso practico al modelo en hardware de consumo: el checkpoint original en BF16 ocupa cientos de gigabytes, mientras que esta distribucion ofrece variantes desde IQ1_S (23,91 GB) hasta Q4_K_M (59,05 GB), ademas de un proyector de vision BF16 separado de 3,38 GB para entrada de imagenes. Es relevante porque permite ejecutar un MoE de 95B en una unica GPU profesional (por ejemplo, una A10) o en configuraciones multi-GPU de consumo, mediante llama.cpp y runtimes compatibles.

La publicacion se creo el 17 de diciembre de 2026 y se actualizo el 21 de diciembre de 2026, con 461.145 descargas y 98 likes en el Hub. El tamaño del repositorio es de 281,6 GB, ya que incluye todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con proyecciones SSM; modelo base Mistral |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | Aproximadamente 7B (segun el sufijo A7B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (repo con safetensors y gguf); BF16 para el proyector de vision |
| Proyector de vision | mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf (3,38 GB, descarga separada) |
| Drafter opcional | TensorFold DFlash2 (1,84 GB) para decodificacion especulativa en runtimes compatibles |
| Tamaño del repo | 281,6 GB |
| Metodo de cuantizacion | Importance matrix (imatrix) con corpus AtomicChat de 192 secuencias de 512 tokens; 14.303 de 14.336 pares capa-experto calibrados (99,77%) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral de tipo "layers-expert", con 14.336 pares capa-experto segun los datos de calibracion de la model card. Las referencias a proyecciones "SSM alpha and beta" sugieren un componente de espacio de estados (State Space Model) integrado con las capas MoE, aunque la model card no detalla si es una arquitectura hibrida completa o un modulo auxiliar. En las variantes de baja precision, los presets IQ2 mantienen el indexer y las proyecciones SSM alpha y beta en Q8_0 cuando la forma del tensor lo permite.

No hay informacion detallada disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion se realizo con una importance matrix recopilada sobre el checkpoint original, usando 192 secuencias de 512 tokens del corpus AtomicChat calib-corpora. Para IQ1_S se usan 50 tensores de expertos enrutados en IQ1_S, con proyecciones down de expertos en Q2_K (bloques 3 y 4) e IQ2_XXS (bloques 5, 7, 36 y 37); los 992 tensores no-expertos se verificaron byte a byte contra la fuente MXFP4_MOE. MXFP4_MOE conserva los pesos expertos empaquetados originales con Q8_0 en las matrices elegibles; Q4_K_M recuantiza los expertos MXFP4 a Q4_K y Q6_K.

## Capacidades

- Generacion de texto: modelo conversacional base (`conversational`), compatible con endpoints estandar.
- Entrada multimodal imagen+texto (`image-text-to-text`) mediante el proyector de vision BF16 descargado aparte y cargado con `--mmproj`.
- Razonamiento y generacion de codigo: capacidades genericas del modelo base Mistral, sin evaluacion especifica publicada en la model card.
- Ejecucion local via llama.cpp con decodificacion especulativa opcional mediante el drafter TensorFold DFlash2.
- Compatibilidad con endpoints estandar del Hub (`endpoints_compatible`).
- Soporte de tool calling, agentes, multi-step reasoning y thinking mode: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible; los unicos indicios son dos pruebas informales (capital de Italia y traduccion de "good morning" al espanol) de la variante IQ1_S.

## Casos de uso

- Ejecucion de un MoE de 95B en una sola GPU profesional: con IQ1_S (23,91 GB) o IQ2 remonta en una NVIDIA A10 de 24 GB se puede cargar el modelo con `-ngl 99`, segun la prueba text-only descrita por el autor. Ademas se puede usar MXFP4_MOE (53,38 GB) o Q4_K_M (59,05 GB) en equipos con 64-96 GB de VRAM (multi-GPU de consumo o A100/H100).
- Asistente conversacional local con privacidad: al ejecutarse con llama.cpp en hardware propio, los datos no salen de la maquina. Adecuado para entornos con requisitos de confidencialidad gracias al formato GGUF y a la licencia open-weight.
- Analisis de imagenes y documentos escaneados: cargando el proyector de vision BF16 (3,38 GB) con `--mmproj`, el modelo acepta entradas imagen+texto para describir imagenes, extraer informacion de capturas o responder preguntas visuales.
- Experimentacion e investigacion con cuantizacion extrema: la variante IQ1_S con bloques mixtos IQ1_S/Q2_K/IQ2_XXS sirve como objeto de estudio para medir la degradacion de calidad en MoE bajo 2 bits por parametro (el autor reporta 8/10 respuestas exactas en diez prompts cortos).
- Inferencia con decodificacion especulativa: en runtimes compatibles con drafter (TensorFold DFlash2, 1,84 GB), se puede acelerar la generacion en modelos MoE con cuantizacion de 4 bits.
- Integracion via API compatible con OpenAI: la etiqueta `endpoints_compatible` y el formato conversacional permiten servirlo con llama.cpp server o vLLM (si soporta GGUF) y conectar clientes existentes.
- Generacion de codigo en pipelines locales: aunque no hay benchmarks publicados de codigo, la estructura MoE con ~7B activos reduce el coste por token, viable para autocompletado o revision de codigo en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de evaluacion en la model card es una prueba informal de la variante IQ1_S: 8 respuestas exactas sobre 10 prompts cortos, tanto con limite de generacion de 256 como de 768 tokens. Con 768 tokens fallo la capital de Italia y la traduccion de "good morning" al espanol. El autor compara con un candidato de 23,51 GB que puntuo 6/10 a 256 tokens y 8/10 a 768. El propio autor advierte que estas pruebas no miden la precision general.

Prueba de ejecucion text-only en una NVIDIA A10 con llama.cpp: `-ngl 99 -c 2048 -np 1 -b 128 -ub 128` (la model card queda cortada en ese punto).

## Requisitos de hardware

| Variante | Tamaño archivo | VRAM estimada (pesos + overhead de contexto y buffers) |
|---|---|---|
| IQ1_S | 23,91 GB | ~26-28 GB (probado en A10 de 24 GB en modo text-only) |
| IQ2_XXS | 28,95 GB | ~32-34 GB |
| IQ2_S | 28,79 GB | ~32-34 GB |
| IQ2_M | 34,71 GB | ~38-40 GB |
| Q3_K_M | 47,57 GB | ~51-54 GB |
| MXFP4_MOE | 53,38 GB | ~57-60 GB (dos shards) |
| Q4_K_M | 59,05 GB | ~63-66 GB (dos shards) |
| Proyector de vision (BF16) | 3,38 GB | +3,4 GB si se usa imagen |
| Drafter TensorFold DFlash2 | 1,84 GB | +1,8 GB si se usa decodificacion especulativa |

- GPU recomendadas: NVIDIA A10 (24 GB) para IQ1_S text-only (confirmado por el autor); A100 80 GB o H100 80 GB para MXFP4_MOE y Q4_K_M en una sola GPU; configuraciones multi-GPU (2x RTX 4090 de 24 GB, 2x 48 GB professional) para las variantes de 47-59 GB.
- GPU de consumo: las variantes de 23-35 GB no caben en una sola RTX 4090 (24 GB) una vez sumados context cache y buffers; requieren offload a CPU o multi-GPU. Las variantes IQ2_XXS/IQ2_S (~29 GB) caben en 2x 24 GB.
- Opciones de despliegue: llama.cpp (con `--mmproj` para imagen), servidores compatibles con GGUF y endpoints compatibles con OpenAI; vLLM/TGI/Ollama no confirmados en la informacion disponible.
- Latencia y throughput: no disponible; la unica referencia es la configuracion de llama.cpp usada por el autor (`-c 2048 -np 1 -b 128 -ub 128`) en una A10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales, ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF | 7 variantes de cuantizacion; multimodal |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors (BF16) | Checkpoint original; requiere mucho mas VRAM |
| AtomicChat/NemoChonk-Nano-95B-A7B-GGUF | 95B totales, ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF | Repo alternativo citado para el proyector de vision |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante IQ1_S esta marcada como experimental por el propio autor; la cuantizacion extrema degrada la calidad (fallos en pruebas triviales como la capital de Italia).
- La cuantizacion por debajo de Q3_K_M pierde precision y puede afectar al razonamiento, al codigo y a la fidelidad factual.
- Solo 33 de los 14.336 pares capa-experto carecen de datos de calibracion en el imatrix, pero las variantes IQ1_S e IQ2 combinan precisiones mixtas (IQ1_S, Q2_K, IQ2_XXS) que introducen heterogeneidad en los pesos.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia "other" personalizada; hay que revisar sus terminos antes de uso comercial y redistribucion.
- Los idiomas soportados no estan declarados; la traduccion no se ha evaluado sistematicamente.
- La entrada de imagen requiere descargar el proyector por separado y cargarlo con `--mmproj`; sin el, el modelo solo procesa texto.
- La longitud de contexto no esta indicada; la prueba del autor usa `-c 2048`, por lo que no hay confirmacion de ventanas mayores.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada; aplican los riesgos habituales de un modelo de lenguaje sin documentar.
- Los tamaños de archivo estan en GB decimales; la VRAM real incluye el cache de contexto y los buffers de computo, que pueden añadir varios GB.
- Las variantes de 47-59 GB requieren dos shards y configuraciones multi-GPU o offload, con impacto en latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio alternativo con el proyector de vision: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Proyector de vision BF16: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Corpus de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora/tree/7c6e80da63170ebabb3110800b377309240f79de/builds/mistral-small-4-moe
- Licencia: LICENSE.md en el repositorio (detalle en el propio repo)
