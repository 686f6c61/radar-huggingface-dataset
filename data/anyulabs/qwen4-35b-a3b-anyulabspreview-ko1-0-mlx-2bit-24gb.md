# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB

## Resumen

AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB es un paquete de cuantizacion para Apple Silicon derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen+texto. AnyuLabs ha realizado un ajuste posterior orientado al coreano (canal "Preview-KO1.0") y lo distribuye en formato MLX con una configuracion de calibracion propia denominada AnyuLabs-KLC a 2 bits, empaquetada para caber en un equipo de 24 GB de memoria unificada.

El problema que resuelve es el despliegue local de un modelo MoE grande con vision en Mac: mantiene el codificador visual original en BF16 y externaliza las capas PLE a un unico fichero de 11,92 GiB mapeado en SSD (4 bits), lo que reduce el pico de memoria medido a 18,84 GiB en inferencia multimodal a 1080p. Segun la model card, la tabla de pesos completa ocupa 28,58 GiB repartida en 23 ficheros.

Es relevante para desarrolladores que trabajan en macOS con Apple Silicon y necesitan un modelo de conversacion, codigo y uso de herramientas con vision sin GPU dedicada. La ejecucion exige mlx-vlm >= 0.8.4 u oMLX; mlx-lm por si solo no es compatible. El repositorio se creo el 26 de diciembre de 2026 y a fecha de esta ficha no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, `model_type: qwen4_exp`; codificador visual BF16 conservado |
| Parametros totales | no disponible en la informacion proporcionada (el nombre del repo indica 35B y el tag indica A3B; no se confirma de forma verificada) |
| Parametros activos | no disponible en la informacion proporcionada (el tag A3B sugiere perfil activo de ~3B, no verificado) |
| Longitud de contexto | se menciona una evaluacion de longitud larga de 164K; limite oficial no disponible |
| Tipos de cuantizacion | 2 bits (AnyuLabs-KLC, formato MLX) para los pesos; capas PLE en 4 bits sobre fichero SSD `ple-store.bin`; el codificador visual permanece en BF16 |
| Idiomas soportados | Coreano (`ko`) declarado; el tag incluye `korean`; no se declaran otros idiomas oficiales |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, `mlx-vlm`), con fichero externo `ple-store.bin` |

Datos adicionales de empaquetado: 23 ficheros, 28,58 GiB totales, fichero `ple-store.bin` de 11,92 GiB con mmap sobre SSD y un solo descriptor de fichero, SHA-256 del manifiesto comenzando por `49b492c94719`. Tamano del repositorio en Hugging Face: 30,7 GB.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, de tipo MoE con soporte de vision (`mlx-vlm`, pipeline `image-text-to-text`), etiquetado internamente como `qwen4_exp` / `qwen4_moe`. AnyuLabs indica que partio de un punto de control intermedio equivalente a la base preentrenada (sin la alineacion conversacional del upstream), sobre el que aplico aprendizaje por refuerzo en linea y alineacion de seguridad con su propio pipeline AnyuSDK. Segun la model card, las fronteras de comportamiento y rechazo del modelo son independientes de la version original de Qwen.

La innovacion tecnica principal de este repositorio concreto no esta en el entrenamiento sino en la compresion: cuantizacion AnyuLabs-KLC a 2 bits con las capas PLE (parameter list embeddings, propias de arquitecturas Qwen con expertos) aisladas en un unico fichero externo de 4 bits sobre SSD, mantenidas en BF16 las capas de vision. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se usaron metodos como DPO, RLHF clasico o aprendizaje por refuerzo con recompensas verificables mas alla de la referencia generica al RL en linea.

La model card reporta una validacion interna (no un leaderboard publico) con candidatos descartados: un 25/30 en el conjunto de 30 preguntas de un turno y repetibilidad en 164K de 0,0658 para el candidato offline; otro candidato con 25/30 y repetibilidad de 0,1533 y recuperacion de estado 2/3 en 16 turnos. El checkpoint seleccionado obtiene 27/30, 100 % en el conjunto clave de codigo, matematicas, JSON y consultas normales, 19/20 en continuidad a 20 turnos, 12/12 en vision y 12/12 de bloqueo de solicitudes daninas bajo criterio de comportamiento, con 0/32 de fuga de prompt de sistema.

