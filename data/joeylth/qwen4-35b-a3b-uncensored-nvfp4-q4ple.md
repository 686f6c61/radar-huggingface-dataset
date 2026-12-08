# Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE es un repack en formato GGUF del modelo abliterado Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen y posteriormente modificado por OpenUncensored para reducir su comportamiento de rechazo. El autor de este repositorio, Joeylth, se limita a recomprimir el formato: conserva los tensores NVFP4 de los expertos enrutados del repositorio fuente y recuantiza la tabla de n-gramas (PLE) de FP8 a IQ4_NL para reducir el tamano en disco.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: ofrece dos variantes (Budget y Full) que ocupan entre 31,32 GiB y 34,52 GiB, con los expertos siempre en NVFP4 y la unica diferencia en la precision de las capas densas (Q8_0 frente a BF16). Incluye la cabeza MTP para decodificacion especulativa y un proyector de vision separado para entrada de imagen.

Es relevante ahora porque permite ejecutar un modelo con 56.376.752.000 parametros totales (segun safetensors) en una unica GPU de consumo como la RTX 5070 de 12 GB, apoyandose en offload a RAM del sistema, con un rendimiento medido de aproximadamente 1.700 tok/s en prefill y 70 tok/s en decodificacion en esa configuracion. La licencia Apache-2.0 heredada facilita su uso comercial, aunque la naturaleza abliterada introduce riesgos de contenido que deben evaluarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza MTP y proyector de vision |
| Parametros totales | 56.376.752.000 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_NL (tabla PLE), Q8_0 o BF16 (capas densas), F32 (escalas), BF16 (proyector de vision) |
| Idiomas soportados | zh, en (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos tiers: BUDGET y FULL) mas mmproj GGUF separado para vision |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen4-35B-A3B. La arquitectura combina capas densas con expertos enrutados y una tabla de n-gramas denominada PLE (n-gram table), ademas de una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. El repositorio incluye tambien un proyector de vision (`mmproj-Qwen4-35B-A3B-NVFP4-BF16.gguf`, 0,84 GiB) que se carga por separado para entrada de imagen, lo que confirma capacidades multimodales de tipo image-text-to-text.

En cuanto al proceso de cuantizacion aplicado en este repositorio: los expertos enrutados (120 tensores, 16,88 GiB) no se recuantizan y conservan los tensores NVFP4 del repositorio fuente, con precision mixta ModelOpt de 4 bits y una escala E4M3 por cada 16 pesos. La tabla PLE, almacenada en origen como FP8 (E4M3) con una escala global, se recuantiza a IQ4_NL (32 valores por bloque, 18 bytes, cuantizador de tabla), con un RMSE relativo muestreado frente a FP8 de aproximadamente un 8,0 %, reduciendo el tamano de 19,07 GiB a 10,73 GiB. Las capas densas se mantienen en Q8_0 en el tier Budget y en BF16 sin tocar en el tier Full. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision separado.
- Razonamiento y respuesta a instrucciones, con comportamiento de rechazo reducido por el proceso de abliteration.
- Decodificacion especulativa habilitable gracias a la cabeza MTP incluida en el archivo.
- Soporte multilingue limitado a chino e ingles segun la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de consumo: el tier Budget (31,32 GiB) con offload de capas a RAM permite ejecutar el modelo en una RTX 5070 de 12 GB con 64 GB de RAM, segun las pruebas del autor, adecuado para prototipado e investigacion sin infraestructura de datacenter.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterado, sirve para estudiar el comportamiento de rechazo, sesgos y contenido no filtrado en entornos controlados de evaluacion.
- Procesamiento de documentos con imagen: el proyector de vision permite tareas de image-text-to-text como descripcion de figuras o extraccion de informacion de capturas, cargando el mmproj junto al modelo principal.
- Generacion de texto creativo sin restricciones editoriales: el caracter uncensored lo hace util para escritura de ficcion o guiones donde los filtros estandar resultan limitativos, siempre con revision humana.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite medir aceleraciones de inferencia en pipelines de investigacion sobre tecnicas de decodificacion.
- Evaluacion comparativa de cuantizaciones: los dos tiers (Q8_0 frente a BF16 en capas densas) permiten estudiar el impacto de la precision de capas densas en calidad y velocidad sobre el mismo esqueleto de expertos NVFP4.
- Servicio conversacional de bajo coste en ingles o chino: con un throughput medido de unos 70 tok/s en decodificacion y 1.700 tok/s en prefill en la configuracion probada, puede sostener chat interactivo en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son mediciones de inferencia del autor en una RTX 5070 (12 GB VRAM) con 64 GB DDR4-2666 y Windows:

