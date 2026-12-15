# loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom

## Resumen

ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom es un paquete de runtime para AMD Loom publicado por el usuario loom-draft, que empaqueta el checkpoint GGUF Qwen3.8-27B-Omnimerge-v6-MTP (cuantizacion Q4_K_M) del proyecto ManniX-ITA en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta loom-port. No es un modelo nuevo ni un fine-tune: los pesos son los del GGUF original sin modificar, y el aporte del repositorio es la portabilidad del checkpoint al stack de ejecucion Loom sobre ROCm/hrx-system.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parametros con capacidad multimodal (imagen de entrada) y soporte de decodificacion especulativa MTP (multi-token prediction) segun la nomenclatura del checkpoint original. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una unica peticion concurrente.

Su relevancia es acotada pero tecnica: sirve como prueba de concepto de ejecucion de modelos GGUF de gran tamano sobre aceleradores AMD (gfx1151, Ryzen AI Max+ 395 "Strix Halo") mediante Loom, y documenta de forma transparente el estado de las puertas de correccion frente a llama.cpp. El repositorio tiene 0 descargas y 0 likes, fue creado el 15 de diciembre de 2026 y su tamano declarado es de 0,0 GB, por lo que debe considerarse un borrador de runtime ("draft runtime") no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), segun nomenclatura del checkpoint base; detalles no disponibles |
| Parametros totales | 27.000 millones (27B), segun el nombre del checkpoint base |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Decodificacion especulativa | no aplicable en este paquete (el checkpoint base incluye MTP) |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la soporta) |
| Entrada/salida de audio | no aplicable |
| API | `/v1/chat/completions` estilo OpenAI |
| Tool calling | no determinado |
| Razonamiento / etiquetas think | no determinado |
| Esfuerzo de razonamiento | no determinado |
| Muestreo (sampling) | no determinado |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: la model card solo describe el proceso de generacion del paquete Loom a partir del GGUF `Qwen3.8-27B-Omnimerge-v6-Q4_K_M.gguf` del repositorio ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF (commit `6061f1c`). Los programas `.loom` se generaron con loom-port (commit `40c6eb6cf9`), compilado contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios, sin ningun LLM en el bucle de generacion.

La arquitectura del modelo base se infiere unicamente de su nombre: familia Qwen3.8, 27B parametros, variante "Omnimerge-v6" y "MTP" (multi-token prediction, empleada habitualmente para decodificacion especulativa). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de atencion. En el plano del runtime, el paquete si documenta dos decisiones tecnicas relevantes: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` para reservar el pool de memoria completo por adelantado en lugar de crecimiento elastico. La decodificacion especulativa figura como "no aplicable" en este paquete, pese a que el checkpoint base lleva MTP en el nombre.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens (las pruebas de referencia del proyecto cubren documentos de 1k a 32k).
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Capacidad multimodal de imagen: el modelo upstream la soporta, pero Loom no la implementa; la puerta `vision` del proyecto figura como "not yet re-measured".
- Tool calling: estado "not determined"; existe una puerta `agent` de bucle multi-turno con llamadas a herramientas, pero sin medicion registrada.
- Razonamiento y etiquetas think: estado "not determined"; existe una puerta `agent_think_off` para el bucle de herramientas con razonamiento desactivado, tambien sin medir.
- Decodificacion especulativa: no aplicable en este paquete.
- Audio (entrada/salida): no aplicable.
- Multilingue: no disponible; la model card no declara idiomas.
- Concurrencia: 1 peticion simultanea; existe una puerta `consistency` para verificar que peticiones concurrentes dan la misma salida que aisladas, sin evidencia registrada.

## Casos de uso

- Evaluacion de Loom sobre AMD Strix Halo: el paquete permite medir el rendimiento y la correccion de un modelo de 27B en cuantizacion Q4_K_M sobre gfx1151 (Ryzen AI Max+ 395) frente a llama.cpp, que es el objetivo declarado del proyecto. Es adecuado porque expone comandos reproducibles (`loom-fetch`, `loom-serve`) y un `REPORT.md` con el metodo de medicion.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom` permite servir el modelo desde un cliente local con interfaz OpenAI; util para prototipos de chat local en equipos con GPU AMD.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer datos o responder preguntas sobre documentos de hasta 32k tokens, rango que las puertas `golden` y `kl` del proyecto usan explicitamente como referencia.
- Pruebas de correccion de kernels: las puertas `kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits` y `decision` permiten comparar token a token la salida de Loom con llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de kernels generados para AMD.
- Investigacion de runtime alternativo a llama.cpp: para desarrolladores que quieran validar un backend ROCm/hrx-system en lugar de llama.cpp o vLLM, el paquete ofrece un caso de uso real con un modelo de 27B y una configuracion de memoria fija reproducible.
- Generacion de codigo y razonamiento conversacional: el modelo base Qwen3.8 de 27B es de proposito general y puede usarse para asistencia de codigo y matematicas, pero en este paquete las capacidades de tool calling, razonamiento y muestreo estan sin determinar, por lo que no es apto para produccion sin validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete "are not yet re-measured" en Strix Halo (gfx1151), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco se proporcionan datos de MMLU, HumanEval, GSM8K ni latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27B parametros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso de los pesos ronda los 15-16 GB, mas overhead de contexto para 40.960 tokens, pero la model card no publica la cifra.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el comando de ejemplo usa `--device=amdgpu://`.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD ROCm/hrx-system, no a NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; Strix Halo es un SoC con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade. La model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Latencia y throughput: no disponibles; no se han remedido en Strix Halo.
- Configuracion de memoria: `--pool_backing=fixed` reserva el pool completo al arranque; `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU y consume CPU mientras hay trabajo en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom | 27B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Borrador de runtime, 0 descargas, puertas sin medir |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF (checkpoint base) | 27B | no disponible | GGUF | no disponible en la informacion | Fuente del paquete, commit `6061f1c` |
| llama.cpp (runtime de referencia) | no aplica | no disponible | GGUF | MIT (proyecto) | Referencia usada por las puertas de correccion del paquete |

No se dispone de datos de rendimiento comparativo entre el paquete Loom y llama.cpp para este checkpoint, ya que las mediciones en Strix Halo no se han vuelto a realizar. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos, y es necesario compilar `loom-serve` desde ese commit concreta.
- Sin evidencia de correccion: todas las puertas de calidad (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; la propia model card indica que una puerta sin ejecucion registrada no constituye evidencia.
- Capacidades clave sin determinar: tool calling, razonamiento (etiquetas think), esfuerzo de razonamiento y muestreo aparecen como "not determined", lo que impide garantizar comportamiento en agentes o en produccion.
- Sin vision: aunque el modelo upstream soporta entrada de imagen, Loom no la implementa en este paquete.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe cargas de trabajo de alto rendimiento.
- Repositorio sin validacion de la comunidad: 0 descargas, 0 likes, creado y actualizado el mismo dia (15 de diciembre de 2026), tamano declarado de 0,0 GB.
- Idiomas no declarados: no se puede asumir soporte multilingue ni calidad en castellano.
- Sesgos y riesgo de alucinacion: no disponibles; no hay informacion sobre evaluaciones de sesgo ni tasas de alucinacion del modelo base.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del checkpoint base ManniX-ITA no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Dependencia de hardware concreto: las mediciones y la configuracion estan orientadas a AMD Strix Halo (gfx1151); no hay datos para otras GPU.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom
- Checkpoint base GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
