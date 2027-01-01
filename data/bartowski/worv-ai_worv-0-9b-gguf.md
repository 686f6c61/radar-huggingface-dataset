# bartowski/worv-ai_WoRV-0-9B-GGUF

## Resumen

WoRV-0-9B es un modelo de visión-lenguaje orientado al control de robots en simulación, desarrollado por worv-ai. Se trata de un ajuste fino del checkpoint base WoRV-0-9B-Base, que a su vez deriva de Qwen3.5-9B, y está diseñado para leer fotogramas de cámara junto con retroalimentación de pose a lo largo de episodios multi-turno, generar un plan y emitir un comando de texto para el gripper.

La ficha que nos ocupa es la cuantización GGUF realizada por bartowski mediante llama.cpp (release b13868) con calibración imatrix, lo que permite ejecutar el modelo en hardware de consumo y en entornos donde no hay GPU de gran memoria. El pipeline declarado es image-text-to-text y el modelo está etiquetado como compatible con endpoints.

Su relevancia actual radica en que lleva la robótica encarnada a un formato portable y ejecutable localmente, con licencia Apache 2.0, cuantizaciones desde bf16 (18,41 GB) hasta Q4_0 (5,60 GB) y soporte de decodificación especulativa MTP. El conteo de descargas y likes en el Hub es 0 en el momento de la consulta, lo que indica una publicación muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.197.093.888 segun metadatos del Hub; la model card indica 10B en el checkpoint de origen |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: no se indica número de capas, tipo de atención, ni composición del dataset de entrenamiento. Lo que sí consta en la model card es que 9B o 10B es un modelo de chat visión-lenguaje ajustado a partir de WoRV-0-9B-Base, que deriva de Qwen3.5-9B, especializado en control robótico en simulación. El modelo recibe texto e imagen (con el proyector multimodal en un archivo mmproj separado) y produce una salida textual estructurada como plan seguido de comando de gripper.

Como innovaciones técnicas documentadas aparecen la decodificación especulativa mediante MTP (multi-token prediction), la cuantización imatrix realizada con llama.cpp b13868, y una plantilla de prompt con etiquetas think para el modo de razonamiento. La plantilla con definiciones de herramientas emplea el formato XML de tool_call con bloque function, lo que sugiere entrenamiento o soporte para function calling. No se documentan fases de RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto con razonamiento activable mediante etiquetas think.
- Comprensión de imagen para entrada vision-lenguaje, mediante archivo mmproj.
- Control de robot en simulación: lectura de fotogramas de cámara y retroalimentación de pose para episodios multi-turno.
- Planificación seguida de acción: el modelo escribe un plan y luego un comando de texto para el gripper.
- Soporte de tool calling y function calling con el formato XML documentado.
- Capacidad de agente y razonamiento multi-paso dentro de un episodio.
- Compatible con endpoints HTTP.
- Soporte multiidioma: no disponible en la información proporcionada.

## Casos de uso

