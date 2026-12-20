# litert-community/Qwen3.5-9B

## Resumen

Qwen3.5-9B en formato LiteRT-LM es la conversion del modelo Qwen/Qwen3.5-9B de Qwen (Alibaba) al formato `.litertlm` para el runtime LiteRT-LM de Google, orientado a inferencia on-device y en el borde (edge). La ficha la mantiene la comunidad `litert-community`, no el autor original del modelo, y distribuye varias recetas de cuantizacion (INT8 y Mixed INT4) con variantes especificas para GPU y CPU segun la version del runtime.

El modelo base es un transformer hibrido de 9B parametros con 32 capas: 24 capas de atencion lineal GatedDeltaNet y 8 capas de atencion completa (una de cada cuatro), con contexto nativo de 262.144 tokens en el checkpoint original, aunque los ficheros LiteRT-LM de esta conversion estan limitados a 4.096 tokens. Qwen3.5 integra entrenamiento vision-lenguaje de fusion temprana y soporta 201 idiomas y dialectos, pero estos ficheros contienen unicamente el decodificador de texto (8.953.803.264 parametros), sin torre de vision ni cabeza de prediccion multi-token.

Es relevante porque permite ejecutar un modelo de 9B con arquitectura hibrida en hardware de consumo (GPU de portatil, movil de gama alta) mediante un runtime especifico de Google, con tasas de decodificacion de 46,1 tok/s en un Mac Studio M4 Max y licencia Apache 2.0, lo que facilita su uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 32 capas, 24 GatedDeltaNet (atencion lineal) y 8 atencion completa; hidden size 4096, intermediate size 12288, 16 cabezas de atencion con 4 KV heads de 256, atencion lineal con 16 key heads y 32 value heads de 128 |
| Parametros totales | 8.953.803.264 en estos ficheros (decodificador de texto); el release completo de Qwen3.5-9B tiene 9.653.104.368 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos en el checkpoint original; 4.096 tokens en estos ficheros LiteRT-LM |
| Tipos de cuantizacion | INT8 (dynamic en pesos fully connected y embedding) y Mixed INT4 (int4 blockwise-32 en pesos fully connected, int8 en embedding y lm_head, 48 proyecciones GatedDeltaNet en float) |
| Idiomas soportados | 201 idiomas y dialectos segun Qwen (no verificado en estos ficheros) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

La arquitectura es la hibrida de Qwen3.5: de las 32 capas, 24 usan atencion lineal GatedDeltaNet, que mantiene un estado recurrente y convolucional de tamano constante, y 8 usan atencion completa con KV cache creciente (una capa de cada cuatro). El vocabulario es de 248.320 tokens con embeddings no atados. Solo las 8 capas de atencion completa acumulan KV cache; las 24 lineales mantienen estado de tamano fijo, lo que reduce drasticamente el coste de memoria en contextos largos.

El modelo base se entreno con fusion temprana vision-lenguaje y escala de reinforcement learning, segun la documentacion de Qwen, pero los ficheros de esta conversion solo incluyen el decodificador de texto, con la misma carga text-only que `Qwen3_5ForCausalLM` en el repositorio original. La conversion se realizo con `litert-torch` (commit 115a1360 con el parche hibrido de Qwen3.5) y se probo en `litert-lm` 0.18.0. Los ficheros con sufijo `gpu_composite_v0190` y `v0200` exportan composites para GPU con activaciones fp32 declaradas y requieren `min_runtime_version` 0.19.0. Las variantes `v0200` convierten los nodos `odml.short_conv_step` a channels-last para mejorar el rendimiento en GPU.

## Capacidades

- Generacion de texto y razonamiento en modo thinking opcional (desactivado por defecto en estos ficheros; se activa con `ThinkingConfig(enable_thinking=True)` o `--thinking true` en la CLI).
- Razonamiento multi-paso en modo thinking, con el razonamiento devuelto en el canal `thought` declarado (etiquetas think) y la respuesta en el texto.
- Codigo y matematicas (el modelo base reporta MMLU-Pro 82,5 e IFEval 91,5 segun Qwen, no verificados en esta conversion).
- Capacidades multilingues: 201 idiomas y dialectos segun Qwen.
- Sin capacidades de vision ni video en estos ficheros: la torre de vision y la cabeza de prediccion multi-token del release original no estan incluidas.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.
- Plantilla de chat basada en la de los ficheros Qwen3.5-4B (plantilla `models/qwen3_5` de LiteRT-LM en commit 87ab9334, con `enable_thinking` a false por defecto y macro de content-parts).

## Casos de uso

