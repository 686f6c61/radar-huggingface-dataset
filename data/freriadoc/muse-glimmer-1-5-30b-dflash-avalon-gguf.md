# freriadoc/Muse-Glimmer-1.5-30B-DFlash-Avalon-GGUF

## Resumen

El repositorio `freriadoc/Muse-Glimmer-1.5-30B-DFlash-Avalon-GGUF` no contiene un modelo generativo completo, sino un *drafter* (borrador) auxiliar para decodificacion especulativa del modelo Muse Glimmer 1.5 30B de Meta, empaquetado en formato GGUF y optimizado para el motor de inferencia Avalon de `freriadoc`. El drafter propone tokens candidatos que el modelo principal verifica, de modo que nunca decide la respuesta final; su funcion es acelerar la decodificacion reduciendo el numero de pasos necesarios para generar una secuencia.

El artefacto ocupa 1,72 GB frente a los 1,88 GB del drafter original de Meta (una reduccion de alrededor del 8,5 %) y recorta cada paso de decodificacion en torno a un 3 % en una RTX 3090. Los pesos declarados en metadatos del Hub son 2.772.159.744 parametros (aproximadamente 2,77 mil millones, pese al "30B" del nombre del paquete, que corresponde al modelo principal con el que trabaja). La licencia es Apache 2.0, heredada del original.

Su relevancia actual es limitada por una dependencia bloqueante: los ficheros necesitan Avalon 2.0.0, que a fecha de publicacion (2 de enero de 2027) no estaba disponible. Hasta su lanzamiento, el autor recomienda emplear el drafter propio de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer drafter especializado en decodificacion especulativa (DFlash2 de Meta), con convoluciones cuantizadas a 4 bits |
| Parametros totales | 2.772.159.744 (2,77 mil millones) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la orden de ejemplo usa `-c 131072`, pero corresponde al modelo principal) |
| Tipos de cuantizacion | GGUF; convoluciones en Q4_G (tipo propio de Avalon), con base de proyeccion en metadatos para filtrar la cabeza de salida |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K-conv4-basis.gguf`) |

## Arquitectura y entrenamiento

El fichero es un drafter DFlash2 de Meta preparado para el motor Avalon. No se trata de un modelo entrenado desde cero por `freriadoc`: el autor declara que todo el contenido es el original de Meta, sin cambios, salvo dos modificaciones. La primera es la cuantizacion de las convoluciones del drafter a 4 bits con el tipo Q4_G de Avalon. La segunda es la inclusion en los metadatos de una base de proyeccion de baja dimension que permite a Avalon descartar previamente parte de las salidas de la cabeza del drafter antes de calcular las puntuaciones exactas.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre si meta-modelos aplico RLHF o DPO en el drafter.

En cuanto a calidad, el autor reporta una medicion del numero de tokens aceptados por paso sobre texto impuesto (2.988 posiciones, 15 borradores): 5,35 con el drafter de Meta frente a 5,31 con este drafter, es decir, una variacion de -0,042 +- 0,042. El desglose atribuye -0,008 +- 0,013 a las convoluciones en 4 bits y -0,039 +- 0,047 al filtrado de la cabeza de salida. El modelo principal sigue verificando cada token propuesto, por lo que la calidad de la respuesta final no depende del drafter.

## Capacidades

- Generacion de texto acelerada en conjuncion con el modelo principal Muse Glimmer 1.5 30B mediante decodificacion especulativa.
- Propuesta de multiples tokens candidatos por paso, que el modelo principal acepta o rechaza.
- Filtrado previo de la cabeza de salida gracias a la base almacenada en metadatos, que evita calcular puntuaciones exactas innecesarias.
- Integracion con `llama-server` mediante `--spec-type draft-dflash` junto con `-md` para indicar el fichero del drafter.
- No es ejecutable de forma autonoma: no genera respuestas por si mismo, no tiene soporte de tool calling, agentes, vision ni audio.
- Perfil de una unica pasada paralela (`--parallel 1`) en el ejemplo de uso publicado.
- Soporte de Flash Attention (`-fa on`) y plantillas Jinja (`--jinja`) en la orden de despliegue proporcionada.
- Rendimiento medido unicamente en NVIDIA (RTX 3090); no hay medicion en AMD.

## Casos de uso

- Aceleracion de inferencia local de Muse Glimmer 1.5 30B: se carga con `llama-server -m Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf -md <drafter> --spec-type draft-dflash` para reducir el tiempo por token en un entorno de escritorio con RTX 3090.
- Despliegue con ahorro de memoria en GPU: el drafter ocupa 1,72 GB en lugar de 1,88 GB, lo que libera aproximadamente 160 MB en la misma GPU dedicados a cabida de contexto o a otros procesos.
- Pruebas de investigacion sobre decodificacion especulativa: al ser una variante con cambios acotados y medidos, sirve como punto de comparacion frente a DFlash2 original en experimentos de tasa de aceptacion.
- Benchmarking de motores de inferencia: permite comparar `llama-server` con el motor Avalon sobre el mismo par modelo-drafter y aislar el efecto de la cuantizacion de convoluciones.
- Integracion en pipelines experimentales de generacion por lotes con `--parallel 1`: util cuando el modelo principal debe servir peticiones secuenciales con baja latencia por token.
- Valoracion de tecnicas de compresion de borradores: la base de proyeccion en metadatos ilustra un metodo de poda en tiempo de scoring que puede replicarse en otros drafters GGUF.
- Validacion de licencias: al heredar Apache 2.0 del original, un equipo puede evaluar contractualmente el artefacto antes de decidir su inclusion en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica reportada es la tasa de aceptacion en decodificacion especulativa:

| Metrica | Drafter de Meta | Este drafter | Diferencia |
|---|---|---|---|
| Tokens por paso (2.988 posiciones, 15 borradores) | 5,35 | 5,31 | -0,042 +- 0,042 |
| Convoluciones en 4 bits | no disponible | efecto neto medido | -0,008 +- 0,013 |
| Filtrado de cabeza de salida | no disponible | efecto neto medido | -0,039 +- 0,047 |
| Tamano del fichero | 1,88 GB | 1,72 GB | -0,16 GB (aprox. -8,5 %) |
| Reduccion de duracion por paso (RTX 3090) | referencia | aprox. -3 % | aprox. -3 % |

## Requisitos de hardware

- VRAM del drafter: 1,72 GB en disco y en memoria al cargarse; se suma a la del modelo principal `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, cuyo consumo no se detalla en la informacion disponible.
- GPU de referencia: NVIDIA RTX 3090 (24 GB), unica plataforma donde el autor ha medido la mejora (aprox. 3 % por paso).
- GPU consumer: cabe en cualquier GPU con al menos 1,72 GB libres tras cargar el modelo principal; el limite real lo establece el modelo de 30B en INT4.
- Otros aceleradores: rendimiento en AMD sin medir segun el autor; H100 y A100 no tienen datos publicados.
- Opciones de despliegue: `llama-server` con `-md`, `--spec-type draft-dflash`, `-c 131072`, `-fa on`, `--jinja` y `--parallel 1`; el motor Avalon es compatible pero requiere la version 2.0.0, no publicada a fecha de creacion del repositorio.
- Latencia: no se da cifra absoluta de latencia ni de throughput; solo la reduccion relativa de aproximadamente 3 % en la duracion de cada paso de decodificacion.

