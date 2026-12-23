# Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2

## Resumen

NemoChonk Flash 422B-A24B Preview es un modelo de lenguaje de gran escala en formato Mixture of Experts (MoE), con 422.000 millones de parametros totales y 24.000 millones activos por token. La ficha corresponde a una variante cuantizada en MXFP4 publicada por el usuario Avifenesh, derivada de su propio checkpoint base `Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4`.

Esta variante concreta, identificada como "Flare TP2", esta organizada en un diseno de dos rangos (two-rank layout) pensado para ejecutarse en un par de estaciones DGX Spark. El repositorio ocupa 64,6 GB y se distribuye bajo la licencia `mistral-5-ecosystem-open-weight-license`, lo que sugiere una relacion con el ecosistema de modelos abiertos de Mistral, aunque la model card no detalla el origen exacto de los pesos.

El modelo es relevante para desarrolladores que necesitan desplegar un MoE de 422B en hardware de escritorio o de borde con memoria unificada, recurriendo a cuantizacion MXFP4 y a un particionado en dos rangos para repartir el checkpoint entre dos nodos. La informacion publicada es muy escasa: no hay datos de arquitectura detallada, entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); detalles internos no disponibles |
| Parametros totales | 422B (segun el nombre del modelo) |
| Parametros activos | 24B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | safetensors (checkpoint de 64,6 GB, 80 archivos de entrada segun la model card) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de la nomenclatura del propio modelo: un MoE con 422B de parametros totales y 24B activos, lo que implica un ratio de activacion de aproximadamente 5,7 %. No se indica el numero de expertos, el numero de capas, la dimension oculta ni el mecanismo de enrutamiento.

Tampoco hay informacion sobre el proceso de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineamiento. La unica innovacion tecnica documentada es de despliegue: el formato MXFP4 (bloques de 4 bits con escala compartida) combinado con un layout de dos rangos ("TP2", tensor parallel de 2) disenado para ejecutarse en un par de DGX Spark. La model card indica que el checkpoint estaba en proceso de subida y que los 80 archivos de entrada se publicarian en la rama principal tras verificar sus hashes.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se documenta explicitamente.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas aparece vacio en los metadatos).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Despliegue en cluster de dos DGX Spark: el layout TP2 y la cuantizacion MXFP4 estan disenados especificamente para repartir el checkpoint de 64,6 GB entre dos nodos con memoria unificada, lo que permite servir un MoE de 422B sin infraestructura de centro de datos.
- Inferencia local de alta capacidad: con 24B de parametros activos, el modelo puede ofrecer un coste por token bajo en hardware de borde, adecuado para prototipos de asistentes conversacionales en entornos con memoria unificada.
- Experimentacion con cuantizacion MXFP4: el repo sirve como referencia para investigadores que quieran evaluar la perdida de calidad de MXFP4 frente a FP8 o BF16 en un MoE de gran escala.
- Investigacion sobre enrutamiento de expertos: al ser un MoE con ratio de activacion bajo, es util para estudiar comportamiento de enrutamiento y especializacion de expertos, siempre que se disponga del checkpoint completo.
- Evaluacion comparativa de licencias: al estar bajo `mistral-5-ecosystem-open-weight-license`, puede usarse en estudios sobre terminos de uso comercial en modelos abiertos de gran escala.
- Base para fine-tuning: el checkpoint puede servir como punto de partida para ajuste fino en dominios especificos, aunque la licencia impone restricciones que deben revisarse antes de publicar derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 64,6 GB en MXFP4 para el checkpoint completo, repartido entre dos nodos en el layout TP2 (unos 32,3 GB por nodo, mas overhead de activaciones y KV cache).
- GPU recomendadas: DGX Spark (diseno objetivo segun la model card). No se documentan otras configuraciones.
- Cabe en consumer GPU: no en una sola GPU consumer; el checkpoint de 64,6 GB excede la VRAM de cualquier RTX 4090 (24 GB) o RTX 5090. Requiere al menos dos nodos o GPUs con memoria unificada.
- Opciones de despliegue: no documentadas. El formato MXFP4 y el layout TP2 sugieren un runtime especifico ("Flare") no identificado en la informacion disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones de calidad publicadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no es una licencia open source estandar; debe revisarse el archivo `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- Caveat de produccion: la model card indica que el checkpoint estaba en proceso de subida y que los 80 archivos de entrada se publicarian tras verificar hashes; el repositorio puede estar incompleto o en estado preview.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- El layout TP2 esta pensado para un entorno muy concreto (dos DGX Spark); su portabilidad a otras plataformas no esta documentada.
- No hay informacion sobre el modelo base original ni sobre quien desarrollo los pesos subyacentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2
- Modelo base: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4
- Source pack (revision del modelo base): https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4/tree/2de9704f6d66491ec06ce11361c729661f55cfb1
- Licencia: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4-Flare-TP2/blob/main/LICENSE.md
