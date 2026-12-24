# linjian257/DFLASH3-NB-MLX

## Resumen

DFLASH3-NB-MLX es un modelo borrador (*draft model*) de decodificación especulativa pensado para acelerar la inferencia de Qwen4-35B-A3B en oMLX sobre Mac con Apple Silicon. Lo publica el usuario linjian257 y empaqueta los pesos BF16 originales de DFLASH3-NB para el cargador DFlash2 integrado en oMLX. No es un modelo de chat: propone tokens candidatos, incluidos tokens de nombres de herramientas y argumentos JSON, que el modelo objetivo (Qwen4-35B-A3B) verifica antes de emitir la respuesta final.

Con 395.158.784 parámetros (81 tensores BF16, 790 MB), su relevancia radica en reducir la latencia de generación en un modelo MoE de 35B con 3B activos, un escenario donde el cuello de botella en Mac suele ser la memoria y el ancho de banda. La edición MLX está pensada exclusivamente para el ecosistema oMLX/MLX en macOS; para hosts NVIDIA con Windows o Linux existe una edición separada (DFLASH3-NB) orientada a RUST-SPLASH y SEP-SPLASH con modelos objetivo en GGUF.

El modelo se publica bajo licencia Apache 2.0 y deriva de RadixArk/Qwen4-35B-A3B-Dflash2. La verificación realizada cubre descubrimiento, selección en el desplegable y carga en el backend CPU de MLX bajo Linux; la generación completa, la tasa de aceptación y el rendimiento real en Apple Silicon siguen sin probarse según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (DFlash2), 81 tensores BF16; arquitectura interna no detallada |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; cuantizacion opcional a 4 bits del borrador en tiempo de carga mediante oMLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con config.json y model.safetensors.index.json |

## Arquitectura y entrenamiento

DFLASH3-NB-MLX es un modelo borrador de 395 millones de parámetros destinado a la decodificación especulativa con el objetivo Qwen4-35B-A3B. En este esquema, el borrador genera múltiples tokens candidatos por paso y el modelo objetivo los valida en paralelo, aceptando la secuencia correcta o corrigiéndola. La model card indica que el borrador propone tokens también en nombres de herramientas y argumentos JSON, lo que lo hace apto para flujos de *tool calling*.

Los pesos son una adaptación de RadixArk/Qwen4-35B-A3B-Dflash2 (copyright 2026 RadixArk) con la configuración de DFLASH3-NB ajustada para oMLX. El paquete contiene 81 tensores BF16 (790 MB) idénticos a los de la edición original DFLASH3-NB; lo que cambia entre ediciones es el cargador y la configuración de índice. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

La verificación reportada por el autor se ejecutó en el backend CPU de MLX bajo Linux con la configuración real de Qwen4 y pesos compartidos de relleno, comprobando el descubrimiento del modelo, el filtrado en el desplegable de borradores, la carga nativa y el enganche con la clase de modelo Qwen4 de oMLX, tanto en BF16 como con cuantización de borrador a 4 bits. Todos los tensores BF16 coincidieron con el original.

## Capacidades

- Proposición de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B.
- Propuesta de tokens dentro de nombres de herramientas y argumentos JSON, útil para *tool calling*.
- Carga en BF16 o con cuantización opcional a 4 bits del borrador para reducir memoria.
- Integración con el cargador DFlash2 nativo de oMLX (ruta de aceleración DFlash en los ajustes del modelo Qwen4).
- Compatible con el motor VLM de oMLX cuando el objetivo se identifica como `qwen4_moe`.
- No es un modelo generativo autónomo: no produce respuestas finales, solo propuestas que el modelo objetivo valida.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o modo de razonamiento: no disponibles.

## Casos de uso

- Aceleración de chat local en Mac con Apple Silicon: cargar Qwen4-35B-A3B en formato MLX (por ejemplo, la build de 4 bits de mlx-community) junto a DFLASH3-NB-MLX en oMLX y activar DFlash en los ajustes del modelo objetivo para reducir la latencia por token en generación interactiva.
- Servidores de API locales en macOS: exponer Qwen4 a través de oMLX usando el identificador del modelo objetivo en el cliente de chat o API, con el borrador actuando de forma transparente para acelerar las respuestas.
- Flujos de *tool calling* y agentes: como el borrador propone tokens de nombres de herramientas y argumentos JSON, encaja en pipelines donde Qwen4 invoca funciones y el borrador acelera la emisión de las llamadas estructuradas.
- Experimentación en decodificación especulativa: permite medir tasa de aceptación y ganancia de velocidad en Apple Silicon con un borrador pequeño (395 M) frente a un objetivo MoE de 35B con 3B activos.
- Ahorro de memoria en equipos con RAM unificada limitada: activando la cuantización a 4 bits del borrador en tiempo de carga se reduce la huella del borrador frente a los 790 MB en BF16.
- Evaluación y desarrollo de integraciones oMLX: el paquete sirve para probar la ruta DFlash del motor VLM (`qwen4_moe`) y detectar conflictos con Lightning MTP o VLM MTP en la versión 0.8.7.
- Despliegue híbrido Mac-servidor: un Mac que se conecta por navegador o API a un host NVIDIA no necesita el borrador en local; en ese caso se usa la edición DFLASH3-NB con RUST-SPLASH o SEP-SPLASH y objetivo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la generación completa, la tasa de aceptación y el rendimiento en Apple Silicon no se han probado; solo se verificaron el descubrimiento y la carga del modelo.

