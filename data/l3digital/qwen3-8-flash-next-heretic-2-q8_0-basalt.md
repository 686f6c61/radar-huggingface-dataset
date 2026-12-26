# L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt es un paquete de cuantizacion Q8_0 en formato Basalt, publicado por L3Digital el 22 de diciembre de 2026, del modelo Qwen3.8-Flash-Next en su variante "heretic-2" (edicion decensorizada mediante la herramienta Heretic) creada por trohrbaugh. El modelo original es de tipo mixture-of-experts (MoE), desarrollado por el equipo Qwen, con 125 mil millones de parametros totales, 6 mil millones activos, 48 capas y 512 expertos por capa, ademas de una tabla de n-gramas de 51 mil millones de parametros. Su pipeline es image-text-to-text: procesa texto e imagenes.

La relevancia de este paquete reside en que ofrece el modelo completo en un unico archivo de 180,4 GiB (193,7 GB) con los expertos y casi todas las matrices grandes en Q8_0, junto con el codificador de vision y dos "drafters" para decodificacion especulativa (el MTP propio del modelo y DFlash 2 de Inco AI). La ventana de contexto nativa es de 262.144 tokens, uno de los valores mas altos entre los modelos MoE abiertos de su categoria.

Requiere un entorno muy exigente: GPU NVIDIA Blackwell, Basalt 0.10.0 con `--drafter mtp` (el drafter DFlash 2 solo funciona con una compilacion desde fuente que incluya el PR #4251 de Basalt) y suficiente RAM de sistema, ya que el modelo no cabe en una tarjeta de 96 GB y parte de los expertos permanecen en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), 48 capas, 512 expertos por capa, mas tabla de n-gramas; vision encoder incluido |
| Parametros totales | 125B (mas tabla n-grama de 51B) |
| Parametros activos | 6B |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0 (expertos y matrices grandes); vision encoder y drafters incluidos |
| Idiomas soportados | en, zh, multilingue |
| Licencia | qwen-community-1.0 (etiqueta "other") |
| Formato de pesos | Basalt pack (un unico archivo, 180,4 GiB / 193,7 GB) |

## Arquitectura y entrenamiento

El modelo original Qwen3.8-Flash-Next es un MoE de 125B parametros con 6B activos por token, 48 capas y 512 expertos por capa. Incorpora ademas una tabla de n-gramas de 51B parametros. Este paquete concreto es una cuantizacion Q8_0 del checkpoint BF16 de trohrbaugh/Qwen3.8-Flash-Next-heretic-2, que a su vez es una edicion decensorizada del Qwen3.8-Flash-Next mediante Heretic (metodo de "abliteration"/decensoring). No se dispone de informacion sobre los datos de entrenamiento originales, el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO.

Innovaciones tecnicas relevantes de este paquete: decodificacion especulativa con dos drafters (MTP del propio modelo y DFlash 2 de Inco AI) y cuantizacion Q8_0 de expertos y matrices grandes, con los demas tensores mantenidos en los mismos bytes que la variante MXFP8. Fidelidad medida frente al padre BF16: divergencia KL media de 0,0202 (intervalo de confianza del 95 %: 0,0184 a 0,0219) y mismo token mas probable en el 95,4 % de las posiciones.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas multilingues.
- Modo de razonamiento "thinking" activable y desactivable.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Tool calling / function calling (penetrado con el test tool-calling por el autor: 92,0 sobre 100, media de tres ejecuciones).
- Razonamiento de multiples pasos y uso de herramientas en conversaciones agente.
- Generacion de codigo y matematicas (nivel documentado en GM8K y HumanEval, vease Benchmarks).
- Ventana de contexto muy larga de 262.144 tokens, con recuperacion de hechos comprobada hasta 257.474 tokens.
- Decodificacion especulativa con MTP y DFlash 2 (este ultimo solo con compilacion desde fuente).
- Video: no evaluado por el autor.
- Comportamiento decensorizado: sigue rechazando muchas solicitudes (58 de 100 en la prueba del autor con thinking activado); no es un modelo "sin filtros".

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentacion intercalada sin truncamiento, y usar tool calling para consultar sistemas internos o CRM.
- Generacion de codigo en produccion: el modelo obtiene HumanEval 159 de 164 correctos en el paquete Q8_0; su soporte de function calling permite integrarlo en pipelines de CI/CD para revision, generacion de tests o explica el interacutar con APIs.
- Analisis de documentos e imagenes tecnicas: al combinar vision y contexto largo, puede analizar planos, diagramas o capturas de pantalla junto con documentacion extensa (por ejemplo, manuales de miles de paginas).
- Investigacion y analisis legal o cientifico: el contexto de 257K tokens permite ingerir articulos completos o expedientes extensos y mantener coherencia entre secciones.
- Asistencia en entornos multiagente: su soporte de tool calling y razonamiento multi-paso lo hace apto para orquestadores que coordinan agentes, aunque en produccion conviene desactivar o restringir el modo thinking para controlar la latencia.
- Traduccion y generacion multilingue: cubre ingles, chino y multilingue; util para localizacion de contenido con coherencia de terminologia en textos largos.
- Prototipos de investigacion sobre decensoring: su utilidad principal en este paquete es servir como base de estudios comparativos sobre abliteration y sus efectos en refusals y calidad, dado que el autor publica metricas de refusals y fidelidad.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (L3Digital) en Basalt 0.10.0 con `--drafter mtp`:

| Prueba | Resultado Q8_0 | Resultado MXFP8 (variante hermana) |
|---|---|---|
| GPQA Diamond (198 preguntas) | 181 correctas (91,4 %) | 180 correctas |
| GSM8K (primeras 200) | 194 correctas (97,0 %) | 194 correctas |
| HumanEval (164) | 159 correctas (97,0 %) | 161 correctas |
| Tool calling (media de 3 ejecuciones, de 100) | 92,0 | 91,0 |
| Refusals (de 100, juez 1 / juez 2) | 58 / 59 | 58 / 61 |
| Torneo/chequeo de capacidades (22 checks) | 22/22 aprobadas | no disponible |
| Fidelidad frente a BF16 (KL media) | 0,0202 | 0,0257 |
| Mismo token mas probable que el padre | 95,4 % | 94,6 % |

Throughput de generacion medido con MTP: 240 tokens/s tras 0 tokens y 199 tokens/s tras 131.072 tokens (Q8_0); 248 y 219 tokens/s para la variante MXFP8. Memoria pico en RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM y contexto configurado a 262.144 tokens: 96.498 MiB de VRAM.

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU) en la informacion disponible.

