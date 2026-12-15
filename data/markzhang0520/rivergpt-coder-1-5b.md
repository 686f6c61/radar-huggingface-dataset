# MarkZhang0520/RiverGPT-Coder-1.5B

## Resumen

RiverGPT-Coder-1.5B es un modelo de investigación derivado de Qwen/Qwen2.5-Coder-1.5B, desarrollado por MarkZhang0520 para la extensión de editor RideCPP. Está especializado en autocompletado de código C++ mediante relleno de huecos (fill-in-the-middle, FIM), usando los tokens especiales de Qwen para prefijo, sufijo y relleno.

El modelo se obtuvo mediante ajuste fino con MLX QLoRA (base en 4 bits, rango 8 en 8 capas) y se distribuye como modelo fusionado en bf16 en formato safetensors, con un adaptador LoRA MLX separado. Su relevancia radica en que demuestra un flujo de trabajo completo de ajuste fino local en Apple Silicon (M5 Pro, 24 GB de memoria unificada) para una tarea muy concreta: completar código C++ sin conexión.

Se trata de un piloto pequeño: 2.139 ejemplos de entrenamiento procedentes de tres repositorios con licencias permisivas, 100 pasos de entrenamiento y una ventana de entrenamiento de como máximo 1.400 tokens. No es un modelo de propósito general ni un benchmark, sino una herramienta acotada para experimentación con FIM y LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.5B (modelo base); 2,64M parámetros entrenables en el adaptador LoRA (0,171 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento: hasta 1.400 tokens; inferencia en RideCPP: 1.600 caracteres antes del cursor y 900 después |
| Tipos de cuantizacion | bf16 (modelo principal); GGUF Q4_K_M disponible en repositorios separados; base cuantizada a 4 bits durante el QLoRA |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, ~2,9 GB); GGUF Q4_K_M en repositorio aparte; adaptador LoRA MLX separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only con atención causal estándar. El ajuste fino se realizó con MLX QLoRA sobre una base cuantizada a 4 bits, con rango 8 aplicado a 8 capas, lo que dio 2,64M parámetros entrenables. El objetivo de entrenamiento es fill-in-the-middle con los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>` y `<|fim_pad|>`.

El mejor checkpoint (v3) se entrenó durante 100 pasos sobre un conjunto núcleo de 2.139 ejemplos de entrenamiento y 361 de validación, extraídos de tres repositorios con licencia permisiva: TheAlgorithms/C-Plus-Plus (MIT), kth-competitive-programming/kactl (CC0-1.0) y ShahjalalShohag/code-library (MIT). El repositorio de GitHub incluye scripts para un conjunto de programas completos más grande y una mezcla de replay 50/50, pero esos experimentos degradaron la calidad con la capacidad actual del LoRA y no se seleccionaron. No se publicaron pesos del adaptador ni los ficheros de datos en el repositorio de GitHub.

## Capacidades

- Generación de texto y autocompletado de código C++ mediante FIM.
- Relleno de huecos con los tokens especiales de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`, `<|fim_pad|>`).
- Completado de fragmentos de algoritmos y código de asignaturas en un solo fichero.
- Soporte conversacional heredado del modelo base (etiqueta `conversational` en la model card).
- Idiomas: inglés y chino.
- Compatible con `text-generation-inference` y endpoints.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito documentados.

## Casos de uso

- Autocompletado local de C++ en RideCPP: el modelo completa el código en el punto del cursor usando hasta 1.600 caracteres de prefijo y 900 de sufijo, sin conexión a red, lo que lo hace adecuado para entornos de desarrollo offline o con requisitos de privacidad.
- Asistencia en ejercicios de algoritmos y código de asignaturas: al estar entrenado con repositorios de bibliotecas competitivas (kactl, code-library), puede sugerir implementaciones de estructuras de datos y algoritmos clásicos en C++ de un solo fichero.
- Experimentación con FIM y LoRA en Apple Silicon: sirve como referencia reproducible para probar flujos de QLoRA con MLX, fusión de adaptadores y exportación a safetensors en un M5 Pro con 24 GB de memoria unificada.
- Evaluación de pipelines de cuantización: al existir versiones GGUF Q4_K_M (1.5B y 0.5B) y un adaptador LoRA MLX separado, permite comparar calidad entre bf16, 4 bits y distintos formatos de despliegue.
- Prototipado de extensiones de editor: el repositorio de GitHub incluye el código de entrenamiento y evaluación, útil para adaptar el enfoque a otros lenguajes o dominios con nuevos conjuntos FIM.
- Investigación sobre sobreajuste en ajustes finos pequeños: con 100 pasos sobre 2.139 ejemplos, el modelo es un caso de estudio útil para medir el equilibrio entre especialización y degradación de la generación.
- Completado de fragmentos en pipelines de revisión de código: puede integrarse como paso previo de sugerencia en herramientas que luego validan con compilador o clangd, dado que el modelo no hace comprobación de tipos.