| Metrica | Valor medido | Configuracion |
|---|---|---|
| Prefill (contexto largo) | ~1.700 tok/s | PolyStrata / KVMem, ajustes KVMem afinados |
| Decodificacion | ~70 tok/s | PolyStrata / KVMem, ajustes KVMem afinados |
| Ventaja tier Budget frente a Full | hasta ~30 % mas rapido | LM Studio, llama.cpp CUDA 12 runtime 2.86.0, offload y MTP activados |

## Requisitos de hardware

- VRAM estimada: el tier Budget ocupa 31,32 GiB y el Full 34,52 GiB en disco; con offload de capas a RAM puede ejecutarse en GPUs de 12 GB como la RTX 5070 probada por el autor.
- RAM del sistema: 64 GB DDR4-2666 en la configuracion de referencia; recomendable al menos esa cantidad para el offload.
- GPU recomendadas: RTX 5070 (12 GB) verificada; para carga completa en VRAM sin offload se necesitarian GPUs de 40-48 GB o superiores (A100 80 GB, H100, RTX 6000 Ada), aunque no se han probado en la informacion disponible.
- Cabe en GPU de consumo: si, con offload parcial; el tier Budget es el recomendado para VRAM limitada.
- Opciones de despliegue: LM Studio con runtime llama.cpp CUDA 12 (version 2.86.0 probada), PolyStrata y KVMem (probados); otros motores no verificados. El tensor PLE requiere que el loader soporte IQ4_NL o Q8_0.
- Latencia y throughput: ~1.700 tok/s en prefill y ~70 tok/s en decodificacion en la maquina de referencia con contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE (este) | 56,38 B | no disponible | GGUF (NVFP4 + IQ4_NL) | Apache-2.0 | Abliterado, dos tiers, vision via mmproj |
| stien95/Qwen4-35B-A3B-Uncensored-NVFP4 (fuente) | no disponible | no disponible | NVFP4 (ModelOpt) | Apache-2.0 | Modelo base del que se repacka este GGUF |
| Qwen/Qwen4-35B-A3B (original) | no disponible | no disponible | safetensors | Apache-2.0 | Version oficial sin abliteration |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: el comportamiento de rechazo reducido no garantiza que las salidas sean correctas o seguras; el propio autor advierte que el riesgo debe evaluarse por cuenta propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a chino e ingles segun la model card; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la informacion disponible.
- El tensor PLE solo es compatible con loaders que soporten IQ4_NL o Q8_0; una build temprana con Q4_0 producia salidas incoherentes en algunos motores.
- Solo se han verificado las configuraciones LM Studio, PolyStrata y KVMem en Windows con RTX 5070; otros hardware y runtimes pueden comportarse de forma distinta.
- Licencia Apache-2.0 permite uso comercial, pero exige conservar el aviso de copyright upstream, declarar los cambios realizados y no presentar el resultado como una release oficial de Qwen.
- El rendimiento depende criticamente del offload a RAM; sin suficiente RAM del sistema el modelo no cargara.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Joeylth/Qwen4-35B-A3B-Uncensored-NVFP4-Q4PLE
- Modelo base (NVFP4): https://huggingface.co/stien95/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0 del original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- LM Studio: https://lmstudio.ai/
- PolyStrata: https://github.com/simplexai-labs/PolyStrata
- KVMem: https://github.com/kvmem/kvmem
