# BobClawblaw/Qwen3.8-Flash-Next-INT4-Mixed-TensorFold

## Resumen

Qwen3.8-Flash-Next-INT4-Mixed-TensorFold es una reescritura de formato (no una nueva cuantizacion) del checkpoint cuantizado Minachist/Qwen3.8-Flash-Next-INT4-Mixed-AutoRound, publicada por BobClawblaw. El modelo original es una variante multimodal de tipo Mixture of Experts (MoE) de la familia Qwen3.8-Flash-Next, con soporte de texto, imagen y video, tool calling, modo de razonamiento (etiquetas think) y una cabeza MTP para decodificacion especulativa.

Esta publicacion concreta reorganiza los pesos para que el motor TensorFold los sirva en pares de NVIDIA DGX Spark con tensor parallelism TP=2. Los valores int4 de los expertos enrutados son identicos bit a bit a los de AutoRound; los lineales int6 e int8 se conservan como enteros con sus escalas; la tabla n-gram (PLE) en bf16 de 102 GB se comprime a e4m3 de 51 GB; y la torre de vision se copia sin cambios. El repositorio ocupa unos 119 GB en 95 archivos (182,5 GB de tamano de repo reportado por Hugging Face).

Su relevancia es operativa: ahorra a los usuarios del recetario de despliegue una descarga de 165 GB y unos 25 minutos de GPU de conversion, y permite ejecutar un MoE multimodal de gran tamano con ventana de 262.144 tokens (perfil de 1M con YaRN x4) sobre hardware DGX Spark emparejado. No es un modelo para consumo general ni para motores estandar sin parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atencion, DeltaNet, expertos compartidos, mezcladores hyper-connection, indexer, proyecciones PLE y torre de vision de 27 bloques; cabeza MTP para decodificacion especulativa |
| Parametros totales | no disponible (el recuento de parametros de la ficha de HF no esta verificado y el autor advierte de no inferir tamano de pesos a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en ambos rangos; perfil de 1M con YaRN x4 |
| Tipos de cuantizacion | Expertos enrutados int4 simetrico (grupos de 128, escalas fp16 convertidas a bf16 en grupos de 64 con sesgo -8 x escala, layout affine tipo MLX); lineales int6 (grupos de 64) e int8 como bytes int8 con escalas fp32; tabla n-gram (PLE) en e4m3 con una escala por tabla; expertos de la capa MTP en 4 bits affine (grupos de 64, min/max); embeddings en bf16 |
| Idiomas soportados | en, multilingual |
| Licencia | qwen-community (Qwen Community License del modelo fuente) |
| Formato de pesos | safetensors, layout TensorFold (quant_method "affine-experts", bits 4, group_size 64, formato "affine-experts-v2") |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con componentes poco habituales: capas DeltaNet, un experto compartido, mezcladores hyper-connection, un indexer y proyecciones PLE (con una tabla n-gram de gran tamano), ademas de una torre de vision de 27 bloques en bf16 y una cabeza MTP (multi-token prediction) que actua como draft para decodificacion especulativa. La verificacion se ejecuta con los pesos principales.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO: no disponible. Lo que si documenta la model card es el proceso de conversion: los expertos enrutados conservan las palabras empaquetadas int4 del checkpoint AutoRound de Minachist sin recuantizar; los lineales int6 e int8 se reempaquetan como enteros int8 con escalas fp32; la tabla n-gram bf16 de 102 GB pasa a e4m3 de 51 GB (3 bits de mantisa por valor, la forma que usa la exportacion NVFP4 de NVIDIA); los expertos de la capa MTP se cuantizan a 4 bits affine; y router, normas, conv taps, torre de vision y proyecciones MTP se copian exactamente. El desempaquetado de compressed-tensors se verifico bit a bit contra la libreria compressed-tensors 0.19.0; en una capa muestreada, los expertos decodificados difieren de la dequantizacion fuente en 1,7e-3 de rms relativo por el redondeo fp16 a bf16 de las escalas, y el kernel int8 coincide con una referencia fp32 dequantizada a 3e-7 relativo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagen y video (torre de vision de 27 bloques, bf16, sin cambios respecto al checkpoint fuente); pipelines image-text-to-text y video-text-to-text.
- Tool calling y function calling.
- Modo de razonamiento con etiquetas think.
- Decodificacion especulativa mediante cabeza MTP y borradores por copia.
- Ventana de contexto de 262.144 tokens y perfil de 1M con YaRN x4.
- Capacidades multilingues (idiomas declarados: en y multilingual).
- Soporte de agentes y razonamiento multi-paso derivado del tool calling y del modo de razonamiento.
- Servicio con hasta dieciséis streams concurrentes en el recetario de referencia.

## Casos de uso

- Analisis de video de larga duracion: el modelo acepta video como entrada y dispone de 262.144 tokens de contexto, lo que permite resumir o consultar grabaciones extensas sin trocear manualmente; en el recetario, las caracteristicas del video se reparten entre dos rangos (el rango 0 ejecuta la torre y el rango 1 recibe las caracteristicas de cada peticion).
- Revision documental con imagenes: extraccion de datos de capturas, formularios o diagramas combinada con texto largo en una misma ventana, usando el pipeline image-text-to-text.
- Agentes con herramientas: el soporte de tool calling y el modo de razonamiento permiten cadenas de varios pasos donde el modelo decide que funcion invocar, interpreta el resultado y continua; el recetario incluye pruebas de tool calls y esquemas JSON.
- Asistencia conversacional de contexto largo: dieciseis streams concurrentes con ventana completa de 262.144 tokens en ambos rangos, adecuado para sesiones multi-turno con historial extenso.
- Generacion y revision de codigo: el recetario de evaluacion mide HumanEval, lo que indica uso previsto en tareas de programacion; encaja en pipelines internos donde el modelo propone parches y valida con herramientas.
- Razonamiento matematico multilingue: el suite de evaluacion incluye GSM8K y MGSM, orientado a resolucion de problemas aritmeticos en varios idiomas.
- Despliegue en infraestructura DGX Spark: caso de uso de plataforma, con TensorFold a TP=2, perfil de 1M con YaRN y decodificacion especulativa activada.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que las mediciones de calidad y velocidad sobre el par de DGX Spark (MMLU, GSM8K, MGSM, HumanEval, IFEval, tool calls, esquemas JSON, contexto largo hasta 64k, vision y comprobaciones de exactitud) estan en el README del recetario y en su carpeta `evidence/`, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de inferencia; el autor advierte explicitamente de no inferir VRAM del recuento de parametros de la ficha de HF. El repositorio ocupa unos 119 GB en 95 archivos: cuerpo y expertos unos 71 GiB, tabla n-gram e4m3 51 GiB (bloqueada en memoria host por el motor) y torre de vision 0,84 GiB.
- GPU recomendadas: pares de NVIDIA DGX Spark, con una copia por nodo y TensorFold en TP=2.
- GPU de consumo: no disponible; el layout y el motor no estan pensados para GPU consumer.
- Opciones de despliegue: TensorFold con el parche del recetario (el TensorFold 0.6.6 estandar no lee esta carpeta). Arranque con `python3 -m spark up`, configurando `converted_repo` y `converted_revision` en `recipe.toml` para descargar esta carpeta en lugar de convertir. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; las mediciones estan referenciadas al README del recetario y a `evidence/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-INT4-Mixed-TensorFold (este) | no disponible | 262.144 (1M con YaRN x4) | safetensors, layout TensorFold; TensorFold parcheado en DGX Spark TP=2 | qwen-community | Hugging Face, 18 descargas, 0 likes |
| Minachist/Qwen3.8-Flash-Next-INT4-Mixed-AutoRound | no disponible | no disponible | safetensors, compressed-tensors (int4/int6/int8) | qwen-community | Hugging Face (modelo base) |
| Checkpoint original Qwen3.8-Flash-Next | no disponible | no disponible | safetensors bf16 (snapshot de 165 GB) | Qwen Community License | no disponible |

No se dispone de datos de benchmarks ni de parametros para establecer una comparativa de rendimiento con alternativas de la misma categoria; los unicos puntos comparables son el formato, el motor de servicio y el proceso de cuantizacion.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el parche de TensorFold del recetario; TensorFold 0.6.6 sin parche no lee esta carpeta.
- Solo esta validado para el despliegue descrito (pares de DGX Spark, TP=2); no hay informacion de funcionamiento en otras configuraciones.
- La tabla n-gram en e4m3 introduce 3 bits de mantisa por valor y la conversion de escalas fp16 a bf16 introduce un error de 1,7e-3 de rms relativo en los expertos; los expertos de la capa MTP se recuantizan a 4 bits y solo sirven como borrador.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; aplican las advertencias habituales de modelos generativos multimodales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura de idiomas: solo se declaran en y multilingual; no hay lista cerrada de idiomas.
- Licencia: Qwen Community License del modelo fuente; hay que revisar sus terminos antes de uso comercial. El trabajo de cuantizacion de Minachist y esta conversion se distribuyen bajo la misma licencia.
- Sin afiliacion con Alibaba, Qwen, Intel ni Minachist.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para dimensionar memoria.
- La exactitud del kernel y del desempaquetado se verifico en capas muestreadas, no en todos los tensores.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen3.8-Flash-Next-INT4-Mixed-TensorFold
- Modelo base: https://huggingface.co/Minachist/Qwen3.8-Flash-Next-INT4-Mixed-AutoRound
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Recetario de despliegue en dos DGX Spark: https://github.com/BobClawblaw/qwen38-flashnext-int4mixed-2x-dgx-sparks
- Tarjeta social: https://huggingface.co/BobClawblaw/Qwen3.8-Flash-Next-INT4-Mixed-TensorFold/resolve/main/social-card.png
