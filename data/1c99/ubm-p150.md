# 1c99/ubm-p150

## Resumen

`1c99/ubm-p150` es un port no oficial del modelo Universal Brain Model (UBM) base de Meta al acelerador Tenstorrent Blackhole p150a, utilizando la pila de software TTNN sobre tt-metal v0.81.0-rc1. La finalidad del repositorio no es distribuir pesos, sino ofrecer el codigo necesario para ejecutar la ruta de EEG del encoder de UBM sobre hardware de Tenstorrent, convirtiendo ventanas de EEG de 64 canales, preprocesadas con el procesador original de Meta, en los tokens de salida del encoder.

El modelo subyacente es un encoder de UBM que se emplea para extraccion de caracteristicas (`feature-extraction`) sobre senales de EEG. Este port cubre exclusivamente la ruta de EEG y solo la version base: no soporta MEG, iEEG, fMRI ni fNIRS, ni otros tamanos del modelo. El repositorio incluye pruebas de precision frente a una referencia en fp32 (14 de 14 filas con resultado superan la verificacion, una fila sin datos por ausencia de cabeza de tarea) y mediciones de latencia en una unica p150a.

La relevancia de este port reside en que demuestra la ejecucion de un modelo de neurotecnologia de Meta sobre hardware especifico de Tenstorrent con latencias de milisegundos (3,73 ms end-to-end para ventanas de 2 s en perfil `accurate`), lo que resulta interesante para quienes investigan despliegues en aceleradores alternativos. El uso es exclusivamente de investigacion y no comercial, dado que los pesos de UBM estan bajo CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Universal Brain Model (UBM) de Meta, portado a TTNN sobre tt-metal; arquitectura concreta del transformer no disponible en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se procesan ventanas de EEG de 8 s y 2 s; no es un contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo procesa senales de EEG, no texto) |
| Licencia | Pesos: CC BY-NC 4.0 (no comercial, de Meta). Codigo del port: Apache-2.0. Codigo de Meta (UBM): MIT |
| Formato de pesos | Pesos descargados desde `facebook/universal-brain-base` en la revision `821039809dcd` mediante `dev/fetch_upstream.sh` (no se alojan en el repositorio); formato concreto no disponible |

## Arquitectura y entrenamiento

Segun la informacion proporcionada, el modelo subyacente es la version base de Universal Brain Model de Meta, descrito en el articulo de H. Banville et al., "Universal Brain Model: scaling a single architecture across recording devices" (arXiv:2612.34411). La model card de Meta indica que el checkpoint se entreno sobre un subconjunto de los estudios de preentrenamiento y que esta prevista la publicacion de checkpoints actualizados. La configuracion de preentrenamiento de EEG de Meta lista el conjunto de datos utilizado (seccion 1 de `docs/GATES.md`), por lo que las grabaciones usadas en las pruebas de precision podrian formar parte de los datos de preentrenamiento del modelo liberado.

El port se ejecuta sobre tt-metal / TTNN v0.81.0-rc1 (commit `18b718f8`). Parte del codigo (`code/tt_ubm/_vendor/tt_med_common/vit.py`) esta adaptado del modelo `depth_anything_v2` de tt-metal, lo que sugiere una estructura compatible con ViT, aunque no se especifican detalles adicionales sobre capas, atencion o mecanismos de entrenamiento (RLHF, DPO, etc.). La informacion disponible no incluye el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Extraccion de caracteristicas a partir de ventanas de EEG de 64 canales, procesadas previamente con el procesador de Meta.
- Conversión de ventanas temporales de 2 s y 8 s en tokens de salida del encoder.
- Ejecucion sobre un unico acelerador Tenstorrent Blackhole p150a con TTNN.
- Dos perfiles de ejecucion: `accurate` (con resultado de gate) y `fast` (sin resultado de gate).
- Procesamiento por lotes (batch) con limites documentados: batch hasta 8 para ventanas de 8 s y hasta 32 para ventanas de 2 s en perfil `accurate`.
- Modo de streaming que conserva la tabla posicional en el dispositivo entre ventanas consecutivas.
- No soporta MEG, iEEG, fMRI ni fNIRS.
- No dispone de cabeza de tarea ni de salida de clasificacion/decodificacion.
- No se documentan capacidades de generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Investigacion en decodificacion de EEG: el modelo convierte ventanas de EEG en tokens del encoder, que pueden servir como representaciones de entrada para cabezas de tarea desarrolladas por el investigador (el repo no incluye cabeza).
- Despliegue experimental en aceleradores Tenstorrent: permite evaluar la viabilidad de ejecutar modelos de neurotecnologia sobre Blackhole p150a con latencias medidas por debajo de 12 ms para ventanas de 8 s.
- Procesamiento en streaming de senales EEG: el modo stream conserva la tabla posicional entre ventanas, lo que resulta adecuado para pipelines continuos con ventanas de 2 s (2,74 ms end-to-end en perfil `fast`).
- Validacion de portabilidad de modelos: util como caso de estudio para portar modelos de Meta a tt-metal y verificar su precision frente a referencias fp32 (14 filas verificadas, 1 sin datos).
- Prototipado de sistemas BCI (interfaces cerebro-computador) en entorno de investigacion no comercial, siempre que no se use para diagnostico ni decisiones sobre individuos.
- Benchmarking de hardware alternativo: las mediciones de latencia (end-to-end, stream y device-only) sirven para comparar el rendimiento de p150a frente a GPUs en tareas de extraccion de caracteristicas neuronales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. Si se documentan mediciones de velocidad y precisión del port:

Precisión frente a fp32 (perfil `accurate`, batch 1, ruta EEG base): 14 de 14 filas evaluadas PASS; 1 fila NO-DATA por ausencia de tarea downstream.

