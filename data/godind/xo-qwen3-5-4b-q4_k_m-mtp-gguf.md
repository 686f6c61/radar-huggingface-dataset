# godind/xo-qwen3.5-4b-q4_k_m-mtp-gguf

## Resumen

`xo-qwen3.5-4b-q4_k_m-mtp-gguf` es una cuantizacion GGUF Q4_K_M del modelo Qwen3.5-4B de Alibaba Qwen, modificada por el autor independiente godind para incorporar la cabeza MTP (multi-token prediction) del checkpoint MTP oficial. El resultado es un unico fichero de 2,82 GB que conserva intactos los 426 tensores del modelo base y anade los 15 tensores `blk.32.*` de la cabeza de prediccion multi-token, habilitando decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`.

El modelo resuelve un problema concreto de despliegue: permitir acelerar la inferencia de un transformer denso de 4.326.350.848 parametros en hardware modesto sin necesidad de un modelo borrador separado. La cabeza MTP actua como draft interno, de modo que el mismo fichero genera los tokens candidatos y los verifica, reduciendo el coste de memoria frente a esquemas de decodificacion especulativa con modelo auxiliar.

Es relevante por su caracter practico: esta empaquetado para XO for Signal K, un entorno de laboratorio del propio autor, y demuestra el flujo de injerto de cabezas MTP sobre cuantizaciones existentes con un script reproducible (`scripts/training/graft-head.py` del repositorio `godind/xo-lab`). La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con cabeza MTP de prediccion multi-token |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (426 tensores del base + 15 de la cabeza MTP) |

Datos adicionales del fichero: 2.822.133.856 bytes, SHA-256 `b175c3f45f708f2625189db70426949e02f815e9d1a6877f641144f6df76e612`, `qwen35.block_count` 33, `qwen35.nextn_predict_layers` 1.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer denso de 4.326.350.848 parametros. Sobre el se injerta una cabeza MTP que anade una capa adicional (`blk.32`) con `nextn_predict_layers` igual a 1, tomada del checkpoint `unsloth/Qwen3.5-4B-MTP-GGUF`. Esta cabeza predice varios tokens futuros a la vez, lo que permite usarla como modelo borrador en decodificacion especulativa: el modelo propone N tokens candidatos y el modelo principal los verifica en un solo paso forward.

El proceso de construccion no implica entrenamiento adicional. El script `graft-head.py` (commit `55c585bb6bc57d202c7c9127428f6bab35c86282`) copia todos los tensores y claves de metadatos del GGUF base (`unsloth/Qwen3.5-4B-GGUF`, revision `e87f176479d0855a907a41277aca2f8ee7a09523`) e incorpora unicamente los tensores de la cabeza desde el donante (`unsloth/Qwen3.5-4B-MTP-GGUF`, revision `86835bf9949e4d14d6860f7910b1340ad4f271a9`). Se uso el paquete `gguf` de Python 0.19.0 y numpy. La innovacion tecnica destacable es la decodificacion especulativa integrada en un unico fichero, sin modelo borrador externo.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Decodificacion especulativa mediante la cabeza MTP, activable con `--spec-type draft-mtp --spec-draft-n-max 3` en llama.cpp.
- Sin decodificacion especulativa, el fichero reproduce exactamente las salidas del modelo base Qwen3.5-4B.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere integracion con servidores de inferencia tipo API.
- Capacidades del modelo base Qwen3.5-4B (razonamiento, codigo, matematicas, tool calling, multilingue): no detalladas en la informacion proporcionada.

## Casos de uso

- Despliegue en llama.cpp con aceleracion especulativa: cargar el fichero con `--spec-type draft-mtp --spec-draft-n-max 3` para reducir la latencia de generacion sin necesidad de un segundo modelo borrador en memoria, algo especialmente util en equipos con VRAM limitada.
- Asistente conversacional local: el tag `conversational` y el tamano de 4,3B parametros permiten ejecutar un chatbot en estaciones de trabajo consumer, con la cabeza MTP mejorando el throughput en respuestas largas.
- Integracion en entornos Signal K: el modelo fue empaquetado para XO for Signal K, de modo que encaja en pipelines de datos nauticos o de telemetria que requieran procesamiento de lenguaje natural en local.
- Prototipado de decodificacion especulativa: sirve como referencia reproducible para investigadores que quieran estudiar el injerto de cabezas MTP sobre cuantizaciones GGUF, ya que el script y las revisiones exactas estan documentados.
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` indica que puede exponerse detras de una API HTTP para aplicaciones que consuman un endpoint de chat completions.
- Evaluacion comparativa de cuantizaciones: al conservar los tensores del base sin cambios, permite medir el efecto aislado de la cabeza MTP frente al mismo fichero Q4_K_M sin ella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB solo para los pesos en Q4_K_M; anadir overhead de contexto KV, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: no especificadas en la informacion. Por tamano, cualquier GPU consumer con 6-8 GB o mas deberia alojar el modelo con contexto moderado.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares, aunque el fabricante no lo confirma.
- Opciones de despliegue: llama.cpp (con soporte de `--spec-type draft-mtp`), y por extension los runners basados en llama.cpp como Ollama o servidores compatibles con endpoints. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles. La cabeza MTP esta pensada para reducir la latencia mediante decodificacion especulativa con hasta 3 tokens candidatos (`--spec-draft-n-max 3`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Decodificacion especulativa | Licencia |
|---|---|---|---|---|---|
| xo-qwen3.5-4b-q4_k_m-mtp-gguf | 4,33B | no disponible | Q4_K_M | Si, MTP integrada | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4,33B | no disponible | safetensors original | No | Apache 2.0 |
| unsloth/Qwen3.5-4B-GGUF | 4,33B | no disponible | Q4_K_M y otras | No (sin cabeza MTP) | Apache 2.0 |
| unsloth/Qwen3.5-4B-MTP-GGUF | 4,33B | no disponible | Q4_K_M | Si, MTP | Apache 2.0 |

La diferencia clave frente a las alternativas es la fusion de base y cabeza MTP en un unico fichero GGUF, lo que simplifica el despliegue frente a usar dos ficheros separados.

## Limitaciones y advertencias

- Solo se distribuye una cuantizacion (Q4_K_M); no hay variantes Q5, Q8 ni de mayor precision en el repositorio.
- La cabeza MTP solo aporta beneficio si el runtime soporta `--spec-type draft-mtp`; en otros motores de inferencia el fichero se comporta como el base sin aceleracion.
- Sin decodificacion especulativa, las salidas son identicas al modelo base, por lo que no hay mejora de calidad.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma especificas en la informacion proporcionada.
- El modelo tiene 0 likes y 223 descargas, con lo que la validacion comunitaria es escasa.
- El autor no publica resultados de benchmarks ni evaluaciones de calidad; la idoneidad para produccion no esta verificada de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-4B por si impone condiciones adicionales.
- El repositorio solo contiene el fichero GGUF y su model card; no hay codigo de inferencia ni demos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/godind/xo-qwen3.5-4b-q4_k_m-mtp-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- GGUF base (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- GGUF con cabeza MTP (unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Repositorio del laboratorio XO: https://huggingface.co/godind/xo-lab
