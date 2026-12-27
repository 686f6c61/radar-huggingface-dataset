# kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion de 4 bits de inclusionAI/Ling-3.0-flash, el modelo MoE de inclusionAI convertido a formato GGUF por el usuario kingjones777 mediante su motor de inferencia Super Roc, disenado especificamente para las GPU integradas Strix Halo de AMD (Ryzen AI Max+ 395, gfx1151). El modelo base emplea la arquitectura bailingmoe3 con 127.486.405.600 parametros totales, 43 bloques y una ventana de contexto nativa de 262.144 tokens, de la que la configuracion de ejemplo carga 131.072.

El repositorio se identifica explicitamente como "research build": no es la build de servicio del autor, sino la mitad "sin proteccion de la cabeza" de una pareja emparejada con el objetivo de medir el coste de proteger el LM head. El archivo final ocupa 68,02 GB con una media de 4,27 bits por peso usando el formato ROCmFP4 (ftype 106) propio de AMD, que no esta soportado por llama.cpp mainline, Ollama ni LM Studio: requiere una build compatible con ROCmFPX.

Su relevancia reside en que demuestra que un modelo de 127.000 millones de parametros puede ejecutarse a 44,99 tok/s de generacion y 453,3 tok/s de procesamiento de prompt en un unico Ryzen AI Max+ 395 con 128 GB de memoria unificada, algo que hasta ahora exigia hardware de centro de datos. Es, ademas, un caso de estudio sobre el impacto del nivel de cuantizacion del LM head en la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE, transformer) con capa MTP en blk.42 |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo); 131.072 cargados en la configuracion de ejemplo |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso), Q5_K, Q8_0, FP32; ftype 106 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (938 tensores) |

Desglose de precision declarado por el autor:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---|---|
| Expertos, cabeza draft integrada, atencion, capas recurrentes, cabeza de salida, expertos compartidos, capas feed-forward | ROCmFP4 | 4,25-4,5 | 67,50 GB |
| Embedding de entrada | Q5_K | 5,5 | 0,28 GB |
| Routers, capas recurrentes, cabeza draft integrada | FP32 | 32 | 0,22 GB |
| Cabeza draft integrada | Q8_0 | 8,5 | 14 MB |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-flash, un transformer de mezcla de expertos (MoE) identificado internamente como `bailingmoe3`, con 43 bloques y una capa de prediccion multi-token (`nextn_predict_layers = 1`, cabeza MTP en `blk.42`). El checkpoint cuantizado conserva ademas una cabeza draft integrada en Q8_0 y capas recurrentes en FP32 para mantener estabilidad numerica, mientras que el grueso de los pesos (expertos, atencion, feed-forward y cabezas compartidas) va en ROCmFP4. ROCmFP4 es un formato de 4 bits disenado para GPU AMD que emplea una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso).

No hay informacion disponible sobre los datos de entrenamiento del modelo base: numero de tokens, composicion del corpus, procesos de RLHF o DPO, ni innovaciones tecnicas del entrenamiento. La unica decision tecnica documentada en esta build es la ausencia de `--output-tensor-type`, que deja `output.weight` en Q4_0_ROCMFP4_FAST (tipo 101, 4 bits) en lugar del Q6_K de la build de servicio; `token_embd.weight` permanece en Q5_K. La build de servicio protege la cabeza y rinde 30,7 tok/s frente a los 32,0 tok/s de esta build, con 116 MB adicionales, una diferencia medida de 1,3 tok/s.

## Capacidades

- Generacion de texto conversacional, razonamiento general y generacion de codigo (se midio un throughput medio de 41,6 tok/s en dos prompts de codigo).
- Soporte de tool calling y function calling: la medicion del autor registra 7/8 herramientas en modo obligatorio y 7/8 en modo automatico.
- Modo de razonamiento con etiquetas think, desactivado por defecto en el comando de ejemplo y activable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Decodificacion especulativa mediante la cabeza draft MTP integrada (desactivada en las mediciones publicadas: "Drafter: off").
- Cache de prompt eficaz: en el segundo turno se reutilizaron 6.972 de 6.996 tokens.
- Ventana de contexto larga de hasta 262.144 tokens nativos.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Vision y audio: no disponibles.

## Casos de uso