Latencia medida en una p150a (AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5, tt-metal v0.81.0-rc1 `18b718f8`, batch 1, 2026-12-25):

| Medicion | p150a |
|---|---|
| `accurate`, ventana de 8 s: end to end | 11,30 ms |
| `accurate`, ventana de 8 s: stream | 10,25 ms |
| `accurate`, ventana de 8 s: device only | 9,74 ms |
| `accurate`, ventana de 2 s: end to end | 3,73 ms |
| `accurate`, ventana de 2 s: stream | 3,39 ms |
| `accurate`, ventana de 2 s: device only | 3,23 ms |
| `fast` (sin gate), ventana de 8 s: end to end | 7,16 ms |
| `fast` (sin gate), ventana de 8 s: stream | 6,37 ms |
| `fast` (sin gate), ventana de 8 s: device only | 5,91 ms |
| `fast` (sin gate), ventana de 2 s: end to end | 3,09 ms |
| `fast` (sin gate), ventana de 2 s: stream | 2,74 ms |
| `fast` (sin gate), ventana de 2 s: device only | 2,58 ms |

## Requisitos de hardware

- Acelerador requerido: una tarjeta Tenstorrent Blackhole p150a.
- Entorno de pruebas de referencia: AMD Ryzen 7 9700X, 64 GB DDR5, PCIe Gen5 x16, Ubuntu 24.04.5.
- Software: tt-metal / TTNN v0.81.0-rc1 (commit `18b718f8`), compilado en `$HOME/tt-metal`.
- VRAM estimada para inferencia: no disponible.
- No es compatible con GPU convencionales (A100, H100, RTX 4090) ni con opciones de despliegue como vLLM, llama.cpp, Ollama o TGI: el port es especifico de TTNN.
- Los comandos `tt serve` y `tt-model serve` no aplican porque el repositorio solo contiene codigo, sin pesos, contenedor ni servidor.
- Preprocesamiento: se ejecuta en el host con el procesador de Meta y queda fuera del tiempo medido.
- Latencia: 11,30 ms end-to-end (8 s, `accurate`), 3,73 ms end-to-end (2 s, `accurate`), 7,16 ms y 3,09 ms en `fast` para 8 s y 2 s respectivamente.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables con datos de parametros, contexto o rendimiento.

| Modelo | Hardware objetivo | Ruta sensorial | Perfil de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1c99/ubm-p150 | Tenstorrent Blackhole p150a | EEG (base) | `accurate`, `fast` | Codigo Apache-2.0; pesos CC BY-NC 4.0 | Hugging Face (codigo) + GitHub |
| Otros modelos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo codigo: no incluye pesos, datos de EEG, imagen de contenedor ni servidor.
- Solo ruta EEG y version base: no se soportan MEG, iEEG, fMRI ni fNIRS, ni otros tamanos del modelo.
- Cobertura comprobada: 64 canales en ventanas de 8 s y 2 s, sin canales de relleno.
- La verificacion mide acuerdo con la referencia fp32, no la calidad de decodificacion; el repositorio no incluye cabeza de tarea.
- Limites de batch: en ventanas de 8 s se rechaza batch > 8. En tt-metal `18b718f8`, batch 32 produjo valores incorrectos en el paso de atencion (entradas inventadas) y salida fuera de cota en el encoder real (21 de 32 ventanas de desarrollo) por causa desconocida; con `accurate` y batches de 1 a 8 el paso de atencion quedo dentro de cota. En ventanas de 2 s se comprobo batch 1, 4, 8 y 32; se rechaza por encima de 32. Otras longitudes de ventana se rechazan por encima de batch 1 al no estar comprobadas.
- El perfil `fast` no tiene resultado de gate; en la misma verificacion su paso de atencion quedo fuera de cota en todos los batches, incluido un solo ejemplo. Los batches mayores que 1 no estan validados y no devuelven los bits de un unico ejemplo.
- La revision v0.1.0 publico una velocidad con batch 32 que ha sido retirada.
- El preprocesamiento en Meta's processor se ejecuta en el host y queda fuera del tiempo medido.
- La forma de entrada (batch, canales, muestras) y el perfil quedan fijados al capturar la traza; por peticion varian los valores de EEG y las posiciones de canal.
- La model card de Meta advierte de que el modelo se preentreno con datasets de investigacion publicos cuyas poblaciones, dispositivos y paradigmas no son representativos de todos los usos, y que el rendimiento varia ampliamente entre tareas y dispositivos.
- Restricciones de uso: solo investigacion, no dispositivo medico, no diagnostico ni tratamiento, no uso clinico ni sobre individuos (la model card de Meta excluye diagnostico clinico, monitorizacion o decisiones sobre individuos, inferencia de rasgos o estados mentales y uso sin validacion en la poblacion, dispositivo y tarea objetivo).
- Uso no comercial obligatorio: los pesos son CC BY-NC 4.0.
- El port es no oficial y no esta afiliado ni respaldado por Tenstorrent, Meta ni Hugging Face.
- Las grabaciones usadas en las pruebas de precision podrian pertenecer al conjunto de preentrenamiento de Meta, lo que sesga la verificacion.
- El checkpoint fijado corresponde a la revision `821039809dcd`; Meta advierte de que llegaran checkpoints actualizados.

## Enlaces

- Hugging Face del port: https://huggingface.co/1c99/ubm-p150
- Repositorio GitHub del port: https://github.com/1c99/ubm-p150
- Licencia y pesos: https://github.com/1c99/ubm-p150#model-licence-and-weights
- Pesos upstream (Meta): https://huggingface.co/facebook/universal-brain-base
- Articulo: H. Banville et al., "Universal Brain Model: scaling a single architecture across recording devices": https://arxiv.org/abs/2612.34411
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
