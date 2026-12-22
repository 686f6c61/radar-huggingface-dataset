# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G-Vision-DSpark

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G-Vision-DSpark es un empaquetado de un solo fichero en formato Basalt que combina tres componentes: el modelo de texto abliterado Mix-128G derivado de DeepSeek-V4.1-Flash-1214, el proyector de vision de OrcaRouter y el drafter DSpark original de DeepSeek. Lo publica el usuario disillusioned (no el laboratorio DeepSeek) y esta pensado para servir el modelo con decodificacion especulativa y capacidad multimodal imagen-texto desde un unico archivo de 220,25 GiB.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) en precision mixta, con pesos de expertos enrutados cuantizados en IQ1_S, IQ1_M e IQ2_XXS, y el resto de pesos de texto en BF16, F32 y cuantizaciones K (Q4_K, Q5_K, Q6_K). El pack incrusta tambien una tabla Engram de 103 GiB en IQ4_NL, el tokenizador y la plantilla de chat. La etiqueta "128G" proviene de la mezcla de OrcaRouter, no de un recuento de parametros verificado.

Su relevancia es de nicho: es una conversion de conveniencia para quien quiera un unico fichero con vision, decodificacion especulativa y un modelo de texto con el comportamiento de rechazo reducido, servido con el runtime Basalt 0.10.0. No es un modelo oficial de DeepSeek y no tiene benchmarks medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en precision mixta (derivado de DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens configurados en el ejemplo de servicio (`--max-context 1048576`); el contexto efectivo depende de la colocacion en memoria y de la VRAM libre |
| Tipos de cuantizacion | Expertos enrutados: IQ1_S, IQ1_M, IQ2_XXS. Otros pesos de texto: BF16, F32, Q4_K, Q5_K, Q6_K. Tabla Engram: IQ4_NL. Proyector de vision: BF16 y F32. Drafter DSpark: MXFP8, MXFP4, BF16 y F32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Basalt (fichero unico `.basalt` de 236.487.819.237 bytes, 220,25 GiB) |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 236,5 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 y orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento

El pack integra tres piezas. Primero, un modelo de texto MoE abliterado (Mix-128G) procedente de OrcaRouter, que a su vez deriva de DeepSeek-V4.1-Flash-1214; "abliterated" indica una modificacion de pesos orientada a reducir el comportamiento de rechazo. Segundo, el proyector de vision BF16/F32 de OrcaRouter, incrustado en el pack y verificado por SHA-256 frente al original. Tercero, el drafter DSpark original de DeepSeek, en formatos MXFP8, MXFP4, BF16 y F32, que habilita decodificacion especulativa.

La cuantizacion es heterogenea: los expertos enrutados van en formatos de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS), mientras que los pesos no enrutados se conservan en BF16, F32 o cuantizaciones K de mayor calidad. La tabla Engram, de 103 GiB, se lee de disco por defecto y debe alojarse en NVMe local rapido. El tokenizador y la plantilla de chat van embebidos en el pack.

