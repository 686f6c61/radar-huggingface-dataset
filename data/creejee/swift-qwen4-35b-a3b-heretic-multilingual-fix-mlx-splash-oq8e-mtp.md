# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash (oQ8e-mtp) es un modelo derivado de la familia Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Lo publica el usuario CreeJee en Hugging Face como un merge de multiples variantes: la base Swift-Qwen4-35B-A3B, la version "Uncensored-Heretic" de OS-Software, la cuantizacion MLX oQ8e-mtp de mlx-community y dos LoRA de correccion (langleak-fix de Baguvics y Multilingual-Fix de LPFchan).

El modelo esta disenado para ejecucion local en Apple Silicon mediante el runtime MLX/Splash, con cuantizacion de 8 bits en los expertos MoE y en el modulo PLE (Per-Layer Embeddings), lo que reduce el peso en disco a unos 57,8 GiB y la memoria residente a unos 36,3 GiB gracias al offload a SSD del PLE. La variante "Heretic" elimina o reduce sustancialmente los rechazos de seguridad integrados mediante ortogonalizacion de direcciones de rechazo en 44 tensores de proyeccion de las capas 18 a 39, sin tocar los 40 expertos enrutados.

Su relevancia radica en combinar en un unico paquete: cuantizacion agresiva para Mac de 64 GB o mas, correcciones multilingues (con enfasis en coreano), soporte de vision (pipeline image-text-to-text), decodificacion especulativa DFlash2 y MTP, y un comportamiento sin filtros de seguridad para investigacion de alineacion y escritura creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4, con modulo PLE (Per-Layer Embeddings) y MTP (Multi-Token Prediction) |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en expertos MoE, PLE y tronco/cabeza/MTP; group size 64; tambien disponibles variantes 3/5/6-bit en el mismo track |
| Idiomas soportados | no disponibles (etiqueta "korean" y "multilingual-fix" presentes; sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, 13 shards, ~57,8 GiB en disco) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE de tipo Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye un modulo PLE (Per-Layer Embeddings) que puede descargarse a SSD mediante la opcion `qwen4_ple_ssd_offload: true`, reduciendo la memoria residente de ~57,8 GiB a ~36,3 GiB. Tambien incorpora MTP (Multi-Token Prediction) y es compatible con decodificacion especulativa mediante el modelo auxiliar `RadixArk/Qwen4-35B-A3B-Dflash2`.

