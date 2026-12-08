# master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo Web-Qwen4-35B-A3B-Uncensored, un ajuste fino de dominio desarrollado por master-is-six sobre el modelo base Qwen/Qwen4-35B-A3B. Esta especializado en generacion de frontend de un solo archivo, WebGL/Three.js, visualizacion de datos, SVG procedural y juegos interactivos, e incorpora una ablacion de rechazos ("uncensored"/"abliterated") junto con un post-entrenamiento multi-etapa orientado a codigo web ejecutable.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con aproximadamente 35B de parametros totales y unos 3B activos por token, lo que permite velocidades de generacion de 73 a 190 tokens por segundo en GPUs modernas. El repositorio distribuye cuantizaciones nativas de la arquitectura `qwen4exp` calibradas con imatrix, incluyendo variantes modulares "NoPLE" que separan la tabla de embeddings por capa (PLE) para reducir el consumo de VRAM.

Su relevancia actual radica en que es una de las primeras publicaciones GGUF del dia cero para la arquitectura Qwen4 MoE, con soporte directo en llama.cpp, Ollama y LM Studio, y con un enfoque de "vibe coding" para generar aplicaciones web completas y autocontenidas en una sola respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (variante nativa `qwen4exp`) |
| Parametros totales | 55.518.065.792 (~55,5B segun safetensors; el autor lo denomina 35B-A3B) |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | 32768 tokens (valor de ejemplo en la guia de llama-server; no se especifica el maximo oficial) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_XS (NoPLE), DP-10GB (NoPLE), DP-29GB, PLE-IQ4_NL, PLE-Q8_0, imatrix (metadata) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con capas Mixture-of-Experts en el que solo se activan aproximadamente 3B de parametros por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano. La variante GGUF emplea la arquitectura nativa `qwen4exp` y cuantizaciones calibradas con imatrix, con verificacion SHA-256 publicada en el repositorio.

Sobre el modelo base, el autor aplica un algoritmo propio de ablacion de baja distorsion ("low-distortion abliteration") que elimina los comportamientos de rechazo con una perdida minima de capacidades, seguido de un post-entrenamiento de dominio en varias etapas: SFT sobre HTML/WebGL/SVG verificables de un solo archivo, RL con comprobacion de ejecucion y una fase de alineacion "anti-slop". El autor declara una mejora de +0,85 puntos porcentuales en la media completa frente al Qwen4 original y un incremento de 23,3 puntos en la prueba web_hard_30. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

Una innovacion destacable es la separacion modular de la tabla de embeddings por capa (PLE, "per-layer token embedding") en ficheros independientes, que permite compartir un unico shard Engram/PLE entre varios modelos de 35B y descargar solo el "tronco" NoPLE, ahorrando entre 10 y 20 GB de VRAM al mover la tabla a RAM de sistema.

## Capacidades

- Generacion de frontend completo en un unico archivo HTML autocontenido, con CSS y JavaScript embebidos.
- Generacion de escenas 3D con Three.js y WebGL, incluyendo shaders y geometria procedural.
- Visualizacion de datos (dataviz) y graficos interactivos.
- Generacion de SVG procedural e interactivo.
- Creacion de juegos interactivos en navegador.
- Razonamiento, matematicas y generacion de codigo general (se reportan ARC 97%, GSM8K 96% y HumanEval 90%).
- Capacidad "uncensored"/abliterated: responde sin los rechazos tipicos del modelo base.
- Soporte de conversacion multi-turno y generacion de texto general.
- Idiomas: ingles y chino (no se declara castellano).
- No incluye vision multimodal ni MTP nativo en esta variante (el autor remite a otros modelos de su familia para esas capacidades).
- Compatible con endpoints y con el ecosistema llama.cpp/Ollama/LM Studio.

## Casos de uso

