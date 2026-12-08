# djeddyau/qwen4-35b-a3b-iqr-v4-bf16ngram

## Resumen

Qwen4-35B-A3B IQR-V4 with bf16 n-gram table es una variante derivada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario djeddyau. Se trata de un contenedor de cuantizacion IQR-V4 (trellis quantisation) en formato propietario `.rad` que incorpora un drafter de decodificacion especulativa Dflash2 y una tabla n-gram PLE almacenada en bf16 plano en lugar de fp8-e4m3. El modelo resuelve el problema de servir un modelo multimodal de gran tamano con decodificacion especulativa en hardware AMD ROCm/RDNA4 manteniendo la tabla n-gram en su precision original.

La unica diferencia respecto a los contenedores IQR-V4 originales es el tipo de dato de la tabla PLE n-gram (`blk.1.ple_ngram.weight`, de 160003584 x 128), que pasa de fp8-e4m3 con escala bf16 a bf16 plano. El resto de bytes (tronco, expertos enrutados, torre de vision, drafter, vocabulario, plantilla de chat, perfil de expertos y metadatos) se mantienen sin recuantizar. La tabla crece de 19,07 GiB a 38,15 GiB pero se mapea desde disco, por lo que no afecta a la VRAM ni a la velocidad.

El modelo es relevante para desarrolladores que trabajan con el stack Radiance sobre GPUs AMD y necesitan eliminar la cuantizacion del camino n-gram sin alterar el resto del checkpoint. No es una version oficial de Qwen y hereda las licencias upstream. El repositorio ocupa 173,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y tabla PLE n-gram, segun modelo base Qwen4-35B-A3B |
| Parametros totales | no disponible (el nombre indica 35B, sin confirmacion en la informacion) |
| Parametros activos | no disponible (el nombre indica A3B, sin confirmacion) |
| Longitud de contexto | 1.048.576 tokens (segun configuracion `max-model-len` de ejemplo) |
| Tipos de cuantizacion | IQR-V4 trellis (iq4r e iq5r); tabla n-gram en bf16; drafter en OCP-MXFP4 + u2 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (Radiance), no cargable por transformers ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal con mezcla de expertos (MoE) que incluye una torre de vision, segun los tags y el pipeline `image-text-to-text`. Sobre esa base, esta variante aplica la cuantizacion IQR-V4 (trellis quantisation) definida en el repositorio IQR-V4, e incorpora un drafter de decodificacion especulativa Dflash2 con cabeza de borrador u2 y cuantizacion OCP-MXFP4. Ademas, integra una tabla PLE n-gram de 160003584 x 128 pesos que se usa en el camino de decodificacion especulativa.

La innovacion tecnica de esta variante concreta es servir la tabla n-gram en bf16 plano en lugar de fp8-e4m3 con escala bf16. La tabla se mapea desde disco (`ngram-placement: disk`) y solo se lee fila a fila, por lo que su tipo no afecta ni a la VRAM ni a la velocidad de inferencia. No se realizo ningun proceso de calibracion ni de recuantizacion: cada contenedor IQR-V4 se copio y se extendio en su sitio, conservando los pesos en sus offsets originales y anadiendo la tabla bf16 al final. La tabla es byte-identica a la del fichero de ISTA-DASLab (verificado en cabeza, medio y cola). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias a la torre de vision incluida.
- Decodificacion especulativa mediante el drafter Dflash2, orientada a reducir la latencia de generacion.
- Uso de tabla n-gram PLE en bf16 para el camino de decodificacion especulativa.
- Soporte de contexto largo de hasta 1.048.576 tokens en la configuracion de ejemplo.
- Compatibilidad con el stack Radiance 2.6.0 o superior sobre ROCm y GPUs AMD RDNA4.
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal sobre GPUs AMD: el modelo se sirve con Radiance 2.6.0+ en hardware ROCm/RDNA4, lo que permite desplegar un modelo de 35B con vision en entornos AMD sin depender de CUDA.
- Decodificacion especulativa de baja latencia: el drafter Dflash2 con cabeza u2 permite generar borradores de tokens y verificarlos con el modelo principal, reduciendo el tiempo por token en cargas interactivas.
- Procesamiento de documentos largos con imagen: con una ventana de hasta 1.048.576 tokens, el modelo puede ingerir documentos extensos que combinan texto e imagenes en una sola pasada.
- Investigacion sobre cuantizacion trellis: los contenedores IQR-V4 sirven como banco de pruebas para evaluar el impacto de la precision de la tabla n-gram en la calidad de la decodificacion especulativa.
- Servicio con tabla n-gram mapeada desde disco: al usar `ngram-placement: disk`, el modelo es adecuado para entornos donde la VRAM es limitada y se prefiere mantener la tabla en SSD sin penalizar la velocidad.
- Reproducibilidad de checkpoints: al mantener todos los pesos en sus offsets originales y solo anadir la tabla bf16, el modelo es util para pipelines que necesitan comparar el mismo checkpoint con dos precisiones de tabla n-gram.
- Despliegue en un solo nodo con `tp: 1`: la configuracion de ejemplo usa tensor parallelism 1, lo que simplifica el despliegue en una unica GPU o nodo con suficiente memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se realizo una evaluacion de calidad separada para esta variante y que las mediciones del repositorio IQR-V4 aplican a todos los pesos excepto la tabla n-gram.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card indica que el envelope de VRAM coincide con el de los contenedores IQR-V4, ya que la tabla n-gram se mapea desde disco y nunca se mantiene en VRAM.
- GPU recomendadas: hardware AMD con soporte ROCm y arquitectura RDNA4, segun los tags del modelo. No se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; los tags apuntan a RDNA4, pero no se confirma un modelo concreto.
- Opciones de despliegue: exclusivamente Radiance 2.6.0 o superior con formato `.rad`. No es cargable por transformers ni por llama.cpp.
- Configuracion de ejemplo: `tp: 1`, `max-model-len: 1048576`, `kv-cache-dtype: i8`, `ngram-placement: disk`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| djeddyau/qwen4-35b-a3b-iqr-v4-bf16ngram (este) | 35B (segun nombre) | 1.048.576 | `.rad` | apache-2.0 | Tabla n-gram en bf16, drafter Dflash2 |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B (segun nombre) | no disponible | `.rad` | no disponible | Tabla n-gram en fp8-e4m3 con escala bf16 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (segun nombre) | no disponible | GGUF | no disponible | Fuente de la tabla bf16; incluye alternativa Q8_0 sin benchmarks |
| Qwen/Qwen4-35B-A3B | 35B (segun nombre) | no disponible | no disponible | no disponible | Modelo base oficial |

## Limitaciones y advertencias

- No es una version oficial de Qwen: es un modelo derivado y hereda las licencias upstream.
- Solo se puede cargar con Radiance 2.6.0 o superior en formato `.rad`; no es compatible con transformers ni con llama.cpp.
- Requiere hardware AMD con ROCm y arquitectura RDNA4; no se menciona soporte para CUDA.
- La tabla n-gram en bf16 ocupa 38,15 GiB en disco (frente a 19,07 GiB en fp8), lo que aumenta el requisito de almacenamiento y exige mapeo desde disco.
- No se realizo una evaluacion de calidad especifica para esta variante; el impacto de la tabla bf16 en la calidad final no esta medido de forma independiente.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponible en la informacion proporcionada.
- La licencia apache-2.0 se declara en los metadatos, pero al ser un derivado conviene verificar las condiciones de los modelos base y del drafter.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/djeddyau/qwen4-35b-a3b-iqr-v4-bf16ngram
- Contenedores IQR-V4 originales: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Fuente de la tabla bf16: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
