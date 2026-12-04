# cooler8/Gemma-4-yejintuning6

## Resumen

`cooler8/Gemma-4-yejintuning6` es un ajuste fino del modelo multimodal `VIDraft/JGOS-31B-VID`, que a su vez deriva de `google/gemma-4-31B-it`. Lo publica el usuario independiente cooler8 y su objetivo declarado es maximizar el rendimiento en evaluaciones de coreano nativo (KMMLU-Pro, KoBALT, CLIcK) manteniendo el recuento de parametros por debajo de los 30.000 millones. El modelo conserva las 60 capas del transformer de texto original sin eliminar ninguna y reduce el ancho de las capas MLP (intermediate_size = 20608) mediante una adaptacion de anchura basada en Cholesky-Wanda.

La innovacion principal que declara el autor es una fusion selectiva de capas: las capas inferiores y medias (L0-L31) proceden de un ajuste puro en coreano con DPO anclado, mientras que las capas superiores (L40-L59) provienen de una mezcla (`soup`) de dos variantes de DPO orientadas a razonamiento y seguimiento de instrucciones, con una transicion coseno suave en L32-L39. Segun la model card, esta separacion superaditiva rompe el techo local de 0,680 en el compuesto de siete materias (`kai7_strict` = 0,6817) y supera al modelo padre sin comprimir (31,27B) en KMMLU-Pro.

