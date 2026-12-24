# ichibanm/XENO-Micro-Verified

## Resumen

XENO-Micro-Verified es un micro-modelo de lenguaje real de 2 capas y dimension oculta d=96, entrenado con straight-through estimator (STE) ternario sobre el corpus XENO y exportado al formato `.xeno` v2 con codificacion base-243 a 1,60 bits por peso (bpw). Lo publica el usuario ichibanm en Hugging Face bajo licencia AGPL-3.0 y con la libreria `xeno` como runtime.

El aspecto diferencial no es el rendimiento, sino el enfoque de inferencia verificable: el artefacto `xeno_coder_micro.xeno` incluye comprobaciones de integridad CRC32C y verificacion Freivalds F61, acompanadas de un recibo de prueba (`xeno_coder_micro.xeno.cert.json`) con replay exact-bucket verificado. Esto lo convierte en una pieza de investigacion para explorar cuantizacion extrema sub-2 bits y auditoria criptografica de pesos, mas que en un modelo listo para produccion.

El repositorio ocupa 0,0 GB, no registra descargas ni likes y no declara idiomas soportados ni pipeline de inferencia estandar. Su relevancia actual es acotada: sirve como referencia reproducible de arquitectura transformer minima con pesos ternarios y verificacion formal, no como alternativa a modelos de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 2 capas, d=96, SwiGLU, RMSNorm y RoPE |
| Parametros totales | No disponible (no se publica cifra explicita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (entrenada con STE ternario) y exportada a base-243 a 1,60 bpw |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.xeno` v2 (B243, 1,60 bpw); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer compacto de 2 capas con dimension de modelo d=96, activacion SwiGLU, normalizacion RMSNorm y embeddings posicionales rotatorios (RoPE). El entrenamiento emplea ternary STE, es decir, una cuantizacion ternaria {-1, 0, +1} aplicada con straight-through estimator sobre el corpus XENO, lo que permite mantener gradientes aproximados durante el ajuste de pesos discretos.

La exportacion se realiza al formato propietario `.xeno` version 2 mediante codificacion base-243, alcanzando 1,60 bits por peso. El paquete incorpora verificacion de integridad con CRC32C y comprobacion Freivalds F61, ademas de un recibo de prueba en JSON que acredita el replay exact-bucket. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el runtime `xeno`.
- Inferencia verificable: los pesos del artefacto `.xeno` pueden auditarse con `xeno verify` frente a corrupcion o manipulacion.
- Ejecucion minima con prompt de texto mediante `xeno run`.
- No se documenta soporte de tool calling, function calling, agentes, capacidades multilingues, modo thinking, vision ni audio.
- No se documenta la tarea concreta del sufijo `coder` mas alla del nombre del fichero (`xeno_coder_micro.xeno`).

## Casos de uso

- Investigacion en cuantizacion extrema: uso del modelo para reproducir experimentos de pesos ternarios a 1,60 bpw y medir el impacto en perplejidad y coherencia frente a cuantizaciones de 2 y 4 bits.
- Auditoria de integridad de pesos: aplicacion de `xeno verify` con CRC32C y Freivalds F61 para validar que un artefacto de modelo no ha sido manipulado entre distribucion y despliegue.
- Reproducibilidad en laboratorio: el recibo `xeno_coder_micro.xeno.cert.json` permite contrastar el replay exact-bucket con otra ejecucion y detectar divergencias en la descarga de pesos.
- Docencia sobre transformers minimos: la configuracion de 2 capas, d=96, SwiGLU+RMSNorm+RoPE sirve para explicar los bloques basicos de un transformer en clases o talleres.
- Base para experimentos de decodificacion y analisis de embeddings: con un modelo tan pequeno y reproducible se pueden estudiar dinamicas de atencion o embeddings sin coste de GPU.
- Comparativa de runtimes de cuantizacion: usar el formato `.xeno` v2 como referencia de codificacion base-243 frente a GGUF o safetensors en estudios de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 2 capas y d=96 a 1,60 bpw el peso de los parametros es del orden de kilobytes, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: CPU suficiente en la practica; no se documentan GPU especificas (A100, H100, RTX 4090).
- Compatibilidad con GPU consumer: si, cualquier GPU consumer o incluso CPU sirve por tamano.
- Opciones de despliegue: runtime propio `xeno` (`pip install git+https://github.com/bahira/xeno-arch`), con subcomandos `xeno verify` y `xeno run`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XENO-Micro-Verified | 2 capas, d=96 (params no disponibles) | no disponible | AGPL-3.0 | `.xeno` v2 (1,60 bpw) | Inference verificable con CRC32C y Freivalds F61 |
| GPT-2 small | ~124 M | 1024 | MIT | safetensors, GGUF | Referencia transformer clasico |
| TinyStories / micro-LM tipicos | 1-15 M | variable | MIT/Apache | safetensors, GGUF | Entrenados para texto muy corto |
| Pythia-14M | ~14 M | 2048 | Apache-2.0 | safetensors | Modelo de investigacion reproducible |

Las alternativas de la tabla se incluyen como contexto; no se ha encontrado una comparativa publicada de XENO-Micro-Verified con esos modelos.

## Limitaciones y advertencias

- Modelo experimental con 2 capas y d=96: la calidad generativa sera muy baja y no es apto para tareas de produccion.
- No se documentan idiomas ni vocabulario; se desconoce el dominio del corpus XENO mas alla del nombre.
- Riesgo alto de alucinacion y salidas incoherentes por tamano y cuantizacion ternaria.
- Licencia AGPL-3.0: obliga a redistribuir el codigo fuente si se ofrece el modelo como servicio en red, lo cual es restrictivo para uso comercial cerrado.
- Formato propietario `.xeno` v2: dependencia de la libreria `xeno` (instalada desde git), sin interoperabilidad con herramientas comunes de cuantizacion o servidores de inferencia.
- No se ha publicado informacion sobre sesgos, datos de entrenamiento, contexto maximo ni benchmarks; evaluar en produccion sin esas cifras es arriesgado.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni ecosistema de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichibanm/XENO-Micro-Verified
- Demo (Space): https://huggingface.co/spaces/ichibanm/xeno-studio
- Repositorio de la arquitectura: https://github.com/bahira/xeno-arch
