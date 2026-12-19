# janantos/translategemma-12b-it-loom

## Resumen

`janantos/translategemma-12b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF cuantizado `translategemma-12b-it.Q4_K_M.gguf`, derivado a su vez de `mradermacher/translategemma-12b-it-GGUF`. El modelo subyacente es TranslateGemma 12B instruct, un modelo de traduccion multimodal (texto e imagen a texto) de la familia Gemma de Google, orientado a traduccion profesional entre idiomas con soporte de entrada de imagen para traducir texto contenido en fotografias.

El paquete esta pensado para ejecutarse sobre GPU integrada AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el runtime Loom y `loom-serve`, que expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia radica en que demuestra la ejecucion de un modelo de 12B en cuantizacion Q4_K_M sobre hardware AMD de consumo con memoria unificada, con mediciones de rendimiento frente a llama.cpp ROCm y un techo roofline calculado para 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.

La ficha se centra en el paquete de despliegue y en el modelo base; los datos no documentados en la informacion disponible se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma; detalles de capas y atencion no disponibles) |
| Parametros totales | 12B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | Al menos 32k tokens (se miden escenarios de decode y prefill a 32k; limite maximo no disponible) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (el prompt de ejemplo usa ingles a checo; el modelo se presenta como traductor profesional multilingue) |
| Licencia | MIT |
| Formato de pesos | GGUF (dentro de un paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

El modelo subyacente es TranslateGemma 12B instruct, de la familia Gemma, con arquitectura transformer y capacidad multimodal de entrada (image-text-to-text): acepta texto e imagenes y produce texto. El paquete Loom no modifica el checkpoint GGUF: lo sirve tal cual con un preset de ejecucion para AMD Strix Halo, incluyendo opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El unico detalle tecnico de entrenamiento inferible es el formato de prompt estructurado que espera la plantilla de chat: campos `source_lang_code`, `target_lang_code` y `text` o `image`, con instrucciones de traducir solo el texto y omitir explicaciones, simbolos y pictogramas. No hay cabeza MTP ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Traduccion de texto entre idiomas mediante plantilla estructurada con codigos de idioma de origen y destino.
- Traduccion de texto contenido en imagenes (OCR implicito orientado a traduccion): recibe una imagen y devuelve solo la traduccion del texto visible.
- Generacion de texto instructiva en formato chat multi-turno.
- API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Entrada multimodal texto + imagen (image-text-to-text).
- Tool calling: no aplicable segun la model card.
- Modo de razonamiento o thinking: no aplicable segun la model card.
- Esfuerzo de razonamiento configurable: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Capacidades multilingues: el modelo esta disenado para traduccion multilingue, pero la lista concreta de idiomas no esta disponible.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo procesa documentos de hasta 32k tokens (prefill medido a 32k) y devuelve solo la traduccion, lo que permite integrarlo en pipelines de localizacion sin postprocesado de explicaciones.
- Traduccion de texto en capturas y fotografias: la entrada de imagen permite extraer y traducir rotulos, menus o carteles directamente, ignorando simbolos y pictogramas segun la instruccion de la plantilla.
- Servicio de traduccion autoalojado en estacion de trabajo AMD: con `loom-serve` sobre Ryzen AI Max+ 395 se obtiene una API OpenAI-compatible para equipos de desarrollo sin GPU dedicada.
- Atencion al cliente multilingue: conversaciones multi-turno con contexto de hasta 32k tokens para traducir y responder mensajes de usuarios en varios idiomas.
- Traduccion por lotes en servidor con concurrencia: el paquete reporta mediciones de 4 streams en paralelo (techo roofline de 119,1 tok/s agregados), adecuado para procesar colas de textos cortos.
- Evaluacion de rendimiento de runtimes: el paquete incluye metodologia comparativa frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts, util para decidir motor de inferencia en Strix Halo.
- Traduccion de contenido visual en flujos de accesibilidad: convertir texto de imagenes a otro idioma para lectores de pantalla o interfaces localizadas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Incluye unicamente mediciones de rendimiento del runtime Loom frente al techo roofline en AMD Ryzen AI Max+ 395 (228 GB/s, 44 TFLOP/s sostenidos a 85 W). Las columnas de llama.cpp, margen y porcentaje de roofline aparecen sin valores medidos ("—"), por lo que solo se reproducen los techos roofline:

| Metrica | Roofline (tok/s) | Loom medido | llama.cpp medido |
|---|---|---|---|
| Decode, prompt corto | 31,3 | no disponible | no disponible |
| Decode, contexto 2k | 29,4 | no disponible | no disponible |
| Decode, contexto 32k | 23,4 | no disponible | no disponible |
| Prefill, documento 1k | 1999,1 | no disponible | no disponible |
| Prefill, documento 2k | 1963,8 | no disponible | no disponible |
| Prefill, documento 8k | 1928,5 | no disponible | no disponible |
| Prefill, documento 16k | 1885,0 | no disponible | no disponible |
| Prefill, documento 32k | 1803,6 | no disponible | no disponible |
| 4 streams, decode agregado | 119,1 | no disponible | no disponible |
| Decodificacion especulativa | n/a | n/a | n/a |

Metodologia declarada: mismo GGUF, mismo runner y job de DevLab, mismos prompts; Loom con espera activa; llama.cpp ROCm con argumentos de servidor no registrados; sin barrido de ajuste en ningun motor; margen de +-3 % considerado empate.

## Requisitos de hardware

- VRAM/memoria: el checkpoint es Q4_K_M de 12B; la memoria necesaria exacta no esta disponible. El paquete esta orientado a memoria unificada de AMD Ryzen AI Max+ 395 (Strix Halo) con `--pool_backing=fixed`.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151), con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W segun el roofline del paquete.
- GPU consumer: no hay datos de ejecucion en NVIDIA consumer; el paquete Loom esta disenado para AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` (instalacion con pipx), `loom-fetch` para descargar el paquete y `loom-serve` para servir la API; el GGUF subyacente puede ejecutarse tambien con llama.cpp ROCm segun la comparativa.
- Latencia y throughput: solo techos roofline (31,3 tok/s decode en prompt corto; 23,4 tok/s a 32k; 1999,1 tok/s prefill a 1k; 119,1 tok/s agregados con 4 streams). Mediciones reales de Loom y llama.cpp no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| janantos/translategemma-12b-it-loom | 12B | al menos 32k | Traduccion texto/imagen, paquete Loom para AMD | MIT | Hugging Face (0 descargas, 0 likes) |
| mradermacher/translategemma-12b-it-GGUF | 12B | no disponible | Mismo checkpoint en GGUF, para llama.cpp | no disponible | Hugging Face |
| TranslateGemma 12B instruct (original) | 12B | no disponible | Modelo base de traduccion multimodal | no disponible | no disponible en la informacion |

No hay datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La plantilla de chat espera contenido estructurado (`source_lang_code`, `target_lang_code`, `text`/`image`) que la API OpenAI-style no transporta; hay que enviar el turno ya renderizado como texto plano, lo que complica la integracion con clientes estandar.
- El paquete esta optimizado para AMD Strix Halo con Loom; en otras GPU o runtimes el rendimiento y la compatibilidad no estan documentados.
- No hay resultados de benchmarks de calidad de traduccion (BLEU, COMET, etc.) en la informacion disponible.
- Riesgo de alucinacion en la traduccion de imagenes: la instruccion pide ignorar simbolos y pictogramas, pero no hay evaluacion publicada de fidelidad.
- La lista de idiomas soportados no esta disponible; el ejemplo solo cubre ingles a checo.
- Las mediciones de rendimiento del paquete estan incompletas (columnas de Loom y llama.cpp vacias), por lo que las cifras roofline son techos teoricos, no rendimiento observado.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar subidos o ser de reciente creacion; conviene verificar la disponibilidad antes de usarlo en produccion.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base original no esta confirmada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/janantos/translategemma-12b-it-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/translategemma-12b-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
