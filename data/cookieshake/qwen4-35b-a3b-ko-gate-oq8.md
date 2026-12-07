# cookieshake/Qwen4-35B-A3B-KO-Gate-oQ8

## Resumen

Qwen4-35B-A3B-KO-Gate-oQ8 es una conversion a formato MLX del modelo pbomaster/Qwen4-35B-A3B-KO-Gate, publicada por el usuario cookieshake. Se trata de una cuantizacion de 8 bits (oQ8) realizada con la herramienta oMLX 0.8.5, que aplica precision mixta y mide la sensibilidad de cada tensor frente a un proxy uniforme de 4 bits. El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parametros nominales y 3.000 millones activos por token, especializado en coreano mediante un proceso de "gate" o adaptacion linguistica.

La relevancia de esta publicacion es doble. Por un lado, ofrece una ruta de despliegue en hardware Apple Silicon para un MoE de gran tamano, algo poco habitual en el ecosistema MLX. Por otro, documenta de forma transparente una limitacion importante: el autor no pudo verificar la generacion de texto porque el modelo ocupa unos 61 GB y supera el limite de 52 GB de memoria unificada que Metal impone en un Mac de 64 GB. Esta pensado, por tanto, para equipos con 96 GB o mas de memoria unificada.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 7 de diciembre de 2026. La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque conviene revisar la licencia del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 |
| Parametros totales | 55.964.637.075 (segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3.000 millones por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8 (8 bits, precision mixta, calibrada contra proxy uniforme de 4 bits) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (no compatible con mlx-lm estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos (MoE), identificado en los tags como qwen4_moe. La denominacion 35B-A3B indica 35.000 millones de parametros totales y 3.000 millones activos, aunque el recuento real de safetensors asciende a 55.964.637.075 parametros, una discrepancia que probablemente refleja el empaquetado de los expertos o la inclusion de tensores auxiliares. El sufijo KO-Gate sugiere un proceso de adaptacion al coreano, posiblemente mediante un mecanismo de compuerta o gate que modula la salida hacia el idioma objetivo.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La conversion a MLX se realizo con oMLX 0.8.5 en nivel oQ8, que aplica precision mixta por tensor: los tensores mas sensibles conservan mayor precision y los menos sensibles se comprimen mas agresivamente, usando como referencia una cuantizacion uniforme de 4 bits. El resultado incluye tensores especificos de oMLX, como ngram_embedding.weight_scale, que impiden cargar el modelo en mlx-lm convencional y obligan a usar el runtime oMLX con trust_remote_code activado. El tokenizador incluye tokenization_qwen4.py, identico al del repositorio oficial de Qwen.

## Capacidades

- Generacion de texto en coreano, idioma principal declarado en la model card.
- Razonamiento y generacion de codigo heredados de la familia Qwen4, aunque no verificados en esta conversion.
- Capacidad de mezcla de expertos: solo se activan unos 3.000 millones de parametros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al coreano segun los metadatos; el modelo base podria conservar competencias en otros idiomas, pero no se documenta.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Procesamiento de lenguaje natural en coreano sobre Apple Silicon: el modelo permite ejecutar un MoE de gran tamano en Macs con 96 GB o mas de memoria unificada, util para prototipado local sin depender de GPUs dedicadas.
- Generacion de texto asistida en entornos de desarrollo con MLX: integrable en scripts Python que usen el runtime oMLX para tareas de redaccion, resumen o traduccion desde y hacia coreano.
- Investigacion sobre cuantizacion oQ: el repositorio sirve como referencia para estudiar el impacto de la precision mixta de 8 bits en un MoE de 56.000 millones de parametros, comparando con la build oQ4 del mismo pipeline.
- Evaluacion de modelos Qwen4 en hardware Apple: util para equipos que quieran medir latencia y calidad de un MoE coreano antes de migrar a despliegues en GPU.
- Filtrado y clasificacion de contenido en coreano: el modelo puede emplearse para tareas de moderacion o etiquetado semantico en pipelines locales.
- Base para fine-tuning posterior: al estar en formato MLX y con licencia Apache 2.0, puede servir como punto de partida para adaptaciones especificas, aunque el autor no documento el proceso de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 61 GB para los pesos en oQ8, segun el propio autor.
- El autor indica que el modelo supera el limite de 52 GB de Metal en un Mac de 64 GB, por lo que no puede generarse texto en ese hardware.
- Hardware recomendado: Mac con 96 GB o mas de memoria unificada (M2 Ultra, M3 Ultra o M4 Max con configuracion alta).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 48 GB sin cuantizacion adicional.
- Opciones de despliegue: exclusivamente oMLX con trust_remote_code activado; no es compatible con mlx-lm estandar, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no verifico la generacion en su hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-oQ8 | 55.964.637.075 (3B activos) | no disponible | Apache 2.0 | MLX (oMLX) | Conversion oQ8, solo coreano, no verificada |
| pbomaster/Qwen4-35B-A3B-KO-Gate | 35B nominales (3B activos) | no disponible | no disponible | Formato original | Modelo base del que deriva esta conversion |
| Build oQ4 del mismo pipeline | 35B nominales (3B activos) | no disponible | Apache 2.0 | MLX (oMLX) | Version de 4 bits verificada por el autor, menor huella de memoria |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria con informacion suficiente para una comparativa cuantitativa.

## Limitaciones y advertencias

- Generacion no verificada: el autor no pudo probar la inferencia porque el modelo excede el limite de memoria de su Mac de 64 GB; la calidad de salida es, por tanto, incierta.
- Compatibilidad restringida: requiere oMLX y trust_remote_code; no funciona en mlx-lm, vLLM, llama.cpp ni otras herramientas estandar.
- Idioma limitado: los metadatos solo declaran coreano; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: inherente a los modelos generativos, agravado por la falta de verificacion de esta conversion.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los datos de entrenamiento originales.
- Licencia: Apache 2.0 en esta conversion, pero conviene verificar la licencia del modelo base pbomaster/Qwen4-35B-A3B-KO-Gate antes de uso comercial.
- Repositorio sin adopcion: 0 descargas y 0 likes, sin evidencia de uso en produccion ni validacion por terceros.
- Discrepancia de parametros: el nombre comercial indica 35B pero los safetensors suman casi 56B, lo que puede afectar a estimaciones de memoria y coste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-KO-Gate-oQ8
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Herramienta oMLX: https://github.com/jundot/omlx
