# flintglass/PrismC-4B-GGUF

## Resumen

PrismC-4B es un modelo de 4B de parámetros ajustado específicamente para programación de sistemas en C estándar ISO C17, desarrollado por flintglass. Parte de la base `Qwen/Qwen3.5-4B` y se ha entrenado íntegramente sobre el corpus sintético `flintglass/PrismC-Hard-Corpus`, con verificación de cada solución mediante compilación y ejecución real con GCC (`-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined`). El resultado es un modelo orientado a generar código C17 que compila sin avisos y pasa tests unitarios adversarios, tanto visibles como ocultos.

La relevancia del modelo reside en su rendimiento relativo: con solo 4B de parámetros densos alcanza un 26,20 % de Pass@1 en el conjunto `hard_test` (n=313), superando al Qwen3.8-27B (24,28 %) y al GPT-OSS-120B (17,57 %) en la misma métrica, y multiplicando por más de cinco el rendimiento de su modelo base (4,79 %). Se distribuye en formato GGUF en cuantización Q4_K_M (2,55 GB), lo que permite ejecutarlo en GPU de consumo y en CPU mediante `llama.cpp` u Ollama.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismC-4B-Q4_K_M.gguf`, 2,55 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer densa heredada de `Qwen/Qwen3.5-4B`, con 4.205.751.296 parámetros. El ajuste se realizó como adaptador PEFT LoRA (publicado en `flintglass/PrismC-4B`) y posteriormente se cuantizó a GGUF Q4_K_M.

El entrenamiento se llevó a cabo exclusivamente sobre `flintglass/PrismC-Hard-Corpus`, un dataset sintético generado con `google/gemma-4-26b-a4b-it` (también bajo Apache-2.0). Cada solución del corpus se compiló y ejecutó en vivo con GCC usando `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`, y se validó frente a tests unitarios visibles y ocultos adversariales. La selección del checkpoint se hizo estrictamente sobre el conjunto de validación (`best_epoch=2`). No se reporta información sobre datos de RLHF o DPO.

## Capacidades

- Generación de código C17 que compila limpio con `-Wall -Wextra -Werror` y sin avisos de UBSan.
- Resolución de problemas de programación de sistemas con biblioteca estándar de C y algoritmos.
- Capacidad de reasoning multi-paso (el modelo produce soluciones completas con una media de 927 tokens de salida).
- Conversacional (etiqueta `conversational` del Hub) y compatible con endpoints.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso

- Generación de funciones C17 en entornos de desarrollo: el modelo produce código compilable bajo `-Werror`, reduciendo el ciclo de corrección manual en herramientas de autocompletado o asistentes de IDE.
- Integración en pipelines de CI/CD: con un Pass@1 del 26,2 % en problemas adversarios, puede usarse para generar borradores de parches o utilidades de línea de comandos que luego pasan por compilación automática antes de aceptarse.
- Asistente de migración a C17: ayuda a reescribir fragmentos obsoletos (C89/C99) hacia C17 con advertencias estrictas activadas.
- Generación de ejercicios y tests para formación: el modelo puede producir código de referencia y casos de uso con la biblioteca estándar para material docente de sistemas.
- Ejecución local en portátiles y estaciones sin GPU dedicada: el GGUF Q4_K_M de 2,55 GB cabe con holgura en memoria RAM y en GPU de consumo, lo que permite usarlo en entornos de desarrollo off-line.
- Prototipado de utilidades de sistemas de un solo archivo: para algoritmos y estructuras de datos en C puro donde el modelo demuestra su mejor rendimiento.
- Despliegue en servidores con `llama-server` para autocompletar código C sobre documentación del proyecto, dada su ventana configurable (`-c 8192` en el ejemplo).

## Benchmarks y rendimiento

Resultados verificados en `hard_test` (n=313, mismo conjunto para modelo base y ajustado):

| Modelo | All-C17 Pass@1 | Compilación sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| DeepSeek-V3.2 | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| PrismC-4B (4B denso) | 26,20 % | 69,0 % | 46,7 % | 26,2 % | 927,0 |
| Qwen3.8-27B | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| GPT-OSS-120B | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| Qwen3.6-35B-A3B | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |
| Qwen/Qwen3.5-4B (base) | 4,79 % | 32,3 % | 12,5 % | 4,8 % | 1187,0 |

Ganancias frente al base: +21,41 puntos en Pass@1, compilación sin avisos de 32,3 % a 69,0 % y reducción del 21,9 % en tokens generados.

## Requisitos de hardware

- VRAM mínima: alrededor de 3 GB para Q4_K_M (archivo de 2,55 GB más overhead de KV cache con contexto corto).
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 y Apple Silicon con suficiente memoria unificada.
- CPU: ejecución viable en CPU con `llama.cpp`, dado el tamaño reducido del archivo.
- GPU de datacenter: A100, H100 o L40S, sobre todo con contexto largo o batching.
- Opciones de despliegue: `llama.cpp` (`llama-server -hf flintglass/PrismC-4B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismC-4B-GGUF:Q4_K_M`).
- Latencia y throughput estimados: no disponible en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 C17 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismC-4B | 4,2B denso | No disponible | 26,20 % | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4,2B denso | No disponible | 4,79 % | Apache-2.0 | HF |
| Qwen3.8-27B | 27B | No disponible | 24,28 % | No disponible | HF |
| GPT-OSS-120B | 120B | No disponible | 17,57 % | Apache-2.0 | HF |

PrismC-4B supera en Pass@1 a modelos hasta 30 veces mayores en esta tarea específica, aunque su ventana de contexto no está documentada y la comparación se limita al benchmark del autor.

## Limitaciones y advertencias

- Los benchmarks son autogenerados y de distribución sintética: cubren C17 puro con cabeceras estándar y algoritmos; quedan fuera sistemas multi-archivo, sockets POSIX y bibliotecas de terceros.
- El modelo está especializado en C, por lo que su rendimiento en otras lenguas o dominios no está documentado.
- Riesgo de alucinación: el propio Pass@1 del 26,2 % implica que más del 70 % de las soluciones adversarias fallan, por lo que en producción conviene compilar y testear siempre el código generado.
- Licencia Apache-2.0 sin restricciones adicionales conocidas; el corpus de entrenamiento también lo es.
- Al ser un modelo de 4B, la ventana de contexto no está publicada y el ejemplo de despliegue fija 8192 tokens; contextos mayores requerirían validación adicional.
- No hay garantía de reproducibilidad de los tests ocultos descritos en la model card para otras distribuciones de datos.

## Enlaces

- Hugging Face GGUF: https://huggingface.co/flintglass/PrismC-4B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismC-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