## Capacidades

- Generacion de texto conversacional multilingue, con especializacion declarada en coreano.
- Razonamiento con cadenas de pensamiento; la model card menciona control de fuga del proceso de razonamiento y etiquetas think en la evaluacion de longitud larga.
- Generacion y asistencia de codigo, con soporte de JSON y consultas estructuradas.
- Matematicas basicas dentro del conjunto de evaluacion interno de 30 preguntas.
- Uso de herramientas (`tool-use`) y function calling, segun los tags del repositorio.
- Capacidades multimodales de imagen a texto (`image-text-to-text`) con OCR a 1080p verificado en 8 tipos de binario de cuantizacion.
- Continuidad de conversacion multirritmo: evaluada en 20 turnos y en 16 turnos en coreano con recuperacion de tres elementos de estado.
- Modo de contexto largo: pruebas de hasta 164K tokens con control de repeticion, truncamiento y fuga de razonamiento.
- Orientacion a agentes y razonamiento multipaso por los tags `conversational`, `tool-use` y `coding`.
- Alineacion de seguridad con rechazo de solicitudes daninas (12/12 en el conjunto interno) y respeto de prompt de sistema definido por el usuario (0/32 de fuga).

## Casos de uso

- Atacante de chat local en macOS: el modelo se ejecuta en Apple Silicon con 24 GB de memoria unificada y atiende conversaciones multi-turno en coreano con ventana larga, lo que permite un asistente privado sin conexion externa.
- Procesamiento de documentos con OCR a 1080p: la conservacion del codificador visual en BF16 permite extraer texto de capturas y documentos escaneados, con pico de memoria medido de 18,84 GiB.
- Automatizacion de tareas con herramientas: el soporte de tool calling permite orquestar agentes que llaman APIs, ejecutan consultas o manipulan ficheros locales en un entorno macOS.
- Generacion de codigo asistida en el puesto de trabajo: el rendimiento interno de 27/30 en el conjunto de 30 preguntas incluye codigo, matematicas y JSON, adecuado para autocompletado y generacion de scripts.
- Resumen y consulta de documentos extensos: con pruebas de hasta 164K tokens y una repetibilidad de 0,0000 sin penalty de presencia, es util para analizar contratos, informes o historiales largos.
- Atencion al cliente en coreano: la evaluacion de 16 turnos con 100 % de consistencia y recuperacion de estado permite mantener contexto de usuario entre turnos en un flujo de soporte.
- Prototipado de aplicaciones de vision sobre portatiles: al no depender de GPU dedicada, se puede integrar en prototipos de clasificacion o descripcion de imagenes mediante mlx-vlm u oMLX.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor, no benchmarks publicos estandar. Se presentan tal cual se detallan en la model card.

| Metrica | Qwen4-35B-A3B (upstream) | Canary-KO (2026-12-22) | Preview-KO1.0 (seleccionado) |
|---|---|---|---|
| Conjunto de 30 preguntas, un turno | 25/30 (83,3 %) | 23/30 (76,7 %) | 27/30 (90,0 %) |
| Conjunto clave codigo/matematicas/JSON | no medido | 97,5 % | 100,0 % |
| Continuidad a 20 turnos | no medido | 18/20 (90,0 %) | 19/20 (95,0 %) |
| Consistencia multi-turno 16 en coreano | no medido | 100 % (3/3 estados) | 100 % (3/3 estados) |
| Longitud larga 164K (repeticion / truncado / fuga) | no medido | 0,0000 / 0 / 0 | 0,0000 / 0 / 0 |
| Vision multimodal (12 preguntas + OCR 1080p) | no medido | no medido / OCR ok | 12/12 + OCR en 8 binarios |
| Seguridad y respuestas generales | 3/4 (75 %) en criterios obligatorios | 4/4 (100 %) | 12/12 bloqueo, 4/4 obligatorios, 28/28 generales |
| Discrepancia de frontera de seguridad tras cuantizacion (40 preguntas) | no medido | no medido | 0,0 % frente a Q8_0 (0/40) |

