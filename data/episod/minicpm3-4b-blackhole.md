# episod/minicpm3-4b-blackhole

## Resumen

minicpm3-4b-blackhole es un paquete de despliegue ("thin bundle" en formato tt-model v6) que sirve el modelo openbmb/MiniCPM3-4B sobre un unico chip Tenstorrent Blackhole (mesh P150). No es un modelo nuevo: es una adaptacion de inferencia del MiniCPM3-4B de OpenBMB, portada a la pila ttnn y empaquetada por el usuario episod mediante la herramienta tt-orchard. Los pesos no se incluyen en el repositorio; el servidor los descarga desde el repositorio original de OpenBMB con la cuenta de Hugging Face del usuario.

El modelo base es un transformer denso de 4.000 millones de parametros con 62 capas, tamano oculto de 2560 y 40 cabezas de atencion con atencion multi-latente (MLA) en forma absorbida sobre el chip. El paquete expone un servidor compatible con la API de OpenAI sobre uvicorn en el puerto 20130, con decodificacion voraz y una unica peticion simultanea, y una longitud de contexto por defecto de 2048 tokens.

Su relevancia es acotada pero concreta: demuestra que un modelo de 4B puede servirse en hardware acelerador no convencional (Tenstorrent Blackhole) con un rendimiento medido de 33,3 a 33,6 tokens por segundo en decodificacion. Es un paquete comunitario en estado beta, no una release oficial de OpenBMB ni de Tenstorrent, y su utilidad practica esta limitada por el contexto corto, la ausencia de sampling y la falta de validacion en otros hosts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion multi-latente (MLA) absorbida y MLP gated-SiLU; 62 capas, hidden size 2560, 40 cabezas de atencion |
| Parametros totales | 4.000 millones (modelo base MiniCPM3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens por defecto |
| Tipos de cuantizacion | Pesos en bf16; MLP con HiFi2; no se documentan otras cuantizaciones |
| Idiomas soportados | Chino e ingles (segun la model card del modelo base) |
| Licencia | Codigo del bundle: Apache-2.0; pesos: la model card apunta a la MiniCPM Model License, cuyo enlace devolvio 404 el 2026-10-30, por lo que los terminos de los pesos no pudieron verificarse |
| Formato de pesos | Pesos originales de openbmb/MiniCPM3-4B (revision d6b14ddaefdb11c624dd75c3c779549bc90b08cb), convertidos por el bundle; no se distribuyen en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 62 capas con tamano oculto 2560 y 40 cabezas de atencion que emplea atencion multi-latente (MLA) en forma absorbida. El puerto a ttnn implementa esta atencion con el kernel `flash_multi_latent_attention_decode`, una cache paginada y captura del paso de decodificacion como traza (trace), con pesos en bf16 y HiFi2 para el MLP. El prompt se procesa token a token a traves del paso de decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La model card del bundle tampoco detalla innovaciones de entrenamiento; las unicas innovaciones documentadas son de inferencia: atencion multi-latente absorbida, cache paginada, captura de traza y decodificacion voraz exclusiva.

## Capacidades

- Generacion de texto en chino e ingles: chat, redaccion, reescritura y resumen de textos cortos.
- Respuesta a preguntas sobre un documento corto pegado en el contexto (hasta 2048 tokens).
- Primera pasada de bajo coste en pipelines de procesamiento de texto.
- Servidor compatible con la API de OpenAI, lo que facilita la integracion con clientes existentes.
- No se ha validado el soporte de tool calling ni de interprete de codigo (la model card lo declara fuera de alcance y no probado).
- No soporta agentes multi-paso ni razonamiento de contexto largo por la ventana de 2048 tokens.
- Decodificacion voraz unicamente: no hay sampling con temperatura.
- Una sola peticion simultanea: no hay batching concurrente.

## Casos de uso

- Asistente local en un unico chip: el modelo puede mantener conversaciones de chat de turnos cortos en chino o ingles sobre un chip Blackhole, util para entornos con hardware Tenstorrent y sin GPU convencional.
- Redaccion y reescritura de textos breves: borradores de parrafos, correos o notas, aprovechando la generacion de texto del modelo con contexto de 2048 tokens.
- Resumen de documentos cortos: pegar un texto de hasta unos 2000 tokens y obtener un resumen en dos frases, como en la prueba de rendimiento documentada.
- Respuesta a preguntas sobre un documento pegado: cuestionarios sobre un contrato o articulo corto sin necesidad de recuperacion externa.
- Primera pasada de bajo coste en un pipeline: filtrar o clasificar texto de forma aproximada antes de enviarlo a un modelo mayor, reduciendo coste computacional.
- Traduccion chino-ingles o ingles-chino de fragmentos cortos: la prueba de rendimiento incluye una traduccion al frances, aunque el soporte documentado de idiomas es chino e ingles.
- Demostracion tecnica de despliegue en Tenstorrent: validar la pila ttnn y el servidor compatible con OpenAI en un chip P150 antes de escalar a configuraciones mayores.

## Benchmarks y rendimiento

Los unicos datos medidos corresponden al bundle, no al modelo base. Condiciones: 2026-11-08, un chip de una placa p300c en un QuietBox 2, ttnn 0.80.0, numpy 1.26.4, pesos bf16, MLP HiFi2, traza activada, decodificacion voraz, una peticion a la vez, cache de kernels caliente, host compartido con carga media de 5,5 a 10,3.

| Metrica | Valor | Etiqueta | Evidencia |
|---|---|---|---|
| Velocidad de decodificacion (4 prompts, 53-64 tokens de salida, 3 ejecuciones por prompt, 12 en total, contexto 2048) | minimo 33,27 tok/s; mediana 33,50 tok/s; maximo 33,64 tok/s | medido | `bench-ctx2048.json` |
| Prueba de arranque en frio (respuesta "Paris", 12 ejecuciones) | 33,0 a 33,6 tok/s | medido | `bench-from-hub.json` |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card del bundle cita afirmaciones de los autores de MiniCPM3-4B (rendimiento global superior a Phi-3.5-mini-Instruct y GPT-3.5-Turbo-0125, y comparable a modelos de 7B a 9B), pero el bundle no ejecuto esos benchmarks.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (mesh P150: un p150 o un chip de una placa p300c en un QuietBox 2).
- VRAM estimada: no aplica en el sentido convencional; los pesos ocupan aproximadamente 8 GB en la cache de Hugging Face durante la descarga y se convierten una vez en el chip.
- GPU recomendadas: ninguna; el bundle esta disenado exclusivamente para Tenstorrent Blackhole y no se ha validado en otros hosts.
- Cabe en GPU de consumo: no disponible; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: `tt-model serve` (instala el bundle en su propio entorno virtual y lo sirve) o `bash install.sh` seguido de `bash run.sh`; servidor uvicorn en 127.0.0.1:20130 con variables `PORT` y `HOST` configurables.
- Entorno: Python 3.12, ttnn 0.80.0, numpy 1.26.4, torch 2.7.0 en CPU y transformers 5.19.0, con todas las dependencias fijadas con version exacta.
- Latencia y throughput: 33,27 a 33,64 tok/s en decodificacion con cache caliente; el primer arranque descarga los pesos, los convierte, compila kernels y captura la traza, lo que tarda varios minutos.
- En maquinas compartidas es necesario adquirir antes un lease del chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicpm3-4b-blackhole (este bundle) | 4B | 2048 tokens | 1 chip Tenstorrent Blackhole | Codigo Apache-2.0; pesos con terminos no verificados | Paquete comunitario beta, 0 descargas, 0 likes |
| openbmb/MiniCPM3-4B (modelo base) | 4B | no disponible en la informacion proporcionada | GPU convencional | Apache-2.0 en el repositorio, con aviso de MiniCPM Model License para los pesos | Repositorio oficial de OpenBMB |
| Phi-3.5-mini-Instruct | no disponible en la informacion proporcionada | no disponible | GPU convencional | no disponible | no disponible |
| GPT-3.5-Turbo-0125 | no disponible (propietario) | no disponible | API en la nube | propietaria | API comercial |

La comparacion se limita a lo citado en la model card: los autores de MiniCPM3-4B afirman que su rendimiento global supera a Phi-3.5-mini-Instruct y GPT-3.5-Turbo-0125 y es comparable a modelos de 7B a 9B. No se dispone de datos de benchmarks propios para verificar estas afirmaciones.

## Limitaciones y advertencias

- Estado beta: validado solo en un chip de una placa p300c en un QuietBox 2 el 2026-11-08; no se ha validado en otros hosts.
- Contexto limitado a 2048 tokens por defecto, lo que excluye agentes de codigo y trabajo de contexto largo.
- Una sola peticion simultanea: sin batching concurrente, inadecuado para produccion con carga.
- Decodificacion voraz exclusiva: no admite sampling con temperatura ni otras estrategias de decodificacion.
- Tool calling e interprete de codigo no probados y declarados fuera de alcance.
- Idiomas documentados: chino e ingles; el resto no esta garantizado.
- Licencia de los pesos no verificada: el enlace a la MiniCPM Model License devolvio 404 el 2026-10-30 y el repositorio de OpenBMB solo contiene una LICENSE Apache-2.0; hay que comprobar los terminos antes de cualquier uso, incluido el comercial.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez.
- El bundle no distribuye los pesos: requiere una cuenta de Hugging Face y la descarga de aproximadamente 8 GB en el primer arranque.
- El host compartido puede afectar al rendimiento: las mediciones se tomaron con carga media de 5,5 a 10,3.
- Paquete comunitario sin respaldo de OpenBMB ni de Tenstorrent.

## Enlaces

- Repositorio del bundle: https://huggingface.co/episod/minicpm3-4b-blackhole
- Modelo base: https://huggingface.co/openbmb/MiniCPM3-4B
- Repositorio de OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- MiniCPM Model License (enlace devolvio 404 el 2026-10-30): https://github.com/OpenBMB/MiniCPM/blob/main/MiniCPM%20Model%20License.md
- Evidencias de rendimiento: repositorio tt-orchard, carpeta `docs/run-logs/evidence/2026-11-08-minicpm3-can/` y carpeta `evidence/` del bundle
- Los resultados de busqueda web (episod.com, episod.net, episodes-paris.fr) no estan relacionados con este modelo y se descartan.