## Benchmarks y rendimiento

Evaluación con 30 prompts reservados por conjunto, decodificación greedy (temperatura 0, máximo 64 tokens), tokens de relleno eliminados. La similitud es `difflib.SequenceMatcher` entre la línea esperada y la generada.

| Conjunto de prueba | Base | RiverGPT-Coder v3 |
|---|---:|---:|
| Conjunto mixto de código fijo | 0,140 | 0,662 |
| Conjunto de programas completos | 0,123 | 0,608 |

La coincidencia exacta de línea fue 0/30 en ambos casos y `;;` nunca apareció. El propio autor indica que se trata de una evaluación piloto pequeña, no de un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero bf16 ocupa ~2,9 GB, por lo que se necesita aproximadamente 3-4 GB de memoria para cargar los pesos; con cuantización GGUF Q4_K_M el requisito baja a ~1 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; las versiones GGUF Q4_K_M caben en GPUs de gama de entrada y en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores para bf16, y en prácticamente cualquier GPU moderna con la versión Q4_K_M.
- Despliegue: transformers, text-generation-inference (etiqueta `endpoints_compatible`), llama.cpp/Ollama con el GGUF (`rivergpt-coder:1.5b`), y MLX en Apple Silicon con el adaptador LoRA.
- Entrenamiento: el autor lo ejecutó en un Apple M5 Pro con 24 GB de memoria unificada, con 2,35 GB de pico de memoria MLX, 1,11 GB de RSS de proceso y 59,3 % de pico de CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiverGPT-Coder-1.5B | 1.5B | 1.400 tokens (entrenamiento) | FIM en C++ | Apache-2.0 | Hugging Face, GGUF, LoRA MLX |
| Qwen2.5-Coder-1.5B (base) | 1.5B | Contexto nativo de Qwen2.5 (no detallado en la información disponible) | Código general multilingüe | Apache-2.0 | Hugging Face |
| RiverGPT-Coder-0.5B-GGUF | 0.5B | No disponible | FIM en C++ (variante pequeña) | Apache-2.0 | Hugging Face (GGUF) |

El modelo base Qwen2.5-Coder-1.5B obtiene 0,140 y 0,123 de similitud en los conjuntos de prueba del autor, frente a 0,662 y 0,608 de RiverGPT-Coder v3, lo que muestra la ganancia del ajuste fino en la tarea FIM concreta. No se dispone de comparativas con otros modelos FIM de C++ en la información proporcionada.

## Limitaciones y advertencias

- Piloto pequeño: 100 pasos de entrenamiento sobre 2.139 ejemplos; es esperable sobreajuste.
- Solo C++: no está entrenado para otros lenguajes.
- La corrección semántica no está garantizada: el modelo puede elegir una variable incorrecta o repetir una sentencia.
- No tiene conciencia del proyecto: no hay recuperación entre ficheros ni comprobación de tipos en el momento de la generación.
- Sin validación con clangd todavía.
- No sustituye a compilar o revisar el código.
- La evaluación es un piloto con 30 prompts por conjunto, no un benchmark representativo.
- Idiomas limitados a inglés y chino en la model card; el uso principal es código C++.
- Licencia Apache-2.0 para el modelo base y el adaptador; las licencias de los datos de entrenamiento están en `DATA_LICENSES.md` del repositorio de GitHub.
- El repositorio de GitHub no incluye ficheros fuente, conjuntos de datos ni pesos del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B
- Adaptador LoRA MLX: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B-LoRA
- GGUF Q4_K_M 1.5B: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B-GGUF
- GGUF Q4_K_M 0.5B: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-0.5B-GGUF
- GitHub del proyecto: https://github.com/JiangWanZhengChouYv/RiverGPT-Coder
- Repositorio RideCPP: https://github.com/JiangWanZhengChouYv/RideCPP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
