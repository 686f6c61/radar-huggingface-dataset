# 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8 es una cuantizacion de terceros del modelo OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED, realizada por el usuario 4osme y publicada en Hugging Face el 26 de diciembre de 2026. Se trata de un modelo multimodal de tipo image-text-to-text, con arquitectura MoE de tipo DeepSeek (identificador deepseek_v41), que combina capas densas en Q8_0 con expertos enrutados cuantizados en EXL3-INT8 y tablas N-gram Engram empaquetadas en GGML Q6_K.

El trabajo destaca por su asignacion de bits por capa (RCO), que replica el perfil de sensibilidad de ISTA-DASLab y elimina por completo las capas a 1,0 bpw: los 120 matrices enrutadas quedan repartidas entre 1,5, 2,0 y 2,5 bpw, con una media enrutada de 1,6458 bpw. El repo ocupa 609,0 GB, de los cuales 161,28 GB corresponden a las tablas Engram y 130,7 GB al tamano activo del tier IQ1_M (129,8 GB en la variante solo texto).

Es relevante para desarrolladores que necesiten desplegar un modelo de esta familia en hardware consumer o de gama de estacion de trabajo con offload de RAM, ya que la cuantizacion permite residencia parcial en VRAM y streaming desde SSD de las tablas Engram, a costa de requerir el motor exllamav3 1.6 o project-maya con soporte EXL3-INT8 nativo en Xe2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de la familia DeepSeek (deepseek_v41) con capas densas, torre de vision, MTP/DSpark y tablas Engram N-gram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 (k2 en {3,4,5}, 1,5/2,0/2,5 bpw) en expertos enrutados; Q8_0 en densas y LM head; GGML Q6_K en tablas Engram; BF16 en torre de vision; 4,0 y 2,0 bpw en expertos MTP/DSpark |
| Idiomas soportados | no disponible (la model card menciona texto multilingue en el calibrado) |
| Licencia | MIT |
| Formato de pesos | safetensors (indexados por capa), con packs ds4 para exllamav3/project-maya |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento nuevo. El modelo base, OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED, organiza sus pesos en 40 capas enrutadas (`model-layer-00-routed.safetensors` hasta `model-layer-39-routed.safetensors`), acompanadas de un bloque denso en Q8_0 (7,86 GB: atencion, shared, proyecciones Engram y MTP denso), un LM head en Q8_0 (0,70 GB) y un bloque no enrutado (1,83 GB: embeddings, router, HC, Markov y normas). Incluye ademas una torre de vision BF16 de 0,97 GB y expertos MTP/DSpark en dos variantes (4,0 bpw por defecto y 2,0 bpw opcional).

El proceso de cuantizacion aplica Hessian Block-LDLQ consciente de activaciones, calibrado sobre 16.384 tokens procedentes de codigo, documentacion tecnica, C4, Wikipedia, texto multilingue y dialogos agenticos de llamada a herramientas DSML de DeepSeek-V4.1. Para `w1`/`w3` se usa una Hessiana FP64 compartida de 5120 x 5120 con regularizacion `sigma_reg = 0,025`, descomposicion Block-LDL con bloque de 16, Block-LDLQ en GPU con `g_scale = 0,90` y un refit exacto de `svh` por columna. Para `w2` se calcula una Hessiana SwiGLU por experto de 2304 x 2304 de forma progresiva a partir de las salidas cuantizadas `w1_q`/`w3_q`, con contraccion diagonal de Ledoit-Wolf (`alpha = n / (n + 4096)`, `sigma_reg = 0,10`). La asignacion de bits replica el perfil `IQ1_M.txt` de ISTA-DASLab: 90 matrices a 1,5 bpw, 25 a 2,0 bpw y 5 a 2,5 bpw (estas ultimas en los `down_proj` criticos de YOCO/Indexer en las capas L08, L11, L20, L24 y L39). Las tablas Engram se empaquetan en superbloques GGML Q6_K (256 valores en 210 B con escalas en linea) para streaming de fila en una sola lectura, reduciendo su tamano de 203,07 GB en FP8 a 161,28 GB.

## Capacidades

