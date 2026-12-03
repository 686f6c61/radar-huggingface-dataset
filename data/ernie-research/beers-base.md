# ernie-research/Beers-base

## Resumen

Beers-Base es un checkpoint multimodal desarrollado por ernie-research, construido sobre Qwen3-VL 4B como columna vertebral y entrenado dentro del pipeline Beers / Cheers V2. El modelo unifica en una sola red la generacion de imagenes texto-a-imagen, la edicion de imagenes guiada por instrucciones, la comprension visual y la generacion de texto conversacional. Se distribuye con licencia Apache 2.0 y pesos en safetensors, con un total de 4.974.494.177 parametros (aproximadamente 5B) y un repositorio de 9,9 GB.

La innovacion principal es que la difusion opera directamente en espacio de pixeles, sin VAE separado, mediante flow matching con actualizaciones Euler y un scheduler de dos extremos densos parametrizado por kappa. La interfaz es compatible con Hugging Face Transformers (requiere `trust_remote_code=True` por la implementacion custom incluida en el repositorio) y expone metodos de alto nivel como `generate_image`, `edit_image`, `understand`, `generate_text` y `generate_chat_text`.

Es relevante porque propone un unico modelo de ~5B que cubre generacion, edicion y comprension visual con resoluciones de salida escalables (la rejilla de 128x128 produce 2048x2048 pixeles), lo que simplifica arquitecturas de producto que de otro modo requeririan un VLM y un modelo de difusion independientes. El checkpoint publicado corresponde a la etapa 3 (Stage 3) del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3-VL 4B con difusion en espacio de pixeles y flow matching |
| Parametros totales | 4.974.494.177 (aproximadamente 5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), con codigo custom para `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL 4B, un transformer vision-language, y le anade una cabeza de difusion que genera imagenes en espacio de pixeles, eliminando la necesidad de un VAE independiente. La generacion se realiza mediante flow matching con actualizaciones Euler, controlada por un scheduler "two-end-dense" con el parametro kappa (por defecto 0,35). La rejilla de salida se especifica en unidades de 16 pixeles: `height` y `width` de 128 producen una imagen de 2048x2048. El checkpoint corresponde a la etapa 3 del pipeline Beers / Cheers V2; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Entre los mecanismos tecnicos destacables figuran el classifier-free guidance de texto (`cfg_scale`), la guia de imagen de referencia para edicion (`image_cfg_scale`, por defecto 1,25), la guia espacial de muestreo (`ssg_scale`, desactivada por defecto con valor 1,0) y el control del shift del scheduler de flujo (3,0 en generacion, 6,0 en edicion). El modelo se ejecuta en bfloat16 por defecto y se carga con `device_map="auto"`.

## Capacidades

- Generacion texto-a-imagen con control de resolucion via rejilla (cada unidad equivale a 16 pixeles), pasos de denoising, shift, cfg-scale, kappa, prompt negativo y semilla.
- Edicion de imagenes guiada por instrucciones en lenguaje natural, con guia de imagen de referencia configurable.
- Comprension de imagenes: respuesta a preguntas sobre el contenido visual con control de `max_new_tokens` y muestreo.
- Generacion de texto y continuacion de texto.
- Generacion de texto en formato chat conversacional.
- Interfaz unificada en Transformers con metodos dedicados (`generate_image`, `edit_image`, `understand`, `generate_text`, `generate_chat_text`).
- Soporte de prompt negativo en generacion de imagenes.
- Control de reproducibilidad mediante semilla.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones para contenidos editoriales: el modelo produce imagenes de hasta 2048x2048 pixeles en una sola pasada, adecuado para portadas, cabeceras de blog y material de marketing sin pipeline de superresolucion adicional.
- Edicion fotografica asistida por instrucciones: cambiar cielos, iluminacion o elementos concretos mediante `edit_image` con prompt en lenguaje natural y guia de imagen de referencia, util en flujos de retoque semi-automatico.
- Catalogos de producto: generar variaciones de imagenes de producto (fondos, ambientacion) a partir de una referencia, manteniendo coherencia mediante `image_cfg_scale`.
- Moderacion y descripcion automatica de imagenes: usar la capacidad de comprension visual para generar descripciones o responder preguntas sobre contenido subido por usuarios.
- Asistentes conversacionales con capacidad visual: combinando `generate_chat_text` y `understand`, se puede construir un chatbot que interprete imagenes y responda en texto.
- Prototipado rapido de interfaces creativas: al estar disponible en Transformers con `trust_remote_code`, se integra en notebooks y scripts de investigacion para experimentar con schedulers, shifts y escalas de guia.
- Generacion de datos sinteticos para entrenamiento: producir pares imagen-texto controlados por semilla y prompt para aumentar datasets de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con aproximadamente 5B parametros en bfloat16, los pesos ocupan en torno a 10 GB; sumando activaciones y buffers de difusion, se recomienda un minimo de 16-24 GB de VRAM para ejecucion comoda.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia sin cuantizacion.
- GPU de consumo: cabe en RTX 4090 y potencialmente en GPUs de 16 GB con cuantizacion, aunque no se documentan tipos de cuantizacion en la informacion disponible.
- Despliegue: Transformers con `trust_remote_code=True` y `device_map="auto"`; el repositorio incluye `run.py` como CLI de referencia. No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del numero de pasos de denoising (75 por defecto) y de la resolucion de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beers-Base | aproximadamente 5B | no disponible | T2I, edicion, comprension, texto | Apache 2.0 | Hugging Face, codigo custom |
| Qwen3-VL 4B (base) | aproximadamente 4B | no disponible en esta ficha | Vision-language, texto | no disponible en esta ficha | Hugging Face |
| Modelos de difusion T2I dedicados (p. ej. familia SD/Flux) | variable | no aplica | T2I, edicion | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; no se han publicado benchmarks que permitan contrastar rendimiento frente a Qwen3-VL 4B original ni frente a modelos de difusion dedicados.

## Limitaciones y advertencias

- El checkpoint es la version "Base" de la etapa 3; no se documenta si existe una version afinada (instruct/chat) con mejor alineacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio: solo debe cargarse desde fuentes de confianza.
- No se detallan sesgos conocidos, composicion del dataset ni procesos de alineacion (RLHF/DPO), por lo que el riesgo de sesgos y de alucinacion visual o textual no puede evaluarse con la informacion disponible.
- Los idiomas soportados no estan documentados; el comportamiento multilingue es incierto.
- La longitud de contexto no esta especificada, lo que limita la planificacion de casos con entradas largas.
- La generacion por defecto usa 75 pasos de denoising, lo que implica un coste computacional elevado por imagen; no se documentan modos acelerados.
- No se documentan tipos de cuantizacion oficiales, lo que complica el despliegue en hardware limitado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los datos de entrenamiento subyacentes antes de un uso comercial a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/ernie-research/Beers-base
- Repositorio GitHub: https://github.com/ernie-research/Beers
- Paper (referencia arXiv indicada en los tags): arxiv:2612.03216
