# anemll/Qwen4-35B-A3B-CoreAI-ANE

## Resumen

Qwen4-35B-A3B-CoreAI-ANE es un paquete de pesos autocontenido publicado por anemll para su motor de inferencia ANEMLL-FORGE, una implementación que ejecuta el modelo Qwen4-35B-A3B sin depender de llama.cpp. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, según indica el sufijo A3B del identificador.

El repositorio no contiene un modelo entrenado por anemll, sino una distribución de pesos ya convertidos y troceados para dos objetivos de hardware concretos: el Apple Neural Engine del iPhone (chip A20 Pro, identificador h19p) y el del Mac con chip M6 (identificador h18g). Combina ejecución en ANE mediante bundles CoreAI `.aimodelc` con un motor MoE independiente sobre Metal 4, e incorpora un cabezal de decodificación especulativa MTP3 y tablas de embeddings Engram transmitidas desde SSD.

Es relevante porque ilustra una vía de despliegue de un MoE de 35B en hardware Apple de consumo y móvil, con cuantizaciones agresivas (IQ2_S/IQ3_S en los expertos enrutados, IQ4_NL en los embeddings Engram) y un diseño de memoria que separa pesos residentes en ANE de pesos transmitidos bajo demanda. El paquete se publica bajo licencia Apache 2.0 y ocupa 31,2 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con motor hibrido ANE + Metal 4, decodificacion especulativa MTP3 y embeddings Engram |
| Parametros totales | 35B (segun identificador Qwen4-35B-A3B) |
| Parametros activos | 3B aproximados (sufijo A3B) |
| Longitud de contexto | 96K en el bundle de Mac M6 (h18g); no disponible para iPhone |
| Tipos de cuantizacion | IQ2_S, IQ3_S (expertos enrutados), IQ4_NL (Engram), Q4_K (drafter MTP), int8 (lm_head y bundles ANE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, `.aimodelc` (CoreAI ANE), `small_weights.bin` + manifiesto JSON |

## Arquitectura y entrenamiento

El modelo base es un transformer con capa MoE de 40 bloques y 256 expertos por bloque, segun la descripcion de los pesos GGUF del repositorio. El paquete distribuye los expertos enrutados en cuantizacion mixta IQ2_S/IQ3_S (13,39 GB), los embeddings de tokens y metadatos del tokenizador BPE en el mismo GGUF, y las tablas de embeddings Engram n-gram (PLE) en un fichero separado IQ4_NL de 11,52 GB que se transmiten de forma perezosa desde SSD. El cabezal MTP3 (bloque `blk.40`, 256 expertos, Q4_K, 1,58 GB) actua como drafter para decodificacion especulativa.

La innovacion principal no esta en el entrenamiento, del que el repositorio no aporta informacion, sino en el motor de inferencia: los bundles CoreAI `.aimodelc` ejecutan capas concretas en el Neural Engine (identificados como GDN, QSA, ShExp y L40_MTP en el objetivo iPhone; diez chunks con modos T=1/4/64 y QSA de 96K en el objetivo Mac), mientras que el MoE se ejecuta en un motor Metal 4 independiente. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento propios del modelo base Qwen4-35B-A3B, aunque el repositorio no detalla evaluaciones.
- Ejecucion de un MoE de 35B con 3B activos en hardware Apple mediante reparto entre Neural Engine y GPU Metal.
- Decodificacion especulativa con drafter MTP3, orientada a reducir la latencia por token.
- Contexto largo de hasta 96K tokens en el bundle para Mac M6.
- Embeddings Engram n-gram con transmision perezosa desde SSD, pensados para reducir la huella de memoria residente.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local en iPhone (A20 Pro): el bundle `ane_h19p_chunks4` de 2,51 GB permite ejecutar el modelo troceado en cuatro chunks de diez capas sobre el Neural Engine, adecuado para asistentes on-device con requisitos estrictos de privacidad.
- Inferencia local en Mac con chip M6: el bundle `ane_m6_int8` de 2,69 GB con contexto de 96K sirve para procesar documentos largos o conversaciones extensas sin salir del equipo.
- Investigacion en motores de inferencia alternativos: util para comparar el rendimiento de ANEMLL-FORGE frente a llama.cpp en el mismo hardware, dado que el paquete prescinde de llama.cpp.
- Evaluacion de decodificacion especulativa: el drafter MTP3 Q4_K permite medir la ganancia de throughput de la decodificacion especulativa en un MoE de este tamano sobre Metal.
- Pruebas de arquitecturas con embeddings Engram: el fichero IQ4_NL transmitido desde SSD permite estudiar el impacto del streaming de tablas de embeddings en la latencia y en el uso de memoria.
- Desarrollo de aplicaciones Apple con CoreAI: los bundles `.aimodelc` y el manifiesto `small_weights_manifest.json` sirven como referencia para integrar modelos MoE en el Neural Engine mediante las APIs de CoreAI.
- Reproducibilidad y verificacion de artefactos: los hashes SHA-256 publicados de `small_weights.bin` y del manifiesto permiten validar la integridad de la descarga en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Objetivo iPhone: chip A20 Pro (identificador h19p), con bundle ANE de 2,51 GB mas los GGUF compartidos.
- Objetivo Mac: chip M6 (identificador h18g), con bundle ANE de 2,69 GB, contexto de 96K y diez chunks.
- Peso total del repositorio: 31,2 GB, repartidos entre bundles ANE, GGUF de expertos (13,39 GB), Engram (11,52 GB) y drafter MTP3 (1,58 GB).
- Almacenamiento: se requiere SSD para el streaming perezoso de las tablas Engram IQ4_NL.
- VRAM y memoria unificada: no disponible; el diseno depende de memoria unificada Apple y del Neural Engine, no de GPU discretas tipo A100, H100 o RTX 4090.
- Opciones de despliegue: motor ANEMLL-FORGE con CoreAI y Metal 4; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CoreAI-ANE (este) | 35B totales, 3B activos | 96K (Mac M6) | Apache 2.0 | Hugging Face, pesos para ANE y Metal |
| Modelo base Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | no disponible en la informacion proporcionada |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros paquetes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye la model card del modelo base ni datos de entrenamiento, sesgos o evaluaciones; cualquier uso en produccion requiere consultar la documentacion original de Qwen4.
- El paquete esta acoplado a hardware Apple concreto (A20 Pro y M6) y al motor ANEMLL-FORGE; no es portable a GPU NVIDIA ni a otros runtimes sin conversion adicional.
- Las cuantizaciones IQ2_S e IQ3_S en los expertos enrutados son agresivas y pueden degradar la calidad respecto a los pesos originales en precision completa.
- El streaming de embeddings Engram desde SSD introduce dependencia de la velocidad del almacenamiento y puede afectar a la latencia.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.
- Los hashes SHA-256 solo cubren `small_weights.bin` y su manifiesto; el resto de artefactos no tiene verificacion publicada en la informacion disponible.
- Idiomas soportados y restricciones de uso comercial mas alla de Apache 2.0: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anemll/Qwen4-35B-A3B-CoreAI-ANE
- Repositorio o paper del motor ANEMLL-FORGE: no disponible
- Documentacion de CoreAI: no disponible
- Otros enlaces (blogs, demos, repos): no disponible
