# kqw8/DeepSeek-V4.1-Flash-1214-Native-MXFP4-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Native-MXFP4-Basalt es un reempaquetado del modelo oficial DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario kqw8 en formato Basalt. No se trata de un modelo nuevo ni de una cuantizacion adicional: los pesos son los del release oficial sin modificar, con los expertos conservando su cuantizacion nativa MXFP4 de 4 bits y la tabla Engram manteniendo sus 8 bits originales.

El paquete existe como control experimental del pack Unbound v2 del mismo autor, con identicos ficheros fuente y convertidor, de modo que las unicas diferencias entre ambos residen en los 1.941 tensores que Unbound edita. El repositorio ocupa 510,7 GB y se distribuye en dos ficheros `.basalt` con sumas SHA-256 verificadas.

Su relevancia es acotada: el propio autor indica que los ficheros estan verificados pero que el modelo todavia no se ha ejecutado en una GPU. Ademas, requiere una GPU Blackwell y alrededor de 269 GiB de VRAM y RAM combinadas para los expertos, por lo que su uso practico queda restringido a entornos de investigacion con hardware especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la referencia a "expertos" y a la tabla Engram de la model card; detalles completos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 nativo (4 bits) en expertos; 8 bits en la tabla Engram |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`, dos ficheros: `-01.basalt` y `-02.basalt`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de la presencia de expertos en formato MXFP4 y de una tabla Engram en 8 bits. Por la nomenclatura y la referencia a expertos se infiere una arquitectura de mezcla de expertos, pero no se detallan numero de capas, dimensiones, numero de expertos ni mecanismo de enrutamiento. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni tecnicas de alineacion como RLHF o DPO.

La innovacion de este repositorio no es arquitectonica sino de empaquetado: utiliza el convertidor `convert.py --checkpoint` de Basalt v0.10.0 sobre el checkpoint oficial en la revision `8108c1f4`, verificando cada fichero contra su SHA-256 antes de la conversion. El resultado preserva la cuantizacion nativa del release original, sin requantizar. Los scripts de reconstruccion se incluyen en el directorio `rebuild/`.

## Capacidades

- Generacion de texto (`pipeline_tag: text-generation`), heredada del modelo base.
- Capacidades especificas de razonamiento, codigo o matematicas no documentadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (campo de idiomas vacio).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Control experimental en investigacion sobre cuantizacion: el modelo sirve como referencia sin editar frente al pack Unbound v2, ya que ambos comparten ficheros fuente y convertidor y solo difieren en 1.941 tensores. Es el uso principal declarado por el autor.
- Validacion de pipelines de conversion a Basalt: permite comprobar que el convertidor reproduce fielmente el checkpoint oficial, verificando sumas SHA-256 y comparando comportamiento con el release original.
- Evaluacion de la cuantizacion nativa MXFP4 en expertos: util para medir la perdida de calidad de la cuantizacion de 4 bits frente al modelo en precision original, siempre que exista el modelo base para comparar.
- Pruebas de integracion del runtime Basalt: el par de ficheros permite ejercitar la carga dividida en dos shards y la lectura de la tabla Engram desde RAM o desde NVMe rapido.
- Laboratorio interno con hardware Blackwell: equipos que ya dispongan de GPU Blackwell pueden usar el modelo para experimentos controlados, aunque el autor no reporta ejecucion en GPU.
- Reproducibilidad de releases: los hashes publicados y la revision del checkpoint permiten auditar que un despliegue corporativo o academico carga exactamente los pesos oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los ficheros estan verificados pero que el modelo no se ha ejecutado todavia en una GPU.

## Requisitos de hardware

- GPU: se requiere una GPU Blackwell; no se concretan modelos (B200, GB200 u otros).
- Memoria: los expertos ocupan 269 GiB de VRAM y RAM en conjunto.
- Tabla Engram: 189 GiB adicionales, que pueden residir en RAM o leerse desde una unidad NVMe rapida.
- Encaje en GPU de consumo: no disponible; los requisitos de memoria y arquitectura descartan GPUs de consumo convencionales.
- Opciones de despliegue: runtime Basalt cargando `-01.basalt` con ambos ficheros en la misma carpeta; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Memoria requerida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial) | Checkpoint original de DeepSeek | Precision original del release | No disponible | No disponible en la informacion | Hugging Face, `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1214-Unbound-v2-Native-MXFP4-Basalt | Basalt | MXFP4 + Engram 8 bits, con 1.941 tensores editados | Igual que este modelo (269 GiB + 189 GiB) | MIT | Hugging Face, `kqw8/...Unbound-v2-Native-MXFP4-Basalt` |
| DeepSeek-V4.1-Flash-1214-Native-MXFP4-Basalt (este) | Basalt | MXFP4 nativo + Engram 8 bits | 269 GiB expertos + 189 GiB Engram | MIT | Hugging Face, `kqw8/...Native-MXFP4-Basalt` |

## Limitaciones y advertencias

- El modelo no se ha probado en GPU; su correcto funcionamiento en inferencia no esta verificado, solo la integridad de los ficheros.
- Requiere GPU Blackwell y 269 GiB de VRAM/RAM mas 189 GiB para la tabla Engram, lo que lo hace inviable en estaciones de trabajo convencionales.
- Es un reempaquetado independiente: no esta avalado por DeepSeek ni por los autores de Basalt.
- No hay informacion sobre sesgos, riesgo de alucinacion, limites de contexto ni idiomas soportados.
- El repositorio tiene 0 descargas y 1 like, lo que limita la evidencia externa de su uso en produccion.
- Aunque la licencia es MIT, los pesos subyacentes provienen de DeepSeek; la model card no detalla las condiciones del release original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kqw8/DeepSeek-V4.1-Flash-1214-Native-MXFP4-Basalt
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack Unbound v2 de control: https://huggingface.co/kqw8/DeepSeek-V4.1-Flash-1214-Unbound-v2-Native-MXFP4-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
