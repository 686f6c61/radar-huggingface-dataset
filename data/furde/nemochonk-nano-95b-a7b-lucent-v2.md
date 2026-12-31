# furde/NemoChonk-Nano-95B-A7B-Lucent-v2

## Resumen

NemoChonk Nano 95B-A7B Lucent-v2 es una fusion comunitaria derivada de Mistral 5 Nano Preview (95B-A7B), distribuida por el usuario de Hugging Face "furde" bajo el identificador furde/NemoChonk-Nano-95B-A7B-Lucent-v2. No se trata de una publicacion oficial de Mistral: es un merge de adaptadores LoRA sobre el checkpoint Blackfrost-Research/Nano-95B-A7B-DERISKED, que a su vez deriva del modelo original de Mistral. El modelo conserva la estructura del checkpoint original y esta orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text).

Con 95.000 millones de parametros totales y 7.000 millones activos por token, el modelo responde al patron de mezcla de expertos (MoE) con expertos cuantizados en formato nativo MXFP4. La receta de merge combina dos adaptadores (BreadChonk v3 con coeficiente 0,606 y Spellbreak con coeficiente 1,0), acumulados en FP64 y redondeados una sola vez a BF16. Su relevancia actual es acotada: el autor declara explicitamente que el lanzamiento busca hacer reproducibles los artefactos exactos, no acreditar una mejora de capacidad general ni de seguridad.

El repositorio ocupa 63,3 GB y se reparte en cuatro shards de checkpoint, tokenizer y ficheros de configuracion. La libreria asociada es Basalt, con un conversor especifico que el autor indica como necesario para reconstruir el pack compilado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura 95B-A7B y las etiquetas mistral5/nemochonk |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en los expertos (formato nativo del payload cuantizado); tensores no modificados conservan su representacion original en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license: other) |
| Formato de pesos | Safetensors en cuatro shards, con tokenizer y configuracion en la raiz del repositorio; pack Basalt compilado reconstruible mediante el conversor |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos heredada del checkpoint Mistral 5 Nano Preview, con 95B parametros totales y 7B activos por token. Las etiquetas del repositorio indican el uso de MXFP4 en los payloads de expertos cuantizados, que mantienen su formato nativo tras el merge; el resto de tensores no modificados conservan su representacion original. El modelo base declarado es Blackfrost-Research/Nano-95B-A7B-DERISKED, y por encima de el se aplican dos adaptadores LoRA.

El proceso de fusion se documenta con detalle reproducible: los updates de adaptadores se acumulan en FP64 y se redondean una sola vez a BF16. Los coeficientes externos son 0,606 para BreadChonk v3 (chleba/breadchonk-nano-95b-lora) y 1,0 para Spellbreak (spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored). El repositorio incluye SHA256SUMS, reconstruction.json y tensor-sha256.json con los recibos de verificacion por tensor. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO; el autor senala que la release no incluye datasets de entrenamiento ni transcripciones privadas de evaluacion. El pack Basalt compilado no se duplica en el repositorio: se reconstruye con el conversor stock de Basalt en la revision fijada y el conversor Mistral5, verificando el SHA256 historico 91e326ad8dac1eda809d1a362da9679c1515485a7ab41f50488e7b4f95bf7dc5 (59.214.119.816 bytes).

## Capacidades

- Generacion de texto e inferencia multimodal de imagen y texto a texto, segun el pipeline declarado (image-text-to-text).
- Razonamiento de mezcla de expertos con 7B parametros activos por token sobre un total de 95B, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo de razonamiento, audio, vision): vision implicitamente por el pipeline image-text-to-text; modo de razonamiento y audio no disponibles.
- Ajuste fino mediante adaptadores LoRA, demostrado por la propia receta de merge que combina BreadChonk v3 y Spellbreak.

## Casos de uso

