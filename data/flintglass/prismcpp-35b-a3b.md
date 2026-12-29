# flintglass/PrismCpp-35B-A3B

## Resumen

`flintglass/PrismCpp-35B-A3B` (Wave 50) es un adaptador LoRA PEFT en 100 % Apache-2.0 que convierte el modelo base MoE `Qwen/Qwen3.6-35B-A3B` en un especialista en programacion de sistemas en C++20. Lo desarrolla el usuario `flintglass` y se ha entrenado sobre el corpus sintetico `flintglass/PrismCpp-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de `hard_test` retenido).

El proposito es cubrir un nicho que los LLM generalistas resuelven con baja fiabilidad: generar cabeceras y unidades de traduccion C++20 que compilen sin avisos con `-Wall -Wextra -Werror` y pasen UBSan y `_GLIBCXX_DEBUG`. El autor verifica cada solucion con GCC `g++` real y unit tests ocultos adversariales, lo que produce un salto de +45,00 puntos en Pass@1 sobre el base identico (24,80 % a 69,80 %) y reduce un 30,9 % los tokens generados.

Es relevante porque demuestra que un ajuste fino verificado por compilador sobre un MoE de 35B totales con 3B activos puede superar a competidores de mayor tamano en una tarea estrecha, manteniendo licencia permisiva y un coste de inferencia de 3B parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `Qwen/Qwen3.6-35B-A3B`) con adaptador LoRA PEFT |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base; solo si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M disponible en el repo GGUF derivado (20,25 GB); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); GGUF en `flintglass/PrismCpp-35B-A3B-GGUF` |
| Tamano del repositorio | 2,2 GB |
| Libreria | peft |
| Dataset de entrenamiento | `flintglass/PrismCpp-Hard-Corpus` (3.200 train / 300 val / 500 hard_test) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura MoE del base `Qwen/Qwen3.6-35B-A3B`, con 35B de parametros totales y 3B activos por token. Sobre esa base se aplica un adaptador LoRA entrenado con PEFT, de modo que los pesos del modelo fundacional no se modifican. La especializacion se dirige por completo a C++20 de sistemas: pure STL, uso de UBSan, `_GLIBCXX_DEBUG` y compilacion limpia sin avisos.

El corpus es sintetico, generado con profesores Apache-2.0, y cada solucion se valida en vivo con GCSE `g++` bajo los flags `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`, ademas de contra tests unitarios visibles y ocultos. La seleccion de checkpoint es estricta sobre la particion de validacion (`best_epoch=2`). El autor declara explicitamente que el reparto de benchmarks evalua cabeceras standalone pure STL y que proyectos CMake multi-unidad o bibliotecas de terceros quedan fuera de la distribucion evaluada.

## Capacidades

- Generacion de codigo C++20 de sistemas: cabeceras y unidades de traduccion en pure STL.
- Cumplimiento estricto de compilacion con `-Wall -Wextra -Werror` (tasa de compilacion sin avisos del 88,4 %).
- Codigo seguro bajo UBSan y `_GLIBCXX_DEBUG` (Pass@1 del 69,80 % en `hard_test`).
- Razonamiento tecnico sobre sintaxis, semantica y errores de compilacion de C++20.
- Capacidades heredadas del base Qwen3.6-35B-A3B mediante el adaptador (no documentadas en la ficha: tool calling, agentes, multilingue, thinking mode).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Generacion de cabeceras C++20 en pipelines de CI/CD: el adaptador puede invocarse en un job de build para proponer o corregir cabeceras que deben pasar `-Werror` y UBSan antes de aceptar el PR; su Pass@1 del 69,80 % y la reduccion del 30,9 % en tokens lo hacen adecuado para iteraciones rapidas.
- Asistente de correccion de errores de compilacion: integrar el modelo en un bucle que reciba el diagnostico de `g++` y regenere el codigo hasta eliminarlo, dado que el adaptador se entreno sobre soluciones verificadas con `-Werror`.
- Refactorizacion de codigo C++ hacia C++20: migrar patrones antiguos a C++20 (concepts, ranges, coroutines) con compilacion limpia verificada.
- Generacion de tests unitarios y de fuzz para cabeceras pure STL: crear casos que cubran rutas de corrupcion detectadas por UBSan.
- Educacion y formacion: servir como tutor que explica decisiones de diseno en C++20 y produce ejemplos que compilan bajo flags estrictos.
- Revision estatica en pre-commit: ejecutar el modelo como filtro previo a la integracion para detectar codigo que violaria `-Werror` o UBSan.
- Generacion de codigo para entornos embebidos o sistemas de baja latencia donde se requiera STL pura y ausencia de dependencias de terceros.

## Benchmarks y rendimiento

Resultados de `hard_test` (n=500), comparativa proporcionada por el autor:

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/PrismCpp-35B-A3B` (35B MoE / 3B activos) | 69,80 % | 88,4 % | 85,6 % | 69,80 % | 899,3 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 61,40 % | 73,8 % | 73,6 % | 61,40 % | 1323,0 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 57,60 % | 79,4 % | 76,8 % | 57,60 % | 2090,0 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 45,80 % | 73,4 % | 66,2 % | 45,80 % | 1200,9 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 29,40 % | 50,6 % | 46,4 % | 29,40 % | 1621,9 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 25,20 % | 49,6 % | 42,8 % | 25,20 % | 1432,6 |
| Base identico (`Qwen/Qwen3.6-35B-A3B`) | 24,80 % | 42,4 % | 38,4 % | 24,80 % | 1301,0 |