- Prototipado rapido de interfaces web: generar una pagina HTML completa y autocontenida a partir de una descripcion, lista para abrir en el navegador, gracias a su entrenamiento especifico en archivos unicos verificables.
- Generacion de dashboards de visualizacion de datos: el modelo produce graficos interactivos y componentes dataviz en una sola respuesta, adecuado para equipos que necesitan maquetas funcionales rapidas.
- Escenas 3D y demos WebGL: crear escenas Three.js con iluminacion, camaras y animaciones para prototipos de producto o demos tecnicas.
- Generacion de SVG e iconografia: producir ilustraciones vectoriales procedurales para integracion en sitios web o herramientas de diseno.
- Desarrollo de minijuegos en navegador: generar juegos interactivos completos en un archivo para pruebas de concepto o contenido educativo.
- Asistente de codigo frontend en local: desplegado con Ollama o LM Studio en una estacion de trabajo con GPU de 24 GB, sirve como copiloto de maquetacion sin depender de la nube.
- Automatizacion de maquetas en pipelines internos: integrado via llama-server con API compatible con OpenAI para generar variantes de UI en procesos de diseño iterativo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Nota |
|---|---|---|
| frontend_eval_50 | 98,0% (49/50) | Evaluacion de render en Chromium |
| web_hard_30 | 93,3% | +23,3 puntos frente al Qwen4 base |
| ARC | 97% | Razonamiento |
| GSM8K | 96% | Matematicas |
| HumanEval | 90% | Codigo |
| Media macro (ARC/GSM8K/HE) | 94,33% | — |
| Media completa (full-split) | 89,77% | +0,85 pp frente al Qwen4 stock |
| Tasa anti-truncado `</html>` | x12 | Mejora declarada frente al base |
| Velocidad de generacion | 72,8 t/s (Q4_K_M, CUDA Blackwell) | Smoke test con llama-cli |
| Rango de velocidad declarado | ~73–190 t/s | GPUs modernas |

## Requisitos de hardware

- VRAM estimada: ~24–32 GB para Q4_K_M (o descarga parcial a CPU); ~48–64 GB para Q8_0.
- Variantes NoPLE: el tronco IQ4_XS ocupa 17,67 GiB, DP-10GB 18,06 GiB y Q4_K_M 19,96 GiB, a los que se suma el shard PLE compartido (10,73 GiB en IQ4_NL o 20,27 GiB en Q8_0).
- Truco de memoria: usar `-ot per_layer_token_embd=CPU` para mantener la tabla PLE (~20B) en RAM de sistema y ahorrar 10–20 GB de VRAM, con perdida de velocidad declarada nula.
- GPU recomendadas: A100, H100 y GPUs Blackwell para maxima velocidad; RTX 4090 (24 GB) es viable con Q4_K_M y offload de PLE a CPU.
- Cabe en GPU de consumo de 24 GB con la configuracion anterior; el autor indica que para GPUs de 6 GB hay que recurrir a otra variante de su familia (Strata).
- Opciones de despliegue: llama.cpp (llama-server/llama-cli), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio.
- Throughput: 72,8 t/s medidos en Q4_K_M con CUDA; rango declarado de 73–190 t/s segun hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-GGUF | ~55,5B totales / ~3B activos | 32k (ejemplo) | Frontend, 3D, dataviz, uncensored | apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | ~55,5B totales / ~3B activos | no disponible | Proposito general | apache-2.0 | Pesos originales |
| Jumping-Omni Qwen4-35B-A3B-Uncensored-GGUF | ~55,5B / ~3B activos | no disponible | Multimodal (vision) y MTP | apache-2.0 | GGUF en HF |
| Jumping-Omni Strata (6GB+) | ~55,5B / ~3B activos | no disponible | Variante para GPUs pequenas | apache-2.0 | GGUF en HF |

Las tres alternativas pertenecen a la misma familia del autor y comparten el modelo base Qwen4-35B-A3B; no se dispone de datos de benchmarks comparativos independientes frente a modelos de otros autores.

## Limitaciones y advertencias

- La ablacion de rechazos ("uncensored") elimina filtros de seguridad: el modelo puede generar contenido que el base rechazaria. Requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion en codigo y datos: los benchmarks son autodeclarados por el autor y no se han verificado de forma independiente.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- La longitud de contexto de 32k aparece solo como valor de ejemplo en la guia de llama-server; el maximo oficial de la arquitectura no se especifica.
- Discrepancia de nomenclatura: el autor lo denomina "35B-A3B" pero safetensors reporta 55,5B parametros totales; conviene verificar el consumo real de memoria antes de desplegar.
- El repositorio completo ocupa 595,3 GB; es imprescindible descargar un unico fichero GGUF de forma selectiva para evitar descargas masivas.
- No confundir los ficheros `*.imatrix.gguf` con pesos del modelo: son metadatos de calibracion.
- Sin vision multimodal ni MTP nativo en esta variante; para ello hay que usar otros modelos de la familia.
- Licencia apache-2.0 permite uso comercial, pero las implicaciones de la ablacion y la calidad del ajuste de dominio deben validarse en el caso de uso concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo padre BF16: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shard Engram/PLE compartido: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Shared-Engram-PLE
- Demo en vivo (galeria): https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Variante multimodal: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante para 6GB+: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