El proceso de construccion es un merge en una sola pasada en FP32 desde BF16 puro: se parte del esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` (expertos MoE y PLE en 8 bits, tronco/cabeza/MTP en 8 bits) y se integran 44 tensores BF16 de proyeccion de la variante Heretic v3 (capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados), el LoRA langleak-fix de Baguvics (scale=1.0) y el LoRA Multilingual-Fix v3.2 de LPFchan (rank=37, scale=0.80, aplicado en lm_head). El resultado se cuantiza a 8 bits con group size 64, parcheando 132 arrays de tensores; la verificacion estatica reporta un coseno minimo post-cuantizacion de 0,999932 y una media de 0,999956. No se ha publicado informacion sobre el dataset de entrenamiento original ni sobre el numero de tokens empleados.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo "thinking" (la model card recomienda parametros de muestreo distintos para modo thinking/agente y modo no-thinking).
- Capacidades de vision: el pipeline es image-text-to-text y la etiqueta "vision" esta presente.
- Soporte multilingue con correcciones especificas (Multilingual-Fix v3.2 y langleak-fix), con enfasis declarado en coreano.
- Compatibilidad con decodificacion especulativa DFlash2 y MTP para acelerar la inferencia.
- Comportamiento "uncensored": los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados.
- Modo agente: la model card menciona "Thinking / Agent Mode" con parametros de muestreo recomendados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM con los rechazos ortogonalizados, comparando respuestas frente a la version base para analizar sesgos y mecanismos de refusal.
- Escritura creativa sin filtros: adecuado para generacion de ficcion, dialogos o guiones donde los modelos estandar rechazan contenido sensible, ejecutandose localmente en un Mac de 64 GB o mas.
- Evaluacion de tecnicas de cuantizacion MoE: la verificacion estatica incluida (coseno minimo 0,999932) permite usar este modelo como caso de estudio de merges en FP32 con cuantizacion 8-bit y group size 64.
- Procesamiento de imagenes y texto en local: al ser un modelo image-text-to-text con vision, puede usarse para descripcion de imagenes o preguntas sobre contenido visual sin salida a la nube.
- Asistente multilingue en coreano y otros idiomas: las correcciones Multilingual-Fix y langleak-fix estan pensadas para mitigar fugas de idioma, por lo que encaja en tareas de traduccion o conversacion multilingue.
- Desarrollo y pruebas de pipelines de decodificacion especulativa: la integracion con DFlash2 y MTP lo convierte en un banco de pruebas para medir aceleraciones de inferencia en Apple Silicon con MLX/Splash.
- Experimentacion con agentes y modo thinking: la model card proporciona configuraciones de temperatura y penalizaciones especificas para modo agente, util para prototipar flujos multi-paso en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: ~36,3 GiB residentes con `qwen4_ple_ssd_offload: true`; ~57,8 GiB en disco (13 shards).
- Hardware recomendado: Mac con Apple Silicon de 64 GB o mas ("64+ GB Mac Flagship" segun la model card).
- En Macs de 16 a 32 GB se recomienda activar el offload a SSD del PLE (`qwen4_ple_ssd_offload: true`).
- GPU CUDA: no disponible para esta variante MLX; el mismo track ofrece builds Basalt para CUDA sm_120 y GGUF para llama.cpp (Unsloth UD y GSQ-RCO).
- Despliegue: runtime MLX / Splash (oMLX), con comando `splash serve <repo> --kv-format int8`; requiere `trust_remote_code: true`.
- Decodificacion especulativa: seleccionar `RadixArk/Qwen4-35B-A3B-Dflash2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp (este) | 35B totales / 3B activos | no disponible | MLX safetensors 8-bit | Apache 2.0 | Merge Heretic + Multilingual-Fix + langleak-fix, solo Apple Silicon |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B totales / 3B activos | no disponible | MLX safetensors 8-bit | Apache 2.0 | Mismo esqueleto sin la ortogonalizacion Heretic (conserva rechazos) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | no disponible | no disponible | no disponible | Base de la parte "uncensored" del merge |
| mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp | 35B totales / 3B activos | no disponible | MLX safetensors 8-bit | no disponible | Esqueleto cuantizado del que parte este modelo |

## Limitaciones y advertencias

- El modelo es una derivacion "uncensored / abliterated": los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados. La model card lo restringe a investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada, con responsabilidad total del usuario sobre las salidas.
- Riesgo elevado de generar contenido sensible, danino o inapropiado sin filtros; no es apto para despliegue en produccion orientado al publico general sin capas adicionales de moderacion.
- Licencia Apache 2.0, pero la propia model card impone una advertencia de uso solo para investigacion ("AS IS"); conviene revisar la compatibilidad con el uso comercial previsto.
- Es un merge de cinco modelos y dos LoRA; la calidad final depende de la interaccion entre las correcciones y no hay benchmarks publicados que la validen.
- Solo disponible en formato MLX para Apple Silicon; no se puede ejecutar directamente en CUDA ni en CPU sin usar las variantes GGUF o Basalt del mismo track.
- El recuento de parametros (35B/3B) procede de la nomenclatura y esta sin verificar, segun advierte la propia plataforma.
- No se especifican los idiomas soportados ni la longitud de contexto; el soporte multilingue se infiere de las etiquetas y de las correcciones aplicadas.
- El requisito de ~36,3 GiB residentes (o ~57,8 GiB sin offload) limita su uso a equipos de gama alta; en Macs de 16-32 GB el rendimiento dependera del offload a SSD.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variantes del mismo track (3/5/6-bit): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp , https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Track estandar Multilingual-Fix (sin Heretic): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Build Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Build Basalt (CUDA sm_120): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo auxiliar de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
