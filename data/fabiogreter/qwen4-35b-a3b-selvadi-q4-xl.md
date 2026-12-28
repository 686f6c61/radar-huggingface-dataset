# fabiogreter/Qwen4-35B-A3B-selvadi-q4-xl

## Resumen

Qwen4-35B-A3B-selvadi-q4-xl es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, preparada por el usuario fabiogreter para el servidor de inferencia selvadi, un motor en Rust escrito para Metal (Apple Silicon). El checkpoint pesa 32,7 GiB repartidos en 18 archivos safetensors y reproduce sin cambios la arquitectura del modelo base: 40 capas, mezcla de atencion completa y gated delta net, 256 expertos con 8 activos por token y una torre de vision en bf16.

Su relevancia es limitada pero concreta: permite ejecutar en un unico Mac (M5 o posterior) un modelo MoE de gran tamano en texto e imagen, con decodificacion especulativa mediante la cabeza de prediccion multi-token del propio checkpoint. No obstante, el formato `qwen4_exp-affine-v1` es propietario del loader de selvadi: no se puede cargar en Transformers, vLLM, SGLang, MLX ni llama.cpp.

El modelo no tiene descargas ni likes registrados en el momento de esta ficha (0 descargas, 0 likes, pipeline text-generation) y sus autor y fecha son los unicos datos de trazabilidad pública disponibles junto a la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion completa cada cuarta capa y gated delta net en las intermedias; 40 capas, 16 cabezas de consulta sobre 2 de clave-valor, tamano oculto 2.048 |
| Parametros totales | No disponible de forma verificada (el tag indica "35B-A3B"; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible de forma verificada |
| Longitud de contexto | 1.048.576 posiciones en el modelo base; los kernels del servidor selvadi se detienen en 262.144 |
| Tipos de cuantizacion | Afina por modulo: 4 bits grupo 64 (expertos enrutados y proyecciones GDN); 8 bits grupo 64 (atencion, experto compartido, LM head, embeddings, gates MoE, puertas del experto compartido, mezclas de entrada hyper-connection, block inject, proyecciones de clave y valor n-gram, proyeccion del indexer de atencion); 4 bits grupo 64 en la cabeza draft; 4 bits grupo 32 en las tablas de embeddings n-gram; bf16 sin cuantizar en la torre de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 archivos, 32,7 GiB); formato propietario `qwen4_exp-affine-v1`, solo legible por selvadi |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base de Qwen y se mantiene sin modificaciones estructurales. El checkpoint declara 40 capas con atencion completa cada cuarta capa y gated delta net (una familia de capas con estado recurrente) entre medias, siguiendo el patron de los modelos hibridos actuales. El MoE cuenta con 256 expertos y 8 activos por token, 16 cabezas de consulta sobre 2 de clave-valor y un tamano oculto de 2.048. El vocabulario alcanza 248.320 tokens. Se conservan dos componentes del original: la torre de vision en bf16 (0,9 GB, `model.visual.*`) y la cabeza de prediccion multi-token (`mtp.lm_head`), cuantizada a 4 bits, que el servidor utiliza para proponer borradores de tokens en decodificacion especulativa.

El proceso de conversion aplica cuantizacion afin per-modulo con `--q4-xl` (`--q8 attn,shared,head,embed --draft-q4`) y queda registrado en el bloque `lily` de `config.json`. No se describe en la model card ningun entrenamiento adicional, ajuste fino, RLHF ni DPO realizado sobre estos pesos. El resultado son 3.341 tensores, de los que 81 pertenecen a la cabeza draft y 333 a la torre de vision. Las tablas de embeddings n-gram ocupan 160.003.584 filas (11,9 GiB a 4 bits).

## Capacidades

- Generacion de texto y conversacion, con API compatible con chat y completions de OpenAI.
- Razonamiento controlable mediante `reasoning_effort`, que acepta `low`, `medium`, `high` y `xhigh` (con la peculiaridad de que `max` se asigna a `xhigh` y `medium` se envia como `high` porque la plantilla de Qwen4 no incluye `medium`).
- Vision basica: el servidor acepta imagenes PNG y JPEG en peticiones de chat, en base64 y redimensionadas a un maximo de 2 megapixeles.
- Decodificacion especulativa mediante la cabeza MTP del propio checkpoint, con muestreo especulativo exacto: la cabeza solo propone y el tronco verifica cada token, de modo que la precision de la cabeza afecta a la tasa de aceptacion, no a lo que el modelo diria.
- Capacidades de agentes multi-paso: la model card indica que el recipe XL se eligio "por analogia" tras mejorar la fiabilidad en turnos largos de agentes en Qwen3.8-Flash-Next, sin una medicion propia para este modelo.
- Capacidades multilingues: no disponible (no se indican idiomas soportados).
- No se describe soporte explicito de tool calling ni function calling en la model card.

## Casos de uso

- **Asistente local en Mac de desarrollo**: ejecutar el modelo en un M5 Max con 128 GB permite tener un asistente de chat privado sin salida a red, gracias al servidor selvadi con API OpenAI y a 131.072 tokens de contexto configurados por defecto en el ejemplo de uso.
- **Analisis de capturas y diagramas**: la torre de vision en bf16 permite pasar imagenes PNG o JPEG (hasta 2 megapixeles) en peticiones de chat para transcripcion, resumen de diagramas o extraccion de texto de capturas de pantalla.
- **Agentes de largo alcance con `reasoning_effort`**: la combinacion de contexto de 131K en el ejemplo, `reasoning_effort` configurable y decodificacion especulativa hace el modelo adecuado para tareas de varios pasos donde la velocidad de decode (148-154 tok/s) importa.
- **Evaluacion de recetas de cuantizacion**: comparar esta variante XL con la q4 estandar (misma base, menos bits en atencion/embeddings) permite medir el coste real en velocidad frente a la mejora de fiabilidad en turnos largos.
- **Pipelines offline de generacion de texto**: el servidor expone `/v1/completions` y `/v1/chat/completions` en localhost, valido para tareas batch (clasificacion, resumen) sobre documentacion y codigo, con la precaucion de que las peticiones en batch decodifican sin borradores.
- **Prototipado de inferencia en Apple Silicon**: estudiar metricas de prefill y decode con decodificacion especulativa sobre prompts reales (4K-64K) como referencia para optimizar kernels Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo ofrece mediciones de rendimiento propias del servidor selvadi en un M5 Max de 40 nucleos de GPU y 128 GB, sobre prompts de documentacion y codigo reales, 256 tokens greedy por ejecucion y mediad de tres repeticiones (2026-12-28); entre parentesis, los valores del checkpoint q4 estandar de la misma serie:

