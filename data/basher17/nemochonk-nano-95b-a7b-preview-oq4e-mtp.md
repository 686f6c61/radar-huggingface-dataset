# Basher17/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantización mixta del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Basher17 en Hugging Face. El checkpoint ha sido generado con la herramienta oQ (oMLX v0.8.10.dev1), una libreria de cuantizacion de precision mixta orientada a ejecucion en Apple Silicon mediante MLX. El resultado es un checkpoint de 100.162B parametros logicos con un promedio efectivo de 4,667 bits por peso y un almacenamiento total de 54,423 GiB.

El modelo combina tres componentes diferenciados: un modelo de lenguaje de 95.192B parametros, un modulo de vision de 1.670B parametros y una cabeza MTP (multi-token prediction) de 3.300B parametros. La nomenclatura del modelo base sugiere una arquitectura de mezcla de expertos con aproximadamente 95B parametros totales y 7B activos, aunque la informacion disponible no detalla la configuracion interna.

Su relevancia practica reside en que permite ejecutar un modelo de casi 100B parametros con requisitos de memoria sensiblemente reducidos en hardware Apple. La cuantizacion asigna 4 bits de forma no uniforme: el 93,264% de los pesos usa MXFP4 con grupo de 32, el 4,989% usa affine de 8 bits con grupo de 64 y el 1,747% restante se mantiene en BF16, un esquema que preserva en mayor precision las capas mas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (tag mistral_large5; arquitectura de mezcla de expertos inferida por la nomenclatura A7B) |
| Parametros totales | 100.162B (93.416B en MXFP4, 4.997B en affine 8-bit, 1.750B en BF16) |
| Parametros activos | No disponible con confirmacion (la nomenclatura A7B apunta a unos 7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 grupo 32 (4,25 bits/peso), affine 8-bit grupo 64 (8,50 bits/peso), BF16 (16 bits/peso); promedio efectivo 4,667 bits/peso |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx); 58,5 GB en repositorio, 54,423 GiB de almacenamiento efectivo |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, etiquetado con la familia mistral_large5. La descomposicion por componentes indica un tronco de lenguaje de 95.192B parametros, un encoder o modulo de vision de 1.670B parametros y una cabeza MTP de 3.300B parametros. La inclusion de la cabeza MTP sugiere soporte de decodificacion especulativa nativa o multi-token prediction, que permite predecir varios tokens por paso de inferencia y reducir la latencia en generacion autoregresiva.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base. El proceso de cuantizacion es el unico proceso documentado: oQ aplica precision mixta seleccionando dinamicamente los bits por tensor, manteniendo en BF16 el 1,747% de los pesos y en 8 bits el 4,989%, lo que suele corresponder a capas de atencion, embeddings o proyecciones de salida mas criticas para la calidad.

## Capacidades

- Generacion de texto autoregresiva con un tronco de lenguaje de 95.192B parametros.
- Procesamiento multimodal de vision gracias al componente de vision de 1.670B parametros.
- Prediccion multi-token mediante la cabeza MTP de 3.300B parametros, orientada a acelerar la decodificacion.
- Ejecucion nativa en Apple Silicon a traves de la libreria MLX.
- Soporte de cuantizacion de precision mixta que preserva calidad en capas sensibles.
- Razonamiento, codigo y matematicas: no documentado explicitamente en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Inferencia local en Mac de gama alta: el checkpoint ocupa 54,423 GiB en almacenamiento, lo que permite ejecutar un modelo de mas de 100B parametros en un Mac Studio o MacBook Pro con suficiente memoria unificada, algo inviable con la version en BF16.
- Prototipado de asistentes multimodales en escritorio: la combinacion de tronco de lenguaje y modulo de vision habilita tareas de descripcion de imagenes, extraccion de informacion de capturas o asistencia sobre documentos escaneados sin depender de la nube.
- Generacion acelerada con decodificacion multi-token: la cabeza MTP puede aprovecharse para reducir la latencia en aplicaciones interactivas donde el tiempo por token es critico, como chat en tiempo real.
- Evaluacion comparativa de cuantizaciones: investigadores pueden comparar este esquema mixto (4,667 bits/peso) frente a cuantizaciones uniformes de 4 bits del mismo modelo base para medir el impacto en calidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, evita el envio de datos a servicios externos, util en sectores regulados con datos sensibles.
- Investigacion sobre precision mixta y capas criticas: la distribucion documentada (93,264% en MXFP4, 4,989% en 8 bits, 1,747% en BF16) sirve como referencia para estudiar que componentes requieren mayor precision.
- Integracion en pipelines de generacion offline: para procesamiento por lotes de documentos largos o tareas de analisis donde la latencia no es critica y se prioriza coste cero en API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 54,4 GiB de almacenamiento de pesos en formato cuantizado MLX; en Apple Silicon, la memoria unificada debe cubrir pesos, KV cache y activaciones, por lo que se recomienda disponer de al menos 64 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (Mac Studio con 64 GB o superior, MacBook Pro con 64 GB). No es ejecutable en GPU NVIDIA directamente con este formato, al estar empaquetado para MLX.
- Cabida en GPU de consumo: no cabe en GPU de consumo con 24 GB; el formato MLX esta orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: libreria MLX (mlx, mlx-lm) y oMLX (oQ v0.8.10.dev1) para la carga y cuantizacion; no se documentan soportes para vLLM, llama.cpp o Ollama en este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la cuantizacion a 4,667 bits/peso reduce el almacenamiento a 54,423 GiB frente a los aproximadamente 200 GiB en BF16, pero la memoria de trabajo requerida depende del contexto usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100.162B logicos (95B lenguaje + 1,670B vision + 3,300B MTP) | No disponible | MXFP4/8-bit/BF16 mixta, 4,667 bits/peso | No disponible | Hugging Face (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B base | No disponible en esta ficha | Original sin cuantizar | No disponible | Hugging Face |
| Otros MoE de ~100B totales con ~7B activos | ~100B / ~7B activos | Variable segun modelo | GGUF, AWQ, etc. | Variable | Variable |

La comparativa detallada con modelos de otros autores no esta disponible en la informacion proporcionada. El principal punto de diferenciacion documentado frente al modelo base es el empaquetado para MLX con precision mixta, que reduce el peso de ~95B a 54,4 GiB.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible, por lo que no se confirma la viabilidad de uso comercial; debe verificarse la licencia del modelo base antes de usarlo en produccion.
- No se documentan evaluaciones de calidad de la cuantizacion: la perdida de precision frente al modelo original en BF16 es desconocida.
- Riesgo de degradacion en tareas sensibles a precision numerica (matematicas, codigo, razonamiento largo) por la cuantizacion a 4,25 bits en el 93,264% de los pesos.
- No hay informacion sobre sesgos, idiomas soportados ni alineacion del modelo base.
- La ejecucion esta restringida al ecosistema MLX de Apple Silicon; no hay pesos GGUF ni formatos para CUDA en este repositorio.
- El repositorio no presenta descargas ni likes y fue creado el 2026-12-28, por lo que carece de validacion comunitaria.
- Al ser un checkpoint derivado de una version "Preview" del modelo base, su calidad y estabilidad podrian cambiar en versiones posteriores.
- El checkpoint incluye una cabeza MTP de 3,300B parametros que puede requerir soporte especifico en la libreria de inferencia; no se documenta su compatibilidad con todas las versiones de mlx-lm.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Basher17/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