- Atencion al cliente automatizada multimodal: el modelo acepta imagen y texto como entrada, lo que permite gestionar conversaciones donde el usuario adjunta capturas, recibos o fotos de producto, manteniendo el coste por token propio de un MoE de 7B activos.
- Generacion de codigo asistida en produccion: al ser un derivado de Mistral 5 Nano Preview, puede usarse como modelo generador en pipelines de revision de codigo o completado, aunque el autor no certifica capacidades concretas y debe evaluarse antes de desplegar.
- Extraccion de informacion de documentos escaneados: al aceptar pares imagen-texto, es apto para tareas de lectura de facturas, formularios o tickets y estructuración del resultado en JSON, tras validacion experimental.
- Trazabilidad y auditoria de artefactos: el repositorio incluye SHA256SUMS, reconstruction.json y recibos por tensor, lo que lo hace util en entornos que exigen reproducibilidad exacta del peso cargado en produccion.
- Escenarios de investigacion sobre fusion de adaptadores: la receta de merge con coeficientes documentados (0,606 y 1,0) y acumulacion en FP64 sirve como caso de estudio para experimentar con composicion de LoRA sobre MoE cuantizados en MXFP4.
- Despliegue con presupuesto de VRAM contenido en infraestructura de 7B activos: util para servir cargas con requisitos de memoria de un modelo MoE de 95B totales pero coste de computo de 7B, si el hardware permite alojar los pesos totales.
- Reconstruccion de pack Basalt para inferencia: el conversor stock y el digest historico permiten reproducir un pack compilado verificado, util para entornos que requieren byte-identidad en la cadena de suministro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que esta release no incluye transcripciones de evaluacion y que no debe interpretarse como una certificacion de capacidad o seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de magnitud, el repositorio ocupa 63,3 GB en pesos safetensors y el pack Basalt compilado historico mide 59.214.119.816 bytes (59,2 GB), por lo que la carga requiere infraestructura con esa capacidad, habitualmente multi-GPU por el numero de shards.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, el escenario natural son nodos con varias GPU de clase datacenter (A100 80 GB, H100 80 GB o superiores).
- Compatibilidad con GPU de consumo: no disponible. Un unico RTX 4090 (24 GB) no puede alojar los pesos completos de 95B en MXFP4; la afirmacion no esta respaldada por documentacion del autor.
- Opciones de despliegue: libreria Basalt con el conversor stock en la revision fijada y el conversor Mistral5. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furde/NemoChonk-Nano-95B-A7B-Lucent-v2 | 95B totales / 7B activos (MoE) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, repositorio de 63,3 GB, pack Basalt reconstruible |
| Blackfrost-Research/Nano-95B-A7B-DERISKED | 95B / 7B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face, modelo base declarado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face, checkpoint original de Mistral |
| blackfrost/Spellbreak (adaptador) | LoRA sobre NemoChonk Nano 95B | no aplica | no disponible | aplica la del adaptador original | Hugging Face |

La comparativa directa en contexto y rendimiento no puede completarse porque ninguno de los tres modelos relacionados publica esos datos en la informacion disponible.

## Limitaciones y advertencias

- No es una release oficial de Mistral: es un merge comunitario derivado de Mistral 5 Nano Preview, y el propio autor aclara que no constituye una reclamacion de mejora de capacidad general ni de seguridad.
- Hereda limitaciones y cambios de comportamiento del modelo base y de los adaptadores; debe evaluarse para el uso previsto antes de cualquier despliegue.
- Datos de licencia: se aplica la Mistral 5 Ecosystem Open-Weight License (license: other, license_name: mistral-5-ecosystem-open-weight-license), ademas de las licencias del modelo base y de los adaptadores originales. Las restricciones comerciales concretas deben consultarse en LICENSE.md, no disponibles en la informacion proporcionada.
- Alucinacion: riesgo no cuantificado; no hay evaluaciones publicadas en la informacion disponible.
- Idiomas soportados no declarados, por lo que no puede asumirse cobertura multilingue en produccion.
- Longitud de contexto no documentada: no es seguro asumir ventanas largas sin verificacion.
- Propiedad MXFP4 heredada en los expertos cuantizados: cualquier proceso de merge o conversor distinto del revisionado puede no producir un pack byte-identico; el autor advierte que no se asuma equivalencia con conversores mas nuevos.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validacion comunitaria de calidad ni de estabilidad.
- Carencia de datasets de entrenamiento y transcripciones de evaluacion impide auditar el origen de comportamientos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furde/NemoChonk-Nano-95B-A7B-Lucent-v2
- Modelo base: https://huggingface.co/Blackfrost-Research/Nano-95B-A7B-DERISKED/tree/1871c11f1f0132a62c12be506f7b08cff56868df
- Checkpoint original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador BreadChonk v3: https://huggingface.co/chleba/breadchonk-nano-95b-lora/tree/65b79484bf5e30dfce7974b56f739c64711433ff
- Adaptador Spellbreak: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored/tree/be556df096cb40e32a5fe1565684a54d6e235477
- Conversor Basalt: https://github.com/jesdga95/basalt/tree/ca90d593a5707d5a7b169593dee405d876177d04
- Licencia: LICENSE.md en el repositorio del modelo
- Integridad: SHA256SUMS, reconstruction.json y tensor-sha256.json en el repositorio del modelo
