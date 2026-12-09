# Kadasiddha/neoncoder

## Resumen

neoncoder no es un modelo de lenguaje, sino un motor de inferencia escrito en C11 (unas 7.000 líneas, sin dependencias más allá de libc) con kernels ARM NEON escritos a mano, orientado a macOS sobre Apple Silicon y a Linux AArch64. Lo desarrolla Kadasiddha y su repositorio de Hugging Face funciona como escaparate de referencia: aloja las mediciones comparativas frente a llama.cpp ejecutando modelos de código de terceros (Qwen2.5-Coder en sus variantes 0.5B, 1.5B, 3B y 7B, DeepSeek-Coder-1.3B-Instruct y GLM-4-9B-0414) en formato GGUF.

El problema que aborda es el coste de memoria y de tiempo de arranque de los motores de inferencia convencionales en hardware ARM sin GPU dedicada. Según las cifras publicadas por el autor, el pico de RSS es del 44-57% del de llama.cpp (4,15 GB frente a 8,72 GB con el 7B en Q4_0) gracias a mapear los pesos en memoria y reempaquetar las matrices int8 in situ, y el tiempo de carga baja de 1,64 s a 0,69 s en el mismo equipo.

Es relevante ahora porque demuestra que un motor mínimo y específico para una arquitectura puede igualar en velocidad de generación (92-102% de llama.cpp) y superar en procesado de prompt en algunos casos concretos (113% con DeepSeek-Coder-1.3B en Q8_0), además de incorporar decodificación especulativa con un draft de 0,5B que acelera el 7B entre 1,7 y 1,8 veces en código. El repositorio no contiene pesos: la licencia MIT cubre solo el código del motor, y cada modelo conserva la suya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia en C11 con kernels ARM NEON; ejecuta transformers decoder-only en GGUF |
| Parametros totales | no disponible (el repositorio no contiene pesos; se han probado modelos de 0,5B a 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han validado prompts de hasta 2.686 tokens) |
| Tipos de cuantizacion | Q4_0 y Q8_0 (soportados en las mediciones publicadas); sin datos sobre otros tipos |
| Idiomas soportados | no disponible |
| Licencia | MIT (solo el codigo del motor); los pesos de cada modelo mantienen su licencia propia |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

neoncoder es un runtime de inferencia, no un modelo entrenado, por lo que no hay dataset, tokens de entrenamiento ni fases de RLHF o DPO que describir. Su diseño se apoya en tres decisiones técnicas: kernels NEON escritos a mano para las operaciones matriciales del transformer, mapeo en memoria del archivo GGUF con reempaquetado in situ de las matrices int8 al arrancar (lo que mantiene una sola copia de los pesos y explica el ahorro de memoria), y un modo `--precise` que mantiene activaciones y caché de atención en fp32, acercándose al cálculo de referencia en float64 unas 10.000 veces más que el modo por defecto.

El modo por defecto almacena la caché de atención en fp16. El motor incluye decodificación especulativa mediante el flag `--draft`, usando Qwen2.5-Coder-0.5B como modelo borrador para acelerar el 7B. Expone además un servidor con API compatible con OpenAI en 127.0.0.1:8080 mediante el subcomando `serve`. El binario resultante ocupa 0,2 MB y compila con `make` en unos 3 segundos.

## Capacidades

- Inferencia de modelos decoder-only en formato GGUF sobre CPU ARM (Apple Silicon y AArch64 Linux).
- Ejecución de modelos de código: Qwen2.5-Coder (0.5B, 1.5B, 3B, 7B), DeepSeek-Coder-1.3B-Instruct y GLM-4-9B-0414.
- Modo chat interactivo (`--chat`) y modo prompt único.
- Servidor HTTP con API compatible con OpenAI (`serve`), lo que permite integrarlo con clientes existentes.
- Decodificación especulativa con modelo borrador (`--draft`), con salida idéntica a la decodificación greedy simple según el autor.
- Modo de precisión elevada (`--precise`) para reproducir con alta fidelidad el cálculo en float64 del modelo cuantizado.
- Procesado de prompts largos (validado con 2.686 tokens).
- Sin dependencias externas más allá de libc; compilación con `make`.
- No soporta aceleración por GPU, ni visión, ni audio, ni tool calling nativo del motor (dependería del modelo cargado y del formato de prompt).

