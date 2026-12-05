# Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-MTP-GGUF es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Avifenesh. El objetivo es permitir la ejecución del modelo en una única GPU de 24 GB mediante llama.cpp, manteniendo un contexto de 128 000 tokens con 4 slots concurrentes. La estrategia de cuantización es selectiva: los pesos de los expertos (la mayor parte del modelo) se almacenan en NVFP4, el formato de coma flotante de 4 bits que las GPU Blackwell multiplican de forma nativa, mientras que las capas densas (atención, estado Gated DeltaNet, expertos compartidos, router y cabeza de salida) se mantienen en Q8_0 por su impacto acumulativo en la calidad.

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos por capa y 8 expertos activos por token. Incluye una cabeza MTP (multi-token prediction) que se distribuye como modelo borrador para decodificación especulativa, y un proyector de visión en BF16. El repositorio contiene cinco ficheros GGUF: el modelo principal en dos variantes (Q8_0 y Q6_K para las capas densas), la tabla de embeddings n-gram en Q8_0 que reside en memoria del sistema, dos cabezas MTP y el proyector multimodal.

La relevancia de esta ficha es práctica: demuestra una receta de cuantización mixta W4A16 (pesos de 4 bits, activaciones de 16 bits) que hace viable un MoE de 114 GB en BF16 sobre hardware de consumo de gama alta con GPU Blackwell, con un consumo medido de 22,6 GiB de VRAM sin borrador y 23,3 GiB con la cabeza MTP a 128k de contexto y 4 slots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de estado Gated DeltaNet y cabeza MTP; cuantizacion NVFP4 + Q8_0/Q6_K |
| Parametros totales | 20 480 458 752 (20,5 B, segun safetensors del modelo base) |
| Parametros activos | 3 B (designacion A3B del modelo base) |
| Longitud de contexto | 131 072 tokens (128k), con 4 slots concurrentes |
| Tipos de cuantizacion | NVFP4 (expertos), Q8_0 y Q6_K (capas densas), Q4_K (cabeza MTP), BF16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Otros datos tecnicos: el modelo base en BF16 ocupa 114 GB; los expertos suman aproximadamente 60 GiB en BF16 y quedan en 16,9 GiB en NVFP4. Las capas densas ocupan 2,7 GiB en BF16 y unos 3 GiB en Q8_0. La tabla de embeddings n-gram tiene 20 500 millones de valores y se almacena en 21 GB. El tamaño total del repositorio es de 67,5 GB.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 redes de expertos por capa y activación de 8 expertos por token. Incorpora capas de estado Gated DeltaNet junto a la atención, y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO sobre el modelo base.

La innovación de esta publicación es la receta de cuantización. Los expertos se cuantizan a NVFP4, formato que almacena pesos en bloques de 16 con una escala por bloque y que las GPU Blackwell multiplican de forma nativa sin conversión en tiempo de ejecución. El cuantizador aplica tres técnicas: búsqueda de escala por bloque (prueba varias escalas y conserva la de menor error en lugar de tomar el peso máximo), una matriz de importancia medida sobre 400 fragmentos de texto y código que pondera el error según el uso real de cada peso, y una escala potencia de dos por experto. Las capas densas se mantienen en Q8_0 porque cada token las atraviesa y sus errores se acumulan capa a capa; el autor mide que con capas densas en 8 bits la salida se desvía aproximadamente el doble en código respecto al original. Las activaciones se mantienen en 16 bits (W4A16): el autor midió que cuantizar activaciones a 4 bits (W4A4) supone la mayor pérdida en prosa, tres veces superior al coste de las capas densas en 8 bits.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con ventana de 128k tokens.
- Generación de código, con advertencia del autor de que la variante Q6_K se aleja más del original en código que la Q8_0.
- Procesamiento multimodal mediante el proyector de visión incluido (`mmproj-Qwen4-35B-A3B-BF16.gguf`), aunque el autor indica que no lo ha probado.
- Decodificación especulativa nativa mediante la cabeza MTP distribuida como modelo borrador, con tipos `draft-mtp` en llama.cpp.
- Soporte de plantillas de chat mediante `--jinja` (formato conversacional).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no documentado en la información disponible.

## Casos de uso