## Comparativa con modelos similares

| Aspecto | Este drafter (freriadoc) | Drafter DFlash2 de Meta | Modelo principal Muse Glimmer 1.5 30B |
|---|---|---|---|
| Funcion | Borrador especulativo optimizado | Borrador especulativo oficial | Modelo generativo completo |
| Parametros | 2,77 mil millones (metadatos) | no disponible | 30B (por nombre; metadatos no disponibles) |
| Tamano | 1,72 GB | 1,88 GB | no disponible |
| Cuantizacion | GGUF con convoluciones Q4_G | no disponible | INT4 Q4_K (segun nombre del fichero) |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 con politica de uso de Meta |
| Requisito de motor | Avalon 2.0.0 (no publicado) | Avalon y `llama-server` | `llama-server` u otros |
| Medido en | RTX 3090 | RTX 3090 (referencia) | no disponible |

## Limitaciones y advertencias

- Dependencia critica: requiere Avalon 2.0.0, que no estaba publicado en el momento de crear el repositorio; hasta entonces el artefacto no puede usarse y el autor recomienda el drafter de Meta.
- No es un modelo autonomo: si se intenta ejecutar solo, no produce respuestas validas; siempre necesita el fichero `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` de `meta-models`.
- Perdida de tasa de aceptacion: -0,042 +- 0,042 tokens por paso respecto al drafter original; aunque el intervalo incluye el cero, el sesgo observado es negativo.
- Rendimiento verificado solo en NVIDIA RTX 3090; comportamiento en AMD, Apple Silicon u otras GPU sin medir.
- Sin datos de idiomas, sesgos, alucinacion ni composicion de datos del drafter; cualquier advertencia de sesgos debe heredarse del modelo principal de Meta.
- Política de uso: se aplica la politica de uso de Meta ademas de la licencia Apache 2.0, lo que anade restricciones mas alla de las puramente permisivas.
- Popularidad y soporte nulos: el repositorio registraba 0 descargas y 0 likes en el momento de la consulta, sin garantias de mantenimiento.
- Restriccion de paralelismo: el ejemplo publicado usa `--parallel 1`, de modo que el rendimiento con multiples peticiones concurrentes no esta documentado.
- Compatibilidad limitada: el tipo de cuantizacion Q4_G y la base en metadatos son especificos de Avalon y pueden no ser interpretados por otros motores GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/freriadoc/Muse-Glimmer-1.5-30B-DFlash-Avalon-GGUF
- Modelo principal (GGUF) de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Referencia del autor a Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/USAGE_POLICY.md
- Motor Avalon (GitHub): https://github.com/freriadoc/Avalon
