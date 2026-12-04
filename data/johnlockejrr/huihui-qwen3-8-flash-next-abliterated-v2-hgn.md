# johnlockejrr/Huihui-Qwen3.8-Flash-Next-abliterated-v2-HGN

## Resumen

Huihui-Qwen3.8-Flash-Next-abliterated-v2-HGN es una conversion comunitaria del modelo abliterado Huihui-Qwen3.8-Flash-Next-abliterated-v2 (derivado a su vez de Qwen/Qwen3.8-Flash-Next) al formato de pesos propietario HGN v2, utilizado por el servidor halogen-flash-server para hardware AMD Strix Halo (gfx1151). El autor de la conversion es johnlockejrr; el modelo original y el proceso de abliteracion corresponden a huihui-ai, y el modelo base sin censura procede de Qwen. Se trata, por tanto, de una pieza de infraestructura de despliegue mas que de un modelo nuevo: no introduce entrenamiento adicional, sino que reempaqueta pesos GGUF cuantizados a 4 bits en un contenedor optimizado para un backend concreto.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de portabilidad de un MoE de gran tamano (arquitectura Qwen3.8, con atencion hibrida y mezcla de expertos) hacia aceleradores integrados AMD, un nicho con escaso soporte en el ecosistema convencional. Por otro, advierte de que estos pesos no son cargables por transformers, vLLM ni llama.cpp: el formato `.hgn` solo funciona dentro del contenedor halogen-flash-server, lo que limita drasticamente su reutilizacion.

