# FardoX/PRISM

## Resumen

PRISM no es un modelo de lenguaje entrenado, sino un repositorio de investigacion publicado por el autor FardoX que contiene codigo, preregistracion, particiones de datos y mediciones en bruto para un articulo (preprint) sobre inferencia eficiente en CPU de modelos de lenguaje congelados ("frozen"). El paquete incluye motores C++ con extensiones AVX2 (`prism_cpp`, `prism_cpp_v26`, `prism_cpp_v27`, `prism_cpp_omega`), scripts de evaluacion y estadistica, y material teorico y de literatura, orientados a reducir huella de memoria y latencia mediante atencion dispersa (recuperacion de paginas) y cuantizacion de la cache KV a 4 bits.

La relevancia actual reside en que propone tecnicas (atencion dispersa aproximada y cache KV cuantizada) aplicables a modelos congelados que se ejecutan en hardware x86-64 sin GPU, un escenario cada vez mas demandado para despliegue en borde y entornos con restricciones de memoria. El repositorio no distribuye pesos: el flujo de inicio rapido descarga `Qwen/Qwen2.5-0.5B-Instruct-GGUF` (cuantizacion Q4_K_M) y lo ejecuta a traves de un motor construido sobre `llama.cpp` (commit `868803eb`).

El tamano del repositorio es de 0,0 GB, no registra descargas ni "likes" en el momento de la consulta (publicado el 24 de diciembre de 2026 y actualizado el mismo dia), y la unica arquitectura de modelo efectivamente probada segun la model card es la de Qwen2.5-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: framework de inferencia en CPU sobre `llama.cpp` (commit 868803eb) con atencion dispersa y cache KV cuantizada; modelo de prueba: Qwen2.5-0.5B-Instruct |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos: Q4_K_M (via GGUF de Qwen2.5-0.5B-Instruct). Cache KV: `pro_q4_0` (4 bits) |
| Idiomas soportados | en (segun metadatos); no se documentan otros idiomas |
| Licencia | cc-by-4.0 (material original); texto derivado de WikiText-2 en `data/` bajo CC BY-SA |
| Formato de pesos | GGUF (no incluidos en el repo; se descargan aparte) |

## Arquitectura y entrenamiento

PRISM se describe como un trabajo de inferencia rapida y eficiente en memoria para modelos de lenguaje "congelados" (frozen), es decir, sin reentrenamiento de los pesos. El paquete contiene varios motores en C++ compilados para x86-64 con AVX2, FMA y F16C, que enlazan contra las bibliotecas `ggml` de `llama.cpp` (commit `868803eb`). La model card menciona dos extensiones clave: un modo de atencion `--attn-mode prism` que realiza recuperacion dispersa de paginas ("sparse page retrieval", aproximada) y un tipo de cache KV `--kv-type pro_q4_0` de 4 bits. Ambos se exponen como opciones de linea de comandos en `quickstart/prism.py`.

No se describe ningun proceso de entrenamiento ni de ajuste (ni RLHF, ni DPO, ni SFT), dado que no es un modelo sino un conjunto de herramientas. El repositorio incluye preregistracion (`prereg/`), manifiestos SHA-256 (`manifests/`), particiones de desarrollo y de prueba ciega (`data/`, con texto derivado de WikiText-2), registros de mediciones (`raw/`) y scripts de escalado en GPU (`scripts/`). Los motores `prism_cpp` se usan para evaluacion en conjunto retenido y `prism_cpp_v26`, `prism_cpp_v27` y `prism_cpp_omega` son extensiones posteriores de desarrollo. Los scripts y Makefiles referencian la ruta original `/home/antigravity/research` y deben reubicarse con `python3 relocate.py DEST`.

## Capacidades

- Ejecucion de inferencia de modelos GGUF en CPU x86-64 (AVX2, FMA, F16C) mediante motores C++ propios.
- Modo de atencion dispersa aproximada (`--attn-mode prism`) basado en recuperacion de paginas.
- Cache KV cuantizada a 4 bits (`--kv-type pro_q4_0`).
- Generacion de un unico prompt por ejecucion: el script de inicio rapido no soporta chat interactivo.
- Soporte de modelos con plantilla ChatML; probado unicamente con Qwen2.5-0.5B-Instruct.
- No se documenta soporte de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas (idioma declarado: en).