- Asistentes on-device en portatil o movil: el modelo cabe en 6,03 GB (Mixed INT4) o 9,17 GB (INT8) y decodifica a 46,1 tok/s en GPU de Mac Studio M4 Max, lo que permite respuestas interactivas sin conexion a la nube en aplicaciones de escritorio o moviles.
- Generacion de codigo local en IDE: con 4.096 tokens de contexto en estos ficheros, es adecuado para autocompletado y explicacion de fragmentos de codigo en entornos de desarrollo sin enviar codigo a servidores externos.
- Procesamiento de documentos y resumenes de longitud media: la ventana de 4.096 tokens permite resumir articulos, correos o informes tecnicos en local, con la ventaja de privacidad de no salir del dispositivo.
- Razonamiento con modo thinking en tareas de matematicas y logica: activando `enable_thinking=True` se obtiene una cadena de razonamiento separada en el canal `thought`, util para depuracion de problemas paso a paso en aplicaciones educativas.
- Clasificacion y extraccion de informacion en pipelines de edge computing: el modelo puede etiquetar textos, extraer entidades o clasificar tickets en dispositivos con GPU integrada, reduciendo costes de inferencia en la nube.
- Traduccion y atencion multilingue en dispositivos: los 201 idiomas declarados por Qwen permiten traduccion y respuesta en varios idiomas en aplicaciones de viaje o soporte local, aunque la calidad no esta verificada en esta conversion.
- Prototipado de agentes conversacionales en entornos de desarrollo: la integracion con LiteRT-LM y la plantilla de chat con content-parts facilitan pruebas de conversaciones multi-turno en local antes de desplegar en produccion.

## Benchmarks y rendimiento

Datos reportados por Qwen para el modelo base (no ejecutados en esta conversion):

| Benchmark | Resultado |
|---|---|
| MMLU-Pro | 82,5 |
| IFEval | 91,5 |

Rendimiento medido en la conversion LiteRT-LM:

| Metrica | Valor |
|---|---|
| Decodificacion Mixed INT4 en GPU (Mac Studio M4 Max, litert-lm 0.18.0) | 46,1 tok/s |
| Mejora Mixed INT4 `v0190` frente a `mixed_int4` en GPU (litert-lm 0.19.2) | +28,7 % en prefill, +24,4 % en decodificacion |
| Prueba basica `run` con ambos ficheros (litert-lm 0.17.1, CPU de Mac) | Respuesta correcta ("Paris") en una ejecucion |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,03 GB para Mixed INT4 `v0200` y 9,17 GB para INT8 `v0200` (tamano de fichero; el consumo real de memoria puede ser algo mayor por estados y activaciones).
- GPU recomendadas: Mac Studio M4 Max (medido a 46,1 tok/s con Mixed INT4), GPU de escritorio con al menos 8-10 GB de VRAM para INT8 o 6-7 GB para Mixed INT4; no se especifican modelos concretos de NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para Mixed INT4; en moviles de gama alta como Galaxy S26 el motor GPU no compilo para una version anterior del fichero Mixed INT4 (segun la model card).
- Opciones de despliegue: runtime LiteRT-LM (CLI y libreria) en versiones 0.17.1, 0.18.0, 0.18.1, 0.19.x y 0.20.0; los ficheros `_v0190` requieren minimo 0.19.0 en GPU; los `_v0200` estan pensados para 0.20.0.
- Latencia y throughput: 46,1 tok/s de decodificacion en GPU de Mac Studio M4 Max con Mixed INT4 (litert-lm 0.18.0); no se documentan latencias de prefill ni throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (LiteRT-LM, esta ficha) | 8,95B (texto) | 4.096 en estos ficheros (262.144 nativo) | 46,1 tok/s en M4 Max GPU; MMLU-Pro 82,5 e IFEval 91,5 (vendor) | Apache 2.0 | Hugging Face, litert-community |
| Qwen3.5-4B (LiteRT-LM) | 4B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face, litert-community |
| Qwen3.5-2B (LiteRT-LM) | 2B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face, litert-community |
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face, litert-community |

La comparativa se limita a la familia Qwen3.5 en el mismo formato LiteRT-LM; no se dispone de datos de benchmarks ni de contexto para los modelos de menor tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Sin vision ni video: la torre de vision y la cabeza de prediccion multi-token del release original no estan incluidas; el modelo solo procesa texto.
- Contexto reducido: 4.096 tokens en estos ficheros frente a los 262.144 nativos del checkpoint original, lo que limita tareas de contexto largo.
- Modo thinking desactivado por defecto: a diferencia del modelo original de Qwen, que piensa por defecto, estos ficheros requieren activacion explicita; con thinking activado el consumo de tokens y la latencia aumentan.
- Compatibilidad estricta de runtime: los ficheros `_v0190` requieren LiteRT-LM 0.19.0 o superior en GPU (en 0.18.1 en GPU responden con texto corrupto); los `_v0200` estan orientados a 0.20.0.
- Fallos documentados en movil: en Galaxy S26 el motor GPU no compilo para una version anterior del fichero Mixed INT4; conviene validar en el dispositivo objetivo.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones de atribucion mas alla de las condiciones estandar de la licencia.
- Los benchmarks MMLU-Pro e IFEval son reportados por el proveedor (Qwen) y no han sido verificados en esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3.5-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversion Qwen3.5-4B en LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-4B
- Conversion Qwen3.5-2B en LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-2B
- Conversion Qwen3.5-0.8B en LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Organizacion LiteRT Community: https://huggingface.co/litert-community