Delta sobre el base identico: +45,00 puntos en Pass@1, +46,0 puntos en compilacion sin avisos y -30,9 % en tokens de salida. No hay datos publicados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador PEFT: depende del base Qwen3.6-35B-A3B. El adaptador pesa 2,2 GB y debe cargarse junto al base.
- Para cuantizacion Q4_K_M (repo GGUF): 20,25 GB, por lo que cabe en GPU consumer con 24 GB (RTX 3090/4090) con margen ajustado; en A100 40/80 GB o H100 sin problemas.
- Para pesos en BF16/FP16: no disponible en la informacion; estimacion no proporcionada.
- GPU recomendadas: A100, H100 para servido multi-cliente; RTX 4090 viable con GGUF Q4_K_M.
- Opciones de despliegue: PEFT + transformers para el adaptador; `llama.cpp` y Ollama con el GGUF `flintglass/PrismCpp-35B-A3B-GGUF`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Cpp20 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `flintglass/PrismCpp-35B-A3B` | 35B totales / 3B activos | no disponible | 69,80 % | Apache-2.0 | LoRA PEFT + GGUF |
| `google/gemma-4-31b-it` | 31B | no disponible | 61,40 % | no disponible | HF |
| `openai/gpt-oss-120b` | 120B | no disponible | 57,60 % | no disponible | HF |
| `deepseek/deepseek-v3.2` | no disponible | no disponible | 45,80 % | no disponible | HF |
| `qwen/qwen3.5-27b` | 27B | no disponible | 29,40 % | no disponible | HF |
| `Qwen/Qwen3.6-35B-A3B` (base) | 35B / 3B activos | no disponible | 24,80 % | Apache-2.0 | HF |

La ventaja de PrismCpp es la especializacion C++20 verificada con UBSan y `-Werror`, con 3B activos frente a modelos densos de 27-31B o MoE de 120B, lo que reduce el coste por token en produccion.

## Limitaciones y advertencias

- Distribucion sintetica: el reparto de evaluacion son cabeceras standalone pure STL; proyectos CMake multi-unidad y bibliotecas C++ de terceros quedan fuera y su rendimiento alli no esta validado.
- Sesgo hacia C++20: no esta documentado el rendimiento en C++17, C++23 u otros lenguajes.
- Riesgo de alucinacion en APIs, tipos o comportamientos de STL no vistos en el corpus; el autor declara verificacion pero no cobertura exahustiva.
- No se documentan idiomas soportados ni capacidades multilingues del adaptador; se heredan del base pero no se auditan.
- Licencia Apache-2.0 permite uso comercial, pero el autor no proporciona terminos adicionales ni garantias de rendimiento en produccion.
- El modelo se distribute como adaptador PEFT que requiere cargar `Qwen/Qwen3.6-35B-A3B` aparte; el uso en `llama.cpp`/Ollama exige el GGUF derivado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que haya validado los resultados del autor de forma independiente.

## Enlaces

- Adaptador PEFT: https://huggingface.co/flintglass/PrismCpp-35B-A3B
- GGUF derivado: https://huggingface.co/flintglass/PrismCpp-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
