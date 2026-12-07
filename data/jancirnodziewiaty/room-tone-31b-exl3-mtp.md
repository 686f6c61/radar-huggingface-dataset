# jancirnodziewiaty/Room-Tone-31B-exl3-mtp

## Resumen

Room Tone 31B - exl3 quant + MTP drafter es una publicacion de pesos cuantizados en formato exl3 para el modelo base ReadyArt/Room-Tone-31B, un fine-tune de 31B de parametros. La desarrolla el usuario jancirnodziewiaty como "estanteria" (shelf) de cuantizaciones para el cargador exllamav3, e incluye tanto los pesos cuantizados del modelo como un drafter MTP (multi-token prediction) de 4 capas convertido a exl3. El objetivo es permitir ejecutar un modelo de 31B en GPUs de consumo con 16 GB de VRAM manteniendo decodificacion especulativa mediante el drafter.

El repositorio no contiene el modelo original ni su model card completa: es un artefacto de cuantizacion derivado de un fine-tune de terceros. La informacion disponible se limita a los metadatos del repo, la estructura de carpetas y la model card del autor de la cuantizacion. No se publican datos sobre arquitectura del modelo base, dataset de entrenamiento, idiomas, licencia o benchmarks.

La relevancia actual es practica: demuestra el flujo de trabajo de exllamav3 para cuantizar modelos de 31B a 2,5 bits por peso e incorporar un drafter MTP para acelerar la generacion, un patron util para desplegar modelos grandes en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 31B; el repo solo contiene pesos cuantizados exl3) |
| Parametros totales | 31B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | ~131k tokens (soporte indicado para la variante 2.5bpw con MTP en 16 GB) |
| Tipos de cuantizacion | exl3 a 2,5 bits por peso (scale mul 1.25); drafter MTP en exl3 de 4 capas |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la licencia upstream del modelo base, sin especificar) |
| Formato de pesos | safetensors en formato exl3 (dos shards mas indice); drafter en `mtp-b4/` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ReadyArt/Room-Tone-31B mas alla de su tamano de 31B parametros. El repositorio es una cuantizacion: los pesos originales se han convertido a exl3 a 2,5 bits por peso, un formato de cuantizacion de exllamav3 orientado a inferencia en GPU con bajo uso de VRAM. El autor indica que los pesos derivan del modelo base enlazado y heredan su licencia upstream.

El componente diferencial es el drafter MTP (`mtp-b4/`), una cabeza de 4 capas convertida a exl3 a partir de google/gemma-4-31B-it-assistant. Segun la model card, este drafter es compartido entre las cuantizaciones basadas en Gemma de la misma serie y no se ajusta por fine-tune. Su funcion es la decodificacion especulativa multi-token: el drafter propone varios tokens por paso y el modelo principal los verifica, lo que reduce la latencia de generacion. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto: el modelo base es un modelo de lenguaje de 31B; las capacidades concretas no estan documentadas en este repo.
- Decodificacion especulativa: el drafter MTP de 4 capas permite generar varios tokens por paso para acelerar la inferencia.
- Contexto largo: la variante 2.5bpw soporta hasta ~131k tokens en una GPU de 16 GB con MTP.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Despliegue de un modelo de 31B en GPU de consumo: la cuantizacion a 2,5 bpw (12,6 GiB) permite cargar el modelo en una tarjeta de 16 GB, algo inviable con pesos en fp16 (unos 62 GB) o incluso en 8 bits.
- Generacion de texto con contexto largo en local: con ~131k tokens de ventana y MTP, es adecuado para resumir documentos extensos o mantener conversaciones largas sin salir de una sola GPU.
- Aceleracion de inferencia mediante decodificacion especulativa: el drafter MTP propone tokens que el modelo verifica, reduciendo la latencia por token en cargas interactivas.
- Experimentacion con exllamav3: sirve como referencia practica de como estructurar una cuantizacion exl3 con drafter asociado (carpetas `exl3-2.5bpw/` y `mtp-b4/`).
- Prototipado de asistentes conversacionales en hardware modesto: el modelo puede integrarse en un servidor local con una unica GPU de 16 GB para pruebas de concepto.
- Evaluacion de fine-tunes de terceros: permite probar el fine-tune Room-Tone-31B sin necesidad de infraestructura de gran escala, comparando su comportamiento con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,6 GiB para los pesos del modelo (2,5 bpw) mas 0,31 GiB del drafter; en total en torno a 13 GiB, lo que deja margen para cache KV en una GPU de 16 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB); para mayor contexto o lotes grandes, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, segun el autor, con MTP y ~131k de contexto.
- Opciones de despliegue: exllamav3 (requerido; el formato exl3 no es compatible con llama.cpp, Ollama ni vLLM de forma nativa).
- Latencia y throughput: no disponibles; el autor no publica cifras, aunque el drafter MTP esta pensado para reducir la latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Room-Tone-31B-exl3-mtp (este repo) | 31B | ~131k | exl3 2,5 bpw | no disponible | Cuantizacion con drafter MTP para exllamav3 |
| ReadyArt/Room-Tone-31B (base) | 31B | no disponible | safetensors | no disponible | Fine-tune original sin cuantizar |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | no disponible | no disponible | Origen del drafter MTP compartido |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits por peso puede degradar la calidad respecto al modelo base en fp16; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El drafter MTP no esta ajustado especificamente para este fine-tune: se comparte entre varias cuantizaciones basadas en Gemma, por lo que la tasa de aceptacion de tokens especulativos puede variar.
- La licencia no esta declarada en el repo; el autor remite a la licencia upstream del modelo base, que debe verificarse antes de cualquier uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- Dependencia estricta de exllamav3: no es desplegable con llama.cpp, Ollama, TGI o vLLM sin conversion adicional.
- El repositorio tiene 0 descargas y 0 likes, sin validacion por parte de la comunidad; conviene tratar los pesos como no verificados.
- El modelo base es un fine-tune de terceros sin documentacion publica accesible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Room-Tone-31B-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Room-Tone-31B
- Origen del drafter MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
- Cargador exllamav3: https://github.com/turboderp-org/exllamav3
