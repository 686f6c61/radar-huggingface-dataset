# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw-BASALT es un paquete cuantizado derivado de `abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw`, una variante afinada de la serie Gemma 4 de 12.000 millones de parámetros en su version instruct. Lo publica el usuario `abliter8-ai` en Hugging Face con fecha del 24 de diciembre de 2026, empaquetado en el formato BASALT, una libreria propia del autor para distribuir pesos cuantizados con metadatos y sumas de comprobacion embebidas.

El objetivo del paquete es doble: por un lado, reducir el espacio en disco de un modelo de 12B a traves de la cuantizacion heredada del checkpoint padre (FITQ2 a 2,5 bits por peso), y por otro, ofrecer una distribucion verificable que incluya el manifiesto `SHA256SUMS` para comprobar la integridad de todos los ficheros descargados. El peso nativo del repositorio es de 14,0 GB, con un contenido de 13,004 GiB en pesos, y se compone de 1 tensor en BF16, 666 en F32 y 329 en F8_E4M3.

El proyecto es relevante en el contexto de despliegues en hardware con VRAM limitada, donde la cuantizacion a 2,5 bits permite acercar un modelo de 12B a configuraciones de una sola GPU consumidora. La disponibilidad es muy incipiente (0 descargas, 0 likes en el momento de la ficha) y la documentacion del autor se limita a describir el empaquetado y advertencias de calidad, sin resultados de generacion ni de velocidad medidos sobre GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la serie Gemma 4 de 12B; el paquete es un empaquetado BASALT de pesos cuantizados) |
| Parametros totales | 12.000 millones (segun la denominacion "12B" del modelo) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 a 2,5 bits por peso (herencia del modelo padre); el paquete contiene 1 tensor BF16, 666 F32 y 329 F8_E4M3 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | BASALT (formato nativo de la libreria `basalt`) |
| Tamano del repositorio | 14,0 GB (13,004 GiB de pesos) |
| Modelo base | `abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw` |
| Milestone | creado el 2026-12-24T21:25:43Z, actualizado el 2026-12-24T21:26:53Z |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre los datos de entrenamiento del modelo en la informacion proporcionada. La model card del paquete BASALT no describe el transformer subyacente, no indica el numero de tokens de entrenamiento, ni menciona si hubo etapas de RLHF, DPO u otro ajuste por preferencias. La etiqueta `base_model:finetune` en los metadatos confirma que existe un ajuste fino previo sobre el checkpoint `abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw`, que a su vez deriva de la serie Gemma 4 de 12B en su version instruct.

La innovacion tecnica documentada se limita al empaquetado: BASALT incrusta metadatos y sumas de comprobacion en cada seccion del contenedor, verificables mediante el lector nativo de la libreria. El autor advierte que la codificacion nativa puede afectar a la calidad y que las puntuaciones de perplexity y KL del checkpoint padre aplican unicamente a ese checkpoint, no al paquete BASALT, lo que deja sin medir el impacto real de la cuantizacion FITQ2 a 2,5 bpw sobre la generacion.

## Capacidades

- Generacion de texto en un modelo de 12B de la serie Gemma 4 en su version instruct; no se detallan capacidades especificas en la model card.
- Capacidad de seguir instrucciones (sufijo `-it` en el nombre del modelo base).
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Capacidad operativa adicional del paquete: verificacion de integridad mediante `sha256sum -c SHA256SUMS`.

## Casos de uso

