# gufo-org/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-GGUF es una distribucion en formato GGUF de un modelo borrador (*drafter*) para decodificacion especulativa, derivado de RadixArk/Qwen4-35B-A3B-Dflash2 y publicado por gufo-org. No se trata de un modelo de lenguaje autonomo: genera propuestas de tokens que el modelo objetivo Qwen4-35B-A3B verifica uno a uno, de modo que la salida final es identica a la que produciria el objetivo por si solo, pero con menor latencia de decodificacion.

El repositorio contiene dos ficheros: una version BF16 de 801 MB (material de origen para otras cuantizaciones) y una cuantizacion Q4_K_M de 240 MB pensada para servir. El modelo declarado en safetensors suma 395.158.784 parametros, coherente con la funcion de borrador ligero frente a los 35B totales (3B activos) del modelo objetivo Qwen4.

Su relevancia practica es inmediata para quienes sirven Qwen4-35B-A3B en hardware modesto: segun las mediciones del autor en AMD Strix Halo, este borrador supera al MTP integrado del modelo objetivo en throughput agregado (de 124,6 a 134,6 tokens/s con un usuario, y de 219,6 a 241,9 con ocho), manteniendo exactamente el mismo texto de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (DFlash2); lee caracteristicas del objetivo en las capas 20, 24, 28, 32 y 36 y atiende de forma causal dentro de bloque |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no disponible (no es MoE; el objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (F32 en normas y bases de convolucion) y Q4_K_M (45 matrices Q4_K, 4 Q6_K, 32 tensores F32) |
| Idiomas soportados | no disponible (hereda el tokenizer de Qwen4-35B-A3B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2, no un generador independiente. Su funcion es proponer secuencias de tokens que el modelo objetivo Qwen4-35B-A3B valida; al ser el objetivo quien acepta o rechaza cada token, la distribucion de salida no se altera. Tecnicamente consume la mezcla de hiperconexiones (*hyper-connection mix*) del objetivo en las capas 20, 24, 28, 32 y 36, configurada como `dflash.target_feature = hc_mixed`, y aplica atencion causal dentro de cada bloque (`dflash.attention.causal`). El metadato `dflash.target_layers` codifica los `target_layer_ids` del checkpoint original `[19, 23, 27, 31, 35]` desplazados en uno, segun la convencion de llama.cpp.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO; esos datos corresponden al autor original (RadixArk) y no se detallan en la model card de esta distribucion. Los pesos no han sido modificados respecto al checkpoint de origen: el proceso aplicado fue unicamente conversion a GGUF con `tools/models/qwen4_35b_a3b/convert_dflash2.py` (matrices en BF16, normas y bases de convolucion en F32) e incrustacion del tokenizer de unsloth/Qwen4-35B-A3B-GGUF, seguido de cuantizacion Q4_K_M con `llama-quantize`.

## Capacidades

- Decodificacion especulativa: propone tokens para el objetivo Qwen4-35B-A3B, que los verifica; la salida es exactamente la del objetivo.
- Aceleracion de generacion de codigo, JSON, matematicas, SQL y prosa mixta en el modelo objetivo.
- Aprovechamiento de contexto largo: con 8.000 a 56.000 tokens de contexto pegado, las respuestas de codigo decodifican entre un 2 % y un 7 % mas rapido que con el MTP integrado.
- Integracion con el servidor Gufo mediante `--speculative dflash2 --dflash-model`.
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades pertenecen al modelo objetivo.
- No es compatible con llama.cpp como ejecutor de este borrador: llama.cpp puede leer el layout del fichero, pero no ejecuta el drafter con el objetivo Qwen4.

## Casos de uso

- Servicio de Qwen4-35B-A3B en produccion con menor latencia: desplegar el objetivo junto a este borrador Q4_K_M en Gufo permite aumentar el throughput agregado entre un 8 % y un 10 % segun la carga medida (1 a 8 usuarios), sin cambiar el texto generado.
- Asistentes de codigo en hardware de consumo: en una maquina con AMD Strix Halo y el objetivo Unsloth UD-Q4_K_XL, el borrador eleva la decodificacion de respuestas de codigo, el escenario donde el autor reporta mayores ganancias con contexto largo.
- Generacion de JSON y SQL en pipelines automatizados: al acelerar la decodificacion de salidas estructuradas y repetitivas, reduce el tiempo por peticion en servicios que emiten objetos JSON o consultas SQL de forma masiva.
- Despliegue multiinquilino con concurrencia moderada: la ventaja crece con el numero de usuarios (de 134,6 a 241,9 tokens/s entre 1 y 8 usuarios), lo que lo hace adecuado para servidores pequenos que atienden varias sesiones simultaneas.
- Evaluacion y benchmarking de decodificacion especulativa: sirve como referencia reproducible para comparar DFlash2 frente al MTP nativo del objetivo en tareas de codigo, matematicas y prosa.
- Sustitucion del MTP integrado sin cambios en la aplicacion: cualquier cliente que ya consuma Qwen4-35B-A3B a traves de Gufo puede activar el borrador sin modificar prompts ni logica de negocio, ya que la salida es identica.
- Resumenes de documentos largos con cautela: funciona, pero el autor reporta que en resumenes con contexto largo el borrador es entre un 5 % y un 15 % mas lento que el MTP, por lo que conviene reservarlo para cargas de codigo.

## Benchmarks y rendimiento

Mediciones del autor del 7 de diciembre de 2026 en AMD Strix Halo (`gfx1151`), sirviendo el objetivo Unsloth UD-Q4_K_XL (revision `400b9113`, con la actualizacion MTP de Qwen del 7 de diciembre) sobre HTTP, 21 prompts de 384 tokens, greedy, thinking desactivado, tokens por segundo agregados:

| Usuarios | MTP integrado del modelo | Este borrador (Q4_K_M) |
| ---: | ---: | ---: |
| 1 | 124,6 | 134,6 |
| 2 | 156,8 | 171,3 |
| 4 | 188,9 | 206,8 |
| 8 | 219,6 | 241,9 |

Con 8.000 a 56.000 tokens de contexto pegado, las respuestas de codigo decodifican entre un 2 % y un 7 % mas rapido que con MTP, y los resumenes entre un 5 % y un 15 % mas lento. En todos los casos el texto de salida fue identico en ambos modos. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el borrador: aproximadamente 240 MB en Q4_K_M y 801 MB en BF16, sumados a la memoria del modelo objetivo Qwen4-35B-A3B.
- GPU probada por el autor: AMD Strix Halo (`gfx1151`); no se documentan pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: el borrador en si cabe en cualquier GPU con unos cientos de MB libres; el limite real lo impone el objetivo de 35B, que en Q4 requiere del orden de 20 GB o mas.
- Opciones de despliegue: servidor Gufo (`gufo serve llm --speculative dflash2 --dflash-model ...`) o instalacion via `gufo model install qwen4-35b-a3b-q4`. llama.cpp puede leer el fichero pero no ejecuta este borrador con el objetivo Qwen4.
- Latencia y throughput: 134,6 tokens/s con un usuario y 241,9 tokens/s con ocho en Strix Halo con el objetivo UD-Q4_K_XL; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-GGUF (este) | Borrador especulativo DFlash2 | 395 M | no disponible | 134,6-241,9 tok/s (1-8 usuarios, Strix Halo) | Apache 2.0 | GGUF en Hugging Face |
| MTP integrado de Qwen4-35B-A3B | Borrador nativo del objetivo | no disponible | no disponible | 124,6-219,6 tok/s (mismas condiciones) | Apache 2.0 (del objetivo) | Incluido en el modelo objetivo |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador original en safetensors | no disponible | no disponible | no disponible | Apache 2.0 | Safetensors en Hugging Face |

La comparativa se limita a las alternativas documentadas en la informacion disponible; no se conocen otros borradores DFlash2 publicos para este objetivo.

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo sin el objetivo Qwen4-35B-A3B no produce resultados validos.
- Incompatibilidad con llama.cpp como ejecutor: solo Gufo ejecuta este drafter con el objetivo Qwen4 en el momento de la publicacion.
- Rendimiento dependiente de la tarea: en resumenes con contexto largo es entre un 5 % y un 15 % mas lento que el MTP integrado.
- Sesgos y alucinaciones: al heredar la distribucion del objetivo, cualquier sesgo o alucinacion proviene de Qwen4-35B-A3B, no del borrador; no se documentan sesgos especificos.
- Idiomas: no se declaran idiomas soportados; la cobertura linguistica depende del tokenizer y del objetivo Qwen4.
- Contexto maximo: no documentado para el borrador; el limite efectivo lo fija el objetivo.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion a RadixArk, Qwen y Unsloth recogidos en `LICENSE` y `NOTICE`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de las cifras de rendimiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base (borrador original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del objetivo (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Proyecto Gufo: https://github.com/gufo-org/gufo
- Blog de Gufo: https://gufo.blog/
- Documentacion de Qwen4 35B-A3B en Gufo: https://gufo.blog/docs/development/models/qwen4-35b-a3b