El repositorio ocupa 118,8 GB e incluye el checkpoint principal (62,1 GiB), una tabla n-gram de 51B parametros en FP8 (47,7 GiB) obligatoria, y una torre de vision opcional (0,84 GiB). La conversion se ha verificado a nivel de procedencia y error de cuantizacion, pero no se ha registrado aun que el modelo cargue y genere correctamente en el motor destino, ni existen benchmarks de velocidad o calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.8-Flash-Next) con atencion hibrida (linear attention y atencion completa), hiperconexiones y cabeza MTP; empaquetado en formato HGN v2 |
| Parametros totales | no disponible (el checkpoint principal pesa 62,1 GiB; la tabla n-gram anade 51B parametros en FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (I4R para expertos enrutados, NF4 con escalado RMS con signo, Q6G64 para mezcladores de hiperconexion, FP8 para tabla n-gram, BF16 para torre de vision y tensores passthrough) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | `.hgn` (HGN v2, spec 1.1.0); no compatible con safetensors, GGUF, transformers, vLLM ni llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer de mezcla de expertos con atencion hibrida que combina capas de atencion lineal con capas de atencion completa, e incorpora hiperconexiones (tensores Q6G64 en la conversion) y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La variante Huihui aplica abliteration sobre los pesos originales para reducir el filtrado de seguridad, y se distribuye en cuantizaciones unsloth-UD-IQ4_XS. Esta conversion parte de esos GGUF y los reempaqueta mediante `bf16-to-hgn` (perfil v2, politica `bf16-hgn-v2-rtn-nf4-signed-rms-trellis-v1`, `--ht-beam 128`, semilla 0), ejecutado en una RTX 3090 con backend CUDA.

No se ha realizado entrenamiento adicional. La conversion transforma 1.658 tensores de origen en 2.349 tensores de salida en 30 minutos y 20 segundos, procesando 231,2G valores. La verificacion reporta `provenance_attested: true` y errores de cuantizacion medidos contra los pesos originales: 0,939% en expertos enrutados (uniforme en todas las capas), 0,75% en LM head, 0,67% en embeddings, 0,62-0,69% en proyecciones de atencion, 0,61-0,62% en expertos compartidos, 0,8-1,1% en `in_proj_a`, `in_proj_b` y puerta de expertos compartidos, ~0,07% en mezcladores de hiperconexion y tabla n-gram, y 0% exacto en 52 de las 100 familias de tensores (normas, router, estado SSM, torre de vision). Estos valores reflejan error de cuantizacion, no calidad de modelo.

## Capacidades

- Generacion de texto en ingles y chino, heredadas del modelo Qwen3.8-Flash-Next subyacente.
- Razonamiento y codigo: capacidades propias de la familia Qwen3.8, aunque no documentadas explicitamente en esta conversion.
- Vision: soportada si se monta `qwen38-flash-next-vision.hgn`; sin ese fichero el motor opera solo en texto.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Recuperacion asistida por n-gram: la tabla FP8 de 51B parametros actua como lookup externo obligatorio, lo que sugiere un mecanismo de prediccion de tokens apoyado en n-gramas.
- Modelo abliterado: filtrado de seguridad reducido de forma significativa; puede producir contenido sensible, controvertido o inapropiado.
- No se documentan tool calling, function calling, soporte de agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration: permite estudiar como se comporta un modelo sin filtrado de seguridad en tareas controladas, comparando respuestas frente a la variante stock de Qwen3.8-Flash-Next.
- Despliegue en AMD Strix Halo (gfx1151): unico escenario para el que estos pesos estan disenados; se montan en el contenedor halogen-flash-server y se sirven via API local.
- Evaluacion de formatos de pesos alternativos: util para equipos que comparan HGN v2 frente a GGUF o safetensors en terminos de huella de memoria y velocidad de carga en aceleradores integrados.
- Prototipado de asistentes bilingues EN/ZH en entornos aislados, sin exposicion publica, aprovechando el soporte de ambos idiomas.
- Procesamiento de imagenes en local si se anade la torre de vision, por ejemplo para descripcion o extraccion de informacion de capturas en un pipeline interno.
- Pruebas de decodificacion especulativa con la cabeza MTP para medir ganancias de throughput en hardware integrado.
- Reproduccion del pipeline de conversion: el comando `bf16-to-hgn convert` documentado permite replicar el proceso sobre otros GGUF de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las pruebas de carga, generacion, velocidad y calidad en halogen-flash-server aun no se han registrado.

## Requisitos de hardware

- VRAM/residencia: aproximadamente 62 GiB residentes para `model.hgn`, mas la tabla n-gram mapeada en memoria (47,7 GiB). Total del repositorio: ~111 GiB en disco.
- Hardware objetivo: AMD Strix Halo con gfx1151; el motor halogen-flash-server esta disenado para esa plataforma.
- La conversion se genero en una RTX 3090 (sm_86), aunque el convertidor documenta CUDA como cualificado en sm_89. No se ha comparado la salida CUDA byte a byte con el backend CPU.
- No cabe en GPUs de consumo convencionales (RTX 4090, 3090) en su forma completa; requeriria memoria unificada de al menos ~110 GiB o segmentacion agresiva no documentada.
- Opciones de despliegue: exclusivamente halogen-flash-server. No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Este modelo (HGN v2) | no disponible | no disponible | `.hgn` | qwen-community-1.0 | Solo halogen-flash-server (gfx1151) |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | no disponible | no disponible | GGUF (IQ4_XS) | qwen-community-1.0 | llama.cpp y derivados |
| peonist-ai/halogen-qwen3.8-flash-next | no disponible | no disponible | `.hgn` | qwen-community-1.0 | halogen-flash-server (version stock, sin abliterar) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | safetensors | qwen-community-1.0 | transformers, vLLM, TGI |

La diferencia clave frente al GGUF de huihui-ai es el formato: el GGUF es portable a llama.cpp, mientras que esta conversion queda atada al motor halogen. Frente a la version stock de peonist-ai, la unica diferencia es la abliteration.

## Limitaciones y advertencias

- Modelo sin censura: el filtrado de seguridad esta significativamente reducido; puede generar contenido sensible, controvertido o inapropiado. Los autores de origen recomiendan uso de investigacion o controlado, revision de salidas y evitar aplicaciones comerciales de cara al publico.
- Conversion no cualificada: no ha sido validada por los autores de ningun proyecto upstream; no consta que cargue ni genere correctamente en halogen-flash-server.
- Sin benchmarks: no hay datos de velocidad ni calidad, por lo que no puede evaluarse su idoneidad en produccion.
- Portabilidad nula: los pesos `.hgn` no se cargan en transformers, vLLM ni llama.cpp; solo funcionan en el contenedor halogen-flash-server sobre gfx1151.
- Dependencia obligatoria de la tabla n-gram (47,7 GiB): debe mantenerse junto a `model.hgn`; sin ella el modelo no funciona.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Licencia Qwen Community 1.0: revisar las clausulas de uso comercial antes de cualquier despliegue; el Hub la etiqueta como "other".
- Riesgo de alucinacion inherente al modelo base, agravado por la ausencia de evaluacion publicada.
- La verificacion de conversion se hizo con CUDA en sm_86, no en el hardware objetivo gfx1151; el comportamiento en Strix Halo no esta confirmado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Huihui-Qwen3.8-Flash-Next-abliterated-v2-HGN
- Modelo base en el Hub: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version stock en formato HGN: https://huggingface.co/peonist-ai/halogen-qwen3.8-flash-next
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Convertidor bf16-to-hgn: https://github.com/Quat3rnion/bf16-to-hgn
- Especificacion HGN: https://github.com/jtsylve/hgn-spec
