# flintglass/Gemma-4-26B-A4B-PrismSystems-v2

## Resumen

Gemma-4-26B-A4B-PrismSystems-v2 es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. El adaptador especializa el modelo en generación de código para cinco lenguajes y stacks de backend (C++20, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python FastAPI), entrenado sobre 10.000 tareas cuya salida se validó con los compiladores y sanitizers oficiales de cada lenguaje.

La propuesta es relevante porque no se limita a ajuste supervisado por criterio humano: cada muestra de entrenamiento pasó una verificación automática de compilación y ejecución (g++ con -Werror y UBSan, go vet y race detector, rustc con warnings como error y prohibición de unsafe, tsc estricto con pruebas en Node y TestClient de FastAPI con Pydantic v2). El adaptador pesa 0,3 GB en el repositorio, es Apache-2.0 y se carga mediante peft sobre el modelo base con arquitectura MoE de 26B parámetros totales y 4B activos (según el nombre del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del modelo base google/gemma-4-26b-a4b-it); adaptador LoRA sobre capas congeladas |
| Parametros totales | 26B en el modelo base (adaptador LoRA de 0,3 GB en el repo) |
| Parametros activos | 4B en el modelo base (A4B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo del adaptador; el autor publica una version GGUF Q4_K_M en un repositorio separado |
| Idiomas soportados | no disponibles en los metadatos (el codigo generado cubre C++20, Go, Rust, TypeScript y Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M en el repo separado |

## Arquitectura y entrenamiento

El artefacto de este repositorio es un adaptador LoRA entrenado con PEFT sobre google/gemma-4-26b-a4b-it, un modelo base de tipo mezcla de expertos con 26B parámetros totales y 4B activos. No se dispone de detalles sobre rangos LoRA, módulos adaptados, hiperparámetros ni composición exacta de los datos más allá de las cinco corpora sintéticas citadas: PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus, con un total de 10.000 tareas.

La innovación principal es el filtrado por oráculo: cada tarea se acepta solo si el código generado compila y pasa las pruebas y sanitizers del compilador correspondiente (GCC 11.4.0 con -std=c++20 -Werror y -fsanitize=undefined -D_GLIBCXX_DEBUG, Go 1.23.4 con go vet y go test -race, Rust 1.84.0 con -D warnings y #![forbid(unsafe_code)], TypeScript 5.7.2 con tsc --strict y Node 22 --test, y FastAPI con TestClient y Pydantic v2). Los datos sintéticos se generaron con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). La selección del checkpoint se hizo solo con el conjunto de validación, con best_epoch=1 y sin regresiones reportadas en los cinco oráculos. No se mencionan RLHF ni DPO.

## Capacidades

- Generación de código en C++20, Go, Rust, TypeScript y Python con frameworks de backend (FastAPI).
- Verificación implícita de compilación: el entrenamiento prioriza código que compila y pasa pruebas estrictas (warnings como error, sanitizers de memoria y concurrencia).
- Concurrencia y seguridad en Rust: ejemplos entrenados con prohibición de unsafe y compilación con -D warnings.
- Concurrencia en Go: ejemplos validados con el race detector.
- Pruebas de backend en Python: endpoints FastAPI con validación de modelos Pydantic v2 y pruebas HTTP.
- Reducción de verbosidad: el autor reporta una diminución media del 41,3% en tokens de salida manteniendo las métricas de compilación.
- capacidades de tool calling, agentes, visión, audio y multilingüe general: no disponibles en la información del repositorio.

## Casos de uso

- Generación de módulos C++20 para integración en bibliotecas existentes: el adaptador ha sido entrenado con un oráculo que activa -Werror y sanitizers, por lo que produce código más propenso a compilar sin avisos en proyectos con estas políticas de compilación.
- Creación de servicios Go con pruebas de concurrencia: al haberse filtrado con go test -race, los ejemplos generados tienden a evitar condiciones de carrera en uso de goroutines y canales.
- Escritura de código Rust seguro: el entrenamiento exige #![forbid(unsafe_code)] y compilación con warnings como error, lo que lo hace adecuado para componentes que no deben usar bloques unsafe.
- APIs de backend en FastAPI: el adaptador puede generar unos endpoints con modelos Pydantic v2 al haber pasado pruebas con TestClient, útil para prototipado rápido de servicios internos.
- Pruebas de frontend/backend tipadas en TypeScript: con tsc --strict y --noUncheckedIndexedAccess en el oráculo, es útil para módulos que deben pasar tipado estricto junto a pruebas Node.
- Reducción de coste de inferencia en pipelines de generación de código: la reducción reportada del 41,3% en tokens de salida hace viable su uso en CI/CD donde cada llamada al modelo supone tokens y latencia.
- Generación de ejemplos y tareas de evaluación para benchmarks de compilación, al provenir de corpora públicas Apache-2.0 con criterios reproducibles.

## Benchmarks y rendimiento

Resultados publicados por el autor con muestra retenida n=1000 (200 por lenguaje), comparando el modelo base y el ajustado:

| Oráculo / lenguaje | Base Pass@1 | PrismSystems-v2 Pass@1 | Delta | Tokens medios |
|---|---:|---:|---:|---:|
| C++20 (g++ -Werror -fsanitize=undefined) | 43,00% | 64,00% | +21,00 pts | 1662,4 -> 1058,6 |
| Go 1.23.4 (go vet + go test -race) | 70,50% | 73,50% | +3,00 pts | 1515,1 -> 824,6 |
| Rust 1.84.0 (rustc -D warnings, forbid unsafe) | 20,50% | 59,00% | +38,50 pts | 1508,5 -> 888,4 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | 38,50% | 58,00% | +19,50 pts | 1629,7 -> 1024,4 |
| Python FastAPI (TestClient + Pydantic v2) | 59,50% | 84,50% | +25,00 pts | 1685,8 -> 903,7 |
| Macro 5 lenguajes | 46,40% | 67,80% | +21,40 pts | 1600,3 -> 939,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los resultados anteriores son de criterio del propio autor y se basan en corpora sintéticas; la evaluación cubre tareas de módulo único, quedando fuera sistemas de compilación multi-crate/multi-TU y servicios externos.

## Requisitos de hardware

- VRAM para el modelo base de 26B parámetros totales: no disponible un dato exacto del autor; en cuantización Q4_K_M se publica una versión GGUF de 15,64 GB, que en inferencia requiere aproximadamente 17-19 GB de VRAM o memoria.
- Para cargar el adaptador LoRA junto al modelo base en precisión completa o bf16 se necesita hardware significativamente mayor (estimación típica de 50-60 GB de VRAM para 26B en bf16), lo que excluye GPUs de consumo individuales.
- GPUs recomendadas: el modelo GGUF Q4_K_M puede ejecutarse en GPUs de 24 GB (RTX 4090, A10, L40S, A6000) y, con offload a CPU, en equipos con 32 GB de RAM; en configuración bf16 requiere H100/A100 80GB o múltiples GPU.
- Despliegue: llama.cpp y Ollama para la versión GGUF publicada por el autor; peft con transformers para el adaptador; vLLM o TGI requerirían fusión del LoRA al modelo base y memoria acorde al tamaño completo (no confirmado por el autor).
- Latencia y throughput: no disponibles; el autor solo reporta una reducción del 41,3% en tokens de salida, lo que reduce proporcionalmente el coste de decodificación a igualdad de hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSystems-v2 | 26B totales / 4B activos (base) | no disponible | Pass@1 67,80% macro en 5 oráculos de compilación (evaluación propia) | Apache-2.0 | LoRA PEFT + GGUF Q4_K_M |
| google/gemma-4-26b-a4b-it | 26B totales / 4B activos | no disponible | Pass@1 46,40% macro en los mismos oráculos | Apache-2.0 | safetensors |
| AdaCode/DeepSeek-6.7B-GGUF | 6,7B | no disponible | no disponible | MIT | GGUF |
| Qwen2.5-Coder-7B-Instruct | 7B | 32K (según su model card) | no disponible en esta búsqueda | Apache-2.0 | safetensors / GGUF |

Las alternativas generalistas de código no se han evaluado con estos oráculos de compilación, por lo que la comparación numérica directa no está disponible.

## Limitaciones y advertencias

- El repo contiene solo un adaptador LoRA; no es un modelo autónomo y requiere descargar google/gemma-4-26b-a4b-it y peft para su uso.
- Evaluación basada en datos sintéticos generados por modelos (gemma-4-26b-a4b-it y gpt-oss-120b): posibles sesgos heredados de esos profesores.
- El benchmark solo cubre tareas de módulo único; no se ha evaluado la generación de sistemas multi-crate, builds complejos ni integración con servicios de red externos, por lo que su comportamiento en proyectos reales de gran tamaño es desconocido.
- Riesgo de alucinación en APIs no presentes en los ejemplos de compilación: la validación con compilador no detecta errores conceptuales en código que compila pero implementa una funcionalidad incorrecta.
- No se reportan datos sobre idiomas naturales soportados, tool calling, agentes ni capacidades multimodales; no están demostradas para este adaptador.
- La licencia Apache-2.0 del adaptador no sustituye las obligaciones de la licencia del modelo base: google/gemma-4-26b-a4b-it se distribuye bajo sus propios términos y debe revisarse antes de uso comercial.
- No se ha validado la fusión del adaptador con vLLM/TGI en la información disponible, solo la carga con peft.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems-v2
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSystems-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
