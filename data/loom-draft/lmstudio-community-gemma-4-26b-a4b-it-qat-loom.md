# loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom` es un paquete de ejecucion Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `lmstudio-community/gemma-4-26B-A4B-it-QAT-GGUF`, en su variante `gemma-4-26B-A4B-it-QAT-Q4_0.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime `ROCm/hrx-system`. El modelo subyacente es Gemma 4 26B-A4B en modo instruct y con cuantizacion consciente de cuantizacion (QAT), es decir, una arquitectura MoE con 26B de parametros totales y 4B activos.

El objetivo del paquete no es el modelo en si, sino ofrecer una ruta de despliegue optimizada para GPU AMD integrada Strix Halo (gfx1151, Ryzen AI Max+ 395), con servidor compatible con la API OpenAI `/v1/chat/completions`. Es relevante ahora porque permite ejecutar un MoE de 26B en hardware de consumo AMD sin depender de CUDA ni de llama.cpp, aunque el estado del proyecto es explicitamente de borrador: el runtime publicado (hrx-loom 0.3.0) y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y correctitud aun no se han vuelto a medir en Strix Halo.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos ausentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo subyacente Gemma 4; los detalles internos de capas no estan disponibles en la informacion proporcionada |
| Parametros totales | 26B (segun el nombre del checkpoint) |
| Parametros activos | 4B (segun el nombre del checkpoint, `A4B`) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; el contexto nativo del modelo base no esta disponible) |
| Tipos de cuantizacion | Q4_0 (QAT, cuantizacion consciente de cuantizacion); el paquete se distribuye como programas Loom generados a partir del GGUF Q4_0 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`gemma-4-26B-A4B-it-QAT-Q4_0.gguf`); empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 26B-A4B-it-QAT, un transformer de tipo mixture-of-experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, en version instruct y con cuantizacion consciente de cuantizacion (QAT). La QAT implica que el modelo se entreno teniendo en cuenta la cuantizacion a Q4_0, de modo que la perdida de calidad frente al modelo en precision completa es menor que en una cuantizacion post-entrenamiento equivalente. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El paquete Loom en si no modifica el checkpoint: `loom-port` genera programas `.loom` y un `weights.loom` a partir del GGUF original, junto con `tokenizer.json`, `llm_config.json` e `info.json`. El runtime `hrx-loom` expone un servidor HTTP con API estilo OpenAI. Las capacidades de decodificacion especulativa y de razonamiento se marcan como no aplicables o no determinadas en la model card, y la entrada de imagen y audio no estan soportadas por Loom aunque el modelo original si las tenga.

## Capacidades

- Generacion de texto en modo chat mediante `/v1/chat/completions` con formato compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada de que funcione.
- Razonamiento / thinking: estado "not determined"; el esfuerzo de razonamiento se marca como no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo original si la soporta).
- Entrada y salida de audio: no soportada por Loom (el modelo original si la soporta).
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en equipos con AMD Strix Halo (Ryzen AI Max+ 395): el paquete se sirve con `loom-serve` o Lemonade y expone una API compatible con OpenAI, lo que permite conectar clientes tipo Continue, Open WebUI o scripts propios sin GPU NVIDIA.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de gran extension en una sola pasada.
- Generacion y revision de codigo en local: el modelo instruct de 26B con 4B activos es adecuado para autocompletado y explicacion de codigo en entornos de desarrollo sin conexion, siempre que se acepte la ausencia de evidencia sobre tool calling.
- Prototipado de agentes y pipelines de IA: la API OpenAI permite sustituir un endpoint remoto por el local durante el desarrollo; no obstante, el estado "not determined" de tool calling obliga a validar el bucle de herramientas antes de usarlo en produccion.
- Evaluacion de rendimiento de runtimes AMD: el paquete incluye `REPORT.md` y `info.json` con la metodologia de medicion y las puertas de correctitud de `loom-benchmark`, por lo que sirve como banco de pruebas para comparar Loom frente a llama.cpp en gfx1151.
- Demostraciones offline y entornos con requisitos de privacidad: al ejecutarse integramente en local sobre hardware de consumo, es apto para prototipos donde los datos no pueden salir de la maquina.
- Investigacion sobre cuantizacion QAT: al usar el GGUF Q4_0 QAT sin modificar, permite comparar la calidad de la cuantizacion consciente frente a cuantizaciones post-entrenamiento en el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo "not yet re-measured" y que las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aun no tienen ejecucion registrada para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un MoE de 26B en Q4_0 requiere del orden de 14-16 GB solo para pesos, pero este dato no aparece en la model card y debe considerarse una estimacion no verificada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete esta generado contra `ROCm/hrx-system` y la ruta de dispositivo es `amdgpu://`.
- Compatibilidad con GPU NVIDIA o consumer GPU convencionales: no disponible; el paquete Loom esta orientado a AMD.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con Bazel, ya que hrx-loom 0.3.0 no sirve estos programas) o Lemonade mediante `lemonade pull loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom` (tambien pendiente de soporte en la version publicada).
- Ajustes de ejecucion recomendados en la model card: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput estimados: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it-QAT (Loom, este paquete) | 26B totales / 4B activos | 40.960 tokens (preset Loom) | MIT | `.loom` + GGUF Q4_0, runtime hrx-loom | Borrador; gates y rendimiento sin medir |
| Gemma 4 26B-A4B-it-QAT-GGUF (lmstudio-community) | 26B totales / 4B activos | No disponible | MIT | GGUF Q4_0, llama.cpp / LM Studio | Checkpoint de origen del paquete |
| Modelos MoE de tamano similar en GGUF | No disponible | No disponible | No disponible | GGUF | No disponible |

La unica comparativa directa posible con la informacion disponible es frente al checkpoint GGUF original de lmstudio-community, del que este paquete deriva sin modificaciones: la diferencia es el runtime (Loom frente a llama.cpp) y las limitaciones de funcionalidad de Loom (sin vision ni audio, tool calling y muestreo sin determinar). No se dispone de datos de rendimiento comparativo en Strix Halo.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` en el commit `c78994a957` contra `ROCm/hrx-system` en `4804a0259e`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: ninguna de las puertas de `loom-benchmark` tiene ejecucion registrada para este paquete; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: la model card indica que los resultados en Strix Halo no se han vuelto a medir.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Sin vision ni audio: Loom no soporta entrada de imagen ni de audio aunque el modelo original si lo haga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Contexto limitado a 40.960 tokens por peticion en el preset; el contexto nativo del modelo base no se especifica.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue sin validacion previa.
- Sesgos y riesgo de alucinacion: no hay informacion especifica en la model card; al tratarse de un modelo de lenguaje instruct, persisten los riesgos habituales de alucinacion y sesgo, agravados por la cuantizacion Q4_0.
- Licencia MIT declarada en el paquete; el uso comercial esta permitido por la licencia, pero deben verificarse las condiciones del modelo base Gemma 4 y del checkpoint de lmstudio-community.
- Dependencia de hardware AMD: la ruta `amdgpu://` y el runtime `hrx-system` estan orientados a Strix Halo (gfx1151); no hay informacion sobre otros dispositivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
