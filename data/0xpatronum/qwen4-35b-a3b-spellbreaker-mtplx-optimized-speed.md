# 0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed

## Resumen

Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed es un empaquetado optimizado para Apple Silicon del modelo benthecarman/Qwen4-35B-A3B-uncensored (conocido como Spellbreaker), derivado a su vez de la familia Qwen4-35B-A3B del equipo Qwen. Lo publica el usuario 0xPatronum y su proposito no es ofrecer un modelo nuevo entrenado desde cero, sino un artefacto de distribucion con una receta de cuantizacion concreta y decodificacion especulativa integrada para maximizar el rendimiento en hardware de Apple.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y unos 3.000 millones activos por token, segun la nomenclatura A3B. La ficha tecnica real de safetensors del repositorio declara 6.536.929.683 parametros almacenados, coherente con un empaquetado parcial en 4 y 8 bits sobre una base MoE. El pipeline declarado es image-text-to-text, por lo que se anuncia soporte multimodal de imagen y texto.

Su relevancia actual es practica: demuestra un flujo de trabajo para ejecutar un MoE de gran tamano con decodificacion especulativa sin perdida en un Mac con 48 GB o mas de memoria unificada, alcanzando aproximadamente 100 tokens por segundo en decodificacion. La licencia es Apache-2.0 y el modelo ha sido modificado para eliminar rechazos (uncensored), lo que traslada al usuario toda la responsabilidad sobre el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion completa y atencion lineal (GDN) |
| Parametros totales | 35B nominales (6.536.929.683 parametros almacenados en safetensors) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible (se menciona rendimiento estable hasta 64K en las mediciones) |
| Tipos de cuantizacion | 4-bit en expertos enrutados; 8-bit en proyecciones q/k/v/o de atencion completa y en in_proj_qkv/out_proj de atencion lineal |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX), mas block drafter DFlash2 incluido |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion hibrida: capas de atencion completa combinadas con capas de atencion lineal (denominadas GDN en la model card). Esta mezcla reduce el coste de contexto largo manteniendo capacidad de recuperacion en ventanas amplias. El empaquetado de 0xPatronum no reentrena el modelo; aplica una receta de cuantizacion (qwen4-optimized-speed-gdn8) que deja los expertos enrutados en 4 bits para aprovechar los kernels nativos de expertos de MTPLX, y mantiene en 8 bits todos los tensores que la edicion de uncensoring toco, de modo que dicha edicion no se degrada por la cuantizacion.

La innovacion principal es la integracion de decodificacion especulativa sin perdida: incluye una cabeza MTP (multi-token prediction) nativa y un borrador de bloques DFlash2 de RadixArk en el directorio block_drafter/. El modelo principal verifica cada token propuesto, por lo que la salida es identica a la decodificacion normal, pero mas rapida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun el pipeline declarado.
- Decodificacion especulativa acelerada con verificacion del modelo principal (sin perdida de calidad).
- Operacion sin rechazos (uncensored): el modelo no aplica filtros de rechazo aprendidos.
- Compatibilidad con el runtime MTPLX para Apple Silicon, con servidor integrado (mtplx serve).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue concreta: no disponible.

## Casos de uso

- Asistente local en Mac de sobremesa: un usuario con un Mac Studio o MacBook Pro de 48 GB o mas puede servir el modelo con mtplx serve y obtener unas 100 tok/s en prompts cortos, suficiente para chat interactivo sin depender de la nube.
- Procesamiento de documentos largos: el rendimiento se mantiene en torno a 95 tok/s hasta 64K de contexto, lo que permite resumir o analizar contratos, informes y transcripciones extensas en una sola pasada.
- Analisis de imagenes con texto asociado: al declarar pipeline image-text-to-text, puede emplearse para describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes en flujos locales.
- Desarrollo y prototipado sin restricciones de contenido: al ser uncensored, encaja en entornos de investigacion donde se necesita estudiar respuestas sin filtros, siempre con supervision y responsabilidad del operador.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como banco de pruebas reproducible para comparar el rendimiento del camino nativo frente a la decodificacion plana (100 frente a 53 tok/s).
- Generacion de contenido creativo sin censura: escritura de ficcion, guiones o material editorial donde el autor requiere control total sobre el tono y el contenido.
- Inferencia privada y offline: todo el procesamiento ocurre en el dispositivo, util para datos sensibles que no deben salir de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos son de velocidad en Apple Silicon con MTPLX 3.0.0:

| Metrica | Valor |
|---|---|
| Decodificacion con especulacion (prompts cortos) | ~100 tok/s |
| Decodificacion con especulacion hasta 64K de contexto | ~95 tok/s |
| Decodificacion plana sin especulacion | ~53 tok/s |
| Tamano en disco | ~34 GB (repo de 36,5 GB) |
| Memoria unificada minima recomendada | 48 GB |

## Requisitos de hardware

- Memoria unificada: 48 GB o mas en un Mac con Apple Silicon; el modelo ocupa unos 34 GB en disco.
- GPU: exclusivamente Apple Silicon (M-series); no esta pensado para CUDA ni ROCm.
- No cabe en GPUs de consumo tipo RTX 4090 por el formato MLX y el requisito de memoria unificada; en hardware NVIDIA habria que recurrir a otros empaquetados del modelo base.
- Despliegue: runtime MTPLX (mtplx serve --model ./Spellbreaker-Speed --speculation auto); descarga mediante hf download.
- Latencia y throughput: aproximadamente 100 tok/s en decodificacion con especulacion y 53 tok/s sin ella, segun mediciones del autor.
- Nota del autor: la comprobacion estricta de Forge no emitio el sello "verified" porque una peticion de calentamiento cayo brevemente en la ruta lenta; las peticiones medidas usaron la ruta nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed | 35B MoE (3B activos), 6,5B almacenados | no disponible (estable hasta 64K) | Apache-2.0 | Hugging Face, runtime MTPLX | Solo Apple Silicon, uncensored, especulacion sin perdida |
| benthecarman/Qwen4-35B-A3B-uncensored (base) | 35B MoE (3B activos) | no disponible | Apache-2.0 | Hugging Face | Modelo original sin empaquetar para MLX |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B MoE (3B activos) | no disponible | no disponible | Hugging Face | Aporta el block drafter DFlash2 usado aqui |
| Qwen4-35B-A3B (original del equipo Qwen) | 35B MoE (3B activos) | no disponible | Apache-2.0 | Hugging Face | Version con rechazos y sin optimizacion MLX |

## Limitaciones y advertencias

- Modelo uncensored: se han eliminado los rechazos, por lo que puede generar contenido danino, ilegal o sesgado; la responsabilidad recae integramente en el usuario.
- Sesgos conocidos: no disponible; al derivar de Qwen4 y de una edicion de uncensoring, los sesgos del modelo original pueden amplificarse al eliminar salvaguardas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Limitaciones de contexto e idioma: no se documenta la ventana maxima oficial ni la lista de idiomas; las mediciones solo garantizan rendimiento hasta 64K.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la ausencia de filtros puede incumplir politicas de plataformas o normativas sectoriales; conviene revisar el cumplimiento legal antes de desplegarlo.
- Dependencia de hardware: solo funciona con Apple Silicon y el runtime MTPLX; no es portable a CUDA sin reconvertir.
- Advertencia de calidad del empaquetado: el autor indica que la comprobacion estricta de Forge no emitio el sello "verified" por una caida puntual en la ruta lenta durante el calentamiento.
- Trazabilidad: la model card no detalla el dataset, el proceso de entrenamiento ni las evaluaciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Block drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime MTPLX: https://github.com/youssofal/MTPLX
