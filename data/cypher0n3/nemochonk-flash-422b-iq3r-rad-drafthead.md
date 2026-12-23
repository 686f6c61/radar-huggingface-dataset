# cypher0n3/NemoChonk-Flash-422B-IQ3R-RAD-DraftHead

## Resumen

NemoChonk-Flash-422B-IQ3R-RAD-DraftHead es una cuantizacion de 3 bits del modelo Mistral 5 Flash Preview (422B-A24B), publicada por el usuario cypher0n3 en formato nativo de Radiance (`.rad`) para su uso en GPUs AMD RDNA4 (gfx1201) bajo ROCm. El modelo base es un transformer de tipo MoE (mixture of experts) de 422.000 millones de parametros totales con 24.000 millones de parametros activos por token, desarrollado por Mistral AI. La cuantizacion reduce el peso a 176,6 GiB mediante una mezcla de precisiones (expertos en 3 bits, seis capas de expertos en 4 bits y el resto de capas en 8 bits) e incorpora una cabeza de borrador (draft head) de 2 bits para habilitar la decodificacion especulativa acoplada en Radiance.

La relevancia de esta ficha radica en que documenta una implementacion concreta para hardware AMD de consumo profesional (cuatro Radeon AI PRO R9700 de 32 GB) con 128 GB de RAM del sistema, un escenario poco cubierto por las cuantizaciones GGUF orientadas a CUDA. El autor reporta velocidades de 102 a 132 tokens/s en tareas de codigo y resultados de 155/164 en HumanEval+ y 34/40 en LiveCodeBench v6 (40 problemas mas recientes de AtCoder). No se dispone de datos sobre idiomas soportados ni de evaluaciones de precision frente a los pesos originales en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B (24.000 millones) |
| Longitud de contexto | 344.064 tokens por carril en la configuracion de ejemplo (dos carriles) |
| Tipos de cuantizacion | IQ3R: expertos en 3 bits, seis capas de expertos en 4 bits, capas restantes en 8 bits, draft head en 2 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | `.rad` (formato nativo de Radiance) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 422B de parametros totales y 24B activos por token, lo que implica que en cada paso de generacion solo se computa una fraccion pequena de la red. La cuantizacion IQ3R fue generada con `rad-convert` de Radiance 2.12.0 a partir de la receta `nemochonk-flash-iq3r`, a la que el autor anadio una linea para incluir el tensor `mtp.draft_head.weight`. La calibracion se realizo con la matriz de importancia publica de Xylolabs, no con el metodo `EXPCALIB` que mencionan los comentarios de la receta.

La innovacion tecnica principal de esta variante es la inclusion de una cabeza de borrador (draft head) de 2 bits dentro del propio archivo de pesos, lo que permite activar el modo de drafting acoplado de Radiance (`draft-coupling: on`) sin necesidad de un token list separado. El autor reporta que esta cabeza eleva la velocidad de generacion de codigo de 43-44 tokens/s (con token list) a 102-108 tokens/s. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo de esfuerzo configurable (`low`, `high`, `max`; el servidor rechaza `medium`).
- Generacion y edicion de codigo con soporte de razonamiento de alto esfuerzo.
- Matematicas y resolucion de problemas de programacion competitiva (evaluado en LiveCodeBench v6).
- Decodificacion especulativa integrada mediante draft head de 2 bits.
- Capacidades de vision: los pesos de imagen estan incluidos en el archivo, pero el autor los desactiva en su configuracion (`mm-max-patches: 0`) y no los ha probado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de edicion de codigo en produccion: con 131-132 tokens/s en tareas de edicion de archivos sobre cuatro R9700, el modelo es adecuado para integrarse en editores o flujos de CI/CD que requieren aplicar parches y refactorizaciones con baja latencia.
- Generacion de codigo nuevo en pipelines automatizados: los 102-108 tokens/s en escritura de codigo nuevo permiten usar el modelo como generador en herramientas de scaffolding o generacion de tests.
- Resolucion de problemas de programacion competitiva o algoritmica: los resultados de 34/40 en LiveCodeBench v6 (40 problemas recientes de AtCoder) lo hacen util como asistente para entrenamiento o evaluacion de modelos en entornos de competicion.
- Evaluacion de modelos y cuantizaciones: la ficha y la receta permiten reproducir el proceso de cuantizacion IQ3R y comparar la precision frente a los pesos originales, algo relevante para investigadores que estudian el impacto de la cuantizacion en modelos MoE de gran escala.
- Despliegue en infraestructura AMD sin CUDA: al estar empaquetado en formato `.rad` para Radiance, sirve como caso de referencia para equipos que quieren ejecutar modelos de 400B+ en GPUs RDNA4 con ROCm.
- Servicio de chat con contexto largo: la configuracion de ejemplo con dos carriles de 344.064 tokens permite atender conversaciones o documentos extensos, siempre que se disponga de 128 GB de RAM y la configuracion de memoria fijada (pinned memory) adecuada.
- Investigacion sobre decodificacion especulativa: la draft head integrada permite experimentar con drafting acoplado en un modelo MoE de gran tamano sin gestionar token lists externos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| HumanEval+ (un intento por problema, reasoning effort `high`) | 155 de 164 |
| LiveCodeBench v6 (40 problemas mas recientes de AtCoder) | 34 de 40 |
| Velocidad en edicion de archivo (una peticion, tres ejecuciones) | 131-132 tokens/s |
| Velocidad en escritura de codigo nuevo | 102-108 tokens/s |
| Velocidad en escritura de codigo nuevo con token list en lugar de draft head | 43-44 tokens/s |

