# mradermacher/StreamAPD-4B-GGUF

## Resumen

StreamAPD-4B-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo StreamAPD-4B, publicada por el usuario mradermacher. El repositorio no contiene un modelo original, sino una conversion y cuantizacion del checkpoint base alojado en Alexislhb/StreamAPD-4B, pensada para su uso con motores de inferencia compatibles con GGUF como llama.cpp u Ollama.

El nombre sugiere un modelo de aproximadamente 4 mil millones de parametros, aunque los datos reales de safetensors del repositorio indican 333.514.240 parametros, una discrepancia notable que conviene tener en cuenta. El tamano total del repositorio es de 1,0 GB, coherente con un modelo pequeno cuantizado en varios niveles.

La informacion publicada es muy escasa: no se indica licencia, idiomas, pipeline ni arquitectura en la model card, que se limita a listar los tipos de cuantizacion generados. Por tanto, esta ficha recoge lo verificable y marca explicitamente como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 333.514.240 (segun safetensors); el nombre sugiere ~4B |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en formato original no especificado |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base StreamAPD-4B. La model card del repositorio de cuantizaciones no incluye descripcion de la arquitectura (transformer, MoE, SSM u otra), ni datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion: el repositorio se genero con una herramienta de conversion (convert_type: hf) y quantize_version 2, produciendo un conjunto de cuantizaciones estaticas que van desde f16 hasta Q2_K, incluyendo la variante IQ4_XS. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- No se documentan capacidades especificas en la informacion disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta informacion sobre capacidades multilingues.
- No consta modo de razonamiento extendido, vision, audio ni otras capacidades especiales.
- Por el nombre ("APD") y el contexto del autor, no es posible inferir la tarea objetivo sin la model card del modelo base.

## Casos de uso

- Despliegue en CPU o hardware modesto: al tratarse de cuantizaciones GGUF de un modelo pequeno (repo de 1,0 GB), puede ejecutarse con llama.cpp en equipos sin GPU dedicada, aunque se desconoce la calidad resultante.
- Pruebas de integracion en pipelines GGUF: util para validar flujos de carga de modelos cuantizados en herramientas como Ollama o llama.cpp antes de adoptar un modelo mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece hasta doce variantes (f16 a Q2_K), lo que permite medir el impacto de la cuantizacion en latencia y calidad sobre el mismo checkpoint.
- Experimentacion en entornos con memoria limitada: las variantes Q2_K e IQ4_XS reducen el peso del modelo para entornos con poca RAM o VRAM.
- Reproduccion de inferencia offline: el formato GGUF permite ejecucion local sin conexion, adecuado para prototipos en entornos aislados.
- Base para fine-tuning posterior: si la licencia del modelo base lo permite (dato no disponible), podria servir como punto de partida, aunque requeriria reconvertir desde el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: con 333 millones de parametros, las cuantizaciones Q4_K_M ocuparian del orden de 200-250 MB; la variante f16, alrededor de 670 MB. Si el modelo real fuese de 4B parametros, las cifras serian aproximadamente 2,5-3 GB en Q4_K_M y unos 8 GB en f16.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer con 4-8 GB de VRAM seria suficiente en el escenario de 4B.
- Cabe en GPU consumer: probablemente si, dado el reducido tamano del repositorio (1,0 GB total para todas las variantes).
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa general.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia o tarea a partir de la informacion proporcionada, y la discrepancia entre el nombre (4B) y los parametros reales (333M) impide establecer una comparacion fiable por tamano.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 4B pero los safetensors declaran 333.514.240 parametros; verificar el checkpoint base antes de usarlo en produccion.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar la model card del modelo base Alexislhb/StreamAPD-4B.
- Idiomas no documentados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Sin benchmarks: no hay evidencia publicada de rendimiento o calidad.
- Riesgo de alucinacion: desconocido, al no haber evaluaciones.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de forma tipica; para uso real se recomienda Q4_K_M o superior.
- Repositorio con 0 descargas y creado recientemente: sin validacion de la comunidad.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/StreamAPD-4B-GGUF
- Modelo base: https://huggingface.co/Alexislhb/StreamAPD-4B
