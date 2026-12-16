# jesdga/Hy4-flash-Basalt

## Resumen

Hy4-flash-Basalt es un empaquetado cuantizado en un unico archivo del modelo Hy4-flash de Tencent, preparado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El archivo contiene los pesos en NVFP4, la tabla Engram, el codificador de vision SigLIP2, el tokenizador y un drafter DFly2, todo construido a partir del checkpoint BF16 original de Tencent.

El modelo base es una arquitectura MoE con 41 capas de expertos enrutados (512 expertos por capa) y atencion MLA, con una ventana de contexto de hasta 1.048.576 tokens. El empaquetado busca hacer viable la ejecucion local de un modelo de gran escala en una sola tarjeta Blackwell, apoyandose en RAM del sistema para los expertos que no caben en VRAM y en decodificacion especulativa con DFly2.

Es relevante porque demuestra una via practica de despliegue local de modelos MoE de gran contexto en hardware de consumo (RTX 5090), con cifras de rendimiento publicadas y una evaluacion de calidad frente a una referencia BF16 y a una cuantizacion GGUF Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, tabla Engram y vision SigLIP2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (41 capas MoE x 512 expertos enrutados) |
| Longitud de contexto | hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (expertos), E4M3 (Engram), Q8_0 (atencion y proyecciones), BF16 (cabeza de salida, vision, drafter), F32 (router, normas, sesgos) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license-1.0 (Tencent Hy License, Version 1.0) |
| Formato de pesos | archivo unico `.basalt` (159 GB) |
| Tamano del repo | 158,7 GB |
| Modelo base | tencent/Hy4-flash |
| Libreria | basalt (requiere Basalt 0.5.0 o posterior) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas MoE con 41 capas de expertos enrutados (512 expertos por capa, con proyecciones gate/up/down), atencion MLA (multi-head latent attention) y una tabla Engram de 4 capas con 660 millones de filas de dimension 96. Incluye ademas un experto compartido, un MLP denso en la capa 0, proyecciones latentes de MoE, un indexador y proyecciones Engram. El empaquetado anade un codificador de vision SigLIP2 con proyector y un drafter DFly2 para decodificacion especulativa.

