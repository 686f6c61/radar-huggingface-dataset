# FastFlowLM/Ornith-1.5-9B-DFlash-NPU2

## Resumen

Ornith-1.5-9B-DFlash-NPU2 es un modelo borrador (draft model) para decodificacion especulativa, derivado de `ornith-ai/Ornith-1.5-9B-DFlash` (revision `21be3446`) y convertido por FastFlowLM para ejecutarse en la NPU AMD Ryzen AI (arquitectura XDNA 2) mediante el runtime `flm`. No es un modelo autonomo: funciona como la segunda mitad de la etiqueta `ornith1.5-dflash:9b`, cuyos pesos principales son el paquete `ornith1.5:9b` (Ornith-1.5-9B-NPU2, sin cambios). El borrador propone tokens que el modelo principal verifica en una sola pasada, acelerando la decodificacion sin alterar la salida.

El modelo base es Ornith-1.5-9B, un modelo multimodal de 9.000 millones de parametros con pipeline `image-text-to-text`, plantilla de chat, modo de razonamiento (etiquetas think activables o desactivables), soporte de herramientas y entrada de imagen. Este paquete concreto anade unicamente el borrador de 6 capas estilo Qwen3 en formato `q4nx` (747 MB), que lee caracteristicas del modelo principal tras las capas 2, 6, 10, 14, 18, 22, 26 y 30.

