# EEU/EEU-Dory2.0-4B-Abliterated

## Resumen

EEU-Dory2.0-4B-Abliterated es una variante "abliterated" (con las direcciones de rechazo ortogonalizadas) del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario EEU en Hugging Face. El modelo original procede de NVIDIA Nemotron Labs y tiene aproximadamente 4.000 millones de parametros en formato BF16, orientado a generacion de texto y conversacion. La modificacion elimina parcialmente los mecanismos de rechazo del modelo base para reducir las negativas a peticiones, manteniendo el resto de pesos lo mas intacto posible.

La relevancia practica de esta ficha es que documenta una edicion de comunidad sobre un checkpoint de NVIDIA, con detalles tecnicos del proceso de abliteration (separacion de rechazo con Cohen's d = 7.63, divergencia KL de solo 0,0471 respecto al original) y una licencia heredada OpenMDW-1.1. El repositorio figura sin descargas ni likes en el momento de la consulta y con un tamano de 0,0 GB, lo que sugiere que los pesos no estaban materializados o accesibles en ese instante.

Se trata, por tanto, de una ficha centrada en un modelo pequeno (4B) de tipo decoder-only, con capacidades de razonamiento en modo "think" (etiquetas think) y sin modo no-thinking, segun se deduce de la descripcion del proceso de abliteration. Muchos de los datos finos (contexto, cuantizaciones, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia NVIDIA Nemotron Labs Dory2.0, segun metadatos; detalles internos no disponibles) |
| Parametros totales | ~4B (según nombre del checkpoint; no confirmado numericamente en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en este repo; existen GGUF cuantizados en el repo hermano `EEU/EEU-Dory2.0-4B-Abliterated-GGUF` (no se detallan los formatos concretos) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (herencia de la licencia upstream; tag `license:other`) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 es un transformer decoder-only de aproximadamente 4B de parametros, entrenado por NVIDIA Nemotron Labs y distribuido en BF16 con safetensors. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o similar. Tampoco se documentan innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.).

La edicion del autor aplica una "abliteration" con proyecciones direccionales biproyectadas que preservan la norma, extraidas tanto del modo de razonamiento (etiquetas think) como del modo no-thinking. Concretamente, se modifican las proyecciones de escritura residual (`out_proj`, `o_proj`, `down_proj`) en las capas 6 a 50, con un factor alpha = 1,15 y preservacion de la norma de columna. La separacion de rechazo medida alcanza un Cohen's d = 7,63 en el bucle 0, capa 33, con similitud coseno entre bucles de 0,88. La divergencia KL frente al modelo original es baja (0,0471), lo que sugiere que la alteracion funcional fuera de la direccion de rechazo es limitada.

## Capacidades

- Generacion de texto y conversacion mult-turno en el dominio general, heredadas del modelo base.
- Modos diferenciados de razonamiento (etiquetas think) y respuesta directa (no-thinking), segun la descripcion del proceso de abliteration.
- Razonamiento reducido o ausente de rechazo a peticiones, al haberse ortogonalizado la direccion de rechazo (objetivo principal del autor).
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles (el pipeline declarado es text-generation).

## Casos de uso

- Despliegue local de un chatbot conversacional en un portatil o estacion de trabajo con GPU de consumo de 8-16 GB, usando los cuantizados GGUF del repositorio hermano y llama.cpp u Ollama.
- Evaluacion de investigacion en seguridad y alineacion: comparar respuestas del modelo base frente a la version abliterated para medir la eficacia de la ortogonalizacion de rechazo.
- Generacion de texto creativo o de ficcion sin friccion por politicas de rechazo, en entornos donde el operador controla el filtrado posterior.
- Integracion en pipelines de generacion batch de datos sinteticos de texto donde interesa reducir negativas y el operador aplica su propia moderacion.
- Prototipado rapido de asistentes especializados por dominio mediante ajuste fino ligero sobre el checkpoint BF16, con la ventaja de un tamano manejable (~4B).
- Benchmark de tecnicas de abliteration: el repositorio documenta metricas (Cohen's d, KL, capas afectadas) utiles como referencia reproducible para otros investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si reporta metricas del proceso de abliteration:

| Metrica | Valor |
|---|---|
| Separacion de rechazo (Cohen's d) | 7,63 (bucle 0, capa 33) |
| Similitud coseno entre bucles | 0,88 |
| Divergencia KL frente al modelo base | 0,0471 |
| Capas modificadas | 6–50 (`out_proj`, `o_proj`, `down_proj`) |
| Factor alpha | 1,15 (preservacion de norma de columna) |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 8 GB por los ~4B de parametros, mas overhead de contexto y KV cache (estimacion orientativa; no confirmada en la informacion).
- VRAM estimada en cuantizacion 4-bit: del orden de 2,5–3 GB de pesos, lo que permite ejecucion en GPU de consumo de 6–8 GB con contexto moderado.
- GPU recomendadas: cualquier GPU moderna con 8 GB o mas para BF16 (RTX 3060 Ti/4060 Ti/4070/4080/4090, A10, L4); para cuantizacion Q4 son suficientes GPUs de 6–8 GB (GTX 1660 Ti, RTX 3050, etc., segun soporte de llama.cpp).
- Cabe en GPU de consumo: si, tanto en BF16 en GPUs de 8-16 GB como en cuantizado en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp y Ollama con los GGUF del repo hermano; vLLM/TGI para BF16 si la arquitectura es compatible (no confirmado); transformers con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EEU-Dory2.0-4B-Abliterated | ~4B | no disponible | OpenMDW-1.1 | Version abliterated del base de NVIDIA |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | ~4B | no disponible | OpenMDW-1.1 | Modelo base sin modificar |
| EEU/EEU-Dory2.0-4B-Abliterated-GGUF | ~4B (cuantizado) | no disponible | OpenMDW-1.1 | Mismo modelo en GGUF para ejecucion local |

No se dispone de otros modelos comparables de la misma familia o tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una version abliterated, el modelo puede generar contenido que el modelo base rechazaria; el operador debe asumir la responsabilidad del filtrado y la moderacion.
- La abliteration no elimina necesariamente todos los sesgos del modelo base y puede introducir degradaciones sutiles fuera de la direccion de rechazo (aunque la KL reportada sea baja, 0,0471).
- No se detallan idiomas soportados ni longitud de contexto; asumir valores por defecto puede provocar fallos en produccion.
- Riesgo de alucinacion inherente a un modelo de ~4B; no hay datos de evaluacion publicados en este repo.
- La licencia OpenMDW-1.1 (heredada) puede imponer condiciones adicionales de uso; revisar el texto enlazado antes de uso comercial.
- El repositorio aparece con 0 descargas, 0 likes y 0,0 GB de tamano, lo que indica que los pesos podrian no estar subidos o accesibles; verificar antes de integrarlo en un pipeline.
- No hay informacion sobre tool calling ni capacidades de agente; no asumir su presencia en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/EEU/EEU-Dory2.0-4B-Abliterated
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio GGUF hermano: https://huggingface.co/EEU/EEU-Dory2.0-4B-Abliterated-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
