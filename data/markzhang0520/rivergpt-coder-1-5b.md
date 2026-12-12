# MarkZhang0520/RiverGPT-Coder-1.5B

## Resumen

RiverGPT-Coder-1.5B es un ajuste fino de tipo LoRA sobre Qwen2.5-Coder-1.5B, desarrollado por el usuario MarkZhang0520 como piloto de investigación para autocompletado de código C++ mediante fill-in-the-middle (FIM). El modelo está pensado para integrarse en RideCPP, un editor o entorno de desarrollo orientado a C++ competitivo y de algoritmia, y resuelve el problema de sugerir la línea o bloque que falta entre un prefijo y un sufijo de código ya escritos.

Se trata de un modelo denso de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), con arquitectura transformer heredada de Qwen2.5-Coder, contexto de entrenamiento limitado a 1.400 tokens y un contexto de inferencia práctico en RideCPP de 1.600 caracteres antes del cursor y 900 después. El ajuste se realizó con MLX QLoRA en 4 bits, rango 8 sobre 8 capas, entrenando solo 2,64 millones de parámetros (0,171 % del total).

Su relevancia es acotada pero concreta: demuestra que un ajuste fino muy pequeño y local, ejecutado en un Apple M5 Pro con 24 GB de memoria unificada, puede mejorar sustancialmente la similitud de las completaciones FIM en C++ respecto al modelo base (de 0,140 a 0,662 en el conjunto mixto de prueba). No es un modelo de propósito general ni compite con benchmarks estándar; es una herramienta especializada y experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 1.543.714.304 (~1,5 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenamiento: hasta 1.400 tokens; inferencia en RideCPP: 1.600 caracteres de prefijo y 900 de sufijo |
| Tipos de cuantización | Base bf16; adaptador entrenado en QLoRA 4 bits; GGUF f16 local; Q4 planificado |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, ~2,9 GB); adaptador MLX LoRA separado; GGUF planificado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only denso con atención causal estándar. El ajuste fino se realizó con MLX QLoRA: la base se cuantizó a 4 bits y se entrenó un adaptador LoRA de rango 8 sobre 8 capas, lo que supone 2,64 millones de parámetros entrenables, un 0,171 % del total. El adaptador seleccionado (checkpoint v3) se fusionó en la base y se exportó como safetensors bf16 estándar de Hugging Face; el adaptador MLX se publica por separado.

El objetivo de entrenamiento es fill-in-the-middle con los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>` y `<|fim_pad|>`. El conjunto de datos principal consta de 2.139 ejemplos de entrenamiento y 361 de validación, extraídos de tres repositorios con licencias permisivas: TheAlgorithms/C-Plus-Plus (MIT), kth-competitive-programming/kactl (CC0-1.0) y ShahjalalShohag/code-library (MIT). El checkpoint v3 se obtuvo continuando durante 100 pasos el adaptador piloto de dos repositorios sobre este conjunto principal. Los experimentos con un dataset mayor de programas completos y una mezcla de replay 50/50 degradaron la calidad con la capacidad actual del LoRA y no se seleccionaron. El entrenamiento se ejecutó localmente en un Apple M5 Pro con 24 GB de memoria unificada, con un pico de 2,35 GB de memoria MLX y 1,11 GB de RSS de proceso.

## Capacidades

- Autocompletado de código C++ en modo fill-in-the-middle: genera el fragmento que falta entre un prefijo y un sufijo dados.
- Completado de líneas y bloques en código de algoritmia y de asignaturas, orientado a un único archivo.
- Soporte de los tokens FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`, `<|fim_pad|>`).
- Generación de texto conversacional heredada del modelo base, aunque no es su objetivo principal.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión ni audio documentados.

## Casos de uso

