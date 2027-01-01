# luxfi/zen5-coder-gguf

## Resumen

Zen 5 Coder (GGUF) es un modelo de linguistica para programacion desarrollado por Zen LM, Hanzo AI y Zoo Labs Foundation, distribuido en esta variante como "Lux Network Edition" por el usuario luxfi. Se trata de un finetune sobre el repositorio canonico `zenlm/zen5-coder-gguf` orientado a la distribucion de computo soberano en nodos L0/L1 de Lux Network, con atestacion post-cuantica e inferencia verificable on-chain.

La arquitectura declarada es Zen 5 Hybrid Sparse MoE Coder, un diseno MoE hibrido y disperso especializado en tareas de codigo. El repositorio contiene exclusivamente documentacion y metadatos de especificacion: no aloja ficheros de pesos GGUF descargables en la fecha de publicacion de la ficha. Para pesos Zen 5 en formato MLX 4-bit (variante de 9B) el autor remite al repositorio `zenlm/zen5`.

Su relevancia actual es acotada pero especifica: sirve como referencia de especificacion para despliegues verificables de inferencia en redes descentralizadas, no como un modelo listo para produccion en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 5 Hybrid Sparse MoE Coder (MoE hibrido disperso) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (en el repositorio no se alojan pesos); variante relacionada en MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (no presentes en este repositorio); MLX 4-bit en `zenlm/zen5` |

## Arquitectura y entrenamiento

La model card describe la arquitectura como "Zen 5 Hybrid Sparse MoE Coder", lo que indica un transformer con mezcla de expertos dispersa, presumiblemente con capas hibridas (combinacion de atencion y otras operaciones de secuencia), aunque el documento no detalla la composicion de capas, el numero de expertos ni los parametros activos frente a totales.

No se han publicado en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El autor tampoco documenta innovaciones tecnicas concretas mas alla de la nomenclatura hibrida dispersa. Los ficheros `NOTICE` y `SHA256SUMS` del repositorio canonico recogen atribuciones y digests de verificacion, pero no descripciones tecnicas adicionales.

## Capacidades

- Generacion de codigo en tareas de programacion (inferida de la denominacion "coder"; no hay evaluaciones publicadas que la respalden en esta informacion).
- Inferencia verificable on-chain y atestacion post-cuantica en nodos L0/L1 de Lux Network, segun la descripcion del repositorio.
- Distribucion de computo soberano como parte del ecosistema Zoo Network.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Verificacion de integridad de repositorios de modelos: los ficheros `SHA256SUMS` y `NOTICE` permiten a operadores de nodos Lux Network comprobar que los pesos canonicos no han sido alterados antes de desplegarlos.
- Inferencia verificable en nodos descentralizados: el modelo encaja en pipelines donde cada inferencia debe quedar atestiguada in-chain, por ejemplo para APIs de generacion de codigo con trazabilidad auditable.
- Documentacion de referencia para integradores: los metadatos de especificacion (arquitectura declarada, licencia Apache-2.0, relacion con el modelo base) sirven para evaluar la idoneidad del linaje Zen 5 antes de adquirir los pesos canonicos.
- Evaluacion de linajes de modelos coder: al declarar explicitamente la relacion `finetune` sobre `zenlm/zen5-coder-gguf`, el repositorio permite auditar la cadena de derivacion en auditorias de cadena de suministro de IA.
- Prototipado en Apple Silicon via el modelo relacionado `zenlm/zen5` (9B, MLX 4-bit): util para desarrolladores que quieran probar la familia Zen 5 en portatiles Mac antes de migrar a despliegues GGUF.
- Publicacion de atestaciones: el autor expone su CEO (Antje Worring) y CTO fundador (Zach Kelling) para la atribucion institutional, util en procesos de due diligence de proveedores de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publican parametros totales ni activos del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos actuales.
- Opciones de despliegue: el repositorio no incluye pesos GGUF; el modelo canonico `zenlm/zen5-coder-gguf` puede requerir runtimes compatibles con GGUF (llama.cpp, Ollama, etc.), pero no se documenta confirmacion. La variante relacionada `zenlm/zen5` esta pensada para MLX (Apple Silicon).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| luxfi/zen5-coder-gguf (esta ficha) | Hybrid Sparse MoE Coder | no disponible | no disponible | Apache-2.0 | No en este repo |
| zenlm/zen5-coder-gguf (base) | Hybrid Sparse MoE Coder | no disponible | no disponible | Apache-2.0 | Segun autor, si (GGUF) |
| zenlm/zen5 | Zen 5 | 9B | no disponible | no disponible | Si (MLX 4-bit) |
| Otras alternativas coder abiertas | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento con modelos de referencia como CodeLlama, DeepSeek-Coder, Qwen-Coder u otras familias, ni para confirmar disponibilidad de pesos del modelo canonico.

## Limitaciones y advertencias

- El repositorio no contiene ficheros de pesos GGUF: no es utilizable para inferencia sin acudir al repositorio canonico o al siguiente eslabon del linaje.
- La model card es escueta: faltan parametros, contexto, idiomas, datos de entrenamiento, benchmarks y requisitos de hardware, por lo que no es posible validar tecnicamente el rendimiento.
- Riesgo de alucinacion: no evaluado.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion. Conviene revisar el `NOTICE` del repositorio canonico por si incluye condiciones adicionales de atribucion de terceros.
- Al ser un finetune de terceros (luxfi) sobre un modelo de Zen LM, existe recomendacion habitual de auditar la cadena de confianza antes de produccion; aqui los digests `SHA256SUMS` ayudan a verificar integridad pero no garantizan calidad.
- La fecha de creacion (2027-01-01) y el numero de descargas cero indican que el repositorio es recien publicado y sin adopcion registrada.
- La atribucion de "Lux Network Edition" podria implicar condiciones de distribucion adicionales fuera del ambito Apache-2.0 si el ecosistema Lux Network impone su propio marco contractual; conviene verificarlo con el proveedor.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/luxfi/zen5-coder-gguf
- Modelo base: https://huggingface.co/zenlm/zen5-coder-gguf
- Variante de pesos MLX 4-bit (9B): https://huggingface.co/zenlm/zen5
- NOTICE del modelo base: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/SHA256SUMS
- LICENCIA: https://huggingface.co/zenlm/zen5-coder-gguf/raw/main/LICENSE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Lux Network: https://lux.network