## Casos de uso

- Inferencia local de asistentes de código en MacBook con Apple Silicon: cargar Qwen2.5-Coder-7B en Q4_0 ocupa 4,15 GB de pico, lo que deja margen en equipos de 16 GB frente a los 8,72 GB de llama.cpp en el mismo escenario.
- Servicio de completado de código en red local: el subcomando `serve` expone una API compatible con OpenAI, de modo que editores e IDE que ya hablan ese protocolo pueden apuntar a 127.0.0.1:8080 sin adaptadores.
- Despliegue en servidores AArch64 Linux sin GPU: al compilar con `make` y no requerir más que libc, encaja en imágenes de contenedor mínimas y en entornos edge basados en ARM.
- Generación de código en pipelines de CI: con arranque de 0,69 s para el 7B, el coste de levantar el motor por trabajo es bajo comparado con los 1,64 s de llama.cpp.
- Aceleración de modelos grandes con borrador pequeño: usar Qwen2.5-Coder-0.5B como draft para el 7B multiplica por 1,7-1,8 la velocidad en código, útil en sesiones interactivas donde la latencia percibida importa.
- Validación numérica de cuantizaciones: el modo `--precise` permite comparar la salida del modelo cuantizado contra una referencia float64 con un error relativo del orden de 0,0001%, adecuado para auditar el impacto de Q4_0 o Q8_0.
- Experimentación docente o de investigación sobre motores de inferencia: 7.000 líneas de C11 y un binario de 0,2 MB hacen viable leer y modificar el código completo.

## Benchmarks y rendimiento

Mediciones del autor en un MacBook Air M1 (2020), 16 GB de RAM, macOS 27.2.1, 4 hilos, backend CPU de llama.cpp b12845. Porcentajes: neoncoder como proporción de llama.cpp.

| Modelo | Quant | Tamano | Prompt pp512 (tok/s) | Generacion tg128 (tok/s) | Carga (s) | Memoria pico (GB) |
|---|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | Q4_0 | 0,43 GB | 900 / 1090 (83%) | 146,7 / 152,2 (96%) | 0,09 / 0,28 | 0,38 / 0,83 |
| Qwen2.5-Coder-1.5B | Q4_0 | 1,07 GB | 262 / 274 (96%) | 53,8 / 58,2 (92%) | 0,16 / 0,45 | 0,96 / 2,05 |
| Qwen2.5-Coder-3B | Q4_0 | 2,00 GB | 117 / 130 (90%) | 29,7 / 30,7 (97%) | 0,31 / 0,84 | 1,85 / 3,87 |
| Qwen2.5-Coder-7B | Q4_0 | 4,43 GB | 45 / 55 (81%) | 13,3 / 13,9 (96%) | 0,69 / 1,64 | 4,15 / 8,72 |
| DeepSeek-Coder-1.3B | Q8_0 | 1,43 GB | 282 / 249 (113%) | 42,5 / 41,5 (102%) | 0,25 / 1,57 | 1,38 / 3,14 |
| GLM-4-9B-0414 | Q4_0 | 5,48 GB | 30 / 38 (80%) | 10,3 / 10,9 (94%) | 2,04 / 4,23 | 5,14 / 8,96 |

Precisión frente a referencia float64 (error relativo de logits, KL media, top-1):

| Modelo | neoncoder por defecto | neoncoder `--precise` | llama.cpp por defecto | Mismo siguiente token que llama.cpp |
|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | 1,9% / 1,5e-03 / 100% | 0,00009% / 5e-12 | 2,1% / 2,8e-03 / 100% | 100% |
| Qwen2.5-Coder-1.5B | 1,3% / 1,2e-03 / 100% | 0,00007% / 5e-12 | 1,6% / 6,8e-04 / 100% | 100% |
| Qwen2.5-Coder-3B | 3,3% / 2,1e-03 / 100% | 0,00010% / 3e-12 | 3,3% / 1,7e-03 / 97% | 97% |
| Qwen2.5-Coder-7B | 1,1% / 8,7e-05 / 100% | 0,00006% / 9e-13 | 1,6% / 2,2e-04 / 100% | 100% |
| DeepSeek-Coder-1.3B | 1,7% / 8,5e-05 / 100% | 0,00010% / 4e-13 | 2,4% / 1,0e-04 / 100% | 100% |
| GLM-4-9B-0414 | 2,1% / 8,5e-05 / 100% | 0,00010% / 2e-13 | 2,8% / 1,2e-04 / 100% | 100% |