- Generacion de texto conversacional en formato multiturno (pipeline `conversational`).
- Entrada multimodal image-text-to-text mediante torre de vision BF16 opcional (0,97 GB).
- Razonamiento y seguimiento de instrucciones en el modelo base DeepSeek-V4.1-Flash.
- Llamada a herramientas y dialogos agenticos: el calibrado incluye dialogos DSML de tool-calling y terminacion.
- Decodificacion especulativa mediante el modulo MTP/DSpark incluido (variantes de 4,0 y 2,0 bpw).
- Soporte de streaming por filas para tablas Engram en memoria externa (SSD).
- Capacidades multilingues: inferidas del calibrado con texto multilingue; no se detallan idiomas concretos.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de gama consumer y RAM amplia: el diseno permite offload de las tablas Engram (161,28 GB) a SSD y residencia parcial de los expertos enrutados en VRAM, lo que hace viable ejecutar un modelo de esta escala fuera de centros de datos. La model card incluye un grafico de throughput para B70 y B580 con offload a RAM.
- Asistentes de codigo con contexto agentico: el perfil de cuantizacion protege matrices sensibles del Indexer y de YOCO con 2,5 bpw, y el calibrado incluye codigo y documentacion tecnica, lo que reduce la degradacion en tareas de generacion y edicion de codigo.
- Pipelines de agentes con tool calling: el modelo base admite dialogos DSML de llamada a herramientas y terminacion, por lo que puede orquestar flujos multi-paso con funciones externas.
- Procesamiento de documentos con imagen y texto: la torre de vision opcional permite extraer informacion de capturas, formularios o diagramas junto con texto, y la variante `pack-novision` ahorra 0,97 GB cuando no se necesita.
- Inferencia con decodificacion especulativa: el modulo MTP/DSpark de 2,0 bpw (3,41 GB) cabe completo en VRAM en B70 (384/384), lo que permite acelerar la generacion sin penalizar el presupuesto de memoria del modelo principal.
- Servicio de chat multiusuario con presupuesto de memoria ajustado: la combinacion de Q8_0 en densas y EXL3-INT8 en enrutados reduce el espacio activo a 130,7 GB, frente a alternativas de mayor bit-width, para despliegues con RAM y SSD de alta capacidad.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye `tensor-allocation/IQ1_M.txt` con la asignacion exacta por capa y un tier `IQ1_S` planificado (1,38 bpw, 52 capas a 1,0 bpw), util para investigar el impacto de BPW en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano activo del tier IQ1_M: 130,7 GB excluyendo Engram (129,8 GB en solo texto), mas 161,28 GB de tablas Engram que se transmiten desde SSD; el repo completo ocupa 609,0 GB.
- El offload a RAM/SSD es parte del diseno, no una opcion marginal: la model card citada incluye un grafico de throughput para B70 + B580 con offload de RAM.
- El drafter MTP de 2,0 bpw (3,41 GB) cabe completo en VRAM en B70 (384/384), segun la model card.
- No se especifican GPUs recomendadas ni VRAM minima para el modelo principal en la informacion disponible.
- No se indican cifras de latencia ni throughput concretas.
- Opciones de despliegue: exllamav3 1.6 o project-maya, con empaquetado EXL3-INT8 (`mul24 = 0x00DCD12D`) y `1,5 bpw` (`k2 = 3`, 24 palabras `int16` por tile); decodificacion `dp4a` ESIMD nativa en Xe2 y prefill con `reconstruct_rows` fusionado. No hay soporte indicado para llama.cpp, vLLM, Ollama ni TGI.
- La descarga se realiza con `hf` CLI y se gestiona con los packs `pack/`, `pack-novision/`, `pack-mtp2bpw/` y `pack-novision-mtp2bpw/`; es necesario editar `model_dir` en `ds4.txt`.

## Comparativa con modelos similares

| Modelo | Formato | BPW enrutado | Licencia | Disponibilidad |
|---|---|---|---|---|
| 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8 | EXL3-INT8 + Q8_0 + Q6_K | 1,6458 (0 capas a 1,0 bpw) | MIT | Disponible en Hugging Face (163 descargas) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | GGUF | Perfil `IQ1_M` / `IQ1_S` de referencia | no disponible | Disponible en Hugging Face |
| OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED | safetensors (base) | no disponible | no disponible | Disponible en Hugging Face |

## Limitaciones y advertencias

- El modelo es una cuantizacion agresiva: la media de 1,6458 bpw en expertos enrutados implica perdida de precision respecto al modelo base, aunque se haya protegido con block-LDLQ, refit `svh` y asignacion RCO.
- No se han publicado evaluaciones de calidad ni benchmarks; la degradacion real en tareas concretas no esta medida en la informacion disponible.
- Requiere un runtime especifico (exllamav3 1.6 o project-maya) y no es compatible con los motores habituales de inferencia (llama.cpp, vLLM, TGI, Ollama) segun la informacion disponible.
- El despliegue necesita almacenamiento de alta capacidad y ancho de banda (solo el tier IQ1_M completo con Vision, DSpark y Engram ronda 290 GB de archivos; el repo total son 609,0 GB), ademas de offload a RAM y streaming de Engram desde SSD.
- Ids y licencias del modelo base: la model card del cuantizador no detalla restricciones adicionales del base OBLITERATUS; la licencia declarada del repo es MIT, pero conviene verificar la del modelo base antes de uso comercial.
- Idiomas soportados no disponibles; el calibrado menciona texto multilingue, pero no hay lista declarada.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- La variante `IQ1_S/` aparece como planificada, no disponible; la carpeta documentada con datos reales es `IQ1_M/`.
- El estado del repo es muy reciente (actualizado el 29 de diciembre de 2026) y no tiene likes ni historial de uso amplio; puede haber cambios de formato o layout.

## Enlaces

- [Hugging Face: 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8](https://huggingface.co/4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-RCO-INT8)
- [Modelo base: OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED](https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED)
- [Perfil RCO de referencia: ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF)
