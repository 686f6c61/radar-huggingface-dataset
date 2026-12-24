# ichibanm/SmolLM2-1.7B-Instruct-XENO

## Resumen

SmolLM2-1.7B-Instruct-XENO es una version reempaquetada del modelo SmolLM2-1.7B-Instruct de HuggingFaceTB, publicado por el usuario ichibanm el 19 de diciembre de 2026. No es un modelo nuevo ni un fine-tuning: los pesos BF16 del modelo base se han almacenado en un contenedor propietario denominado XNT1 con compresion sin perdida (lossless) implementada por el codec XENO del proyecto bahira/xeno.

El modelo conserva integramente el comportamiento del original porque la compresion es bit-exacta: cada tensor original se registra con su SHA-256 en la cabecera JSON del contenedor y se verifica al cargar. El shard unico `model.safetensors.xnt` pasa de 3,42 GB a 2,27 GB, una reduccion del 33,61 % (ratio de 66,39 % respecto al original).

Su relevancia es practica: permite almacenar y distribuir un modelo de 1.700 millones de parametros en formato BF16 con un tercio menos de espacio y sin degradacion numerica, aunque exige el codec XENO para leer los pesos, por lo que no es un formato directamente consumible por transformers sin una etapa de descompresion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base SmolLM2-1.7B-Instruct; transformador decoder-only segun el modelo base, no detallado en esta ficha) |
| Parametros totales | aproximadamente 1.700 millones (segun el identificador SmolLM2-1.7B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no es cuantizacion: pesos BF16 comprimidos sin perdida con codec XENO (metodo `bf16` en el contenedor); algunos tensores pueden almacenarse como `raw` |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | contenedor XNT1 (`model.safetensors.xnt`), con cabecera JSON y blobs concatenados; requiere descompresion a safetensors |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo original; se limita a indicar que es una reempaquetacion de HuggingFaceTB/SmolLM2-1.7B-Instruct. El modelo base es un modelo de generacion de texto de 1,7 mil millones de parametros con pesos en BF16, y su configuracion y tokenizador son los de HuggingFaceTB bajo licencia apache-2.0.

La innovacion tecnica del repositorio es el contenedor XNT1: una cabecera binaria `b"XNT1"`, un entero de 32 bits little-endian con la longitud de la cabecera, un JSON con metadatos por tensor (nombre, dtype, shape, metodo de compresion, longitudes, offset de bytes y SHA-256 de los bytes originales) y a continuacion los blobs concatenados. La compresion se aplica sobre representaciones BF16 y garantiza que cada tensor se reconstruye bit a bit, verificando el hash al cargar mediante `iter_xnt_tensors(..., verify=True)`. El modelo no incorpora ninguna modificacion de pesos ni entrenamiento adicional.

## Capacidades

- Generacion de texto en ingles y otros idiomas segun el modelo base SmolLM2-1.7B-Instruct (los idiomas concretos no se detallan en la informacion disponible).
- Razonamiento conversacional y respuesta a instrucciones heredados del modelo Instruct original.
- Generacion de codigo y matematicas basicas, en la medida en que las soporte el modelo base (no se aportan benchmarks en esta ficha).
- Carga y verificacion integridad de pesos mediante el codec XENO, con comprobacion SHA-256 tensor a tensor.
- Descompresion a safetensors para su uso con transformers o carga directa en memoria con `load_xnt_into_model`.
- No se documentan en la informacion disponible capacidades de tool calling, modo thinking, vision ni audio.

## Casos de uso

- Distribucion de modelos en entornos con ancho de banda limitado: el contenedor XNT1 reduce el shard de 3,42 GB a 2,27 GB (33,61 % menos), lo que abarata la descarga y el almacenamiento en registros internos o espejos.
- Archivo a largo plazo de checkpoints BF16: al ser bit-exacto y verificar SHA-256 al cargar, permite conservar pesos sin perdida frente a cuantizaciones irreversibles como int8 o int4.
- Despliegue en servidores con almacenamiento restringido: se descomprime el shard a safetensors y se carga con transformers como cualquier otro modelo de generacion de texto de 1,7B.
- Integracion en pipelines de evaluacion reproducible: la verificacion de hash permite comprobar que los pesos evaluados coinciden exactamente con los del modelo base.
- Pruebas de codecs de compresion: el repositorio sirve como caso real de aplicacion de XENO sobre un modelo de 1,7B con datos de ratio medibles (66,39 %).
- Uso como punto de partida para experimentos de cuantizacion: tras descomprimir, los pesos BF16 son idoneos para aplicar GPTQ, AWQ o GGUF sin partir de una fuente ya degradada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni del modelo reempaquetado ni del base.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,4 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 5-6 GB para contexto moderado.
- Con cuantizacion posterior a la descompresion (por ejemplo int4 o GGUF Q4) el requisito baja a unos 1-1,5 GB de pesos, aunque la cuantizacion no forma parte de este repositorio.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas, como RTX 3060, RTX 4060, RTX 4070 o superiores; en GPUs profesionales funciona en A10, L4, A100 o H100 con holgura.
- Cabe en GPU consumer, incluidas tarjetas de gama media con 6-8 GB en BF16 y de gama baja con 4 GB si se cuantiza tras la descompresion.
- Opciones de despliegue: los pesos deben convertirse primero a safetensors con el codec XENO y luego cargarse con transformers, vLLM, TGI o llama.cpp (tras conversion a GGUF en este ultimo caso); no hay soporte nativo de XNT1 en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: 2,27 GB para el contenedor comprimido; 3,42 GB si se descomprime a safetensors y se mantienen ambos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-XENO | ~1,7B | no disponible | XNT1 (comprimido sin perdida) | apache-2.0 | Hugging Face, requiere codec XENO |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | ~1,7B | no disponible | safetensors BF16 | apache-2.0 | Hugging Face, carga directa |
| SmolLM2-1.7B-Instruct en GGUF (cuantizado) | ~1,7B | no disponible | GGUF (Q4/Q8) | apache-2.0 | disponible en repos de terceros |
| Modelos comparables de 1-2B (no disponibles) | - | - | - | - | - |

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: cualquier caracteristica, sesgo o limitacion del modelo base SmolLM2-1.7B-Instruct se mantiene intacta.
- Al ser un reempaquetado, no se ha publicado ninguna evaluacion propia de este repositorio.
- La carga exige el codec XENO (`bahira/xeno`, modulo `xnt.py`), por lo que el repositorio no funciona directamente con `AutoModelForCausalLM.from_pretrained` sin una etapa previa de descompresion.
- El SHA-256 se verifica en carga con `iter_xnt_tensors(..., verify=True)`; si se omite la verificacion se pierde la garantia de integridad bit-exacta.
- Riesgo de alucinacion: no evaluado en la informacion disponible, se hereda el comportamiento del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0, permisiva para uso comercial, con las atribuciones a HuggingFaceTB (base) y bahira/xeno (codec) indicadas por el autor.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta y no esta verificado por el autor del modelo base, lo que conviene tener en cuenta para uso en produccion.
- La ficha declara `region: usar` y `endpoints_compatible`, pero no se aportan datos sobre compatibilidad efectiva con Inference Endpoints al requerir descompresion.

## Enlaces

- Hugging Face: https://huggingface.co/ichibanm/SmolLM2-1.7B-Instruct-XENO
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Codec XENO: https://github.com/bahira/xeno
- Apoyo al autor del codec: https://ko-fi.com/bahira