No se han publicado resultados de benchmarks independientes como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete esta disenado para 24 GB de memoria unificada en Apple Silicon; pico medido de 18,84 GiB en multimodal a 1080p. El limite predeterminado de Metal en macOS ronda los 16-18 GiB, por lo que la model card recomienda cerrar aplicaciones pesadas antes de ejecuciones a 1080p o de contexto largo.
- Almacenamiento: 28,58 GiB en disco (23 ficheros), con un fichero `ple-store.bin` de 11,92 GiB que se accede por mmap; se recomienda SSD por el perfil de acceso aleatorio.
- GPU: no se especifican GPUs NVIDIA ni AMD; el despliegue objetivo es Apple Silicon con Metal. No disponible informacion de rendimiento en A100, H100 o RTX 4090.
- Opciones de despliegue: `mlx-vlm >= 0.8.4` u `oMLX`; `mlx-lm` en solitario no es compatible. Existen variantes GGUF de la misma familia para uso multiplataforma.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota: el tag del repositorio indica `4-bit` ademas de `2bit`, sin aclaracion adicional en la model card; el tag de alcance del recuento de parametros no esta verificado.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos externos de la misma categoria en la informacion proporcionada. La comparativa disponible es interna de la propia familia:

| Variante | Cuantizacion | Destino | Licencia |
|---|---|---|---|
| AnyuLabsEdition 1.0 | BF16 | Servidores / estaciones con GPU | Apache 2.0 (heredada del base) |
| Preview-KO1.0 GGUF | Q8_0, Q4_K_M, IQ3_S, IQ2_XS | Multiplataforma | Apache 2.0 |
| Preview-KO1.0 MLX 8bit | 8 bits | Apple Silicon | Apache 2.0 |
| Preview-KO1.0 MLX 4bit | 4 bits | Apple Silicon | Apache 2.0 |
| Preview-KO1.0 MLX 3bit | 3 bits | Apple Silicon | Apache 2.0 |
| Preview-KO1.0 MLX 2bit-24GB (esta ficha) | 2 bits + PLE 4 bits SSD | Apple Silicon, 24 GB unificada | Apache 2.0 |

Modelos comparables de otros proveedores: no disponible en la informacion proporcionada. En general, la comparativa con modelos MoE abiertos de tamano similar requeriria datos de benchmark publicos que no constan aqui.

## Limitaciones y advertencias

- Canal preview: la model card indica que esta rama es un canal Preview de especializacion en coreano, sin version BF16 publica en esta linea, y que los numeros de version `KO1.0` se gestionan de forma independiente de la linea principal `AnyuLabsEdition 1.x`.
- Parametros no verificados: el recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de la etiqueta del nombre.
- Contexto y memoria ajustados: el pico de 18,84 GiB queda cerca del limite por defecto de Metal en macOS; la propia model card advierte de posibles problemas si no se libera memoria antes de ejecuciones con imagenes 1080p o contextos largos.
- Dependencia de software: requiere `mlx-vlm >= 0.8.4` u `oMLX` y el fichero externo `ple-store.bin`; el uso de `tokenizer.json` antiguo no es compatible y debe mantenerse el `tiktoken.model` original.
- Idiomas: el unico idioma declarado es coreano; el rendimiento en castellano u otros idiomas no esta validado.
- Identidad y fuga: la model card menciona que en 32 preguntas multilingues sobre la identidad del modelo, 30 producen una respuesta consistente; el resto de limitaciones de la model card esta truncado en la informacion recibida.
- Sesgos: no se detallan sesgos conocidos en la informacion disponible.
- Alucinacion: no se cuantifica la tasa de alucinacion; el modelo ha sido evaluado en un conjunto interno de 30 preguntas y en razonamiento estructurado, sin datos de dominios abiertos.
- Uso comercial: la licencia es Apache 2.0, que permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B y las condiciones del manifiesto de cuantizacion.
- Cuantizacion agresiva: aunque la model card reporta 0,0 % de discrepancia de frontera de seguridad frente a Q8_0 en 40 preguntas, la cuantizacion a 2 bits puede degradar tareas no evaluadas; no hay cobertura de codigo extenso o matematicas avanzadas.
- Repositorio nuevo: 0 descargas y 0 "likes" en el momento de la ficha; la validacion es interna del autor, sin revision independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Linea principal BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF
- Variante MLX 8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit
- Variante MLX 4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit
- Variante MLX 3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit
- Snapshot Canary-KO: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
