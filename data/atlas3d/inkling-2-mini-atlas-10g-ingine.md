# Atlas3D/Inkling-2-Mini-atlas-10g-ingine

## Resumen

Inkling-2-Mini-atlas-10g-ingine es una cuantizacion agresiva del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por Atlas3D bajo licencia Apache-2.0. El checkpoint original es un modelo de mezcla de expertos (MoE) con vision, disenado para tareas image-text-to-text, y esta version lo comprime mediante un esquema propietario de cuantizacion elastica denominado ATLAS2/ATLAS3, que asigna 2,5 bits por peso a 20 de las 24 capas y 3,5 bits a las cuatro capas finales. El resultado son 15.177.278.976 parametros totales empaquetados en 12,7 GB de repositorio.

La relevancia de esta ficha es doble. Por un lado, demuestra una via para ejecutar un MoE multimodal de gran tamano en GPUs de gama consumer y en aceleradores antiguos (Pascal, Volta, Turing) gracias a un motor de inferencia propio, atlas-ingine, que no depende de transformers, vLLM, SGLang ni llama.cpp. Por otro, la propia model card es inusualmente honesta sobre lo que no se ha medido: no incluye evaluaciones de perplejidad, divergencia KL frente al BF16, benchmarks de texto, codigo o vision, ni tasas de aceptacion del decodificador especulativo MTP.

Conviene subrayar que no es un checkpoint estandar. Los pesos usan tensores empaquetados ATLAS2/ATLAS3 con escalas de bloque en U8 y F8_E4M3, y requieren el motor Atlas3DSS/atlas-ingine para cargarse. Cualquier evaluacion seria debe hacerse contra el modelo base en BF16 para cuantificar la degradacion introducida por la compresion sub-4-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con vision; nucleo con bucle triple en capas L06-L17 |
| Parametros totales | 15.177.278.976 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262K segun la model card (mediciones a 2K, 64K y 262K); 16K en configuracion de 12 GB |
| Tipos de cuantizacion | ATLAS2 (2,5 bits/peso) en L00-L19; ATLAS3 (3,5 bits/peso) en L20-L23; escalas de bloque F8_E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados (U8 + F8_E4M3), quant_method "inkling2" / "atlas_elastic"; requiere atlas-ingine |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con un nucleo recurrente de triple bucle que abarca las capas L06 a L17 (core_start=6, core_end=18 segun config.json). Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento elastica sobre los pesos BF16 originales. La asignacion de precision es heterogenea: las capas L00-L19 (incluyendo todo el nucleo con bucle triple) usan ATLAS2 a 2,5 bits por peso, mientras que las capas L20-L23 usan ATLAS3 a 3,5 bits. La model card reconoce explicitamente que esta asignacion contradice una afirmacion previa de la coleccion que decia que el nucleo en bucle recibia mayor precision.

El repositorio incluye 422 tensores de vision (636.512.256 bytes) en el primer shard y un fichero mtp.safetensors (635.801.416 bytes) que corresponde al modulo de decodificacion especulativa multi-token (DSpark MTP). No se documentan en esta ficha el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque esa informacion pertenece al modelo base y no se proporciona aqui. La innovacion tecnica principal es el esquema de cuantizacion elastica con escalas de bloque y el motor atlas-ingine, que permite offload UVA y ejecucion en GPUs sin soporte nativo de los formatos modernos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262K tokens medidos).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, 422 tensores de vision).
- Razonamiento multi-paso y modo thinking, heredados del modelo base.
- Decodificacion especulativa mediante el modulo MTP (DSpark), con tasas de aceptacion no publicadas para esta cuantizacion.
- Capacidades de codigo y matematicas presumiblemente heredadas del base, aunque sin evaluacion publicada en este repositorio.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no confirmado explicitamente en la model card.
- Compatibilidad con GPUs Pascal, Volta y Turing mediante el motor atlas-ingine.

## Casos de uso

