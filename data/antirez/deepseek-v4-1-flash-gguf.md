# antirez/deepseek-v4.1-flash-gguf

## Resumen

DeepSeek V4.1 Flash GGUF es una colección de cuantizaciones en formato GGUF del modelo DeepSeek V4.1 Flash, publicada por el desarrollador antirez para su runtime DwarfStar (ds4), orientado a inferencia local en Apple Silicon con Metal. El paquete ofrece tres variantes (Q2, Q4 y MXFP4) derivadas de distintos checkpoints del modelo base (lanzamiento original, 1017 y 1214), junto con encoders de visión de 0,90 GiB que habilitan entrada multimodal en Metal.

El modelo base es un transformer de DeepSeek con arquitectura MoE (mezcla de expertos) y tablas Engram nativas en FP8 de 188,83 GiB que DwarfStar lee desde disco bajo demanda sin mantenerlas residentes en memoria. La relevancia de esta publicación radica en que permite ejecutar un modelo de gran escala en un único Mac de 128 GB mediante streaming desde SSD, o en configuraciones de mayor memoria con residencia completa, algo poco habitual para modelos de este tamaño.

El repo ocupa 2.987,6 GB y acumula 308.716 descargas y 87 likes, lo que indica una adopción significativa en la comunidad de inferencia local. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram nativas en FP8 (modelo base DeepSeek V4.1 Flash) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de ejecucion usa `--ctx 32768` |
| Tipos de cuantizacion | Q2 (IQ2_XXS en gate/up enrutados + Q2_K en down), Q4 (Q4_K en todos los expertos enrutados), MXFP4 (pesos originales de expertos enrutados); Q8 en proyecciones de atencion, expertos compartidos y salida; F16/F32 en el resto; Engram en FP8 nativo |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con encoder de vision GGUF separado de 0,90 GiB) |

Tamano de cada variante segun la model card:

| Descarga | Tamano de archivo | Pesos principales |
|---|---:|---:|
| `ds41f-q2` | 340,60 GiB | 151,77 GiB |
| `ds41f-q4` | 482,98 GiB | 294,15 GiB |
| `ds41f-mxfp4` | 467 GiB | 278 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (mezcla de expertos) que emplea expertos enrutados (gate/up/down) y expertos compartidos. Una particularidad destacable son las tablas Engram nativas en FP8, de 188,83 GiB por GGUF de lenguaje: DwarfStar lee directamente desde disco las filas necesarias y nunca mantiene la tabla completa residente, lo que reduce drásticamente la huella de memoria en inferencia local.

Las cuantizaciones aplican estrategias diferenciadas: Q2 usa IQ2_XXS en los expertos enrutados de gate/up y Q2_K en los de down; Q4 usa Q4_K en todos los expertos enrutados; MXFP4 preserva los pesos originales de los expertos enrutados. En todas las variantes se retienen en Q8 las proyecciones de atencion, los expertos compartidos y la salida, con tensores F16/F32 en el resto. Los archivos Q2 y Q4 originales se calibraron con la misma muestra de 8.192 tokens. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento (modelo de lenguaje de gran escala).
- Capacidad multimodal de vision mediante encoder GGUF separado de 0,90 GiB, con soporte en CLI (`/read image.png`), en `ds4-agent` y en `ds4-server`.
- Ejecucion con streaming desde SSD (`--ssd-streaming`) para modelos que exceden la memoria disponible.
- Paralelismo tensorial con RDMA entre dos Macs de 128 GB (Q2 en modo residente).
- Contexto configurable en tiempo de ejecucion (ejemplo con 32.768 tokens).
- No se dispone de informacion sobre tool calling, function calling, modo thinking, capacidades de audio ni soporte multilingue especifico.

## Casos de uso

