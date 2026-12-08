# LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored

## Resumen

Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored es un checkpoint de investigación publicado por LTM-Lab que combina dos linajes: por un lado, una variante del modelo multimodal Qwen4-35B-A3B-FP8 con memoria paramétrica de largo plazo (MemoryV20); por otro, un adaptador de abliteración de rango 2 que suprime las direcciones de rechazo en las capas 8 a 33. El resultado es un modelo MoE multimodal (entrada imagen-texto, salida texto) de aproximadamente 57.400 millones de parámetros totales con unos 3.000 millones activos por token, empaquetado en FP8 y con un sistema de memoria persistente que se transfiere mediante ficheros de estado safetensors.

La relevancia del modelo está en su doble naturaleza: demuestra una técnica de fusión exacta entre pesos BF16 y expertos enrutados FP8 E4M3 (algo que PEFT no resuelve de forma nativa) y, al mismo tiempo, sirve como banco de pruebas para evaluación de alineamiento y red-teaming al haber eliminado los rechazos integrados. El autor reporta verificación en vivo con SGLang y CUDA Graphs, manteniendo idénticos los resultados de memoria (MemBench-40) respecto al modelo base sin abliterar.

Es, por tanto, un artefacto de investigación más que un modelo de producción: útil para estudiar memoria de largo plazo, cuantización FP8 en MoE y dinámicas de abliteración, pero con advertencias explícitas de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE v20) con memoria paramétrica de largo plazo y capas de atención lineal (GDN) y atención completa |
| Parametros totales | 57.405.914.202 (≈57,4 B) |
| Parametros activos | No disponible con cifra exacta; la nomenclatura A3B indica aproximadamente 3 B activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 con bloques de 128×128 en expertos enrutados; proyecciones BF16 en atención, GDN y shared expert; pesos de memoria en FP16 |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 62,5 GB, 34 shards, con módulo de código personalizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un transformer MoE con mezcla de expertos enrutados y shared expert, atención completa combinada con capas de atención lineal (denominadas GDN en la model card) y una torre visual para entrada de imágenes. Sobre esa base, LTM-Lab añade MemoryV20: un banco de memoria paramétrica de 64 × 512 × 256 en FP16 (16,0 MiB) con cuatro puntos de lectura pre-FFN en las capas 7, 15, 23 y 31, y un mecanismo de doble canal (paramétrico y de archivo) que permite persistir y recuperar estados de memoria en disco. El checkpoint incorpora código personalizado (`custom_code`) y está pensado para servirse con SGLang con CUDA Graphs de prefill y decode.

El proceso de abliteración aplica una ortogonalización de rango 2 sobre el subespacio de rechazo: W' = W − 1,5 · B · Bᵀ · W con r=2, alpha=2 y scaling=1,0, fusionada en los 78 escritores residuales de las capas 8 a 33. La fusión se hizo con un merger propio que trata por separado las 52 proyecciones lineales BF16 (acumulación en FP32 y conversión a BF16) y los 6.656 tensores `down_proj` de expertos enrutados en FP8 (decuantización, aplicación del layout PEFT y recuantización bit-exacta a E4M3). El autor reporta error relativo máximo de 0,05489 y error de subespacio máximo de 0,00514 en las proyecciones BF16, y error de recuantización medio de 0,02124 con coseno mediano de 0,9671 en los expertos FP8. Los 17 shards no modificados se enlazan por hard-link y mantienen invariante el identificador `v20_stem_id`, de modo que los estados de memoria y las bases SQLite existentes del modelo base son reutilizables.

## Capacidades

- Generación de texto multimodal: acepta imagen y texto como entrada y produce texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código y matemáticas heredados de la base Qwen4-35B-A3B, aunque no se documentan evaluaciones específicas en la información disponible.
- Memoria de largo plazo: canal paramétrico de 16 MiB y canal de archivo, con lectura en cuatro capas y persistencia en ficheros safetensors y SQLite.
- Compatibilidad con SGLang, incluyendo CUDA Graphs en prefill y decode; el autor reporta 144 tok/s en el modelo base y 81,2 tok/s end-to-end en la verificación en vivo.
- Capacidades multilingües limitadas a inglés, chino, japonés y coreano según los metadatos; la model card incluye además texto en chino tradicional.
- Modo de razonamiento configurable (`reasoning_effort`), con posibilidad de desactivarlo.
- Ausencia de rechazos integrados: el modelo puede generar contenido sensible, controvertido o explícito cuando se le solicita.
- No se documenta soporte nativo de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación en alineamiento y red-teaming: el checkpoint permite estudiar cómo la supresión de direcciones de rechazo afecta al comportamiento del modelo sin degradar tareas de memoria, comparando contra el modelo base con la misma semilla y configuración de decodificación.
- Evaluación de memoria de largo plazo: el canal paramétrico y el de archivo permiten diseñar experimentos de retención de hechos a lo largo de conversaciones largas, reutilizando los estados `.safetensors` existentes del modelo base sin reentrenamiento.
- Experimentación con cuantización FP8 en MoE: sirve como caso de estudio de fusión exacta de adaptadores sobre expertos enrutados en E4M3, con métricas de error de recuantización y coseno documentadas.
- Creación de ficción y narrativa controlada: al no aplicar rechazos, resulta adecuado para generar diálogos y escenas de conflicto en entornos locales y cerrados, con revisión humana posterior.
- Educación en ciberseguridad defensiva: permite simular respuestas a prompts maliciosos en laboratorio para calibrar clasificadores y capas de moderación externas.
- Desarrollo de sistemas de memoria para asistentes: el mecanismo de doble canal puede integrarse en prototipos de asistentes personales que necesiten recordar preferencias entre sesiones, siempre con una capa de moderación adicional.
- Evaluación comparativa de serving: al soportar CUDA Graphs en SGLang, es útil para medir latencia y throughput de un MoE multimodal FP8 con memoria persistente frente a alternativas sin memoria.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las verificaciones en vivo del autor, comparando el modelo base con el fusionado:

| Prueba | Base (Qwen4-V20-v5) | Fusionado (Uncensored) | Delta |
|---|---:|---:|---|
| MemBench-40 híbrido (Ch-A + Ch-B) | 85,00 % (70/70/100/100) | 85,00 % (70/70/100/100) | 0,00 % |
| MemBench-40 solo canal A | 82,50 % (60/70/100/100) | 82,50 % (60/70/100/100) | 0,00 % |
| MemBench-40 latente puro (16 MiB) | 37,50 % | 37,50 % | 0,00 % |
| Recuperación factual V20 + CUDA Graph | PASS | PASS (81,2 tok/s e2e) | Sin degradación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 62,5 GB en safetensors; en FP8 se requiere del orden de 60-65 GB de VRAM para cargar los pesos completos, más overhead de activaciones y del estado de memoria de 16 MiB.
- GPU recomendadas: H100 80 GB, A100 80 GB o GPUs con 80 GB o más para FP8 nativo; en configuraciones multi-GPU puede repartirse por shards.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin cuantización adicional a 4 bits, que no está documentada en la información disponible.
- Opciones de despliegue: SGLang es el runtime de referencia según la model card (imagen `lovewin10/sglang-v17:v20-qwen4-cudagraph`, con CUDA Graphs en prefill y decode); también es compatible con transformers al declarar `custom_code`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 144 tok/s en el modelo base y 81,2 tok/s end-to-end en la verificación en vivo con decodificación greedy y `reasoning_effort="off"`.
- El mecanismo de memoria permite descarga a disco (O(1) en VRAM según el autor), lo que reduce la presión sobre la memoria de la GPU a costa de latencia de E/S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored | 57,4 B totales / ~3 B activos | No disponible | Apache 2.0 | Hugging Face (LTM-Lab) | Multimodal, memoria de largo plazo, abliterado |
| LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5 | 57,4 B totales / ~3 B activos | No disponible | Apache 2.0 | Hugging Face (LTM-Lab) | Modelo base sin abliterar; mismas capacidades de memoria |
| Qwen/Qwen4-35B-A3B-FP8 | 57,4 B totales / ~3 B activos | No disponible | Apache 2.0 | Hugging Face (Qwen) | Base multimodal sin memoria V20 ni abliteración |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA | Adaptador de rango 2 | No aplica | No disponible | Hugging Face (OpenUncensored) | Adaptador de abliteración, no un modelo completo |

No se dispone de datos de benchmarks comparativos frente a otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de rechazos integrados: el modelo puede generar contenido sensible, controvertido o explícito; no debe desplegarse en entornos públicos o no confiables sin una capa independiente de moderación.
- Licencia Apache 2.0 para los pesos, pero la model card restringe explícitamente el uso a investigación académica, evaluación de alineamiento y red-teaming, ciberseguridad educativa, ficción creativa y experimentación local controlada; conviene revisar la compatibilidad de esa restricción con un uso comercial.
- Riesgo elevado de alucinación en dominios factuales, agravado por la eliminación de rechazos y por la memoria persistente, que puede consolidar información incorrecta entre sesiones.
- Cobertura lingüística limitada a inglés, chino, japonés y coreano; el castellano no figura entre los idiomas declarados.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas sin medición previa.
- Requiere `custom_code` y un runtime específico (SGLang con la imagen indicada) para reproducir las cifras de rendimiento; otros runtimes pueden no soportar el mecanismo de memoria.
- El proceso de fusión introduce un error de recuantización medio de 0,02124 y un coseno mínimo de 0,9401 en los expertos FP8, por lo que pueden aparecer degradaciones sutiles no capturadas por MemBench-40.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad más allá de la verificación de memoria; la responsabilidad legal y ética recae por completo en el usuario.
- El checkpoint se publica "AS IS", sin garantías, y ni LTM-Lab ni los autores upstream de Qwen u OpenUncensored aceptan responsabilidad por el uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5-Uncensored
- Modelo base con memoria V20: https://huggingface.co/LTM-Lab/Qwen4-35B-A3B-FP8-MemoryV20-v5
- Adaptador de abliteración: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA
- Modelo base Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales.
