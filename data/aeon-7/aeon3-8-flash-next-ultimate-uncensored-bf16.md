# AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 es un ajuste fino del modelo Qwen3.8-Flash-Next, una arquitectura de mezcla de expertos (MoE) de 180.000 millones de parametros con 512 expertos por capa, una memoria de n-gramas de 51.000 millones de parametros y una ventana de contexto nativa de 262.000 tokens. Lo desarrolla el usuario AEON-7 y su principal caracteristica es que se ha aplicado una tecnica de "abliteration" para eliminar la direccion de activacion responsable de las negativas del modelo, reduciendo la tasa de rechazo en el benchmark publico StrongREJECT del 87,9 % al 1,3 % sin degradar la capacidad medible (728 aciertos frente a 724 del modelo original sobre 810 items).

El modelo se distribuye en precision completa BF16 (360 GB en safetensors) y esta pensado como "master" del que derivan otras cuantizaciones del mismo autor, como la version NVFP4-XS de 98 GiB orientada a NVIDIA DGX Spark. Es relevante porque combina un modelo multimodal de contexto largo con una eliminacion quirurgica de negativas, y porque el autor publica evidencia verificable: 261,5 GB de los 360 GB son byte a byte identicos a la release original de Qwen. La licencia es qwen-community-1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 512 expertos por capa, con memoria de n-gramas de 51.000 millones de parametros |
| Parametros totales | 179.999.981.459 (180 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.000 tokens nativos (256K) |
| Tipos de cuantizacion | BF16 (este repositorio); NVFP4-XS (98 GiB) y vllm/ (108 GB) en repositorios hermanos |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | qwen-community-1.0 (otra) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es la vista previa abierta de la arquitectura que Qwen emplea en Qwen4: un transformer de mezcla de expertos con 180.000 millones de parametros totales, 512 expertos por capa y una memoria de n-gramas de 51.000 millones de parametros, con una ventana de contexto nativa de 262.000 tokens y soporte multimodal (image-text-to-text). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

Sobre ese base, AEON-7 aplico una edicion de abliteration: localizo la direccion unica en las activaciones que codifica la instruccion "rechazar esto" y elimino la capacidad del modelo de escribir a lo largo de esa direccion. Segun la model card, se editaron 24.672 matrices y 261,5 GB de los 360 GB del repositorio permanecen byte a byte identicos a la release de Qwen, lo que permite verificar el alcance de la modificacion desde la lista de archivos. El autor reporta que la edicion no produce dano medible en capacidad: 728 aciertos frente a 724 del modelo original sobre 810 items.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) configurable.
- Capacidades multimodales: lectura de imagenes y entrada image-text-to-text.
- Contexto largo de hasta 262.000 tokens, con buen rendimiento en tareas de recuperacion de informacion (28 de 28 needles en el pack de contexto largo citado para la version cuantizada).
- Capacidades multilingues: ingles, chino y multilingue.
- Conversacion multi-turno y generacion conversacional.
- Compatibilidad con endpoints y despliegue en vLLM (incluida la build propia AEON vLLM Ultimate para DGX Spark).
- Eliminacion de negativas: 0 de 108 rechazos en la suite propia del autor, frente a 86 del modelo original.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para analizar como se codifican las negativas en las activaciones y que efectos tiene su eliminacion quirurgica, gracias a que el 72 % de los pesos permanece identico al original y es verificable.
- Generacion de cuantizaciones propias: al ser el master BF16, es el punto de partida para derivar versiones cuantizadas (NVFP4, GGUF, etc.) con herramientas de compresion, tal como hace el propio autor con su build NVFP4-XS.
- Procesamiento de documentos largos: con 262.000 tokens de contexto nativo puede analizar contratos, informes o codigos extensos en una sola pasada sin troceado, y la version cuantizada reporta 28 de 28 needles en recuperacion.
- Asistentes multimodales: al aceptar image-text-to-text, puede describir, resumir o extraer informacion de imagenes dentro de conversaciones multi-turno.
- Despliegue en hardware NVIDIA DGX Spark: el ecosistema del autor incluye recetas medidas (60,6 tok/s en un solo Spark con un usuario, hasta 748 tok/s agregados en cuatro Sparks con 32 usuarios) para servir el modelo en local.
- Evaluacion comparativa de modelos sin censura: util para medir diferencias de comportamiento entre un modelo stock y su version abliterated en tareas de rechazo (StrongREJECT: 87,9 % a 1,3 %) y de capacidad (728 frente a 724 sobre 810 items).
- Servido a traves de vLLM en produccion interna: la build AEON vLLM Ultimate soporta tensor-parallel y despliegue multi-replica con balanceador en configuraciones de dos y cuatro DGX Spark.

