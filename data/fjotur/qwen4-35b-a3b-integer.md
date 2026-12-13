# fjotur/Qwen4-35B-A3B-integer

## Resumen

Qwen4-35B-A3B-integer es una conversión a aritmética entera del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario fjotur. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación de los pesos del modelo original en un formato que el runtime distribuido Fjotur puede ejecutar usando únicamente números enteros. El objetivo es que el mismo modelo produzca exactamente el mismo texto en todos los dispositivos medidos hasta la fecha, eliminando la variabilidad numérica entre plataformas.

La conversión parte del fichero GGUF Q3_K_M publicado por bartowski, no de los pesos originales en precisión completa. Los bloques cuantizados se conservan tal cual y solo se convierten a enteros sus escalas; el resto de tensores en coma flotante se transforman mediante la conversión de referencia de Fjotur. Los valores que alimentan las sumas grandes del modelo son de 8 bits, escalados por tramos de 32 columnas. El resultado es un archivo NumPy `.npz` de 28,3 GiB sin contenido ejecutable.

El modelo se distribuye con licencia Apache 2.0, heredada del original. Su relevancia es acotada: está pensado para el ecosistema Fjotur, que agrupa máquinas propias para ejecutar un único modelo de forma distribuida. Para cualquier otro stack de inferencia (llama.cpp, vLLM, TGI) el formato no es directamente utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen4-35B-A3B; presumiblemente transformer MoE por el sufijo A3B) |
| Parametros totales | no disponible (el nombre sugiere 35B) |
| Parametros activos | no disponible (el nombre sugiere 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | enteros de 8 bits en las sumas principales, escalados por tramos de 32 columnas; bloques Q3_K_M heredados del GGUF de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NumPy `.npz` (archivo único de 28,3 GiB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Por la nomenclatura Qwen4-35B-A3B se deduce un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, pero este dato no se confirma en la información disponible. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO.

La innovación de esta publicación no está en el entrenamiento sino en el proceso de conversión. Fjotur toma el GGUF Q3_K_M de bartowski (commit `beca70cfdea2`) y extrae los bloques cuantizados sin recuantizarlos: los valores pequeños se mantienen y las escalas se convierten a enteros. Los tensores que el GGUF conserva en coma flotante, junto con el resto de componentes del modelo, pasan por la conversión de referencia del repositorio Fjotur, que define paso a paso el grafo de cómputo. El resultado es un modelo que ejecuta todas sus operaciones con aritmética entera, lo que garantiza determinismo bit a bit entre dispositivos de distinta arquitectura.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan capacidades concretas en la model card.
- Código y matemáticas: presumibles por la familia Qwen, sin confirmación en la información disponible.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.
- Determinismo entre dispositivos: capacidad diferencial de esta conversión, ya que los motores de Fjotur producen el mismo texto para la misma petición en todos los dispositivos medidos hasta ahora.

## Casos de uso

- Ejecución distribuida en hardware heterogéneo: Fjotur agrupa varias máquinas propias y reparte el modelo entre ellas; la aritmética entera evita divergencias numéricas entre GPUs, CPUs y otras plataformas, de modo que una misma petición devuelve la misma salida en todos los nodos.
- Reproducibilidad en investigación: al no depender de operaciones en coma flotante no deterministas, el modelo facilita la replicación exacta de experimentos y la comparación de resultados entre entornos.
- Despliegue en clústeres de hardware mixto: útil cuando no se dispone de un parque homogéneo de GPUs y se quiere un único modelo que funcione igual en todas las máquinas disponibles.
- Inferencia de bajo coste en agregados de equipos: el formato de 28,3 GiB permite repartir el modelo entre varios equipos de consumo en lugar de requerir un servidor dedicado.
- Validación de pipelines de cuantización: sirve como referencia para comprobar que una conversión entera produce salidas estables antes de integrarla en producción.
- Pruebas de conformidad numérica: permite verificar que distintas implementaciones del mismo grafo de cómputo devuelven resultados idénticos, útil para auditar motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que las mediciones de Fjotur están en el README del repositorio de GitHub, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 28,3 GiB; la VRAM necesaria para inferencia es superior, ya que hay que sumar el estado de activaciones y caché KV, cuyo tamaño exacto no está disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; 28,3 GiB de pesos superan la VRAM de la mayoría de GPUs de consumo individuales, por lo que probablemente requiere reparto entre varios dispositivos, que es precisamente el caso de uso de Fjotur.
- Opciones de despliegue: el formato `.npz` solo es consumible por el runtime Fjotur; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-integer (este) | no disponible (nombre sugiere 35B totales / 3B activos) | no disponible | `.npz` entero | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (original) | no disponible (nombre sugiere 35B totales / 3B activos) | no disponible | safetensors presumible | Apache 2.0 | Hugging Face |
| bartowski/Qwen4-35B-A3B-GGUF (Q3_K_M) | no disponible | no disponible | GGUF | Apache 2.0 | Hugging Face |

La comparación se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo entero difiere del original en coma flotante: para el mismo prompt no siempre elige los mismos tokens, según reconoce la propia model card.
- La conversión parte de una cuantización Q3_K_M, no de los pesos originales, por lo que acumula la pérdida de precisión de esa cuantización además de la de la conversión entera.
- El formato `.npz` no es portable a los stacks de inferencia habituales; solo funciona con el runtime Fjotur.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El repositorio no tiene descargas ni likes, y el modelo base Qwen4-35B-A3B no aparece verificado en la información disponible; conviene validar su existencia y procedencia antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el fichero `LICENSE` se copia sin cambios de Qwen y la responsabilidad sobre el modelo base recae en su autor original.
- Al ser una conversión de terceros, no hay garantía de mantenimiento ni de actualización a futuras versiones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fjotur/Qwen4-35B-A3B-integer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- GGUF de origen: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF/tree/beca70cfdea28322e3ed11e224848936fb0ccfc6
- Repositorio Fjotur: https://github.com/fjotur/fjotur