- Control de un manipulador robótico en simulación: el modelo consume la imagen de cámara y el estado de pose en cada turno y emite el siguiente comando de gripper, funcionando como política de alto nivel en episodios de RoboMME o LIBERO.
- Agente de planificación en un bucle de control: se integra en un ciclo donde el modelo descompone el objetivo en pasos y cada paso se traduce en una acción para el simulador, aprovechando la salida en dos fases (plan y comando).
- Investigación en robótica encarnada: se puede servir en local con llama.cpp para experimentar con políticas que combinan razonamiento lingüístico y percepción visual, sin necesidad de infraestructura en la nube.
- Evaluación comparativa en benchmarks de manipulación: su etiquetado RoboMME y LIBERO indica que está pensado para medirse en suites de simulación, y permite validar cuantizaciones frente a bf16 para medir degradación.
- Integración en pipelines de investigación de IA multimodal: al ser compatible con endpoints, puede conectarse a un servidor local para experimentos con tool calling sobre las acciones disponibles.
- Prototipado de asistentes para tareas de laboratorio con visión: su combinación de imagen y texto permite prototipar un asistente que describe la escena y sugiere la siguiente operación al operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; añadir memoria para el proyector multimodal, la caché KV y la imagen): desde ~5,6 GB en Q4_0 o Q4_K_S hasta ~9,8 GB en Q8_0 y ~18,4 GB en bf16.
- GPU recomendadas: H100 o A100 para bf16 y cuantizaciones altas; L40S o A6000 para Q6 y Q8; RTX 4090 (24 GB) para cualquier cuantización hasta Q8_0 con margen.
- Cabe en GPU de consumo: sí. Q4_K_M (5,94 GB) y Q4_K_S (5,62 GB) caben en tarjetas de 8 GB; Q5_K_M (7,02 GB) y Q6_K (7,93 GB) caben en 12 GB; Q8_0 (9,79 GB) en 12-16 GB.
- Opciones de despliegue: llama.cpp (versión b13868 o posterior), servidores compatibles con GGUF y endpoints HTTP; Ollama y otros runners basados en llama.cpp pueden cargarlo, si bien la model card cita llama.cpp como referencia. No se documenta soporte para vLLM con GGUF ni para TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| worv-ai/WoRV-0-9B-GGUF (presente) | ~9,2-10B | no disponible | Apache 2.0 | GGUF, llama.cpp |
| worv-ai/WoRV-0-9B | ~10B (checkpoint de origen) | no disponible | Apache 2.0 | safetensors presumiblemente, no detallado |
| Qwen3.5-9B (base arquitectónica) | ~9B | no disponible | no disponible en esta información | no disponible |

Los modelos comparables de robótica encarnada con licencia permisiva y cuantización local no aparecen en la información proporcionada; la comparativa se limita al linaje del propio modelo.

## Limitaciones y advertencias

- El modelo se entrena o ajusta para control de robot en simulación; no hay evidencia en la información disponible de transferencia a un robot físico real.
- No se dispone de longitud de contexto documentada, lo que impide planificar episodios largos con un límite conocido; hay que fijarlo en el runtime de llama.cpp.
- No se documenta el idioma principal de entrenamiento ni el comportamiento multilingüe.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fiabilidad fuera de los benchmarks de manipulación mencionados.
- Las etiquetas de razonamiento (think) y el formato de tool calling son parte del contrato de prompt; usarlos de forma incorrecta puede degradar la salida.
- El repositorio GGUF ocupa 143,3 GB en total por incluir todas las variantes; descargar solo el archivo deseado.
- La licencia Apache 2.0 permite uso comercial con atribución de aviso de copyright y sin garantías de indemnización frente a infracción de patentes o marcas; conviene revisar las condiciones exactas del texto de la licencia.
- Las cuantizaciones inferiores a Q4 pueden degradar la precisión del comando de gripper en tareas sensibles; la card recomienda Q4_K_M como opción por defecto.
- Sin datos de benchmarks ni de sesgos conocidos en la información disponible.

## Enlaces

- [Cuanto GGUF: bartowski/worv-ai_WoRV-0-9B-GGUF](https://huggingface.co/bartowski/worv-ai_WoRV-0-9B-GGUF)
- [Modelo base: worv-ai/WoRV-0-9B](https://huggingface.co/worv-ai/WoRV-0-9B)
- [Release de llama.cpp b13868 usada para la cuantizacion](https://github.com/ggml-org/llama.cpp/releases/tag/b13868)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp/)
- [Q4_K_M (5,94 GB)](https://huggingface.co/bartowski/worv-ai_WoRV-0-9B-GGUF/blob/main/worv-ai_WoRV-0-9B-Q4_K_M.gguf)
- [bf16 (18,41 GB)](https://huggingface.co/bartowski/worv-ai_WoRV-0-9B-GGUF/blob/main/worv-ai_WoRV-0-9B-bf16.gguf)
- [Q8_0 (9,79 GB)](https://huggingface.co/bartowski/worv-ai_WoRV-0-9B-GGUF/blob/main/worv-ai_WoRV-0-9B-Q8_0.gguf)