## Casos de uso

- Despliegue en CPU sin GPU: el motor permite ejecutar un modelo cuantizado Q4_K_M en maquinas x86-64 con AVX2/FMA/F16C, reduciendo la huella de memoria usando cache KV de 4 bits.
- Investigacion reproducible de eficiencia en inferencia: el repositorio incluye preregistracion, particiones de datos y manifiestos SHA-256 para validar mediciones de latencia y memoria.
- Evaluacion comparativa de estrategias de atencion: permite alternar entre atencion densa y atencion dispersa (`--attn-mode prism`) para medir el impacto en calidad y recursos sobre el mismo modelo.
- Prototipado en entornos de borde con memoria limitada: la cuantizacion Q4_K_M de los pesos junto a la cache KV de 4 bits reduce el consumo, aunque no se publican cifras concretas.
- Reproduccion de resultados de un preprint: los logs en `raw/`, los scripts de estadistica en `scripts/` y el codigo LaTeX en `paper/` permiten regenerar figuras y tablas.
- Banco de pruebas de ingenieria: el paquete incluye 32 tests (30 pasan en una copia reubicada; dos de integridad de manifiesto fallan por binarios y caches omitidos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen mediciones en bruto en `raw/` y material de soporte en `bench/`, `theory/` y `literature/`, pero no se proporcionan cifras concretas (conjunto retenido, WikiText-2) en la informacion disponible.

## Requisitos de hardware

- Hardware de CPU requerido: Linux x86-64 con AVX2, FMA y F16C.
- Dependencias de compilacion: `git`, `cmake`, `g++`, `make` y `python3`; es necesario compilar `llama.cpp` (commit `868803eb`) en `third_party/llama.cpp` porque los binarios no se distribuyen.
- VRAM/GPU: no aplica para el flujo descrito (inferencia en CPU); no se publican estimaciones de memoria para GPU.
- Modelo de prueba: Qwen2.5-0.5B-Instruct en GGUF Q4_K_M, descargado aparte del repositorio `Qwen/Qwen2.5-0.5B-Instruct-GGUF`.
- Despliegue: motores propios C++ sobre `ggml`/`llama.cpp`. No se documenta integracion con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles (existen logs en `raw/` que no se incluyen con cifras en la informacion proporcionada).

## Comparativa con modelos similares

No disponible. PRISM no es un modelo de lenguaje y la informacion proporcionada no identifica proyectos comparables de inferencia en CPU con atencion dispersa y cache KV cuantizada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: es codigo, datos y documentacion de investigacion; no se incluyen pesos GGUF, pesos auxiliares, binarios compilados ni caches tokenizadas.
- El modo de atencion dispersa (`--attn-mode prism`) es aproximado, lo que puede degradar la calidad frente a atencion densa.
- El script de inicio rapido envia un unico prompt por ejecucion y no soporta chat interactivo.
- Solo se ha probado con Qwen2.5-0.5B-Instruct; el comportamiento con otros modelos GGUF no esta verificado.
- Los scripts contienen rutas absolutas (`/home/antigravity/research`); es necesario ejecutar `relocate.py` para obtener una copia funcional.
- Tras reubicar, dos tests de integridad de manifiesto fallan por los binarios y caches omitidos; los otros 30 pasan.
- Licencia CC BY 4.0 para el material original; el texto derivado de WikiText-2 en `data/` permanece bajo CC BY-SA, con obligaciones de atribucion y comparticion.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada (dependen del modelo subyacente, no de PRISM).
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta, sin evidencia de mantenimiento ni de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/FardoX/PRISM
- Preprint incluido en el repo: `PRISM_preprint.pdf`
- `llama.cpp` (commit referenciado): https://github.com/ggml-org/llama.cpp (commit `868803eb`; no se garantiza el formato exacto de la URL en la informacion disponible)
- Modelo de prueba: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
