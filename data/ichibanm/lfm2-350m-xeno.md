# ichibanm/LFM2-350M-XENO

## Resumen

LFM2-350M-XENO es una redistribución de los pesos del modelo LiquidAI/LFM2-350M de LiquidAI, empaquetados con el códec de compresión sin pérdida XENO en un contenedor propio denominado XNT1. No se trata de una cuantización: segun la model card, cada tensor BF16 se recupera bit a bit identico al original, con el SHA-256 del tensor original registrado en la cabecera del contenedor y verificado en la carga. El autor del repositorio es el usuario ichibanm.

El modelo base es un transformer de 350 millones de parametros, orientado a generacion de texto, con licencia "other" heredada de LiquidAI. La relevancia de esta ficha es acotada: el interes tecnico esta en el formato de compresion (ratio del 66,55% sobre los safetensors originales, de 0,71 GB a 0,47 GB) y no en una mejora de capacidades del modelo, que permanece identico al base.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye informacion sobre idiomas soportados ni resultados de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM2-350M; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 350 millones (segun el nombre del modelo base LFM2-350M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica: compresion sin perdida en BF16 (no es cuantizacion); el contenedor admite metodos `bf16` (comprimido con XENO) y `raw` (sin comprimir) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base LiquidAI/LFM2-350M) |
| Formato de pesos | Contenedor XNT1 (`model.safetensors.xnt`), convertible a safetensors mediante `xnt.py` |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base LiquidAI/LFM2-350M; este repositorio no modifica pesos ni entrenamiento, solo el empaquetado. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base uso RLHF o DPO.

La innovacion tecnica de este repositorio es el formato de contenedor XNT1: una cabecera binaria con la firma `b"XNT1"`, un entero de 32 bits con la longitud de la cabecera en little-endian, una cabecera JSON y a continuacion los blobs concatenados. Cada entrada JSON describe el nombre del tensor, su `dtype`, `shape`, metodo (`bf16` o `raw`), longitudes, desplazamiento en bytes y el `sha256` de los bytes originales del tensor, lo que permite verificar la integridad bit a bit al cargar con `iter_xnt_tensors(..., verify=True)`. El ratio medido en este repositorio es de 0,71 GB a 0,47 GB (66,55%).

## Capacidades

- Generacion de texto en BF16, con las mismas capacidades que el modelo base LiquidAI/LFM2-350M.
- Carga y verificacion de integridad bit a bit de los tensores mediante el contenedor XNT1 y el parametro `verify=True`.
- Conversion a safetensors para su uso con `transformers` de forma convencional.
- Carga directa en modelo mediante `load_xnt_into_model(model, shard_dir=...)`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingues especificas.

## Casos de uso

- Distribucion de pesos con menor huella de almacenamiento: el contenedor reduce el tamano de 0,71 GB a 0,47 GB sin perdida, util para repositorios con cuotas de almacenamiento o transferencias frecuentes.
- Verificacion de integridad en pipelines de despliegue: el SHA-256 por tensor en la cabecera permite comprobar que los pesos cargados coinciden con los originales antes de servir el modelo.
- Archivado a largo plazo de checkpoints BF16: al ser reversible bit a bit, sirve como formato de archivo sin renunciar a la precision original.
- Integracion en entornos con `transformers`: tras la conversion a safetensors con `save_file`, el modelo se carga como cualquier checkpoint del base.
- Prototipado de inferencia en local con un modelo de 350M parametros, donde el ahorro de espacio en disco es relevante.
- Evaluacion del codec XENO sobre tensores reales de un transformer pequeno, como banco de pruebas para medir ratios de compresion y tiempos de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 350 millones de parametros en BF16 el peso ocupa aproximadamente 0,7 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se indican en la informacion proporcionada; por tamano, cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente en BF16.
- Cabe en GPU consumer: si, por el tamano del modelo base (350M parametros).
- Opciones de despliegue: `transformers` tras convertir el contenedor XNT1 a safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ichibanm/LFM2-350M-XENO | 350M | no disponible | XNT1 (comprimido sin perdida) | other | Pesos identicos a LFM2-350M, 0,47 GB |
| LiquidAI/LFM2-350M | 350M | no disponible | safetensors | other | Modelo base original, 0,71 GB |
| Otros modelos de ~350M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tuning: las capacidades y limitaciones son las del base LiquidAI/LFM2-350M, cuyos detalles no se incluyen en la informacion proporcionada.
- La licencia es "other" y hereda las restricciones del modelo base; no se detallan los terminos, por lo que debe revisarse la licencia de LiquidAI/LFM2-350M antes de uso comercial.
- Requiere el codigo externo `bahira/xeno` (`xnt.py`) para desempaquetar; no es un safetensors estandar y no se carga directamente con `transformers` sin conversion previa.
- El repositorio no declara idiomas soportados ni datos de evaluacion; no hay evidencia propia de rendimiento.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; aplican los del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- La fecha de creacion indicada (2026-12-19) es la registrada en los metadatos del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichibanm/LFM2-350M-XENO
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M
- Codigo del codec XENO: https://github.com/bahira/xeno
- Apoyo al autor del codec: https://ko-fi.com/bahira