- Asistente local de programacion en estacion de trabajo: con 41,6 tok/s en generacion de codigo y una ventana de 131.072 tokens cargada, el modelo puede mantener el contexto completo de un repositorio mediano y responder peticiones de refactorizacion o autocompletado sin salir del equipo.
- Motor de agentes con tool calling sobre GPU integrada: la tasa de 7/8 en llamadas a herramientas permite construir agentes de varios pasos (busqueda web, ejecucion de comandos, consulta a API) en un portatil con Ryzen AI Max+ 395 sin depender de la nube.
- Analisis de documentos extensos: los 262.144 tokens de contexto permiten cargar manuales tecnicos, contratos o expedientes completos y hacer preguntas con recuperacion de informacion en una sola pasada.
- Evaluacion comparativa de cuantizaciones: es el proposito explicito de esta build; sirve para cuantificar el efecto de degradar el LM head a 4 bits frente a la build de servicio con Q6_K, lo que resulta util a equipos que calibran recetas de cuantizacion propias.
- Prototipado rapido de aplicaciones de chat: el servidor expuesto en `127.0.0.1:8080` con nombre de modelo servido permite pruebas end-to-end en local con compatibilidad de endpoints.
- Investigacion sobre decodificacion especulativa con MTP: la cabeza draft en `blk.42` facilita experimentos sobre aceleracion de generacion en hardware RDNA.
- Inferencia offline en entornos sin conectividad o con requisitos de privacidad estrictos: la ejecucion local evita enviar datos sensibles a servicios externos.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.0 (release candidate), una peticion a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 124 s |
| Prompt tok/s (p1k) | 453,3 |
| Prompt tok/s (p8k) | 203,8 |
| Generacion tok/s (p1k) | 44,99 |
| Generacion tok/s (p8k) | 40,0 |
| Generacion de codigo tok/s | 41,6 (media de 2 prompts) |
| Tool calls (obligatorio / automatico) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 6.972 / 6.996 |
| Contexto cargado | 131.072 tokens |
| Drafter | off |
| Decode (comparativa build de servicio) | 32,0 t/s frente a 30,7 t/s |

Tamano: 68.020.249.248 bytes (68,01 GB), 4,27 BPW; sha256 `f7eff54932de653b7ac2b1ee04d0f5d0d9c26a94b484bbcea07a110fef6588e8`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria: 68,02 GB de pesos; el autor ejecuta la carga completa en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU objetivo: Strix Halo (gfx1151). Builds de vista previa disponibles para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas para esas chips.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- No cabe en GPU de consumo con 24 GB (RTX 4090) en esta cuantizacion; requeriria offload masivo a RAM o cuantizaciones adicionales no publicadas.
- Despliegue: Super Roc (`superroc serve --host 127.0.0.1 --port 8080 llm --model ... --context 131072 -t 0 --presence-penalty 0 --think off`), integracion con Lemonade (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`). No es compatible con llama.cpp mainline, Ollama ni LM Studio; se necesita una build de llama.cpp con soporte ROCmFPX.
- Latencia y throughput: ver la tabla de rendimiento; carga inicial de 124 s, 453,3 tok/s de prompt en p1k, 44,99 tok/s de generacion en p1k, 40,0 tok/s en p8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN | 127,49 B | 262.144 | ROCmFP4, ftype 106, GGUF | MIT | Strix Halo y otras RDNA con ROCmFPX |
| Ling-3.0-flash-ROCmFP4-STRIX_LEAN (build de servicio del mismo autor) | 127,49 B | 262.144 | ROCmFP4 con LM head en Q6_K | MIT | Strix Halo |
| inclusionAI/Ling-3.0-flash (base) | 127,49 B | 262.144 | safetensors de precision original | no disponible en esta busqueda | GPU de centro de datos |

Nota: no se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento bruto frente a modelos de tamano similar.

## Limitaciones y advertencias

- La cabeza LM en 4 bits (Q4_0_ROCMFP4_FAST) es un riesgo de calidad real segun el autor, que ha observado caidas de 4/5 a 1/5 en sus propias evaluaciones con cabezas sin proteger. No debe usarse para servir a usuarios finales.
- "Research" designa la receta de cuantizacion, no una modificacion del modelo: los pesos y el alineamiento son los de inclusionAI/Ling-3.0-flash. No es uncensored ni ablated.
- Requiere una build de llama.cpp compatible con ROCmFPX; llama.cpp mainline, Ollama y LM Studio no pueden cargar estos tipos de tensor.
- La etiqueta de tamano del Hub puede mostrar cifras distintas porque Hugging Face aun no reconoce los tipos de tensor ROCmFP4.
- Sesgos del modelo base, idiomas no soportados y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Rendimiento en gfx1100/gfx1101/gfx1102/gfx1103/gfx1150/gfx1152/gfx1200/gfx1201 sin publicar; el autor pide reportes en la issue #4 del repositorio de Super Roc.
- Licencia MIT: permite uso comercial, pero no hay garantia de calidad adecuada para produccion en esta build.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF
- Build de servicio recomendada para ejecutar el modelo: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: inclusionAI/Ling-3.0-flash (referido en los metadatos del Hub)
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes de hardware AMD: https://github.com/kingjones30/superroc/issues/4
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