- Inferencia local en un unico Mac de 128 GB: con `--ssd-streaming` y la variante Q2, el modelo se ejecuta leyendo pesos y tablas Engram desde un SSD local rapido, lo que permite trabajar con un modelo de gran escala sin GPU dedicada.
- Despliegue distribuido en dos Macs de 128 GB: la variante Q2 cabe en paralelismo tensorial residente con RDMA, adecuada para equipos que quieran mayor rendimiento sin un servidor de gran memoria.
- Estacion de trabajo con 512 GB de memoria: la variante Q4 esta pensada para residencia completa en un Mac de 512 GB, ofreciendo mayor fidelidad de pesos que Q2.
- Analisis de imagenes en local: combinando el GGUF de lenguaje con el encoder de vision de 0,90 GiB se pueden procesar imagenes desde la CLI, `ds4-agent` o `ds4-server`, util para tareas de descripcion, extraccion o razonamiento visual sin salida a la nube.
- Servidor de inferencia propio: `ds4-server` permite exponer el modelo con vision habilitada mediante `--vision`, integrable en flujos internos de una organizacion.
- Agentes locales: `ds4-agent` con vision y contexto configurable facilita flujos de agente de multiples pasos sobre documentos e imagenes en entornos con requisitos de privacidad.
- Experimentacion e investigacion: al estar bajo licencia MIT, el paquete es apto para pruebas de cuantizacion, comparativas de calidad entre Q2/Q4/MXFP4 y validacion de runtime Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos principales ocupan 151,77 GiB (Q2), 278 GiB (MXFP4) y 294,15 GiB (Q4), sin contar contexto ni buffers de runtime. Ademas, cada GGUF de lenguaje incluye 188,83 GiB de tablas Engram FP8 que DwarfStar lee desde disco sin residencia completa.
- Mac de 128 GB: Q2 funciona con `--ssd-streaming` en un unico equipo; tambien cabe en paralelismo tensorial residente entre dos Macs de 128 GB con RDMA.
- Mac de 512 GB: objetivo de residencia completa para Q4; en Macs mas pequenos Q4 requiere streaming desde SSD.
- Almacenamiento: se recomienda SSD local rapido para el streaming; Q4 se distribuye en dos partes binarias que el descargador une en `DeepSeek-V4.1-Flash-Q4.gguf`, requiriendo 37 GiB adicionales libres durante el proceso.
- GPU dedicadas (A100, H100, RTX 4090): no disponible en la informacion proporcionada; el paquete esta orientado a Metal en Apple Silicon.
- Opciones de despliegue: runtime DwarfStar (`./ds4`, `ds4-agent`, `ds4-server`) con soporte V4.1 y, para vision, una build con emparejamiento de checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada para construir una comparativa fiable. Como referencia estructural, el propio autor advierte que estos pesos no son intercambiables con los de DeepSeek V4 Flash ni con su drafter DSpark, por lo que no deben tratarse como equivalentes.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DeepSeek V4.1 Flash GGUF (este) | No disponible | No disponible (ejemplo 32.768) | MIT | GGUF |
| DeepSeek V4 Flash | No disponible | No disponible | No disponible | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Los pesos no son intercambiables con DeepSeek V4 Flash ni con el drafter DSpark; mezclarlos produce fallos.
- El emparejamiento de checkpoints entre GGUF de lenguaje y encoder de vision es obligatorio: la fecha del nombre del encoder debe coincidir con la del archivo de lenguaje (1214, 1017 u original).
- Las partes individuales de Q4 no son GGUFs ejecutables hasta que el descargador las une y verifica.
- El streaming desde SSD exige almacenamiento local rapido; un SSD lento degradara notablemente la latencia.
- Los tamanos de pesos indicados no incluyen contexto ni buffers de runtime, por lo que el consumo real de memoria es mayor.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni evaluaciones de calidad de las cuantizaciones.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia MIT upstream incluida en el paquete.
- El soporte de vision requiere una build de DwarfStar con emparejamiento de checkpoints; versiones anteriores no funcionaran.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf
- Runtime DwarfStar: https://github.com/antirez/ds4
- Pull request de emparejamiento de checkpoints: https://github.com/antirez/ds4/pull/1225
- Encoder de vision 1214: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf/resolve/main/DeepSeek-V4.1-Flash-1214-Vision.gguf
- Encoder de vision 1017: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf/resolve/main/DeepSeek-V4.1-Flash-1017-Vision.gguf
- Encoder de vision original: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf/resolve/main/DeepSeek-V4.1-Flash-Vision.gguf
- Modelo base DeepSeek V4.1 Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Checkpoint 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/1bae0e1088993b9b82de08f59de5be5a34e42170