- Despliegue en GPU consumidora de gama alta: el paquete ocupa 13,004 GiB de pesos nativos, por lo que encaja en tarjetas con 24 GB de VRAM como la RTX 4090 siempre que el runtime y la KV cache se dimensionen con margen; adecuado para prototipos e investigacion local del checkpoint cuantizado.
- Prototipado de asistentes conversacionales en entorno de investigacion: el modelo base es un instruct de 12B, apto para pruebas de generacion en un unico servidor con GPU, evitando el coste de un nodo multi-GPU.
- Distribucion reproducible en entornos academicos: el manifiesto `SHA256SUMS` y las sumas de comprobacion por seccion permiten verificar la integridad de la descarga antes de ejecutar el modelo, un requisito frecuente en entornos con controles de procedencia.
- Evaluacion comparativa de cuantizaciones: el paquete citado sirve como objeto de estudio para medir el impacto de FITQ2 a 2,5 bpw frente al checkpoint padre (BF16 o de mayor precision) en tareas de generacion, dado que el autor avisa de que las metricas del padre no se transfieren.
- Investigacion sobre alineacion y comportamiento de modelos abliterados: el linaje del checkpoint base (`abliter8-ai`) sugiere un ajuste orientado a suprimir comportamientos de rechazo; util para estudiar efectos de la abliteracion en combinacion con cuantizacion agresiva, siempre que se respete la licencia aplicable.
- Bases para un servido interno con motores compatibles con BASALT: si el runtime nativo de la libreria `basalt` esta disponible, el paquete puede integrarse en un endpoint interno de generacion; la velocidad y la latencia sobre GPU objetivo no estan medidas segun el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la generacion y la velocidad sobre GPU objetivo permanecen sin medir ("Generation and speed on a target GPU remain unmeasured") y que las puntuaciones de perplexity y KL del checkpoint padre no aplican al paquete BASALT.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,004 GiB de pesos nativos como minimo, mas memoria para buffers de runtime y la KV cache (ciede del contexto, que no esta documentado). Una estimacion prudente situa el minimo operativo en torno a 14-16 GB de VRAM para contextos cortos.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para una unica tarjeta con margen; A100 40/80 GB y H100 80 GB para despliegues con contexto largo o concurrencia.
- Cabe en GPU consumidora: si, previsiblemente en tarjetas de 24 GB, dado el tamano de los pesos; el margen para KV cache queda condicionado al contexto que se configure.
- Opciones de despliegue: lectura nativa mediante la libreria `basalt` (unico runtime documentado por el autor). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato BASALT no es GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles; el autor indica que no se han medido sobre GPU objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw-BASALT | 12B (segun nombre) | no disponible | FITQ2 2,5 bpw (paquete BASALT) | no disponible | Hugging Face, 0 descargas |
| abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw | 12B (segun nombre) | no disponible | FITQ2 2,5 bpw | no disponible | Hugging Face (modelo padre declarado) |
| Gemma 4 12B instruct (checkpoint original) | 12B (segun nombre) | no disponible | BF16 / FP16 | no disponible en esta informacion | no disponible en esta informacion |

No se dispone de datos de rendimiento ni de comparativas oficiales dentro de la informacion proporcionada; los modelos citados se listan por su relacion directa de linaje (padre y origen de la serie), no por comparacion de benchmarks.

## Limitaciones y advertencias

- El autor reconoce que "la codificacion nativa puede cambiar la calidad" del modelo respecto al checkpoint padre; no hay perplexity, KL ni evaluaciones de tarea que lo cuantifiquen.
- Las puntuaciones de perplexity y KL publicadas por el modelo padre aplican solo a ese checkpoint, no a este paquete BASALT.
- No hay mediciones de generacion ni de velocidad sobre GPU objetivo; el rendimiento real es desconocido.
- Licencia no especificada en la informacion disponible; no se puede confirmar el uso comercial sin consultar la licencia del modelo base en Hugging Face.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue en espanol.
- Contexto maximo no documentado; los requisitos de KV cache y el coste por peticion son inciertos.
- Formato BASALT exclusivo de la libreria `basalt`; la compatibilidad con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) no esta garantizada.
- El linaje sugiere un ajuste de tipo abliteracion (supresion de rechazo); puede incrementar el riesgo de generar contenido sensible o inapropiado para produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; propio de modelos cuantizados a 2,5 bpw, aunque no hay mediciones en esta informacion.
- Repositorio con 0 descargas y 0 likes; autor sin traccion documentada, lo que reduce la confianza en el mantenimiento y en la verificacion comunitaria.
- Se recomienda verificar la descarga ejecutando `sha256sum -c SHA256SUMS` en el directorio de descarga antes de su uso.

## Enlaces

- Hugging Face (paquete BASALT): https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw-BASALT
- Modelo padre: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw
- Perfil del autor: https://huggingface.co/abliter8-ai
- Libreria `basalt`: no disponible en la informacion proporcionada
- Paper del formato BASALT: no disponible en la informacion proporcionada
- Demo o repositorio adicional: no disponible en la informacion proporcionada
