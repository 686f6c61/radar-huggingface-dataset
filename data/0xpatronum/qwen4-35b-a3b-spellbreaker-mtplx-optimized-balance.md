# 0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance

## Resumen

Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance es un paquete de pesos cuantizados para Apple Silicon derivado de benthecarman/Qwen4-35B-A3B-uncensored (conocido como Spellbreaker), que a su vez parte de la familia Qwen4-35B-A3B del equipo Qwen. Lo publica el usuario 0xPatronum mediante la herramienta MTPLX Forge, con el objetivo de ofrecer una variante equilibrada entre velocidad y calidad para inferencia local en chips de la serie M de Apple. El modelo conserva la arquitectura MoE del original (35B totales con 3B activos segun la nomenclatura del nombre), aunque los pesos safetensors publicados suman 8.550.011.283 parametros, dato que conviene contrastar con la model card del modelo base.

La receta `qwen4-optimized-balance` aplica cuantizacion afina de 6 bits al cuerpo del modelo (grupo 64), mantiene en 8 bits los tensores que Spellbreaker modifico (proyecciones q/k/v/o de atencion completa y `in_proj_qkv`/`out_proj` de atencion lineal GDN), deja la cabeza MTP en 8 bits y la tabla n-gram PLE en 4 bits. Ademas incorpora un drafter de bloques RadixArk DFlash2 para decodificacion especulativa sin perdida, ya que el modelo principal verifica cada token generado.

Su relevancia actual es practica: permite ejecutar un modelo de gran tamano con contexto largo en un equipo de consumo Apple con 64 GB de memoria unificada, alcanzando velocidades medidas de 77-84 tok/s con especulacion frente a unos 50 tok/s en decodificacion plana. La licencia Apache-2.0 facilita su uso comercial, aunque la eliminacion de rechazos del modelo base traslada toda la responsabilidad de uso al desplegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion completa y atencion lineal GDN; etiqueta `qwen4_moe` |
| Parametros totales | 8.550.011.283 segun safetensors; el nombre indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 3B segun la nomenclatura del nombre (no verificado en la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas con contexto de 7K-64K |
| Tipos de cuantizacion | Cuerpo 6-bit afina (grupo 64); tensores editados por Spellbreaker 8-bit; cabeza MTP 8-bit; tabla PLE n-gram 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX), con bloque `block_drafter/` para DFlash2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atencion hibrida: capas de atencion completa combinadas con capas de atencion lineal del tipo GDN (gated delta network). Sobre esa base, Spellbreaker es una version con los rechazos eliminados (uncensored) publicada por benthecarman. La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original.

La innovacion tecnica de este paquete concreto reside en dos elementos. Por un lado, la receta de cuantizacion selectiva de MTPLX Forge, que protege con 8 bits precisamente los tensores que la edicion de Spellbreaker toco, minimizando la degradacion en las capas mas sensibles. Por otro, la inclusion del drafter RadixArk DFlash2 en `block_drafter/`, que permite decodificacion especulativa a nivel de bloque: el drafter propone tokens y el modelo principal los verifica, de modo que el resultado es identico al de la decodificacion sin especulacion (lossless). La cabeza MTP (multi-token prediction) en 8 bits y la tabla PLE n-gram en 4 bits completan el esquema.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, por lo que admite entradas multimodales.
- Decodificacion especulativa integrada mediante el drafter DFlash2, con verificacion por el modelo principal.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo sin rechazos (uncensored): el modelo responde a peticiones que el original rechazaria.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: un equipo con 64 GB de memoria unificada puede servir el modelo con `mtplx serve`, lo que permite trabajar con un MoE de gran tamano sin GPU dedicada ni conexion a la nube.
- Asistencia de programacion en local: con contexto de hasta 64K y velocidades de 84 tok/s, resulta viable mantener repositorios o ficheros grandes dentro de la ventana y generar parches iterativos sin salir del equipo.
- Procesamiento de documentos largos con imagen: al ser `image-text-to-text`, puede extraer y resumir informacion de capturas, diagramas o PDFs escaneados junto con el texto asociado.
- Investigacion sobre decodificacion especulativa: el paquete incluye el drafter DFlash2 y una configuracion reproducible, lo que lo convierte en un banco de pruebas para medir el impacto de la especulacion en throughput y latencia.
- Desarrollo de prototipos sin restricciones de contenido: para equipos que necesitan evaluar comportamientos sin filtros de rechazo en entornos controlados, con la responsabilidad legal que ello implica.
- Generacion de contenido creativo y editorial: la ventana de contexto amplia y la velocidad sostenida permiten redactar y revisar textos largos de forma interactiva.
- Evaluacion comparativa de niveles de cuantizacion: junto con las variantes Speed y Quality del mismo autor, permite medir el compromiso entre calidad y velocidad en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad del autor:

| Metrica | Valor |
|---|---|
| Throughput con especulacion (prompts cortos) | ~77 tok/s |
| Throughput con especulacion (7K-64K contexto, KV cache 8-bit) | ~84 tok/s |
| Throughput sin especulacion (decodificacion plana) | ~50 tok/s |
| Hardware de medida | Apple M5 Pro, 64 GB, MTPLX 3.0.0, `--speculation auto` |

## Requisitos de hardware

- Memoria recomendada por el autor: 64 GB de memoria unificada.
- Tamano en disco: aproximadamente 45 GB (el repo en Hugging Face ocupa 44,9 GB).
- Hardware objetivo: Apple Silicon (chips de la serie M); la libreria es MLX, por lo que no esta pensado para GPU NVIDIA ni AMD.
- No cabe en configuraciones de consumo con menos de 64 GB de memoria unificada de forma holgada.
- Despliegue: `mtplx serve` con `--speculation auto` y `--kv-quant q8`; descarga mediante `hf download`.
- Latencia y throughput: los indicados en la tabla anterior, medidos en un M5 Pro de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Balance) | 8,55B en safetensors; nombre 35B-A3B | Hasta 64K en pruebas | ~77-84 tok/s con especulacion; ~50 tok/s sin ella | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed | Misma base | No disponible | No disponible | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality | Misma base | No disponible | No disponible | Apache-2.0 | Hugging Face, MLX |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B-A3B (segun nombre) | No disponible | No disponible | No disponible | Hugging Face |

La comparacion con modelos de otras familias (por ejemplo, alternativas MoE de tamano similar en formato GGUF para llama.cpp) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene los rechazos eliminados; el autor declara explicitamente que la responsabilidad de uso recae en el usuario. No es adecuado para despliegues publicos sin moderacion externa.
- La cuantizacion a 6 bits del cuerpo y 4 bits de la tabla PLE introduce degradacion respecto al modelo original, no cuantificada en la informacion disponible.
- El pipeline declarado es `image-text-to-text`, pero la model card no detalla el rendimiento en tareas de vision.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta garantizado.
- El modelo esta empaquetado para MLX y Apple Silicon; no es portable directamente a otros backends sin conversion.
- Existe una discrepancia entre el nombre (35B-A3B) y el recuento de parametros en safetensors (8,55B) que conviene verificar antes de asumir requisitos de memoria o capacidades.
- No hay datos publicados de benchmarks, sesgos conocidos ni tasas de alucinacion.
- El modelo se publico el 12 de diciembre de 2026 y no registra descargas ni likes, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Balance
- Variante Speed: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Speed
- Variante Quality: https://huggingface.co/0xPatronum/Qwen4-35B-A3B-Spellbreaker-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