- Autocompletado en el editor RideCPP: el modelo recibe el prefijo y el sufijo alrededor del cursor y devuelve la línea o bloque intermedio, aprovechando el formato FIM para el que fue entrenado y el contexto práctico de 1.600 caracteres previos y 900 posteriores.
- Asistencia en código de algoritmia competitiva: resulta adecuado para completar implementaciones de estructuras y técnicas habituales en repositorios como KACTL o TheAlgorithms, que forman parte de su dataset de entrenamiento.
- Completado de ejercicios y prácticas de asignatura: al estar entrenado con código de librerías docentes y de referencia, puede sugerir fragmentos en tareas de una sola asignatura o archivo.
- Experimentación con adaptadores LoRA en Apple Silicon: sirve como ejemplo reproducible de ajuste QLoRA con MLX y de fusión de adaptadores en safetensors para quienes investigan flujos locales.
- Investigación sobre prompts FIM: permite estudiar cómo responde un modelo pequeño a distintas formulaciones de prefijo y sufijo en C++.
- Prototipado de asistentes de código offline: al ser un modelo de 1,5 B con licencia Apache-2.0, puede desplegarse en local sin conexión para tareas acotadas de completado, siempre con revisión humana.

## Benchmarks y rendimiento

La model card incluye una evaluación piloto propia, no un benchmark estándar. Se usaron 30 prompts reservados por conjunto, decodificación greedy (temperatura 0, máximo 64 tokens) y similitud `difflib.SequenceMatcher` entre la línea esperada y la generada.

| Conjunto de prueba | Base | RiverGPT-Coder v3 |
|---|---:|---:|
| Conjunto mixto de código fijo | 0,140 | 0,662 |
| Conjunto de programas completos | 0,123 | 0,608 |

La coincidencia exacta de línea fue de 0/30 en ambos casos y la secuencia `;;` nunca apareció. El propio autor advierte que se trata de una evaluación piloto pequeña y no de un benchmark. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en bf16 ocupa ~2,9 GB, por lo que en bf16 se necesitan aproximadamente 3-4 GB de memoria; en cuantización 4 bits el requisito baja a unos 1-1,5 GB, aunque no se publican cifras oficiales de VRAM para inferencia.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores, y en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, por el tamaño del modelo y su cuantización prevista en Q4.
- Opciones de despliegue: transformers (formato safetensors), MLX en Apple Silicon, llama.cpp/Ollama con GGUF (existe un f16 GGUF local y se planifica una versión Q4 con el nombre `rivergpt-coder:1.5b`), y text-generation-inference por los tags del repositorio.
- Latencia y throughput: no disponibles. El autor solo reporta métricas de entrenamiento (pico de 2,35 GB de memoria MLX, 1,11 GB de RSS, 59,3 % de CPU pico), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiverGPT-Coder-1.5B | ~1,5 B | 1.400 tokens (entrenamiento) | FIM C++ especializado | Apache-2.0 | Hugging Face, GGUF planificado |
| Qwen2.5-Coder-1.5B (base) | ~1,5 B | Contexto nativo de Qwen2.5 (no detallado en la información) | Código general multilingüe | Apache-2.0 | Hugging Face |
| Alternativas de completado FIM de ~1,5 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base es la más relevante: en la evaluación piloto del autor, RiverGPT-Coder v3 supera al base en similitud de línea (0,662 frente a 0,140 en el conjunto mixto), a costa de especializarse en C++ y perder generalidad. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Piloto pequeño: solo 100 pasos de entrenamiento sobre 2.139 ejemplos, con riesgo esperado de sobreajuste.
- Especializado exclusivamente en C++; no está pensado para otros lenguajes.
- La corrección semántica no está garantizada: puede elegir una variable incorrecta o repetir una sentencia.
- No tiene conciencia de proyecto: no hay recuperación entre archivos ni comprobación de tipos en el momento de la generación.
- No se ha validado con clangd.
- La coincidencia exacta de línea fue 0/30 en la evaluación, por lo que las completaciones son aproximadas y requieren revisión.
- No sustituye la compilación ni la revisión del código.
- Idiomas limitados a inglés y chino; el castellano no está entre los idiomas soportados.
- Licencia Apache-2.0 para el modelo y el adaptador, pero las licencias de los datos de entrenamiento se detallan en `DATA_LICENSES.md` del repositorio de GitHub; conviene revisarlas antes de un uso comercial.
- El despliegue en Ollama con Q4 está planificado, no publicado; solo existe un GGUF f16 local según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B
- Adaptador MLX LoRA: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B-LoRA
- Repositorio GitHub: https://github.com/JiangWanZhengChouYv/RiverGPT-Coder
- Proyecto RideCPP: https://github.com/JiangWanZhengChouYv/RideCPP
