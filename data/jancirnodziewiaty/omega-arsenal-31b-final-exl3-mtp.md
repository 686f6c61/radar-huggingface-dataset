# jancirnodziewiaty/Omega-Arsenal-31B-Final-exl3-mtp

## Resumen

Omega-Arsenal-31B-Final-exl3-mtp es un paquete de cuantizacion en formato exl3 del modelo base ReadyArt/Omega-Arsenal-31B-Final, publicado por el usuario jancirnodziewiaty. Incluye los pesos cuantizados del modelo en dos variantes (4.0 y 2.5 bits por peso) y un drafter MTP (multi-token prediction) de 4 capas derivado de google/gemma-4-31B-it-assistant, convertido tambien a exl3. El objetivo es permitir la ejecucion del modelo de 31B en GPUs de consumo (24 GB y 16 GB de VRAM) con decodificacion especulativa activada y contexto de aproximadamente 131k tokens.

La relevancia de este repositorio es practica: no se trata de un modelo nuevo, sino de un shelf de cuantizacion optimizado para exllamav3 que reduce el peso de ~62 GB en precision completa a 17.7 GiB (4bpw) o 12.6 GiB (2.5bpw), anadiendo un drafter de 0.31 GiB para acelerar la generacion mediante MTP. El repo ocupa 32.9 GB en total (incluyendo todas las variantes) y fue creado el 6 de diciembre de 2026.

No se dispone de informacion sobre la arquitectura interna del modelo base, su licencia, idiomas soportados ni datos de entrenamiento en la informacion proporcionada. Toda la documentacion disponible se centra en el formato de cuantizacion y el procedimiento de carga con exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 31B; el drafter MTP es un head de 4 capas) |
| Parametros totales | ~31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | ~131k tokens (con MTP drafting, segun la model card) |
| Tipos de cuantizacion | exl3 4.0 bpw (scale mul 1) y exl3 2.5 bpw (scale mul 1.25) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que hereda la licencia upstream del modelo base) |
| Formato de pesos | safetensors en formato exl3 (shards + index); drafter MTP en exl3 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ReadyArt/Omega-Arsenal-31B-Final ni sus datos de entrenamiento. El nombre sugiere un transformer de 31B de parametros, pero no se confirma en la documentacion proporcionada.

Lo que si se detalla es el componente de decodificacion especulativa: un drafter MTP de 4 capas (0.31 GiB en exl3) derivado del head MTP de google/gemma-4-31B-it-assistant. Este drafter se comparte entre las cuantizaciones basadas en Gemma de la misma serie y no se ajusta por finetune. Su funcion es acelerar la inferencia mediante multi-token prediction, permitiendo que el modelo principal valide varias predicciones por paso. El paquete requiere exllamav3 como loader, y el drafter se adjunta desde la carpeta `mtp-b4/`.

## Capacidades

- Generacion de texto autoregresiva con el modelo base de 31B (capacidades especificas no documentadas).
- Decodificacion especulativa mediante MTP drafter de 4 capas, que acelera la generacion.
- Contexto de aproximadamente 131k tokens con MTP drafting activado.
- Ejecucion en GPUs de consumo gracias a las cuantizaciones de 4.0 y 2.5 bits por peso.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPU de 24 GB: cargar la variante `exl3-4bpw/` (17.7 GiB) en una RTX 4090 o similar y activar el drafter MTP para obtener contexto de ~131k tokens con decodificacion especulativa.
- Inferencia local en GPU de 16 GB: usar la variante `exl3-2.5bpw/` (12.6 GiB) en una RTX 4080 o 4060 Ti de 16 GB, manteniendo el drafter MTP para compensar la perdida de precision con velocidad.
- Despliegue de un asistente de contexto largo: aprovechar los ~131k tokens de ventana para tareas de resumen de documentos extensos, analisis de repositorios o conversaciones multi-turno largas en entornos con VRAM limitada.
- Aceleracion de pipelines de generacion: integrar el par modelo+drafter en exllamav3 para reducir la latencia de generacion en aplicaciones interactivas donde el throughput importa.
- Evaluacion comparativa de cuantizaciones: usar las dos variantes (4bpw y 2.5bpw) para medir el impacto de la cuantizacion en calidad frente a velocidad en un mismo modelo base.
- Prototipado de agentes locales: ejecutar el modelo en estacion de trabajo con GPU consumer para experimentar con flujos agenticos antes de migrar a infraestructura mayor, siempre que el modelo base soporte las capacidades necesarias (no confirmado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para `exl3-4bpw/`: 17.7 GiB de pesos; la model card indica que cabe en una tarjeta de 24 GB (o repartido con 24 GB de VRAM total) con MTP drafting a ~131k de contexto.
- VRAM para `exl3-2.5bpw/`: 12.6 GiB de pesos; cabe en una tarjeta de 16 GB con MTP drafting a ~131k de contexto.
- Drafter `mtp-b4/`: 0.31 GiB adicionales.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para 4bpw; RTX 4080 / RTX 4060 Ti 16 GB para 2.5bpw. No se documentan requisitos para A100/H100.
- Opciones de despliegue: exclusivamente exllamav3 (loader obligatorio segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica referencia es que el MTP drafting permite mantener ~131k de contexto en las VRAM indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-exl3-mtp | ~31B | ~131k (con MTP) | exl3 4.0 / 2.5 bpw | no disponible | Hugging Face (exllamav3) |
| ReadyArt/Omega-Arsenal-31B-Final | ~31B | no disponible | pesos originales | no disponible | Hugging Face |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | no disponible | no disponible | Hugging Face (solo drafter MTP) |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- La licencia no esta especificada en la ficha; la model card indica que los pesos heredan la licencia upstream del modelo base, por lo que es imprescindible consultar la licencia de ReadyArt/Omega-Arsenal-31B-Final antes de cualquier uso comercial.
- El modelo solo es cargable con exllamav3; no hay soporte documentado para otros runtimes (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- La cuantizacion a 2.5 bpw implica perdida de precision frente a 4.0 bpw; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El drafter MTP se comparte entre cuantizaciones basadas en Gemma y no esta ajustado por finetune, por lo que su tasa de aceptacion en este modelo concreto no esta documentada.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades especificas (tool calling, agentes, vision) del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- El contexto de ~131k tokens esta condicionado a la activacion del MTP drafting; sin el drafter, el contexto maximo no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Omega-Arsenal-31B-Final-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Drafter MTP upstream: https://huggingface.co/google/gemma-4-31B-it-assistant
- Loader exllamav3: https://github.com/turboderp-org/exllamav3