| Contexto | Prefill (tok/s) | Decode con 1 draft (tok/s) | Decode sin drafts (tok/s) |
|---:|---:|---:|---:|
| 4K | 4.174 (4.188) | 154 (168) | 145 (164) |
| 16K | 4.828 (4.859) | 151 (166) | 142 (161) |
| 32K | 4.951 (4.936) | 150 (159) | 138 (156) |
| 64K | 4.834 (4.853) | 148 (154) | 135 (151) |

La tasa de aceptacion de borradores fue del 69 % sobre texto. Las peticiones que decodifican en batch lo hacen sin borradores.

## Requisitos de hardware

- GPU Apple M5 o posterior (familia de GPU Apple 10); el servidor se niega a arrancar en M1 a M4.
- macOS 26 o posterior; el servidor utiliza el modelo de comandos de Metal 4 y no compila en sistemas anteriores.
- Memoria: el servidor mantiene 22,3 GB de pesos en memoria GPU y lee 12,8 GB de tablas n-gram a traves de la cache de paginas; el resto del conjunto de trabajo va a la cache de sesion. Solo se ha probado en un M5 Max de 128 GB; por tamano, un Mac M5 de 64 GB deberia poder cargarlo.
- Espacio en disco: 35 GB libres mas espacio para la cache de sesion si se activa su nivel en disco.
- No aplica a GPU de servidor (A100, H100) ni a RTX 4090: el checkpoint solo se carga en selvadi.
- Opciones de despliegue: exclusivamente selvadi (Rust, Metal); incompatible con vLLM, llama.cpp, Ollama, TGI, MLX, Transformers y SGLang.
- Throughput estimado (M5 Max, 40 nucleos GPU, 128 GB): prefill 4.174-4.951 tok/s segun contexto; decode 148-154 tok/s con un borrador y 135-145 tok/s sin borradores (mediana de tres repeticiones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Observacion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-selvadi-q4-xl (este) | 35B-A3B (tag no verificado) | 1.048.576 en base, 262.144 en servidor | safetensors propietario `qwen4_exp-affine-v1`, solo selvadi | Apache 2.0 | 8 bits en atencion/shared/head/embed; 4 bits en expertos y draft |
| Qwen4-35B-A3B-selvadi-q4 | 35B-A3B (tag no verificado) | Igual | safetensors propietario, solo selvadi | Apache 2.0 | 4 bits en todo el tronco; decode 164 tok/s a 4K frente a 154-168 del XL |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (tag no verificado) | 1.048.576 | safetensors estandar, Transformers/vLLM/MLX/llama.cpp | Apache 2.0 | Modelo original completo, portable, sin cuantizar |

No se han aportado en la informacion disponible datos de otros modelos comparables ni resultados de benchmarks entre ellos.

## Limitaciones y advertencias

- **Carga exclusiva en selvadi**: los pesos no son legibles por Transformers, vLLM, SGLang, MLX ni llama.cpp. El layout de tensores, los metadatos de cuantizacion y las tablas n-gram empaquetadas son especificos del loader de selvadi. Para uso portable hay que partir del repositorio base.
- **Requisito de hardware muy restrictivo**: solo M5 o posterior y macOS 26 o posterior; el servidor se niega a arrancar en M1-M4.
- **Idiomas no documentados**: la model card no indica los idiomas soportados.
- **Riesgo de alucinacion**: como modelo generativo de texto, puede producir contenido incorrecto; la decodificacion especulativa es exacta y no incrementa este riesgo, pero tampoco lo mitiga.
- **Receta XL sin medicion propia**: la model card indica explicitamente que la eleccion de 8 bits en atencion, experto compartido, LM head y embeddings se basa en la analogia con Qwen3.8-Flash-Next, no en una medicion propia de este modelo, y que la velocidad frente al q4 es peor.
- **Vision limitada**: solo PNG o JPEG en base64, redimensionados a un maximo de 2 megapixeles; no hay soporte de video ni descarga de URLs.
- **Muestreo de razonamiento**: `reasoning_effort` no admite `medium` en la plantilla de Qwen4 (se envia como `high`) y `max` se mapea a `xhigh`.
- **Sin soporte de batch con borradores**: las peticiones que decodifican en batch pierden la decodificacion especulativa.
- **Caveat de licencia**: Apache 2.0 es permisiva para uso comercial, pero verifica la licencia del modelo base Qwen/Qwen4-35B-A3B antes de redistribuir estos pesos.

## Enlaces

- Hugging Face: https://huggingface.co/fabiogreter/Qwen4-35B-A3B-selvadi-q4-xl
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante q4: https://huggingface.co/fabiogreter/Qwen4-35B-A3B-selvadi-q4
- Repositorio del servidor: https://github.com/fabiogreter/selvadi
- Documento de rendimiento del servidor: https://github.com/fabiogreter/selvadi/blob/main/docs/performance.md
