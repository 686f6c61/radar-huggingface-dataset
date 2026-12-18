# gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis

## Resumen

Qwen4-35B-A3B-trellis-3bpw-ignis es un empaquetado cuantizado del modelo Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario gpillon en Hugging Face y esta disenado especificamente para ejecutarse con ignis, un servidor compatible con la API de OpenAI orientado a una unica GPU NVIDIA, en concreto la RTX 5090 de 32 GB.

El paquete reduce los expertos a una media de 3 bits por peso mediante codificacion trellis, mantiene el resto de pesos en 8 bits e incluye la torre de vision, la cabeza MTP del modelo original y un segundo drafter DFlash2 para decodificacion especulativa. Con ello consigue cargar el modelo completo, con su contexto entrenado de 1.048.576 tokens, en una sola tarjeta de consumo.

Su relevancia radica en que demuestra que un MoE de 35B puede servirse en hardware de gama alta de consumo con velocidades de decodificacion superiores a 300 tok/s en una peticion y cercanas a 800 tok/s en ocho peticiones concurrentes, con una divergencia KL respecto al modelo original de entre 0,019 y 0,230 nats segun el idioma. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Expertos en trellis a 3 bits por peso de media; resto de pesos en 8 bits; torre de vision en 8 bits; drafter DFlash2 convertido a NVFP4 |
| Idiomas soportados | No disponible de forma explicita; la model card reporta evaluaciones en ingles, italiano, chino, aleman y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Un unico archivo propietario `qwen4_35b_a3b.ignis` (no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos por token. Esta ficha cuantizada no reentrena el modelo: aplica codificacion trellis a los expertos (media de 3 bits por peso) y mantiene el resto de pesos en 8 bits, incluida la torre de vision. El archivo incluye ademas la cabeza MTP (multi-token prediction) publicada por Qwen en la revision `c93e56b8` y un segundo drafter, DFlash2, procedente de RadixArk/Qwen4-35B-A3B-Dflash2 en la revision `cb9d9b2`, convertido a NVFP4 por ignis.

La innovacion tecnica principal es la combinacion de tres mecanismos de aceleracion: la cabeza MTP del propio modelo, el drafter DFlash2 para decodificacion especulativa y una tabla de n-gramas en RAM del host (unos 11 GB) que acelera la especulacion. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo original, por lo que esos datos no estan disponibles en esta ficha.

## Capacidades

- Generacion de texto conversacional con niveles de razonamiento propios: `low`, `high`, `xhigh` y desactivado.
- Razonamiento de multiples pasos con presupuesto de pensamiento configurable; el modelo piensa por defecto a gran longitud.
- Llamadas a herramientas (tool calling) en el formato propio del modelo.
- Procesamiento de imagenes en conversaciones: una o varias imagenes, en cualquier turno.
- Reutilizacion del prompt procesado de una conversacion, incluida la codificacion de las imagenes.
- Capacidades multilingues, con evaluacion reportada en ingles, italiano, chino, aleman y japones.
- Decodificacion especulativa con MTP y con DFlash2.
- No soportado todavia: video, salida estructurada, herramientas restringidas a un esquema y el endpoint `/v1/decide`; ignis rechaza cada uno por nombre.

## Casos de uso

- Asistente conversacional local con vision: el modelo gestiona conversaciones multi-turno con imagenes en cualquier turno y reutiliza el prompt procesado, lo que reduce el coste de recomputar imagenes en turnos sucesivos.
- Generacion de codigo en un flujo de desarrollo individual: con DFlash2 mide 803 tok/s escribiendo codigo en una RTX 5090, lo que lo hace adecuado para autocompletado y generacion de parches en un entorno de un solo desarrollador.
- Generacion de JSON y salidas de formato controlado: mide 738 tok/s con DFlash2, aunque la salida estructurada estricta no esta soportada y debe validarse en la capa de aplicacion.
- Agentes con llamadas a herramientas: el modelo soporta tool calling en su formato propio y la cabeza MTP rinde mejor en peticiones de agente (449 tok/s frente a 389 con DFlash2).
- Analisis de documentos largos: con 1.048.576 tokens de contexto puede procesar un prompt de 65.536 tokens con primer token en unos 9 segundos y responder a una peticion de 1.026.982 tokens.
- Servicio OpenAI-compatible en una unica GPU: ignis expone la API en `http://127.0.0.1:8000/v1` y un Playground en `/ui/`, con 8 peticiones en paralelo y 769 tok/s agregados.
- Extraccion de informacion sobre imagenes: la torre de vision en 8 bits responde correctamente 66 de 66 imagenes con respuestas conocidas (objetos, colores, conteos, texto y escenas).

## Benchmarks y rendimiento

Rendimiento medido en RTX 5090 (host PCIe Gen 3), cache KV hq-e8-2b, tabla de n-gramas en RAM y MTP a 2 borradores (entre parentesis, sin especulacion):

| Peticiones simultaneas | Decodificacion conjunta |
|---:|---:|
| 1 | 346 tok/s (210) |
| 2 | 519 tok/s (360) |
| 4 | 679 tok/s (556) |
| 8 | 769 tok/s (800) |

Latencia de primer token: unos 1,1 s para un prompt de 8.192 tokens y unos 9 s para uno de 65.536 tokens. Una peticion de 1.026.982 tokens se responde con primer token en 195 s sin especulacion.

Fidelidad respecto al modelo original (divergencia KL en nats y porcentaje de mismo token top):

| Texto | KL (nats) | Mismo token top |
|---|---:|---:|
| Chat | 0,019 | 95,7% |
| Codigo | 0,036 | 93,3% |
| Python | 0,038 | 97,0% |
| Prosa en ingles | 0,075 | 88,6% |
| Italiano | 0,072 | 90,0% |
| Chino | 0,080 | 86,3% |
| Aleman | 0,175 | 84,2% |
| Japones | 0,230 | 79,2% |

En un proxy de MMLU-Pro (281 preguntas, leyendo la letra de respuesta justo despues del prompt), el original obtiene 58,0% y este archivo 58,7%. La torre de vision en 8 bits presenta una diferencia relativa L2 de 0,056 frente a la torre BF16 original en 32 imagenes.

## Requisitos de hardware

- VRAM: el modelo completo cabe en 32 GB (RTX 5090). Los expertos ocupan 11,3 GiB. En una tarjeta Blackwell de 16 GB es necesario descargar el archivo manualmente y arrancar con `--model-artifact` y `--vram-allow-expert-cache-below-floor`, ya que los expertos quedan por debajo del suelo de 12 GiB de la cache de expertos.
- RAM del host: unos 11 GB libres para la tabla de n-gramas y 0,6 GB adicionales para imagenes.
- Disco: 28 GB para el archivo.
- GPU recomendadas: RTX 5090 de 32 GB (perfil `rtx5090` con contexto de 1.048.576 tokens, 8 peticiones en paralelo, MTP a 2 borradores e imagenes activadas); tarjetas Blackwell de 16 GB con el arranque manual indicado.
- Despliegue: exclusivamente mediante ignis (version 0.11.3-alpha.1 o superior). No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.ignis` solo lo lee ignis.
- Rendimiento: 346 tok/s en una peticion y 769 tok/s en ocho con MTP; con DFlash2, 803 tok/s en codigo y 738 tok/s en JSON; en una tarjeta de 16 GB, unos 200 tok/s en una peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-trellis-3bpw-ignis | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | `.ignis`, solo ignis |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | 1.048.576 | No disponible en la informacion | Checkpoint Transformers |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo | No disponible | Apache 2.0 | Checkpoint del drafter |

El original es la referencia de calidad: la model card indica que este archivo es ligeramente inferior en aleman y japones y recomienda el original si se necesitan esos idiomas. El drafter DFlash2 es un componente complementario, no un modelo alternativo, y en esta ficha aparece convertido a NVFP4. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion degrada mas el rendimiento en aleman (KL 0,175) y japones (KL 0,230) que en chat, codigo o ingles; para esos idiomas el original es mejor opcion.
- El modelo piensa por defecto a gran longitud y puede agotar todo su presupuesto de pensamiento en preguntas dificiles; ignis cierra entonces el razonamiento y deja que responda.
- No soporta video, salida estructurada, herramientas restringidas a un esquema ni `/v1/decide`.
- El formato `.ignis` solo lo lee ignis; no hay conversion a safetensors ni GGUF y el despliegue queda ligado a ese servidor.
- En tarjetas Blackwell de 16 GB el arranque normal se rechaza por el suelo de cache de expertos y requiere una opcion de linea de comandos adicional.
- El modelo usa tool calling en su formato propio, no en un esquema estandar, lo que exige adaptacion en la capa de integracion.
- La model card no detalla sesgos conocidos ni datos de entrenamiento del modelo base; esa informacion no esta disponible.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de ignis y del drafter DFlash2, ambos con sus propias condiciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia del drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/e2d573467f835d61d460885e34eb2b0fdd52f187/LICENSE
- Repositorio de ignis: https://github.com/gpillon/ignis
- Guia de instalacion para agentes: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Issue sobre la cabeza MTP: https://github.com/gpillon/ignis/issues/972