## Requisitos de hardware

- VRAM/RAM para el borrador: 790 MB en BF16; con cuantización a 4 bits en tiempo de carga, la huella se reduce respecto a BF16 (no se especifica el tamaño exacto).
- Memoria del objetivo: el borrador no incluye el modelo objetivo; Qwen4-35B-A3B en MLX se descarga aparte (la referencia es mlx-community/Qwen4-35B-A3B-4bit), por lo que la memoria total depende de la cuantización del objetivo.
- GPU recomendadas: Apple Silicon Mac (macOS) con MLX; la model card no enumera chips concretos ni requisitos mínimos de RAM unificada.
- ¿Cabe en GPU de consumo? Está diseñado para Mac con Apple Silicon; para hosts NVIDIA con Windows o Linux debe usarse la edición DFLASH3-NB con RUST-SPLASH o SEP-SPLASH y objetivo GGUF.
- Opciones de despliegue: oMLX 0.8.7 (verificado con MLX 0.32.5 y MLX-VLM 0.8.1) en Mac; en NVIDIA, RUST-SPLASH o SEP-SPLASH. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles (sin pruebas en Apple Silicon según la model card).
- Descarga: `hf download linjian257/DFLASH3-NB-MLX --local-dir ./DFLASH3-NB-MLX`; el borrador y el objetivo deben estar en carpetas separadas dentro del directorio de la biblioteca de modelos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Entorno |
|---|---|---|---|---|---|
| DFLASH3-NB-MLX | Borrador especulativo | 395.158.784 | safetensors (MLX) | Apache-2.0 | oMLX en Mac |
| DFLASH3-NB | Borrador especulativo | 395.158.784 (mismos pesos BF16) | BF16 (edicion original) | Apache-2.0 | RUST-SPLASH / SEP-SPLASH con objetivo GGUF en NVIDIA |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador base | no disponible | no disponible | no disponible | Origen de los pesos adaptados |
| Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales / 3B activos (segun denominacion) | MLX / GGUF | no disponible | Verifica las propuestas del borrador |

Los modelos comparables de otros fabricantes para Mac o para decodificación especulativa no están documentados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de chat: el cliente debe usar el identificador de Qwen4, no el del borrador; oMLX puede ocultar los modelos auxiliares en la lista de chat.
- Rendimiento sin validar: no se han medido generación completa, tasa de aceptación ni velocidad en Apple Silicon; solo se comprobó el descubrimiento y la carga en el backend CPU de MLX bajo Linux.
- Requisito deMotor: la ruta DFlash de oMLX 0.8.7 espera un objetivo `qwen4_moe` en el motor VLM; pueden aparecer conflictos con ajustes Lightning MTP o VLM MTP.
- Edición y configuración inseparables: la configuración y el índice deben corresponder a la misma edición; mezclar DFLASH3-NB-MLX con archivos de la edición original puede romper la carga.
- Compatibilidad limitada: paquete MLX para macOS/oMLX; en NVIDIA se necesita la edición DFLASH3-NB y un objetivo GGUF con los runners citados.
- Riesgo de alucinación: no aplica de forma directa porque el borrador no emite respuestas finales; cualquier token incorrecto lo descarta el modelo objetivo al verificar.
- Sesgos: no disponibles.
- Idiomas: no disponibles.
- Licencia: Apache-2.0 permite uso comercial con atribución; los pesos derivan de Qwen4-35B-A3B-Dflash2 de RadixArk y se distribuyen como versión modificada.
- Integridad: verificar con `shasum -a 256 -c SHA256SUMS.txt`; el SHA-256 de `DFLASH3-NB.safetensors` es `826809f83a81f793e33abf1e5be28f3172465dd02d6a41642c4f5e66d40897c5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linjian257/DFLASH3-NB-MLX
- Edicion original DFLASH3-NB: https://huggingface.co/linjian257/DFLASH3-NB
- Modelo base de los pesos: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- oMLX 0.8.7: https://github.com/jundot/omlx/releases/tag/v0.8.7
- RUST-SPLASH: https://github.com/linjian-ufo/RUST-SPLASH
- SEP-SPLASH: https://github.com/linjian-ufo/SEP-SPLASH
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