- Despliegue en GPUs consumer de 12 GB: la configuracion con --max-ctx 16384 --no-vision sin decodificacion especulativa esta pensada para caber en tarjetas de 12 GB, lo que permite prototipar un MoE multimodal en hardware de escritorio.
- Inferencia en GPUs de 6 GB: la rama feat/atlas-6g-homology con --atlas-6g y contexto de 16K sin vision apunta a tarjetas de 6 GB, util para entornos de laboratorio con hardware limitado.
- Reutilizacion de GPUs antiguas: el soporte explicito de Pascal, Volta y Turing (por ejemplo Tesla P100 o T4) permite aprovechar aceleradores descatalogados en clusters docentes o de investigacion.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text con contexto largo sirve para extraer y razonar sobre capturas, diagramas o formularios junto con su texto asociado, siempre que se valide la calidad frente al BF16.
- Experimentacion con cuantizacion sub-4-bit: util como banco de pruebas para estudiar la degradacion de un MoE multimodal comprimido a 2,5 y 3,5 bits por peso.
- Investigacion en decodificacion especulativa: el modulo MTP incluido permite medir tasas de aceptacion en distintos GPUs y contextos, aunque el autor no publica esas cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no incluye perplejidad, divergencia KL frente al BF16, benchmarks de texto, codigo o razonamiento, puntuaciones de vision ni tasas de aceptacion del MTP para esta cuantizacion. Las cifras de throughput y VRAM mencionadas (5,90 GB con --atlas-6g, menos de 12 GiB en la configuracion de 16K) se midieron en una RTX 3090 de 24 GB y no se aportan logs, repeticiones ni versiones de driver.

## Requisitos de hardware

- VRAM estimada: 5,90 GB en modo --atlas-6g (medido en RTX 3090); menos de 12 GiB en configuracion de 16K sin vision ni especulacion.
- GPU recomendadas: RTX 3090 (medicion real), RTX 5090 y RTX PRO 6000 (cifras externas mezcladas), Tesla P100, Tesla T4 (soporte declarado, no verificado fisicamente).
- Cabe en GPU consumer: si, en tarjetas de 12 GB y potencialmente de 6 GB, aunque el ajuste nativo en 6 GB y 12 GB fisicos esta marcado como no verificado por el autor.
- Opciones de despliegue: exclusivamente atlas-ingine (rama main o feat/atlas-6g-homology para --atlas-6g). No compatible con vLLM, SGLang, llama.cpp, Ollama ni transformers.
- Latencia y throughput: no disponibles con rigor; las cifras del autor carecen de logs y de condiciones reproducibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Mini-atlas-10g-ingine | 15,18 B | hasta 262K | ATLAS2/ATLAS3 (2,5-3,5 bits) | Apache-2.0 | atlas-ingine |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | BF16 | no disponible | transformers y otros estandares |
| Atlas3D/Inkling-2-Mini-Omni-Platos-Keys | no disponible | no disponible | no disponible | no disponible | atlas-ingine (interoperable) |

La comparacion con alternativas de otros fabricantes no es posible con los datos proporcionados; no se dispone de cifras de rendimiento del base ni de modelos de tamano y tarea equivalentes en esta informacion.

## Limitaciones y advertencias

- Degradacion de calidad no medida: la compresion sub-4-bit en 20 de 24 capas, incluido todo el nucleo con bucle triple, puede degradar la calidad respecto al BF16 y nadie lo ha cuantificado publicamente.
- Sin benchmarks ni evaluaciones de vision, texto, codigo o razonamiento para esta cuantizacion.
- Tasas de aceptacion del decodificador especulativo MTP desconocidas.
- El ajuste en GPUs fisicas de 6 GB y 12 GB no esta verificado; las mediciones se hicieron en una RTX 3090 de 24 GB.
- No es un checkpoint estandar: requiere atlas-ingine y sus ramas concretas, con API y flags que evolucionan de forma independiente al modelo.
- Riesgo de alucinacion y sesgos: no documentados para esta version; se heredan del modelo base, del que no se aportan detalles.
- Idiomas soportados no declarados.
- Metadatos heredados problematicos: el NOTICE procede de satellitedown/ingine y referencia parches de abliteration ausentes, y hf_quant_config.json contiene una ruta de build no portable.
- La model card se autodescribe con afirmaciones no falsadas ni verificadas; conviene tratarla como trabajo en curso y no como un artefacto listo para produccion.
- Uso comercial permitido por Apache-2.0, pero sin garantias de calidad ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo interoperable: https://huggingface.co/Atlas3D/Inkling-2-Mini-Omni-Platos-Keys
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine
