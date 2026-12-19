# gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis

## Resumen

Qwen4-35B-A3B-NVFP4-abliterated-ignis es un empaquetado en formato propietario `ignis` del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) en su variante abliterada, es decir, con la direccion de rechazo eliminada del modelo base. Lo publica el desarrollador gpillon como cuantizacion NVFP4 (formato de 4 bits que aprovechan los tensor cores FP4 de las GPU Blackwell) destinada a tarjetas NVIDIA de 32 GB o mas, como la RTX 5090.

El archivo resultante es un unico fichero `qwen4_35b_a3b_abliterated_nvfp4.ignis` de unos 34 GB en disco que solo puede leer el servidor `ignis`, un servidor compatible con la API de OpenAI para una unica GPU NVIDIA. No es un checkpoint de Transformers, ni safetensors, ni GGUF, por lo que no es portable a vLLM, llama.cpp u Ollama. Incluye ademas una torre de vision, una cabeza MTP y un drafter DFlash2 para decodificacion especulativa, y una tabla de n-gramas de 11,52 GB.

Su relevancia es acotada: es un experimento admitido tras una comprobacion minima (unos pocos prompts revisados a mano), no una version validada con las mediciones con las que se publicaron otros modelos de ignis. Ademas, al estar abliterado, responde a peticiones que el Qwen4 original rechaza, lo que obliga a poner las salvaguardas en la capa de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 10.240 expertos enrutados; incluye torre de vision, cabeza MTP y drafter DFlash2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) para los expertos enrutados; 8 bits para el resto de pesos; tabla de n-gramas en el fichero |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ignis` (fichero unico propietario de ignis; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, con 10.240 expertos enrutados. Sobre el se aplico una abliteracion (eliminacion de la direccion de rechazo en los pesos) realizada por huihui-ai, que dio lugar a `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El empaquetado NVFP4 se construye a partir de tres fuentes: los expertos enrutados que la abliteracion no modifico se toman byte a byte del checkpoint `RadixArk/Qwen4-35B-A3B-NVFP4` (13.056 de 20.480 registros); los expertos modificados (proyeccion down de las capas 3 a 31, 7.424 registros) se recodifican con ignis desde los pesos BF16 abliterados en la revision `ab982bc91941d8fb1404683ba9e8d3baef3ebe39`; y el resto de pesos (en 8 bits, 58 matrices modificadas por la abliteracion), la tabla de n-gramas, la cabeza MTP, la torre de vision y el drafter DFlash2 se copian byte a byte del fichero trellis `gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis`. La recodificacion es weight-only: 7.363 registros conservan las escalas publicadas y 61 toman escalas de los maximos propios; las escalas de activacion no se volvieron a medir.

Como innovaciones de inferencia, el fichero incluye decodificacion especulativa mediante cabeza MTP (0,36 GB) y drafter DFlash2 (0,22 GB), ambos generados para los pesos originales, no para los abliterados. El modelo verifica cada token propuesto, de modo que las respuestas son propias, pero no se ha medido la tasa de aceptacion de los borradores. La tabla de n-gramas ocupa 11,52 GB del fichero.

## Capacidades