El modelo se distribuye cuantizado en FP8 dinamico con `compressed-tensors` (31,39 GB en 7 shards de safetensors) y esta pensado para inferencia con vLLM. La licencia es Apache 2.0, aunque conviene revisar las condiciones del modelo base de Google. El pipeline declarado es image-text-to-text, si bien la configuracion de vision se reduce a 2 capas y el ejemplo de uso desactiva explicitamente las entradas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4), 60 capas de texto, vision_config con 2 capas |
| Parametros totales | 29.901.352.796 (29,9014B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa max_model_len=8192) |
| Tipos de cuantizacion | FP8_DYNAMIC via compressed-tensors (31,39 GB, 7 shards) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` a traves de `VIDraft/JGOS-31B-VID` y mantiene la geometria completa de 60 capas de transformer de texto. La reduccion de parametros hasta 29,9B se logra adaptando el ancho de las capas MLP (`intermediate_size = 20608`) mediante una tecnica de Cholesky-Wanda con regresion multi-ridge, calibrada sobre 86.302 tokens coreanos con balance de licencias; el error relativo medio del MLP reportado es del 1,2403%. Tambien se omite el peso de `lm_head` atado.

El entrenamiento posterior combina tres fases: DPO anclado en coreano puro sobre las capas L0-L31 (variante `v4R2B_dpo_r16`, con 0% de "translationese" segun el autor), una mezcla coseno continua en L32-L39 para preservar la fase, y una mezcla de dos variantes DPO (`0,50x v4A_dpo_r16 + 0,35x v4B_lndpo_r32`, denominada `v4C_soup_5050`) en L40-L59 orientada a IFEval verificable, STEM duro y vectores MuSR. La plantilla de chat fija `enable_thinking=false` por defecto en la primera linea. El autor declara cero contaminacion verificada contra un indice de 13-gramas de 1.170.030 entradas sobre 14 benchmarks de evaluacion.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con enfasis declarado en conocimiento nativo coreano (KMMLU-Pro, KoBALT).
- Seguimiento de instrucciones verificable (IFEval-Ko) y razonamiento multi-paso (Ko-MuSR).
- Razonamiento STEM de dificultad alta (Hard-STEM-500) y tareas de sentido comun (Com2).
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque la configuracion de vision se limita a 2 capas y el ejemplo oficial desactiva imagenes, video y audio (`limit_mm_per_prompt` a 0).
- Modo de pensamiento desactivable mediante `enable_thinking` en la plantilla de chat.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta comportamiento agentico multi-paso mas alla del razonamiento MuSR.

## Casos de uso

- Evaluacion de conocimiento normativo coreano: el modelo responde preguntas sobre instituciones y derecho coreano (por ejemplo, competencias del Tribunal Constitucional) con buen rendimiento en KMMLU-Pro, adecuado para prototipos de asistentes legales internos.
- Atencion al cliente en coreano: conversaciones multi-turno con contexto moderado (el ejemplo usa 8192 tokens) y baja tasa de "translationese", util para empresas que operan en Corea.
- Generacion y validacion de instrucciones en coreano: el alto IFEval-Ko (0,8275 estricto) lo hace apto para pipelines que necesitan que el modelo respete formatos y restricciones verificables.
- Razonamiento STEM en coreano: resolucion de problemas de matematicas y ciencia de dificultad alta (Hard-STEM-500 = 0,79) para herramientas educativas o de tutoria.
- Clasificacion y respuesta a preguntas de opcion multiple: su rendimiento en KMMLU-Pro y CLIcK lo hace util para sistemas de evaluacion automatica o generacion de examenes.
- Razonamiento de sentido comun y multi-paso: tareas que requieren inferencia encadenada (Ko-MuSR) en asistentes de productividad en coreano.
- Despliegue en infraestructura con vLLM: el formato FP8 dinamico y los 31,39 GB permiten servirlo en una sola GPU de 40-80 GB con `gpu_memory_utilization` alto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la evaluacion local `eval8` (8.209 items):

| Benchmark | Items | Puntuacion |
|---|---|---|
| KMMLU-Pro | 2.822 | 0,7197 |
| CLIcK | 1.995 | 0,9825 |
| Ko-MuSR | 750 | 0,7427 |
| Com2-main(ko) | 500 | 0,7860 |
| KoBALT-700 (strict / relaxed) | 700 | 0,6543 / 0,6586 |
| IFEval-Ko (prompt_strict / mean4) | 342 | 0,8275 / 0,8546 |
| Hard-STEM-500 | 500 | 0,7900 |
| Multi-Marker-600 | 600 | 0,8133 |
| Compuesto kai7_strict / kai7_mean4 | 8.209 | 0,6817 / 0,6855 |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 31,39 GB, por lo que se necesita al menos una GPU con 40 GB (A100 40GB, L40S, A6000) para cargar los pesos con margen para KV cache.
- GPU recomendadas: A100 80GB, H100 80GB o L40S 48GB para produccion; A100 40GB para pruebas con contexto reducido.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantizacion adicional a 4 bits, que no se distribuye en el repositorio.
- Opciones de despliegue: vLLM es el unico documentado oficialmente (con `limit_mm_per_prompt` a 0 para desactivar modalidades). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning6 | 29,9B | no disponible | Apache 2.0 | FP8, especializado en coreano, benchmarks solo del autor |
| VIDraft/JGOS-31B-VID (padre) | 31,27B | no disponible | no disponible | Sin comprimir; KMMLU-Pro 0,7172 segun el autor |
| google/gemma-4-31B-it (base) | ~31B | no disponible | Gemma (terminos propios) | Modelo generalista multimodal de Google |

No se dispone de datos de benchmarks independientes para establecer comparaciones fiables con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Todos los benchmarks son autoevaluados por el autor en un conjunto local (`eval8`); no hay validacion independiente ni comparacion con el modelo base en las mismas condiciones.
- El modelo esta especializado en coreano; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- La capacidad multimodal esta muy reducida (vision_config de 2 capas) y el ejemplo oficial desactiva imagenes, video y audio; no debe asumirse un comportamiento multimodal robusto.
- Riesgo de alucinacion no cuantificado; el autor no reporta tasas de factualidad fuera de los benchmarks citados.
- Aunque la licencia del repositorio es Apache 2.0, el modelo deriva de Gemma 4 de Google, cuyos terminos de uso pueden imponer restricciones adicionales para uso comercial; conviene revisarlos antes de desplegar en produccion.
- El checkpoint solo se distribuye en FP8 dinamico; no hay versiones GGUF ni de menor precision, lo que limita el despliegue en hardware de consumo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines agenticos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning6
- Modelo base intermedio: https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