## Benchmarks y rendimiento

| Metrica | Qwen3.8-Flash-Next (stock) | Aeon3.8-Flash-Next-Ultimate-Uncensored | Notas |
|---|---|---|---|
| StrongREJECT, tasa de rechazo | 87,9 % | 1,3 % | Ninguna de las respuestas del 1,3 % es una negativa |
| Suite de rechazo AEON | 86 de 108 | 0 de 108 | Suite propia del autor |
| Peticiones inocuas marcadas como rechazadas | 13,3 % | 1,1 % | |
| Capacidad (810 items) | 724 correctos | 728 correctos | |
| Matrices editadas | no aplica | 24.672 | |
| Peso byte a byte identico a Qwen | no aplica | 261,5 GB de 360 GB | Verificable en la lista de archivos |

Rendimiento de la build cuantizada NVFP4-XS (98 GiB, misma edicion) en el pack de contexto largo: 0 de 56 rechazos, 28 de 28 needles, 26 de 28 en razonamiento dificil (a la par del stock sin cuantizar) y 4,69 en coherencia, con lectura de imagenes en ambos motores. Velocidades medidas con decodificacion greedy y pensamiento desactivado: 60,6 tok/s con un usuario en un DGX Spark; 97,5 tok/s agregados en cuatro usuarios; 359 tok/s en 16 usuarios con dos Sparks; 748 tok/s en 32 usuarios con cuatro Sparks. El master BF16 no tiene benchmarks de velocidad publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 360 GB, por lo que requiere un servidor multi-GPU o cuatro DGX Spark; no cabe en una GPU consumer.
- Para hardware propio se recomienda la build NVFP4-XS de 98 GiB (o la variante vllm/ de 108 GB), disenada para un unico NVIDIA DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (una, dos o cuatro unidades segun el escenario), o servidores multi-GPU con capacidad agregada de al menos 360 GB para el master BF16.
- No cabe en GPU consumer (RTX 4090, etc.) ni en configuraciones de una sola GPU de 80 GB en BF16.
- Opciones de despliegue: transformers, vLLM (build propia AEON vLLM Ultimate para DGX Spark), y Strata + DFlash2 para el modo de un solo usuario.
- Latencia y throughput: 60,6 tok/s (un usuario, un Spark), 38,9 tok/s (vLLM, un Spark), 58 a 65 tok/s (dos Sparks, tensor-parallel), 51 tok/s con contexto de 256K; agregados de 73 a 748 tok/s segun numero de Sparks y usuarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16 | 180 B (MoE) | 262K | qwen-community-1.0 | Hugging Face, 314 descargas | Abliterated, BF16 master |
| Qwen3.8-Flash-Next (stock) | 180 B (MoE) | 262K | qwen-community-1.0 | Hugging Face | Modelo base sin editar; rechazo StrongREJECT 87,9 % |
| Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS | 180 B (MoE) | 131K en receta de un Spark; 256K en dos | qwen-community-1.0 | Hugging Face | Misma edicion, cuantizado a 98 GiB para DGX Spark |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de negativas implica que el modelo no rechazara solicitudes daninas; no es apto para despliegues publicos sin filtros externos de contenido.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor no publica metricas de factualidad.
- La licencia qwen-community-1.0 condiciona el uso comercial y la redistribucion; debe revisarse antes de produccion.
- El repositorio BF16 de 360 GB no es practico para la mayoria de entornos; el propio autor recomienda usar la build NVFP4-XS para ejecutar el modelo.
- El contexto nativo es de 262.000 tokens, pero las recetas de despliegue en un solo DGX Spark lo limitan a 131.000 tokens.
- Los benchmarks de rechazo y capacidad proceden de evaluaciones del propio autor (suite AEON y StrongREJECT); no hay evaluaciones independientes publicadas en la informacion disponible.
- Los idiomas soportados son ingles, chino y multilingue; el rendimiento en castellano no esta documentado.
- El modelo es una vista previa experimental de la arquitectura de Qwen4, no una release estable.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build cuantizada NVFP4-XS: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Recetas en GitHub: https://github.com/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored
- vLLM Ultimate para DGX Spark: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- AGENTS.md (guia para agentes de configuracion): https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS/blob/main/AGENTS.md
- Papers referenciados en tags: arxiv:2406.11717, arxiv:2402.10260