No se han publicado resultados de benchmarks de calidad de los modelos (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden el motor, no la capacidad de los modelos.

## Requisitos de hardware

- Plataformas soportadas: macOS sobre Apple Silicon y Linux AArch64; requiere CPU con extensiones NEON.
- Memoria: el pico medido va de 0,38 GB (0.5B Q4_0) a 5,14 GB (GLM-4-9B Q4_0); el 7B Q4_0 necesita 4,15 GB, por lo que cabe en equipos de 8 GB o más.
- Cabe en GPU de consumo solo si se usa otro motor: neoncoder no ofrece backend GPU.
- GPU recomendadas: no aplica; el motor es exclusivamente CPU. Para aceleración por GPU, el autor recomienda llama.cpp.
- Despliegue: binario único compilado con `make`; servidor integrado con API compatible con OpenAI en 127.0.0.1:8080. No se documenta integración con vLLM, TGI, Ollama ni llama.cpp.
- Rendimiento de referencia en M1: 13,3 tok/s de generación con el 7B Q4_0 y 146,7 tok/s con el 0.5B; con decodificación especulativa (draft 0.5B) el 7B alcanza 1,7-1,8 veces esa velocidad en código y 1,25 veces en prosa.
- Otras máquinas darán cifras distintas; el autor solo publica mediciones del MacBook Air M1.

## Comparativa con modelos similares

Comparación de motores de inferencia para GGUF en CPU:

| Motor | Lenguaje / dependencias | Aceleracion GPU | Cuantizaciones | Memoria pico (7B Q4_0) | Carga (7B) | Licencia |
|---|---|---|---|---|---|---|
| neoncoder | C11, solo libc, 0,2 MB | No | Q4_0, Q8_0 (documentadas) | 4,15 GB | 0,69 s | MIT |
| llama.cpp | C/C++, amplio ecosistema | Si (CUDA, Metal, Vulkan) | Amplio catalogo | 8,72 GB | 1,64 s | MIT |
| Ollama | Go sobre llama.cpp | Si, via llama.cpp | Las de llama.cpp | Similar a llama.cpp | Similar a llama.cpp | MIT |

En velocidad de generación neoncoder queda en el 92-102% de llama.cpp y en procesado de prompt entre el 80% y el 113%. Su ventaja está en memoria y tiempo de arranque; su desventaja, en cobertura de modelos, cuantizaciones y ausencia de GPU. No se dispone de datos para comparar con otros motores ARM específicos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una página de referencia del motor; los GGUF deben descargarse de los repositorios originales de cada modelo.
- La licencia MIT cubre únicamente el código de neoncoder; el uso comercial de cada modelo depende de su licencia propia (Qwen, DeepSeek, GLM), que hay que verificar por separado.
- Solo hay backend CPU para ARM; no hay soporte de GPU, x86 ni otras arquitecturas.
- La cobertura de cuantizaciones documentada se limita a Q4_0 y Q8_0; no se confirma soporte de K-quants, IQ-quants ni otros formatos.
- El modo por defecto guarda la caché de atención en fp16, lo que introduce desviaciones frente al cálculo exacto (error relativo de logits del 1,1-3,3% según modelo); para auditorías numéricas hay que usar `--precise`.
- Las cifras de rendimiento proceden de un único equipo (MacBook Air M1, 16 GB) y no son extrapolables a otros chips, incluidos M2, M3 o servidores AArch64.
- No hay datos publicados sobre sesgos, tasas de alucinación ni calidad multilingüe, porque dependen del modelo cargado y no del motor.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento a largo plazo no verificables.
- No se documentan límites máximos de contexto del motor más allá de la prueba con 2.686 tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kadasiddha/neoncoder
- Codigo fuente del motor: https://github.com/Kadasiddha/neoncoder
- Qwen2.5-Coder-7B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Grafico de tokens por modelo: https://raw.githubusercontent.com/Kadasiddha/neoncoder/main/docs/images/tokens_per_model_light.svg
- Grafico de tokens frente a tamano: https://raw.githubusercontent.com/Kadasiddha/neoncoder/main/docs/images/tokens_vs_size_light.svg