- Despliegue local en una GPU de 24 GB: el modelo cabe entero en VRAM (22,6 GiB a 128k y 4 slots) en tarjetas Blackwell como la RTX 5090, lo que permite servir un MoE de 20,5 B de parámetros en una sola máquina de escritorio.
- Servicio conversacional multi-slot: con `-np 4` y 128k de contexto se pueden atender cuatro conversaciones concurrentes, adecuado para prototipos de asistentes o entornos de desarrollo en equipo.
- Aceleración de inferencia con decodificación especulativa: la cabeza MTP añade solo 0,7 GiB de VRAM (de 22,6 a 23,3 GiB) y permite usar `--spec-type draft-mtp` para reducir la latencia de decodificación en llama.cpp.
- Procesamiento de documentos largos: la ventana de 128k permite resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada, manteniendo la tabla n-gram en memoria del sistema (60 GB de RAM fueron suficientes según el autor).
- Evaluación de cuantizaciones en pipelines de investigación: el repositorio ofrece variantes Q8_0 y Q6_K de las capas densas y dos cabezas MTP, lo que permite medir el impacto de cada elección sobre la calidad de salida en texto y código.
- Inferencia con entrada de imágenes: el proyector BF16 incluido habilita el procesamiento visual en llama.cpp, aunque el autor no lo ha validado, por lo que requiere verificación previa en producción.
- Sustitución de APIs en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, el modelo sirve para cargas de trabajo que no pueden enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta mediciones de consumo de memoria y comparaciones cualitativas de desviación respecto al modelo original: 22,6 GiB de VRAM a 128k y 4 slots sin borrador, 23,3 GiB con la cabeza MTP, y una desviación aproximada del doble en código con capas densas en 8 bits frente al original. También indica que la variante MXFP8 de Flare es aproximadamente un 25 % más rápida en decodificación, pero más alejada del original en código.

## Requisitos de hardware

- VRAM estimada: 22,6 GiB con el fichero Q8_0 sin borrador a 128k y 4 slots; 23,3 GiB con la cabeza MTP Q4_K; el fichero Q8_0 con cabeza MTP Q8 requiere reducir el contexto a 64k.
- GPU recomendadas: tarjetas Blackwell (RTX 50-series u otras con soporte nativo de NVFP4) por la multiplicación nativa del formato; el autor cita explícitamente una GPU de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 24 GB como la RTX 5090.
- Memoria del sistema: 60 GB de RAM fueron suficientes con la tabla n-gram en memoria; la tabla se carga con `--ple` y se mantiene fuera de la VRAM (`-ot per_layer_token_embd=CPU`).
- Opciones de despliegue: llama.cpp master con soporte de Qwen4 (commit `a4e5552`) compilado con CUDA; el ecosistema del autor incluye variantes para SGLang, vLLM y Flare de NVIDIA en repositorios separados.
- Ajustes relevantes: `-ngl 999 -fa on -c 131072 -np 4 -kvu -ctk q8_0 -ctv q8_0 --jinja`; para decodificación especulativa, `-md mtp-... --spec-type draft-mtp -ngld all -ctkd q8_0 -ctvd q8_0 -ub 256 --spec-draft-n-ubatch 64`.
- Precisión de activaciones: por defecto llama.cpp usa activaciones de 4 bits en el procesamiento de prompt para capas NVFP4; `GGML_CUDA_MMQ_PREC=q8` fuerza 8 bits, más fiel al original pero algo más lento en prompts largos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-MTP-GGUF (esta ficha) | 20,5 B totales, 3 B activos | 128k | GGUF, NVFP4 + Q8_0 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (Avifenesh) | 20,5 B totales, 3 B activos | 128k | NVFP4, capas densas BF16 | Apache 2.0 | Hugging Face; para SGLang/vLLM |
| Qwen4-35B-A3B-NVFP4-MXFP8-SGLang (Avifenesh) | 20,5 B totales, 3 B activos | 128k | NVFP4 + MXFP8 | Apache 2.0 | Hugging Face; más rápido en 24 GB con SGLang |
| Qwen4-35B-A3B-NVFP4-Flare (Avifenesh) | 20,5 B totales, 3 B activos | 128k | NVFP4, capas densas BF16 | Apache 2.0 | Hugging Face; para NVIDIA Flare, recomendado para código |
| Qwen/Qwen4-35B-A3B (modelo base) | 20,5 B totales, 3 B activos | 128k | BF16 (114 GB) | Apache 2.0 | Hugging Face |

Las cuatro variantes cuantizadas comparten los mismos pesos de expertos en NVFP4 y difieren en la precisión de las capas densas y en el motor de inferencia objetivo. No se dispone de datos de benchmarks para comparar el rendimiento en tareas entre estas variantes.

## Limitaciones y advertencias

- El autor advierte de que la variante Q6_K se aleja más del original en código que la Q8_0; para cargas sensibles a la calidad en programación conviene usar la Q8_0 o la variante Flare.
- El proyector de visión incluido no ha sido probado por el autor; su funcionamiento no está garantizado.
- La cuantización NVFP4 requiere GPU Blackwell para aprovechar la multiplicación nativa; en hardware anterior el rendimiento puede degradarse o requerir conversión en tiempo de ejecución.
- Por defecto, llama.cpp aplica activaciones de 4 bits en el procesamiento de prompt sobre capas NVFP4, lo que reduce la fidelidad; hay que activar `GGML_CUDA_MMQ_PREC=q8` para evitarlo, con coste de velocidad en prompts largos.
- La tabla n-gram de 21 GB debe residir en memoria del sistema; con menos de 60 GB de RAM el despliegue puede no ser viable.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicación reciente sin validación comunitaria extensa.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 para SGLang/vLLM: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-MXFP8 para SGLang: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang
- Variante NVFP4 para Flare: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Variante NVFP4-MXFP8 para Flare: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Repositorio de scripts y receta: https://github.com/avifenesh/qwen4-flare-recipe
