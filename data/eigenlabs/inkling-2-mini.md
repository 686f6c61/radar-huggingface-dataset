# EigenLabs/Inkling-2-Mini

## Resumen

Inkling 2 Mini es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Thinking Machines Lab y distribuido bajo licencia Apache 2.0. Este repositorio concreto (EigenLabs/Inkling-2-Mini) es un espejo sin modificaciones del checkpoint original, preparado para servir el modelo en el runtime DarkBloom. Los pesos se mantienen en su formato nativo mixto NVFP4 / MXFP8 / BF16, sin conversion, recuantizacion ni fusion de tensores.

El modelo emplea una arquitectura denominada `inkling2_loop` (`Inkling2LoopForConditionalGeneration`) que combina un transformer con mezcla de expertos (MoE) y un esquema de capas repetidas: almacena 24 capas decodificadoras, pero las capas 6 a 17 se ejecutan tres veces, lo que resulta en 48 aplicaciones de capa por token. Cuenta con 26.400 millones de parametros totales y 3.400 millones activos, con 128 expertos y top-8 en el enrutamiento. Su ventana de contexto nativa alcanza 1.048.576 tokens.

La relevancia de esta publicacion radica en que expone un checkpoint cuantizado de forma agresiva (NVFP4 en los expertos de las capas 0 a 19, MXFP8 en las capas 20 a 23) manteniendo el resto en BF16, lo que reduce el peso descargable a unos 20,2 GB. Ademas incluye un drafter de decodificacion especulativa (DSpark) en un fichero separado, lo que permite acelerar la generacion sin alterar la salida voraz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (`Inkling2LoopForConditionalGeneration`), transformer MoE con capas repetidas |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | 1.048.576 tokens (`text_config.model_max_length`) |
| Tipos de cuantizacion | Mixta nativa: NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), BF16 (atencion, router, embeddings, readout, torre de vision), F32 (sesgo del router y queries de residuo de atencion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta ademas a la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors (`model-00001-of-00001.safetensors`, 19.526.019.168 bytes, 1.244 tensores) mas `mtp.safetensors` (drafter, 635.801.416 bytes, 54 tensores BF16) |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` se apoya en 24 capas decodificadoras almacenadas, de las cuales las capas 6 a 17 se aplican tres veces cada una, sumando 48 aplicaciones por token. El componente de mezcla de expertos utiliza 128 expertos con seleccion top-8. La atencion emplea un esquema hibrido: 8 ranuras de atencion completa y 40 ranuras deslizantes con ventana de 1.024 tokens por secuencia, mas un pequeno estado de convolucion por secuencia. El modelo integra una torre de vision (422 tensores de vision frente a 822 de lenguaje) para procesar imagenes fijas.

La cuantizacion esta integrada en el propio checkpoint: los expertos de las capas 0 a 19 usan NVFP4 con valores E2M1 y escalas F8_E4M3 cada 16 elementos, con un `amax` F32 por experto; los expertos de las capas 20 a 23 usan MXFP8 con valores F8_E4M3 y escalas E8M0 cada 32 elementos. El resto de componentes permanece en BF16. El repositorio incluye un drafter DSpark de 3 capas con tamano de bloque 8, que propone bloques de tokens verificados por el modelo objetivo, de modo que un runtime correcto produce la misma salida voraz con o sin drafter. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo, con ventana nativa de hasta 1.048.576 tokens.
- Procesamiento de imagenes fijas junto con texto (pipeline image-text-to-text); el video no es una entrada soportada.
- Razonamiento multi-paso y conversaciones multi-turno.
- Decodificacion especulativa mediante el drafter DSpark incluido, con verificacion por parte del modelo objetivo.
- Soporte de cache de prefijos (prefix caching) en el runtime DarkBloom.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: la ventana de 1.048.576 tokens permite ingerir informes completos, contratos o expedientes con figuras y tablas sin truncar el contexto, procesando cada imagen junto al texto que la rodea.
- Asistencia conversacional de largo recorrido: gracias al contexto nativo y a la cache de prefijos del runtime, se pueden mantener sesiones multi-turno muy largas reutilizando el estado previo y reduciendo el coste de reprocesamiento.
- Extraccion de informacion de capturas y formularios: la torre de vision permite leer imagenes fijas y devolver texto estructurado, util en digitalizacion de documentos y validacion de datos.
- Despliegue en hardware Apple silicon: el runtime DarkBloom (MLX Swift) con almacenamiento KV paginado hace viable servir el modelo en entornos de estacion de trabajo con memoria unificada, sin GPU dedicada.
- Generacion acelerada en produccion: el drafter DSpark con tamano de bloque 8 permite reducir la latencia de decodificacion manteniendo la salida voraz identica, adecuado para servicios interactivos.
- Evaluacion e investigacion de tecnicas de cuantizacion: al conservar el formato mixto NVFP4/MXFP8/BF16 sin alterar, sirve como referencia reproducible para comparar runtimes y politicas de cuantizacion.
- Auditoria de procedencia de artefactos: los ficheros `SHA256SUMS` y `artifact-provenance.json` permiten verificar la integridad del checkpoint frente al repositorio upstream, util en pipelines de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este espejo indica explicitamente que no reclama calidad de modelo, cobertura de hardware, throughput ni disponibilidad en catalogo, y remite a la model card upstream de Thinking Machines Lab para sus evaluaciones y metodologia.

## Requisitos de hardware

- Tamano de descarga: aproximadamente 20,2 GB (pesos objetivo mas drafter).
- Memoria para servir: superior al peso residente; hay que sumar la cache KV para 8 ranuras de atencion completa y 40 ranuras deslizantes (ventana 1.024) por secuencia, mas un pequeno estado de convolucion por secuencia.
- GPU dedicadas: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Consumer GPU: no confirmado; el peso de 20,2 GB exige al menos 24 GB de VRAM solo para los pesos, sin contar cache KV ni overhead del runtime, por lo que no cabe en GPUs de 8 o 12 GB.
- Apple silicon: soportado de forma nativa por el runtime DarkBloom (MLX Swift) con almacenamiento KV paginado, drafter DSpark, cache de prefijos y entrada de imagen.
- Otros runtimes: al conservar el layout upstream de Transformers, cualquier runtime que soporte `inkling2_loop` puede leerlo igual que el repositorio original.
- Latencia y throughput: no disponible.
- Recomendacion de descarga: fijar el SHA completo del commit con `--revision`, no una rama.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card del espejo no reclama calidad de modelo ni cobertura de hardware; las evaluaciones deben consultarse en la card upstream.
- El modelo no acepta video como entrada; solo texto e imagenes fijas.
- El contexto nativo de 1.048.576 tokens es teorico: el contexto usable depende del hardware y de la politica de servicio.
- El repositorio mantiene el `config.json` probado y no incorpora el `"dtype": "bfloat16"` de nivel superior que upstream anadio despues (`ed40e7da`); algunos runtimes podrian esperar ese campo.
- El drafter esta presente en el repositorio, pero su mera presencia no implica que un runtime lo utilice; sin soporte explicito no se obtiene la aceleracion.
- La cuantizacion mixta NVFP4/MXFP8 exige runtimes capaces de interpretar esos formatos; un runtime que no los soporte no podra cargar los pesos correctamente.
- Uso comercial permitido por Apache 2.0, pero sujeto adicionalmente a la Model Acceptable Use Policy de Thinking Machines Lab, que puede imponer restricciones de uso.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad fuera de los idiomas evaluados por el autor original.
- Integridad de artefactos y cualificacion de runtime son cuestiones separadas: los hashes verifican los ficheros, no el comportamiento del modelo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EigenLabs/Inkling-2-Mini
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision upstream citada: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/1fb4134b9a74f9681054f4ef82e4bf1f458a2337
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorios del runtime DarkBloom: `Layr-Labs/mlx-swift-lm` y `Layr-Labs/d-inference` (referenciados en la model card, sin URL directa en la informacion disponible)
