# glyd/Qwen3.5-9B-glyd

## Resumen

Qwen3.5-9B-glyd es un checkpoint del modelo Qwen3.5-9B de Alibaba Qwen, reempaquetado por el usuario glyd mediante la herramienta de compresion sin perdida Glyd. El modelo base es un transformer denso de aproximadamente 8,95 mil millones de parametros (el Hub reporta 11,67 mil millones porque cuenta los tensores empaquetados como bytes U8). La aportacion de este checkpoint no es un reentrenamiento ni un fine-tuning: los pesos son exactamente los de Qwen3.5-9B, pero almacenados en 11,85 GiB en lugar de los 16,68 GiB de bf16, una reduccion del 29,0 por ciento, y cada peso decodifica al valor bf16 original bit a bit.

El interes practico esta en el ahorro de almacenamiento y de ancho de banda de descarga sin ninguna perdida de calidad, algo relevante para despliegues con muchas replicas o para entornos con almacenamiento limitado. Sin embargo, el formato requiere la libreria propietaria Glyd, un loader especifico (Qwen3_5ForCausalLM) y hardware NVIDIA con driver 580 o superior, lo que limita su portabilidad frente a los pesos bf16 o GGUF convencionales.

La ficha se centra en lo que la informacion disponible permite afirmar. Los datos sobre arquitectura interna, contexto, idiomas y entrenamiento del modelo base no se detallan en la model card proporcionada, por lo que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (clase Qwen3_5ForCausalLM); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (8,95B reales); el Hub reporta 11.670.880.634 por el empaquetado U8 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Empaquetado sin perdida Glyd (8-bit U8 en disco, decodifica a bf16); no es cuantizacion con perdida |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (pesos heredados de Qwen/Qwen3.5-9B); Glyd tambien Apache-2.0 |
| Formato de pesos | safetensors empaquetados Glyd (153 matrices empaquetadas y 226 tensores sin empaquetar); requiere libreria glyd >= 0.29.1 |

## Arquitectura y entrenamiento

El checkpoint contiene el modelo de lenguaje que construye el loader de Glyd, Qwen3_5ForCausalLM, con 153 matrices empaquetadas y 226 tensores guardados tal cual. No se incluyen los modulos model.visual, mtp.fc, mtp.layers, mtp.norm, mtp.pre_fc_norm_embedding ni mtp.pre_fc_norm_hidden, por lo que las capacidades multimodales o de multi-token prediction del modelo base, si las tuviera, no estan presentes en este paquete. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen3.5-9B y no se detallan aqui.

La innovacion tecnica es el propio formato Glyd: una codificacion sin perdida que reduce el peso en disco un 29,0 por ciento respecto a bf16 manteniendo la decodificacion bit a bit exacta. La verificacion se realiza con `glyd.from_pretrained(..., verify=True)`, que decodifica cada tensor empaquetado y lo compara con el sha256 almacenado en glyd.json. No hay decodificacion especulativa, atencion lineal ni otras modificaciones arquitectonicas: es el mismo modelo, solo reempaquetado.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-9B, aunque la model card no las detalla.
- Codigo y matematicas: presumiblemente presentes por la familia Qwen3.5, pero no confirmadas en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Vision: no incluida; el modulo model.visual queda excluido del checkpoint.
- Modo thinking: no disponible en la informacion proporcionada.
- Verificacion de integridad: capacidad propia del formato Glyd mediante checksums sha256 por tensor.

## Casos de uso

- Despliegue con almacenamiento restringido: usar el checkpoint Glyd en lugar de los pesos bf16 reduce el espacio en disco un 29,0 por ciento (11,85 GiB frente a 16,68 GiB), util en nodos con volumen limitado o en registros de imagenes de contenedor.
- Distribucion de modelos en redes internas: el menor tamano acelera la descarga y la sincronizacion entre replicas, manteniendo exactitud bit a bit con el original.
- Servicio de inferencia en GPU NVIDIA: con el loader glyd y driver 580 o superior, se puede servir el modelo en Ampere, Ada, Hopper o Blackwell para tareas de generacion de texto.
- Validacion de integridad en pipelines de MLOps: ejecutar `verify=True` en la fase de carga para comprobar que los pesos decodificados coinciden con los hashes del modelo base antes de ponerlo en produccion.
- Reproducibilidad de experimentos: al decodificar al valor bf16 original, los resultados de evaluacion deberian coincidir con los del modelo base, lo que facilita comparaciones controladas.
- Archivado a largo plazo: almacenar una copia comprimida sin perdida del modelo base para conservar los pesos exactos con menor coste de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al decodificar a bf16, el modelo ocupa en memoria aproximadamente el mismo espacio que el original (unos 16,7 GiB de pesos en bf16), mas overhead de activaciones y cache KV.
- GPU recomendadas: NVIDIA Ampere, Ada, Hopper o Blackwell (requisito del loader Glyd); driver 580 o superior.
- Cabe en GPU de consumo: no confirmado; por tamano, seria necesario al menos una GPU con 24 GB o mas para bf16, pero la informacion no lo verifica.
- Opciones de despliegue: libreria glyd (`pip install "glyd[gpu]"`), version 0.29.1 o posterior, en Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| glyd/Qwen3.5-9B-glyd | 8,95B | no disponible | Glyd (safetensors empaquetado) | Apache-2.0 | Compresion sin perdida, requiere loader Glyd y GPU NVIDIA |
| Qwen/Qwen3.5-9B | 8,95B | no disponible | bf16 safetensors | Apache-2.0 | Modelo base original, mayor compatibilidad de herramientas |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia de herramienta propietaria: requiere la libreria glyd (>= 0.29.1) y su loader especifico; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI.
- Restriccion de hardware: solo funciona en Linux con GPU NVIDIA Ampere, Ada, Hopper o Blackwell y driver 580 o superior.
- Modulos excluidos: no incluye model.visual ni los modulos mtp, por lo que no ofrece vision ni multi-token prediction aunque el base los tuviera.
- Sin datos de evaluacion propios: no hay benchmarks publicados para este checkpoint; el rendimiento debe inferirse del modelo base.
- Idiomas y contexto no documentados: la model card no especifica ventana de contexto ni cobertura linguistica.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen3.5-9B; no se documentan en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3.5-9B por si imponen condiciones adicionales.
- Verificacion costosa: `verify=True` decodifica todos los tensores y compara hashes, lo que anade tiempo de carga.

## Enlaces

- Hugging Face: https://huggingface.co/glyd/Qwen3.5-9B-glyd
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Repositorio de Glyd: https://github.com/surya-koritala/Glyd