El proceso de cuantizacion parte del checkpoint BF16 de Tencent y redondea cada parte una sola vez, sin calibracion sobre datos: los expertos enrutados se almacenan en NVFP4 (codigos E2M1 con una escala UE4M3 por cada 16 valores elegida por minimo error cuadratico y una escala FP32 por proyeccion), la tabla Engram en E4M3, las proyecciones de atencion y demas en Q8_0, y la cabeza de salida, vision y drafter en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 1M tokens).
- Procesamiento de imagenes mediante el codificador de vision SigLIP2 integrado (`--vision dynamic`).
- Soporte de tool calling y function calling, con la sintaxis de llamadas a herramientas y el formato de chat leidos del propio archivo.
- Modo de razonamiento con interruptor de pensamiento (etiquetas think) segun la configuracion del modelo.
- Decodificacion especulativa con el drafter DFly2 (activable o desactivable con `--spec 0`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local de contexto largo: el modelo puede mantener conversaciones sobre documentos de cientos de miles de tokens gracias a su ventana de 1.048.576 tokens y a una cache KV que crece bajo demanda; el prefill ronda los 3.500 tok/s a 128K y los 2.090 tok/s a 1M.
- Analisis de documentos extensos con imagenes: combinando el codificador SigLIP2 y el contexto largo se pueden procesar informes, contratos o articulos con figuras y tablas en una sola pasada.
- Agentes con tool calling: la sintaxis de llamadas a herramientas y el formato de chat se leen del archivo, lo que permite integrar el modelo en flujos de agentes multi-paso a traves de la API compatible con OpenAI y Anthropic que expone Basalt.
- Generacion de codigo asistida en local: con decodificacion especulativa activada (172 tok/s en modo estructurado) es adecuado para autocompletado y generacion de codigo en un entorno de desarrollo sin salida a la nube.
- Recuperacion en contexto masivo (needle-in-a-haystack): el empaquetado pasa la prueba de recuperacion a 256K (profundidades 10%, 50% y 90%, cache FP16 y FP8) y a 1M (50% de profundidad, cache FP8), lo que lo hace util para busqueda y sintesis sobre corpus muy grandes.
- Despliegue de un modelo MoE grande en una sola estacion de trabajo: Basalt reparte los expertos entre una tarjeta Blackwell, opcionalmente una segunda como peer y la RAM del sistema, lo que permite servir el modelo sin un cluster dedicado.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 (512 tokens cada uno), comparados con una referencia BF16 en llama.cpp (PPL de referencia 18,572):

| Pack | PPL | KLD media | Mismo top-1 |
|---|---:|---:|---:|
| NVFP4 (este empaquetado) | 17,55 | 0,201 | 86,09% |
| Q4_K_M (GGUF de AngelSlim, no incluido) | 19,82 | 0,176 | 86,96% |

Rendimiento en un solo flujo con RTX 5090 a 400 W y RTX 5060 Ti a 180 W como peer, 121 GiB de RAM, en tokens/s:

| Prosa | Estructurado | Chat | Prefill (prompt de 14K) |
|---:|---:|---:|---:|
| 84 | 172 | 92 | 3.454 |

Con el drafter DFly2 activado (por defecto). Los prompts largos se leen a unos 3.500 tok/s a 128K y 2.090 tok/s a 1M; la decodificacion tras un prompt de 116K ronda los 70 tok/s.

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 159 GB, pero el motor reparte los expertos entre VRAM, una segunda GPU opcional y la RAM del sistema; la cache KV ocupa 14,3 GiB a 1M en FP16 y 8,4 GiB con `--kv fp8`.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como RTX 5090; el autor reporta el uso de una RTX 5090 a 400 W mas una RTX 5060 Ti a 180 W como peer con 121 GiB de RAM.
- GPU de consumo: si, en tarjetas Blackwell; el resto de arquitecturas no estan soportadas por el motor Basalt actual.
- Opciones de despliegue: Basalt 0.5.0 o posterior (`bin/basalt serve`), con API compatible con OpenAI y Anthropic; se puede habilitar una segunda GPU con `--gpu 0,1`, ajustar `--max-context` y activar o desactivar la decodificacion especulativa con `--spec 0`.
- Latencia y throughput: 84 tok/s en prosa, 172 tok/s en estructurado, 92 tok/s en chat y 3.454 tok/s de prefill con un prompt de 14K en la configuracion descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-Basalt (jesdga) | no disponible (MoE, 41 capas x 512 expertos) | 1.048.576 | `.basalt` NVFP4 | tencent-hy-license-1.0 | Hugging Face, 389.504 descargas |
| tencent/Hy4-flash (original) | no disponible | no disponible | BF16 | tencent-hy-license-1.0 | Hugging Face |
| AngelSlim/Hy4-flash-GGUF (Q4_K_M) | no disponible | no disponible | GGUF Q4_K_M | tencent-hy-license-1.0 | Hugging Face |

En calidad medida de la misma forma, el pack NVFP4 obtiene una PPL de 17,55 frente a 19,82 del Q4_K_M de AngelSlim, aunque este ultimo presenta una KLD media ligeramente menor (0,176 frente a 0,201) y un porcentaje de mismo top-1 algo superior (86,96% frente a 86,09%).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; la cuantizacion introduce divergencia respecto al BF16 original (86,09% de mismo top-1 frente a la referencia).
- Limitaciones de contexto o idioma: el contexto maximo es de 1.048.576 tokens, pero la cache KV crece con el uso (14,3 GiB en FP16 a 1M); los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia Tencent Hy License 1.0 se aplica al modelo; el archivo es una version modificada (cuantizada y reempaquetada) y no es una release oficial de Tencent. El motor Basalt es MIT.
- Caveats para produccion: requiere GPU NVIDIA Blackwell (sm_120) y Basalt 0.5.0 o posterior; el motor es un fork de Strata (MIT) y las cifras de rendimiento cambian con cada release; la cuantizacion se hizo sin calibracion sobre datos, con un unico redondeo desde BF16.

## Enlaces

- [jesdga/Hy4-flash-Basalt en Hugging Face](https://huggingface.co/jesdga/Hy4-flash-Basalt)
- [tencent/Hy4-flash (modelo base)](https://huggingface.co/tencent/Hy4-flash)
- [AngelSlim/Hy4-flash-GGUF](https://huggingface.co/AngelSlim/Hy4-flash-GGUF)
- [Repositorio de Basalt](https://github.com/jesdga95/basalt)
- [Documentacion de Hy4-flash en Basalt](https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md)
- [Documentacion de modelos y router de Basalt](https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md)
- [Sitio web de Basalt](https://basaltllm.com)
- [Dataset basalt-kld-bases](https://huggingface.co/datasets/jesdga/basalt-kld-bases)
- [Strata (proyecto base de Basalt)](https://github.com/Niko1221/Strata)