Su relevancia es practica: en una NPU Ryzen AI 9 HX 370, la decodificacion especulativa multiplica el rendimiento por 1,82x de media sobre 72 prompts (de 10,6 a 19,3 tokens/s), con picos de 3,43x en llamadas a herramientas, a cambio de unos 1,4 GB adicionales de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa: 6 capas estilo Qwen3, hidden 4096, FFN 12288, 32 cabezas de 128 (8 cabezas KV); lee caracteristicas del modelo principal tras las capas 2, 6, 10, 14, 18, 22, 26 y 30 |
| Parametros totales | No disponible (el paquete pesa 747 MB en Q4_K; el modelo principal asociado es de 9B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Ventana de 2048 tokens por capa en el borrador (el modelo principal tiene contexto mayor, no especificado en la informacion); por encima de unos 16k tokens de contexto el motor decodifica token a token |
| Tipos de cuantizacion | Q4_K para las matrices, BF16 para las normas; formato propietario `q4nx` |
| Idiomas soportados | No disponible en la ficha; los benchmarks incluyen chino, japones y coreano |
| Licencia | MIT (la del borrador upstream y la de Ornith-1.5-9B) |
| Formato de pesos | `dflash_weight.q4nx` (formato FLM, no cargable por otros runtimes); el upstream esta en safetensors BF16 |

## Arquitectura y entrenamiento

El borrador es una red de 6 capas transformer con atencion multi-cabeza (32 cabezas de consulta y 8 de clave/valor, dimension de cabeza 128) y FFN de 12288, que consume las activaciones intermedias del modelo principal en ocho puntos de la pila (capas 2, 6, 10, 14, 18, 22, 26 y 30). Su proyeccion de salida reutiliza las 64.000 filas mas frecuentes del `lm_head` del modelo principal, listadas en `draft_vocab.txt`; el modelo principal sigue verificando cada token contra el vocabulario completo, de modo que esto solo afecta a la tasa de aceptacion, nunca a la salida final.

En cada paso el borrador propone 7 tokens en una pasada; el modelo principal verifica el ultimo token y las 7 propuestas en una pasada de 8 filas sobre la NPU y conserva el prefijo mas largo con el que coincide, mas un token propio (entre 1 y 8 tokens por paso, unos 2,9 de media en el conjunto de benchmarks). Las matrices del borrador, su atencion y proyeccion de salida, las 32 capas de verificacion y el `lm_head` de 8 filas se ejecutan en la NPU; la actualizacion de estado delta-net de los tokens aceptados se ejecuta en CPU durante el siguiente borrado. Si una respuesta resulta impredecible (menos de ~1,5 tokens por paso tras 8 pasos, con umbral mas alto en contexto largo), el motor pasa a decodificacion token a token.

La informacion disponible no detalla los datos de entrenamiento del borrador (numero de tokens, composicion del dataset, uso de RLHF o DPO). El borrador upstream usa bloques de 16 tokens y ventana de 4096; FLM lo ejecuta con bloque de 8 y ventana de 2048.

## Capacidades

- Generacion de texto multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Razonamiento con modo think activable o desactivable (etiquetas think), heredado del modelo principal.
- Llamadas a herramientas (tool calling) y salida estructurada, con la mayor aceleracion medida (3,43x y 3,32x respectivamente).
- Matematicas y generacion de codigo, tanto con razonamiento activado como desactivado.
- Soporte multilingue, con pruebas especificas en chino, japones y coreano.
- No anade capacidades nuevas sobre `ornith1.5:9b`: misma plantilla de chat, herramientas, imagen y contexto; solo acelera la decodificacion.
- Desactivacion de la especulacion mediante `FLM_DISABLE_SPECULATION=1`, con salida identica bit a bit a `ornith1.5:9b`.

## Casos de uso

- Atencion al cliente local en portatiles con Ryzen AI: el modelo gestiona conversaciones multi-turno con modo de razonamiento y tool calling, con una mejora de 1,75x en chat (18,6 tokens/s frente a 10,6) y 1,68x con razonamiento activado, todo ejecutado en la NPU sin GPU dedicada.
- Automatizacion de agentes y llamadas a funciones: es el escenario con mayor ganancia (35,8 tokens/s, 3,43x), adecuado para pipelines de agentes que emiten JSON de herramientas en bucle y donde la latencia por paso es critica.
- Extraccion de datos y salida estructurada: 34,9 tokens/s (3,32x) en tareas de extraccion, util para procesar formularios, facturas o registros en local con requisitos de privacidad.
- Asistente de programacion en el IDE: 26,4 tokens/s en codigo (2,49x) y 23,3 tokens/s con razonamiento activado (2,18x), suficiente para autocompletado y generacion de fragmentos en un portatil.
- Resolucion de problemas matematicos paso a paso: 33,1 tokens/s en matematicas (3,13x) y 32,3 tokens/s con razonamiento activado (3,02x), aprovechando la verificacion en bloque del modelo principal.
- Procesamiento de documentos largos con vision: el modelo acepta imagenes y texto, aunque en documentos de 2-6k tokens la aceleracion baja a 1,25x por la ventana de 2048 tokens del borrador; sigue siendo util para resumenes y preguntas sobre documentos en local.
- Escritura creativa y generacion de contenido: 13,0 tokens/s (1,22x), con la ventaja de que la salida es practicamente identica a la del modelo principal (KL medio 0,003, top-1 99,3% frente a `ornith1.5:9b`).

## Benchmarks y rendimiento

Mediciones de FastFlowLM en AMD Ryzen AI 9 HX 370 (Strix Point, 64 GB DRAM), Linux, FLM v1.0.17, modo de energia Performance de la NPU, decodificacion greedy, 72 prompts de 256 a 384 tokens nuevos en 11 grupos:

| Grupo | Prompts | `ornith1.5:9b` (tok/s) | `ornith1.5-dflash:9b` (tok/s) | Aceleracion |
|---|---:|---:|---:|---:|
| Llamadas a herramientas | 6 | 10,4 | 35,8 | 3,43x |
| Extraccion / salida estructurada | 6 | 10,5 | 34,9 | 3,32x |
| Matematicas | 8 | 10,6 | 33,1 | 3,13x |
| Matematicas (razonamiento activado) | 6 | 10,7 | 32,3 | 3,02x |
| Codigo | 8 | 10,6 | 26,4 | 2,49x |
| Codigo (razonamiento activado) | 6 | 10,7 | 23,3 | 2,18x |
| Chat | 8 | 10,6 | 18,6 | 1,75x |
| Chat (razonamiento activado) | 6 | 10,7 | 17,9 | 1,68x |
| Documentos largos (2-6k tokens) | 6 | 10,1 | 12,6 | 1,25x |
| Escritura creativa | 6 | 10,6 | 13,0 | 1,22x |
| Chino / japones / coreano | 6 | 10,6 | 11,4 | 1,07x |
| **Total 72 (tokens totales / tiempo total)** | **72** | **10,6** | **19,3** | **1,82x** |

Con el muestreador por defecto del modelo (sin `temperature` ni `top_k` en la peticion), la etiqueta promedia 18,4 tokens/s sobre los 72 prompts, 1,73x frente a `ornith1.5:9b` (10,6). Fidelidad frente al modelo BF16 en el conjunto de precision de FLM: KL medio 0,052 y top-1 94,4% (frente a 0,054 y 94,3% de `ornith1.5:9b`); frente a `ornith1.5:9b` mismo, KL medio 0,003 y top-1 99,3%.

## Requisitos de hardware

- Hardware objetivo: NPU AMD Ryzen AI (XDNA 2); requiere el runtime XRT para la decodificacion especulativa (bajo HRX decodifica token a token, como `ornith1.5:9b`).
- Memoria: el borrador anade unos 1,4 GB sobre `ornith1.5:9b`; memoria residente pico de 5,3 GB frente a 3,8 GB en el conjunto de benchmarks; FLM lista la etiqueta en 9,0 GB.
- Plataforma de referencia: Ryzen AI 9 HX 370 (Strix Point) con 64 GB de DRAM.
- No es un modelo para GPU dedicada: los pesos `q4nx` no son cargables por otros runtimes (vLLM, llama.cpp, Ollama, TGI, etc.).
- Despliegue: `flm pull ornith1.5-dflash:9b`, `flm run ornith1.5-dflash:9b` o `flm serve ornith1.5-dflash:9b`; requiere FLM >= v1.0.17.
- Latencia y throughput: 19,3 tokens/s de media en el conjunto de 72 prompts; hasta 35,8 tokens/s en llamadas a herramientas; 11,4 tokens/s en CJK.
- Carga de CPU: parte del paso (actualizacion delta-net, componentes elementales del borrador) se ejecuta en CPU; carga externa intensa en CPU ralentiza cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-DFlash-NPU2 (este) | Borrador de 747 MB para un principal de 9B | Ventana de borrador de 2048 tokens; sin especulacion por encima de ~16k | 19,3 tok/s de media (1,82x sobre el principal) | MIT | Solo FLM >= v1.0.17 en NPU Ryzen AI |
| `ornith1.5:9b` (Ornith-1.5-9B-NPU2) | 9B | No especificado | 10,6 tok/s | MIT | FLM en NPU Ryzen AI |
| Ornith-1.5-9B-DFlash upstream | Borrador de 6 capas | Ventana de 4096 tokens, bloque de 16 | No disponible | MIT | Safetensors BF16, otros runtimes |

No se dispone en la informacion proporcionada de comparativas con otros modelos borrador de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: necesita `ornith1.5:9b` (modelo principal, tokenizador, plantilla de chat, torre de vision y kernels); `flm pull ornith1.5-dflash:9b` descarga ambos.
- Los pesos `q4nx` son propietarios de FLM y no se pueden cargar en vLLM, llama.cpp, Ollama o TGI.
- Requiere FLM >= v1.0.17 y, para la especulacion, el runtime XRT; bajo HRX pierde toda la aceleracion.
- Empates cercanos: al verificar 8 posiciones en una pasada, la salida greedy solo es identica a `ornith1.5:9b` hasta que los dos tokens mas probables estan a pocos pasos de redondeo bf16 entre si; desde ese punto los textos pueden divergir por caminos igualmente probables.
- Contexto largo: por encima de unos 16k tokens decodifica token a token a la velocidad del modelo principal; la ventana de 2048 del borrador reduce la aceptacion en documentos largos (1,25x en 2-6k tokens).
- Rendimiento dependiente de la tarea: en CJK la ganancia es solo de 1,07x; en escritura creativa 1,22x.
- Carga de CPU: carga externa intensa durante la decodificacion penaliza la latencia.
- Riesgo de alucinacion: heredado del modelo principal Ornith-1.5-9B; el borrador no lo mitiga ni lo agrava.
- Sesgos: no hay informacion disponible sobre sesgos en la documentacion proporcionada.
- Licencia MIT, permisiva para uso comercial; verificar las condiciones del modelo principal y del runtime FLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/Ornith-1.5-9B-DFlash-NPU2
- Borrador upstream: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash (revision `21be3446`)
- Modelo principal en NPU: https://huggingface.co/FastFlowLM/Ornith-1.5-9B-NPU2
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Releases de FastFlowLM: https://github.com/ROCm/FastFlowLM/releases
- Sitio de FastFlowLM: https://fastflowlm.com/
- Documentacion: https://fastflowlm.com/docs/
- Guia del modelo: https://fastflowlm.com/docs/models/ornith1.5/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/ornith1.5_results/
- Articulo externo: https://lecompute.fr/edge-ai/fastflowlm-amd-npu-ryzen-ai/