Las mediciones se realizaron en una maquina con cuatro Radeon AI PRO R9700, un Threadripper 9960X, 128 GB de RAM y Radiance 2.12.0. El autor advierte que la muestra de 40 problemas de LiveCodeBench es pequena y que no ha medido la precision frente a los pesos originales. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 176,6 GiB; la configuracion del autor reparte la carga entre cuatro Radeon AI PRO R9700 de 32 GB (128 GB de VRAM total) y mantiene 99 GiB de expertos y 9 GiB de cache de conversacion en RAM del sistema.
- GPU recomendadas: cuatro AMD Radeon AI PRO R9700 (32 GB, RDNA4, gfx1201) bajo ROCm; el autor no reporta pruebas en otras GPU.
- Cabe en consumer GPU: no en una unica GPU de consumo; requiere al menos cuatro GPU de 32 GB o un esquema de offload mas agresivo a RAM.
- RAM del sistema: 128 GB, con unos 7 GiB libres en la configuracion del autor; es necesario elevar el limite de memoria fijada del driver con `options ttm pages_limit=30704754` en `/etc/modprobe.d/ttm.conf` y reconstruir el initramfs.
- Opciones de despliegue: Radiance 2.12.0 o superior (unico runtime documentado en la informacion disponible); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 131-132 tokens/s en edicion de archivo, 102-108 tokens/s en escritura de codigo nuevo y 43-44 tokens/s sin draft head.
- Memoria de imagen: la configuracion desactiva el procesamiento de imagenes (`mm-max-patches: 0`) para ahorrar memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-RAD-DraftHead (este) | 422B totales / 24B activos | 344.064 tokens por carril (config. de ejemplo) | HumanEval+ 155/164; LiveCodeBench v6 34/40; 102-132 tokens/s | mistral-5-ecosystem-open-weight-license | Formato `.rad` para Radiance |
| Mistral 5 Flash Preview (modelo base) | 422B / 24B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (pesos originales) |
| Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD | 422B / 24B activos | no disponible | Mediciones de precision frente a pesos originales en su pagina; velocidad similar segun el autor | mistral-5-ecosystem-open-weight-license | Formato `.rad` para Radiance |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF | 422B / 24B activos | no disponible | no disponible | no disponible | GGUF (calibracion usada por este modelo) |

## Limitaciones y advertencias

- El autor indica que el archivo del modelo aun se estaba subiendo en el momento de publicar la ficha; debe verificarse la integridad con `SHA256SUMS.txt` antes de usarlo.
- La licencia Mistral 5 Ecosystem Open-Weight License exige un acuerdo separado con Mistral para algunos usos comerciales; es obligatorio leerla antes de desplegar en produccion.
- No se ha medido la precision de esta cuantizacion frente a los pesos originales; el autor remite a la pagina de Pearcenator para mediciones de precision.
- La muestra de LiveCodeBench (40 problemas) es pequena y el autor advierte que no debe sobreinterpretarse una diferencia de pocos puntos.
- El modelo requiere 128 GB de RAM y ajustes del driver (limite de pinned memory via `ttm`), con solo unos 7 GiB libres, por lo que no es adecuado para maquinas compartidas.
- Las capacidades de vision estan desactivadas en la configuracion de referencia y no han sido probadas.
- El servidor rechaza el nivel de esfuerzo de razonamiento `medium`; solo acepta `low`, `high` y `max`.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion en la documentacion disponible.
- El formato `.rad` y el runtime Radiance son especificos y no compatibles con ecosistemas CUDA/GGUF; la portabilidad a otras plataformas no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cypher0n3/NemoChonk-Flash-422B-IQ3R-RAD-DraftHead
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Radiance (runtime y receta): https://codeberg.org/StillDeadcode/radiance
- Calibracion de Xylolabs (GGUF): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Build alternativo de Pearcenator: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