El autor reporta verificaciones de integridad: 14 checksums de seccion correctos, 11 secciones con pesos de texto, indices y tokenizador coincidentes por SHA-256 con el pack de texto Mix-128G, 1.027 tensores preservados y 16 expandidos para compatibilidad (1.043 en total, coincidentes con los cinco shards GGUF preparados), y el drafter supero la comprobacion de formato DSpark de Basalt. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino.
- Entrada multimodal imagen-texto mediante el proyector de vision incrustado (pipeline image-text-to-text).
- Decodificacion especulativa con el drafter DSpark: el parametro `--spec 6` permite hasta cinco tokens de borrador junto al ultimo token aceptado, y `--draft-experts 128` habilita todos los expertos en cada etapa del drafter.
- Carga dinamica del codificador de vision bajo demanda en la primera GPU (`--vision dynamic`).
- Contexto configurable hasta 1.048.576 tokens.
- Comportamiento de rechazo reducido por la abliteracion del modelo de texto base.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio multimodal unificado en un solo fichero: desplegar generacion de texto y comprension de imagenes con un unico artefacto `.basalt`, sin gestionar por separado el modelo, el proyector y el drafter.
- Inferencia de contexto muy largo: conversaciones o documentos de hasta 1.048.576 tokens configurados, util para analisis de repositorios, expedientes o corpus extensos, siempre que la colocacion en memoria y la VRAM libre lo permitan.
- Aceleracion de la generacion con decodificacion especulativa: activar `--spec 6` y `--draft-experts 128` para reducir la latencia por token en entornos con dos GPU de 96 GB, a la espera de mediciones en el sistema objetivo.
- Despliegue en hardware de gama profesional: el ejemplo del autor usa dos RTX PRO 6000 Blackwell de 96 GB en modo split con KV en fp8, adecuado para equipos con 192 GB de VRAM agregada.
- Evaluacion de modelos abliterados: investigar el efecto de la reduccion de rechazo en tareas de seguridad, con la advertencia de que el modelo puede generar contenido danino.
- Procesamiento de imagenes con carga bajo demanda: usar `--vision dynamic` para cargar el codificador de vision solo cuando llega una peticion con imagen, ahorrando VRAM en cargas de trabajo mayoritariamente de texto.
- Integracion en pipelines de investigacion sobre MoE de baja precision: estudiar el impacto de cuantizar expertos enrutados a IQ1/IQ2 manteniendo el resto en BF16 y cuantizaciones K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento en doble GPU, la tasa de aceptacion del drafter y la calidad de imagen extremo a extremo aun no se han medido para este pack.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el pack ocupa 220,25 GiB en disco y la tabla Engram de 103 GiB se lee de disco por defecto. El ejemplo de servicio asume dos GPU de 96 GB (192 GB agregados) en modo split con KV en fp8.
- GPU recomendadas: dos RTX PRO 6000 Blackwell de 96 GB segun el ejemplo del autor. No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: no disponible; el tamano del pack y la tabla Engram de 103 GiB hacen inviable un despliegue en GPU de consumo con la configuracion descrita.
- Almacenamiento: NVMe local rapido obligatorio para la tabla Engram.
- Opciones de despliegue: runtime Basalt 0.10.0 (release de GitHub), con el comando `basalt serve`, `--gpu 0,1 --gpu-mode split --kv fp8 --spec 6 --draft-experts 128 --vision dynamic --max-context 1048576 --max-running 1`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; el autor indica que esta configuracion esta pendiente de pruebas en el sistema objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base oficial) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, deepseek-ai |
| DeepSeek-V4.1-Flash-1214-abliterated-GGUF (OrcaRouter) | no disponible | no disponible | Proyector de vision BF16 incluido | no disponible en la informacion | Hugging Face, orcarouter |
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G (Mix-128G de texto) | no disponible | no disponible | No | MIT | Hugging Face, disillusioned |
| Este pack (Vision-DSpark) | no disponible | Hasta 1.048.576 configurados | Si, proyector BF16/F32 | MIT | Hugging Face, disillusioned |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo de texto esta abliterado: OrcaRouter redujo el comportamiento de rechazo y el autor advierte de que puede generar contenido danino; hay que revisar las notas de uso de origen antes del despliegue.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones publicadas para este pack.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- La cuantizacion de expertos enrutados a IQ1_S, IQ1_M e IQ2_XXS puede degradar la calidad frente al modelo base en BF16; no hay mediciones que lo cuantifiquen.
- El contexto maximo de 1.048.576 tokens es una configuracion del servidor, no una garantia: el contexto efectivo depende de la colocacion en memoria y de la VRAM libre.
- Requiere NVMe local rapido para la tabla Engram de 103 GiB; un almacenamiento lento degradara la latencia.
- La configuracion de servicio del ejemplo esta pendiente de pruebas en el sistema objetivo; no hay datos de latencia ni throughput.
- El drafter usa los pesos originales de DeepSeek, no los abliterados; la interaccion entre ambos no esta evaluada.
- Licencia MIT en el pack, pero las condiciones de los modelos de origen (DeepSeek-V4.1-Flash-1214 y el GGUF de OrcaRouter) no se detallan en la informacion proporcionada; conviene verificar su compatibilidad para uso comercial.
- El pack no es un modelo oficial de DeepSeek y no cuenta con soporte del laboratorio.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G-Vision-DSpark
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base abliterado GGUF (OrcaRouter): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Notas de uso de OrcaRouter: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Proyector de vision de OrcaRouter: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/tree/5eb4c98642af002456366f559d3b27419d2cc53b
- Drafter DSpark original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Pack de texto Mix-128G: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G/tree/cdd2a26d357c5c9db12b03235cff735050f75691
- Release de Basalt 0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- Guia de DeepSeek en Basalt: https://github.com/jesdga95/basalt/blob/v0.10.0/docs/models/deepseek41.md