- Generacion de texto conversacional en un servidor compatible con la API de OpenAI.
- Capacidades de vision: el pipeline declarado es `image-text-to-text` e incluye una torre de vision de 0,48 GB para imagenes en el chat.
- Razonamiento y codigo: heredados del Qwen4-35B-A3B base; no hay mediciones publicadas en la informacion disponible.
- Decodificacion especulativa integrada (MTP y DFlash2) para acelerar la generacion.
- Comportamiento sin rechazo: al estar abliterado, atiende peticiones que el modelo original declina.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en una RTX 5090: el fichero esta pensado para una unica GPU Blackwell de 32 GB o mas, con API OpenAI en `http://127.0.0.1:8000/v1`, lo que permite sustituir llamadas a la nube en prototipos personales.
- Analisis de imagenes en chat: la torre de vision incluida permite pasar imagenes al modelo mediante el pipeline `image-text-to-text` en el Playground de ignis.
- Investigacion sobre alineacion y abliteracion: al ser la variante sin direccion de rechazo, sirve para estudiar como cambia el comportamiento del modelo respecto al Qwen4 original en tareas de seguridad.
- Evaluacion de cuantizacion NVFP4 en MoE: el fichero documenta que 15.004 de 22.490 objetos coinciden byte a byte con el NVFP4 estandar, lo que lo hace util para comparar calidad de cuantizacion en expertos enrutados.
- Pruebas de decodificacion especulativa: incluye cabeza MTP y drafter DFlash2 para medir aceleracion en tarjetas Blackwell, aunque la tasa de aceptacion no esta publicada.
- Generacion de texto en entornos sin censura con salvaguardas propias: para aplicaciones donde el filtrado se gestiona en la capa de aplicacion o de herramienta y no en el modelo.
- No es adecuado para despliegue en produccion con usuarios no confiables ni en infraestructura distinta de ignis, dado el formato propietario y la ausencia de mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo se admitio tras una comprobacion minima con unos pocos prompts leidos a mano, no con las mediciones con las que se publicaron otros modelos de ignis.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 34 GB en disco; el autor lo destina a tarjetas Blackwell de 32 GB o mas, como la RTX 5090. El desglose del fichero es: texto 21,05 GB, tabla de n-gramas 11,52 GB, MTP 0,36 GB, vision 0,48 GB y DFlash2 0,22 GB.
- GPU recomendadas: NVIDIA Blackwell con 32 GB o mas (RTX 5090). Para tarjetas no Blackwell existe la variante trellis `gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis`.
- GPU consumer: si, en RTX 5090 (32 GB). No cabe en tarjetas de 24 GB o menos segun los requisitos declarados.
- Opciones de despliegue: unicamente el servidor `ignis` (version 0.12.0 o superior, cuyo catalogo conoce el fichero), con los comandos `ignis-server model download qwen4-35b-a3b-abliterated` y `ignis-server --model-id qwen4-35b-a3b-abliterated`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la tasa de aceptacion de los borradores especulativos no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis | 35B totales / 3B activos | no disponible | `.ignis` | Apache 2.0 | Hugging Face, solo ignis |
| gpillon/Qwen4-35B-A3B-NVFP4-ignis | 35B totales / 3B activos | no disponible | `.ignis` | Apache 2.0 | Hugging Face, solo ignis; version censurada del mismo empaquetado |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | BF16 (checkpoint de Transformers) | Apache 2.0 | Hugging Face; modelo base de esta ficha |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face; fuente de los expertos no modificados |
| gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis | 35B totales / 3B activos | no disponible | `.ignis` (trellis 3 bpw) | Apache 2.0 | Hugging Face; alternativa para GPU no Blackwell |

## Limitaciones y advertencias

- Modelo abliterado: la direccion de rechazo se elimino en el modelo upstream, por lo que responde a peticiones que el original declina y puede seguir instrucciones daninas. Hay que poner las salvaguardas en la aplicacion o en la capa de herramientas y no exponerlo a usuarios no confiables.
- Es un experimento: se admitio tras una comprobacion minima con unos pocos prompts leidos a mano, sin las mediciones de otros modelos de ignis. No se han publicado benchmarks.
- Formato propietario: el fichero `.ignis` solo lo lee el servidor ignis; no es un checkpoint de Transformers, safetensors ni GGUF, y no se puede usar con vLLM, llama.cpp, Ollama o TGI.
- Hardware restringido: requiere una GPU Blackwell de 32 GB o mas. En otras tarjetas hay que usar la variante trellis.
- Decodificacion especulativa sin medir: la cabeza MTP y el drafter DFlash2 se generaron para los pesos originales, no para los abliterados, y la tasa de aceptacion no se ha medido.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, pero al ser una cuantizacion de 4 bits en los expertos y una abliteracion del modelo base, la fidelidad respecto al original no esta verificada con benchmarks.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado por un modelo sin rechazo puede incumplir politicas de uso si se despliega sin filtros.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-NVFP4-abliterated-ignis
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante censurada del mismo empaquetado: https://huggingface.co/gpillon/Qwen4-35B-A3B-NVFP4-ignis
- Variante trellis para GPU no Blackwell: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-abliterated-ignis
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Repositorio ignis: https://github.com/gpillon/ignis
- Guia para agentes de ignis: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Documentacion de ignis en Markdown: https://gpillon.github.io/ignis/llms.txt
- Issue sobre la cabeza MTP: https://github.com/gpillon/ignis/issues/972
