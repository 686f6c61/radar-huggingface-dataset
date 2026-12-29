# brijksharma/Qwen4-35B-A3B-Coding-REAP-GGUF

## Resumen

Qwen4-35B-A3B-Coding-REAP-GGUF es una especialización en código del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario brijksharma. El autor aplica una poda estructurada del 50 % de los expertos enrutados por capa (de 256 a 128) mediante la técnica de saliencia REAP de Cerebras (`gate_weight × ||expert_output||_2`), sin ajuste fino posterior, y elimina los tensores de visión (333) y de predicción multi-token (MTP, 31), dejando el modelo en modo solo texto.

El resultado es un backbone GPU de 18,92B parámetros (frente a los 35,0B originales) que conserva un enrutado activo de 8 expertos más 1 compartido, aproximadamente 3B parámetros activos por token. Además de la poda, el modelo almacena una tabla PLE (Engram) de 20,48B parámetros que puede offloarse a CPU en `llama.cpp`, lo que permite ejecutar la versión cuantizada en GPUs de 16 GB y manejar contextos de hasta 1M tokens en una GPU de 24 GB.

Su relevancia radica en que reduce en dos niveles el hardware mínimo necesario respecto al modelo sin podar (de 32-48 GB a 16 GB) manteniendo métricas de código competitivas (87,8 % en HumanEval y 70,6 % en MBPP+ con `Q5_K_M`), y lo distribuye en formato GGUF listo para `llama.cpp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutado de expertos y tabla PLE (Engram) |
| Parámetros totales | 39,40B almacenados (18,92B backbone GPU + 20,48B PLE) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M, con KV `q4_0`); verificado hasta 128K con KV `q8_0` |
| Tipos de cuantización | `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` (GGUF) |
| Idiomas soportados | No disponible (modelo texto, sin lista de idiomas declarada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp`), cuantizado desde BF16 original sin doble cuantización |

## Arquitectura y entrenamiento

El modelo es una variante podada del MoE Qwen4-35B-A3B. Se reduce el número de expertos enrutados por capa de 256 a 128 (-50 %) usando la saliencia REAP (`gate_weight × ||expert_output||_2`), calculada sobre 24.576 trayectorias de código y tareas agénticas de ingeniería de software, deduplicadas y sin contaminación de benchmarks. El autor reporta una convergencia del Top-50 % del 99,81 % y un coeficiente de Spearman de 0,99986. No se realiza ajuste fino posterior a la poda.

Los tensores de visión (333) y de MTP (31) se eliminan, quedando el modelo como solo texto. La cuantización GGUF se hace directamente desde los pesos BF16 originales para evitar pérdida por doble cuantización, y no se usa imatrix. El modelo incluye una tabla PLE (Engram n-gram) de 20,48B parámetros que en `llama.cpp` puede mantenerse en CPU con `-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on`, reduzando el VRAM efectivo de GPU a 11,3-19,1 GiB según cuantización y contexto.

## Capacidades

- Generación de código en lenguajes de programación habituales (evaluado en HumanEval y MBPP).
- Razonamiento sobre tareas de ingeniería de software de tipo SWE (trayectorias agénticas multietapa durante el perfilado).
- Conversación de texto multirrol para asistencia de programación.
- Compatible con endpoints y con el formato conversacional del Hub.
- No incluye visión (tensores eliminados) ni predicción multi-token (MTP eliminado).
- Capacidad de contexto largo hasta 1M tokens con KV `q4_0` en 24 GB.
- No se declara soporte explícito de tool calling ni function calling en la información disponible.
- No se declara modo de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Asistencia de autocompletado de código en IDE: el modelo puede ejecutarse en una GPU de 16 GB con `Q5_K_M` (13,09 GiB de VRAM con PLE en CPU), sirviendo sugerencias de funciones y módulos con el contexto local del fichero abierto.
- Revisión y depuración de código en pipelines de integración continua: su ventana de contexto de hasta 128K permite analizar repositorios medianos completos con las trazas de error, aunque no se declara tool calling explícito.
- Generación de pruebas unitarias y correcciones guiadas por tests: los datos de HumanEval y MBPP indican que el modelo resuelve tareas de síntesis de funciones a partir de enunciados y firmas.
- Migración de código entre lenguajes o versiones de API: el modelo puede recibir el fragmento original y la descripción del destino en un único prompt largo sin perder contexto.
- Asistente de programación local o privada: con licencia Apache-2.0 y ejecución en `llama.cpp`, puede desplegarse en estaciones de trabajo con GPUs de 16-24 GB sin depender de servicios externos.
- Explotación de contexto largo para análisis de trazas y logs de compilación: con KV `q4_0` y 1M de tokens cabe en 21,99 GiB sobre una GPU de 24 GB, permitiendo procesar logs extensos.
- Evaluación comparativa de poda de MoE: el artefacto sirve como referencia reproducible para investigadores que comparan REAP50 frente a PQEP50 y REAP25 con el mismo arnés de evaluación.

## Benchmarks y rendimiento

Resultados del autor en una NVIDIA L4 de 24 GB, contexto 16K, decodificación greedy (`temp=0.0`), sin ajuste fino ni imatrix:

| Modelo | Expertos | VRAM 16K | tok/s | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-PQEP50 (`Q5_K_M`, 2 pasos) | 128 (-50 %) | 13,09 GiB | 53,6 | 90,2 % | 85,4 % | 84,9 % | 72,0 % |
| Qwen4-REAP50 (`Q5_K_M`) | 128 (-50 %) | 13,09 GiB | 67,0 | 87,8 % | 84,8 % | 83,9 % | 70,6 % |
| Qwen4 sin podar (`UD-IQ2_XS`, 2-bit) | 256 (0 %) | 12,13 GiB | 52,9 | 92,7 % | 88,4 % | 85,2 % | 67,7 % |

En la misma prueba, REAP50 `Q5_K_M` consumió de media 346,2 tokens por tarea MBPP (130.851 tokens totales), frente a 451,3 tokens del modelo sin podar en 2 bits.

## Requisitos de hardware

- VRAM de GPU estimada (con PLE en CPU y KV mínimo): `Q4_K_M` ~11,3 GiB; `Q5_K_M` 13,09 GiB (16K), 14,71 GiB (128K), 21,99 GiB (1M con KV `q4_0`); `Q6_K` ~14,8 GiB; `Q8_0` 19,06 GiB (16K), 20,68 GiB (128K).
- GPUs recomendadas: 16 GB para `Q5_K_M` a 16K-128K; 24 GB (RTX 4090, L4) para `Q8_0` y para 1M de contexto; 12 GB solo con `Q4_K_M` en configuración justa.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB (RTX 4080/4060 Ti 16 GB, L4) con `Q5_K_M` y PLE offloadada; y en 24 GB (RTX 4090) con `Q8_0` o contexto de 1M.
- Despliegue: `llama.cpp` con `-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on`; no se mencionan despliegues con vLLM, TGI u Ollama en la información disponible.
- Rendimiento observado: 67,0 tok/s en L4 (24 GB) con `Q5_K_M` a 16K de contexto; 1.114 tokens de smoke test por evaluación.

## Comparativa con modelos similares

Alternativas del mismo autor y línea de poda, todas derivadas de Qwen4-35B-A3B con Apache-2.0:

| Modelo | Poda | Backbone GPU | Total almacenado | MBPP+ | HumanEval | Perfil de hardware |
|---|---|---:|---:|---:|---:|---|
| Qwen4-35B-A3B-Coding-REAP50 (este) | 50 %, REAP 1 paso | 18,92B | 39,40B | 70,6 % | 87,8 % | 16 GB (`Q5_K_M`) / 24 GB (`Q8_0` y 1M) |
| Qwen4-35B-A3B-Coding-PQEP50 | 50 %, PQEP en 2 pasos | 18,92B | 39,40B | 72,0 % | 90,2 % | 16 GB (`Q5_K_M`), 13,09 GiB |
| Qwen4-35B-A3B-Coding-REAP40 | 40 %, REAP | 22,20B | 42,68B | 73,0 % | No disponible en el extracto | 16-24 GB (`Q6_K` 17,42 GiB) |
| Qwen4-35B-A3B-Coding-REAP25 | 25 %, REAP | 26,98B | 47,46B | 73,5 % | 92,1 % | 24 GB |
| Qwen4-35B-A3B sin podar | 0 % | 35,0B | 39,40B | 67,7 % (2-bit) | 92,7 % | 32-48 GB en 4-8 bits |

Frente al modelo sin podar, REAP50 reduce el hardware mínimo de 32-48 GB a 16 GB y supera al modelo sin podar en 2 bits en MBPP+ (70,6 % frente a 67,7 %) a igual VRAM aproximada. Frente a PQEP50, REAP50 tiene menor precisión en HumanEval (87,8 % frente a 90,2 %) pero mayor velocidad (67,0 frente a 53,6 tok/s).

## Limitaciones y advertencias

- La poda del 50 % de expertos reduce capacidad general frente al modelo base sin podar (HumanEval de 92,7 % a 87,8 % en el caso de 2-bit comparado).
- Modelo especializado en código: no se ha validado su rendimiento en tareas generales de lenguaje, matemáticas o conversación abierta, ni se han publicado resultados de benchmarks generalistas.
- Solo texto: los tensores de visión y de MTP fueron eliminados, por lo que no admite entrada de imagen.
- Los tamaños de fichero en disco del repositorio (387,6 GB) incluyen la tabla PLE y todas las cuantizaciones; el VRAM real de GPU solo baja a 11-19 GiB si se aplica el offload de PLE a CPU. Sin esa bandera, la memoria requerida es mucho mayor.
- Riesgo de alucinación de API y de código no verificado habitual en modelos de código; no se aportan tasas medidas.
- Sesgos lingüísticos y de dominio no evaluados; los idiomas soportados no se declaran.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no garantiza resultados de los benchmarks fuera del arnés indicado (NVIDIA L4, 16K de contexto, greedy).
- El modelo ha sido publicado por un usuario individual (no por Alibaba/Qwen) y la evaluación procede de su propio informe; conviene reproducirla antes de desplegar en producción.
- No se declara soporte de tool calling ni de razonamiento explícito; cualquier uso agéntico requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante PQEP50: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF
- Variante REAP40: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Variante REAP25: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Dataset de saliencia: https://huggingface.co/datasets/brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency
- Código y cuadernos: https://github.com/kishorsharma/qwen-coding-model
