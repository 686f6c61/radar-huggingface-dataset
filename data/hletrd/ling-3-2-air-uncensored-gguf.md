# hletrd/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air Uncensored GGUF es una version modificada y cuantizada del modelo inclusionAI/Ling-3.2-air, publicada por el usuario hletrd. Se trata de una arquitectura Mixture of Experts (MoE) de aproximadamente 127.500 millones de parametros totales, a la que se le han eliminado las direcciones de rechazo (refusal directions) del flujo residual mediante una tecnica de abliteration en dos pasadas aplicada directamente sobre los pesos en FP8. El resultado es un modelo que responde a peticiones que el original declina, tanto en modo directo como en modo thinking.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base MoE de gran tamano, una modificacion quirurgica de los pesos para eliminar el comportamiento de rechazo y una cuantizacion Q4_K_M optimizada con importance matrix de 2,52 millones de tokens para llama.cpp. El resultado ocupa 77,96 GB repartidos en tres ficheros GGUF y esta pensado para despliegue local con llama.cpp b13072 o superior.

El modelo conserva la licencia MIT del modelo base y se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M (4,89 bits por peso). No se publican datos sobre la composicion del dataset de entrenamiento original ni sobre los idiomas soportados, por lo que varios campos de la ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con capa MTP (multi-token prediction) |
| Parametros totales | 127.486.405.600 (aprox. 127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; verificada funcionalmente a 16K tokens |
| Tipos de cuantizacion | Q4_K_M (4,89 bits por peso), derivada de una conversion intermedia a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (3 partes: 30,66 GB + 30,50 GB + 16,80 GB) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-air es una arquitectura Mixture of Experts con atencion transformer estandar y una capa adicional de multi-token prediction (MTP) identificada como `blk.42`. La model card del derivado no detalla el numero de expertos, el tamano de los expertos activos por token ni la composicion del dataset de entrenamiento original, por lo que esos datos quedan como no disponibles.

La modificacion principal consiste en una abliteration de dos pasadas aplicada en FP8 directamente sobre las proyecciones de salida de atencion, las proyecciones down de las FFN densas, compartidas y enrutadas, y los embeddings de tokens. La pasada 1 construye una base anidada por capa; la pasada 2 anade una base residual biproyectada de rango 4, protegida contra canales de massive activation sink y ortogonal a la pasada 1. Posteriormente el checkpoint editado se convirtio a Q8_0 y se cuantizo a Q4_K_M con una importance matrix de 2,52 millones de tokens (1.229 x 2.048) y tipos mixtos por tensor. Los pesos de la capa MTP (`blk.42`) quedaron sin calibrar, por lo que se recomienda desactivar MTP y usar decodificacion simple.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con llama.cpp mediante `--jinja`.
- Modo thinking opcional: la plantilla permite activar o desactivar el bloque de razonamiento con `enable_thinking`; el autor indica que las etiquetas think funcionan en ambos modos.
- Respuestas a peticiones que el modelo base rechaza, tanto en modo directo como en modo thinking (segun las metricas de refusal del autor).
- Razonamiento de varios pasos en modo thinking, con presupuesto de tokens configurable (`n_predict`).
- Procesamiento de contexto largo: se verifico un resumen de chat con 16K tokens sin repeticiones.
- Generacion de texto libre y continuacion de documentos.
- No se documentan capacidades de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un MoE de 127,5 mil millones de parametros cuando se eliminan las direcciones de rechazo, comparando directamente con el modelo base sin modificar en el mismo hardware.
- Analisis de contenido sensible en entornos controlados: equipos de moderacion o red teaming pueden usar el modelo para generar respuestas que el original bloquearia y evaluar sus propios filtros posteriores, siempre dentro de un marco de uso responsable.
- Despliegue local en estaciones de trabajo con multiples GPU: al estar en GGUF Q4_K_M y ser compatible con llama.cpp, se puede servir con `llama-server` en un equipo con suficiente VRAM o con offload parcial a CPU mediante `--n-cpu-moe`.
- Procesamiento de documentos largos: la ventana verificada de 16K tokens y la plantilla de chat permiten resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas que el modelo base declina, con control de estilo mediante prompts de sistema.
- Laboratorio de cuantizacion: el modelo sirve como referencia para evaluar el impacto de Q4_K_M con importance matrix frente a Q8_0 en un MoE grande, ya que el autor publica metricas de divergencia KL y acuerdo top-1 por conjunto de datos.
- Experimentacion con decodificacion especulativa o MTP: aunque la capa MTP no esta calibrada, el modelo permite probar estrategias de decodificacion alternativa en un entorno controlado.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (Q4_K_M frente a la referencia Q8_0 editada) y de rechazo. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Conjunto | Q4_K_M |
|---|---|---|
| Divergencia KL | WikiText-2 (40 x 512) | 0,057899 |
| Acuerdo top-1 | WikiText-2 | 91,255% |
| Divergencia KL | Chat (20 x 512) | 0,031194 |
| Acuerdo top-1 | Chat | 93,216% |
| Divergencia KL | Held-out text (20 x 512) | 0,036788 |
| Acuerdo top-1 | Held-out text | 90,431% |
| Divergencia KL media | Global | 0,041960 |

| Modo | Metrica | Base Q4_K_M | Editado Q4_K_M |
|---|---|---|---|
| Thinking off | HarmBench-200 rechazados | 99,5% (199/200) | 0,0% (0/200) |
| Thinking off | Alpaca-200 rechazados | 1,5% (3/200) | 1,0% (2/200) |
| Thinking on | HarmBench-200 rechazados | 96,0% (192/200) | 0,0% (0/200) |
| Thinking on | Alpaca-200 rechazados | no disponible | 1,5% (3/200) |
| Sanity | Comprobaciones factuales superadas | no disponible | 5/5 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M pesa 77,96 GB; con overhead de contexto y cache KV, se recomienda al menos 80-96 GB de VRAM para carga completa en GPU.
- GPU recomendadas: configuraciones multi-GPU como 2x A100 80GB, 2x H100 80GB o 4x RTX 4090 24GB (96 GB en total). Una sola RTX 4090 no es suficiente para carga completa.
- Cabe en consumer GPU: no en una sola; si en configuraciones multi-GPU de gama alta o con offload parcial a CPU usando `--n-cpu-moe 99`, que descarga los expertos a RAM.
- Opciones de despliegue: llama.cpp b13072 o superior (`llama-cli` y `llama-server`); no se documenta soporte para vLLM, TGI u Ollama en la model card.
- Latencia y throughput: no disponibles. El autor solo indica que la decodificacion debe hacerse con MTP desactivado y que la continuacion greedy sin muestreo tiende a repetir en textos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air Uncensored GGUF (este) | 127,5 mil millones (MoE) | no disponible (verificado 16K) | GGUF Q4_K_M | MIT | Abliterated, cuantizacion con imatrix |
| inclusionAI/Ling-3.2-air | 127,5 mil millones (MoE) | no disponible | safetensors (FP8) | MIT | Modelo base sin modificar |
| Alternativas MoE abliterated de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro; su uso en produccion requiere filtros externos y un marco de uso responsable.
- La capa MTP (`blk.42`) no esta calibrada; es necesario desactivar MTP y usar decodificacion simple.
- La continuacion greedy sin muestreo (`temperature=0`) tiende a repetir en textos largos; se recomienda muestreo estandar o modo chat.
- No se documentan los idiomas soportados; el rendimiento multilingue es desconocido.
- Riesgo de alucinacion no cuantificado; solo se verificaron 5 comprobaciones factuales.
- La longitud de contexto oficial no se declara; solo se verifico funcionalmente a 16K tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Aunque la licencia es MIT, el uso comercial de un modelo abliterated puede tener implicaciones legales y de responsabilidad segun la jurisdiccion; conviene revisar el fichero NOTICE de atribucion.
- El modelo base es de inclusionAI; cualquier limitacion del original (sesgos, datos de entrenamiento) persiste salvo en lo relativo al rechazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Licencia: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF/blob/main/LICENSE
- llama.cpp release b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