## Requisitos de hardware

- Por tamano del paquete (180,4 GiB), no cabe completo en una tarjeta de 96 GB: parte de los expertos permanece en RAM del sistema.
- Configuracion medida por el autor: RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM, cache FP16, contexto 262.144 tokens y una peticion a la vez: 96.498 MiB de VRAM en pico y 55,3 GiB de pesos en RAM, quedando 55.581 MiB de RAM libres tras la carga.
- GPU recomendada: NVIDIA Blackwell (RTX PRO 6000 Blackwell). Otras tarjetas Blackwell como B100/B200 no han sido probadas por el autor.
- En GPU de consumo (RTX 4090, 5090, etc.): no probado; el tamano del paquete y la necesidad de RAM sugieren que no es practico sin multiples GPUs.
- Motor de despliegue: exclusivamente Basalt 0.10.0, con `--drafter mtp`. El drafter DFlash 2 requiere compilar desde fuente con el PR #4251 (fusionado el 24 de diciembre de 2026, sin release).
- Motores alternativos (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato.
- Latencia y throughput estimados: 240 tokens/s con 0 tokens en contexto y 199 tokens/s con 131.072 tokens, con MTP en la configuracion medida (una peticion a la vez).

## Comparativa con modelos similares

| Aspecto | Este paquete (Q8_0, Basalt) | MXFP8 DQ8 (L3Digital) | Basalt original unedited (jesdga) |
|---|---|---|---|
| Descarga | 180,4 GiB | 176,9 GiB | Desde 65,6 GiB |
| Expertos | Q8_0 | MXFP8 | no disponible (varios tamanos) |
| KL frente a BF16 | 0,0202 | 0,0257 | no disponible |
| Memoria pico (262K, 96 GB) | 96.498 MiB | 96.498 MiB | no disponible |
| Pesos en RAM (con 96 GB) | 55,3 GiB | 58,6 GiB | no disponible |
| Velocidad (0 / 131.072 tokens) | 240 / 199 t/s | 248 / 219 t/s | no disponible |
| GPQA Diamond | 181/198 | 180/198 | no disponible |
| HumanEval | 159/164 | 161/164 | no disponible |
| Refusals (juez 1 / 2) | 58 / 59 | 58 / 61 | no disponible |
| Licencia | qwen-community-1.0 | qwen-community-1.0 | qwen-community-1.0 |

## Limitaciones y advertencias

- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones de uso; revisar su texto antes de uso comercial en produccion.
- El paquete es una conversion independiente de L3Digital; no esta respaldada por el equipo Qwen, trohrbaugh, Inco AI ni el autor de Basalt.
- Requiere GPU NVIDIA Blackwell y mucha RAM; en configuraciones mas pequenas no ha sido probado y no hay garantia de funcionamiento.
- Con Basalt 0.10.0, lanzar sin `--drafter mtp` provoca el error `dflash2: meta.dflash2 lacks a setting` porque el motor selecciona DFlash 2 por defecto y no puede ejecutarlo. DFlash 2 solo funciona con una compilacion desde fuente que contenga el PR #4251.
- Aunque es un modelo "uncensored"/abliterated, sigue rechazando solicitudes: 58 de 100 en la prueba del autor con thinking activado (59 con un segundo juez). No es un modelo sin filtros.
- Riesgo de alucinacion inherente a los modelos MoE y a la cuantizacion Q8_0; la fidelidad frente al BF16 es alta pero no perfecta (95,4 % mismo token mas probable).
- Limitacion de idioma: la cobertura documentada es ingles y chino, mas "multilingue"; el rendimiento en otros idiomas no esta evaluado.
- La capacidad de video no ha sido probada.
- Los resultados de GPQA Dimond son de una unica ejecucion (181 de 198); la incertidumbre estadistica no esta detallada.
- Basalt 0.10.0 llena la GPU proporcionada: la memoria medida (96.498 MiB) no es un minimo, es el resultado de una configuracion concreta.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Modelo base (trohrbaugh): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Variante MXFP8 del mismo autor: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Conversion original de jesdga: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Pull request #4251 de Basalt (soporte DFlash 2): https://github.com/jesdga95/basalt/pull/4251
