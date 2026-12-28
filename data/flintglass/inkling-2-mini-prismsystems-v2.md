# flintglass/Inkling-2-Mini-PrismSystems-v2

## Resumen

Inkling-2-Mini-PrismSystems-v2 (Wave 52) es un adaptador PEFT LoRA publicado por el usuario flintglass sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de un ajuste fino orientado a tareas de sistemas y backend en cinco lenguajes: C++20, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python con FastAPI, con generación verificada por los compiladores oficiales de cada lenguaje.

El adaptador se entrenó sobre 10 000 tareas sintéticas filtradas por compilación en vivo procedentes de los corpus Apache-2.0 del propio autor (PrismCpp-Hard-Corpus, PrismGo-Hard-Corpus, PrismRust-Hard-Corpus, PrismTS-Hard-Corpus y PrismFastAPI-Hard-Corpus), generados con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). El objetivo es resolver el problema de generación de código que compila pero no pasa validadores estrictos: errores de warnings, de concurrencia, de comprobación de tipos o de tests de integración HTTP.

Es relevante porque reporta una mejora sustancial en pass@1 estricto sobre el base en las cinco categorías, con reducción media de tokens de salida del 42,6 %, y se distribuye íntegramente bajo Apache-2.0. El repositorio aloja solo el adaptador LoRA (1,5 GB); el autor publica además una versión GGUF Q4_K_M independiente de 16,28 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA, 1,5 GB en repo); base no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M en el repo derivado independiente (16,28 GB) |
| Idiomas soportados | No disponibles (especializado en interfaces de programación: C++20, Go, Rust, TypeScript, Python/FastAPI) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + GGUF en el repo derivado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA PEFT sobre el modelo thinkingmachines/Inkling-2-Mini. El autor no detalla el número de capas, dimensión oculta ni rango del LoRA; la documentación se centra en el procedimiento de entrenamiento y en la verificación. Se entrenó sobre 10 000 tareas verificadas por compilador en vivo y por sanitizers, repartidas entre los corpus Cpp, Go, Rust, TS y FastAPI. La selección de checkpoint se realizó exclusivamente sobre validación, con best_epoch=1 y sin regresiones reportadas en los cinco compiladores.

La innovación técnica clave es la validación estricta por oráculo de compilación: GCC g++ 11.4.0 con -std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all y -D_GLIBCXX_DEBUG; Go 1.23.4 con go vet y go test -race; Rust 1.84.0 con rustc --edition 2021 -D warnings y #![forbid(unsafe_code)]; TypeScript 5.7.2 con tsc --strict --noUncheckedIndexedAccess --noImplicitOverride y Node.js v22.12.0 --test; y FastAPI con TestClient(create_app()), Pydantic v2 y tests HTTP visibles y ocultos. No se reporta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de código en C++20, Go 1.23.4, Rust 1.84.0, TypeScript 5.7.2 y Python con FastAPI, sujeto a compilación estricta con warnings como errores y sanitizers.
- Razonamiento de sistemas y backend en tareas autocontenidas de un solo módulo, con APIs y lógica de concurrencia.
- Verificación orientada a errores: el ajuste reduce la tasa de respuestas que no compilan o fallan los tests.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües de idioma natural: no disponibles.
- Capacidad especial: entrenamiento alineado con salidas verificadas por compilador y con etiquetas think del modelo base (no se mencionan en la información proporcionada).
- Generación de salidas más concisas: reducción media del 42,6 % en tokens de salida frente al base.

## Casos de uso

- Generación de código C++20 en pipelines de CI: el adaptador produce módulos que deben compilar con -Werror, -fsanitize=undefined y _GLIBCXX_DEBUG, lo que reduce el coste de limpieza manual en revisiones de código.
- Escritura de microservicios FastAPI con validación Pydantic v2: útil para prototipar endpoints y tests HTTP visibles, con la salvedad de que solo cubre tareas de un módulo.
- Revisión y reparación de código Go concurrente: los tests con -race y go vet permiten usar el modelo para sugerir correcciones de data races en servicios de backend.
- Generación de módulos Rust seguros: gracias a la restricción #![forbid(unsafe_code)] y rustc -D warnings, encaja en repositorios que prohíben código inseguro y quieren warnings estrictos.
- Migración o reescritura de lógica entre lenguajes de sistemas (por ejemplo, una función de C++ a Rust o a TypeScript): el modelo está entrenado simultáneamente en los cinco lenguajes, con validación en cada uno.
- Asistencia a desarrolladores en entornos locales con llama.cpp u Ollama: la versión GGUF Q4_K_M permite inferencia offline sin servicio externo, útil para entornos con restricciones de red.
- Automatización de tests de backend: el ajuste apunta a tests y código que pasan las suites de prueba, reduciendo el tiempo hasta la primera compilación correcta.

## Benchmarks y rendimiento

Resultados retenidos (n=1000, misma base frente a adaptador):

| Lenguaje / oráculo | Corpus | n | Pass@1 base | Pass@1 adaptador | Delta | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| C++20 (g++ -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG) | PrismCpp-Hard-Corpus | 200 | 1,00 % | 56,50 % | +55,50 pts | 1799,7 -> 1126,1 |
| Go 1.23.4 (go vet + go test -race) | PrismGo-Hard-Corpus | 200 | 9,50 % | 85,50 % | +76,00 pts | 1757,7 -> 808,3 |
| Rust 1.84.0 (rustc -D warnings + forbid(unsafe_code)) | PrismRust-Hard-Corpus | 200 | 10,00 % | 53,50 % | +43,50 pts | 1772,9 -> 982,6 |
| TypeScript 5.7.2 (tsc --strict + Node 22 --test) | PrismTS-Hard-Corpus | 200 | 1,50 % | 62,00 % | +60,50 pts | 1797,4 -> 1169,4 |
| Python FastAPI (TestClient + Pydantic v2) | PrismFastAPI-Hard-Corpus | 200 | 1,50 % | 81,00 % | +79,50 pts | 1795,0 -> 1038,9 |
| Macro 5 lenguajes | — | 1000 | 4,70 % | 67,70 % | +63,00 pts | 1784,5 -> 1025,1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria del adaptador: 1,5 GB de pesos safetensors LoRA; requiere cargar el modelo base thinkingmachines/Inkling-2-Mini, cuyos parámetros totales no están disponibles.
- Versión GGUF Q4_K_M independiente: 16,28 GB, apta para llama.cpp y Ollama.
- VRAM estimada: no disponible para el base; para la versión GGUF Q4_K_M se puede inferir una huella en torno a 16-20 GB, aunque no se publica cifra oficial.
- GPU recomendadas: no disponibles. Con la variante Q4_K_M de 16,28 GB, una GPU consumer de 24 GB como la RTX 4090 es la candidata habitual; no hay confirmación del autor.
- Despliegue: PEFT + transformers para el adaptador, llama.cpp u Ollama para la versión GGUF. vLLM y TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoría. La información proporcionada solo incluye al modelo base thinkingmachines/Inkling-2-Mini como referencia, sin especificaciones de parámetros, contexto ni licencia de otros modelos.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|
| Inkling-2-Mini-PrismSystems-v2 | No disponible | No disponible | Apache-2.0 | Macro pass@1 67,70 % en 5 lenguajes |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | No disponible | Macro pass@1 4,70 % en el mismo conjunto |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse sobre corpus sintéticos, el adaptador puede reproducir los sesgos de distribución de los profesores (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b).
- Riesgo de alucinación: no se mide de forma general; el entrenamiento con verificación por compilador reduce el riesgo de código no funcional, pero no de explicaciones.
- Alcance del benchmark: solo tareas autónomas de un módulo por lenguaje. Las construcciones multi-crate, multi-unidad de traducción y los servicios de red externos quedan fuera del alcance.
- Recomendación de contexto: no publicada; no se debe asumir ventana larga sin consultar el modelo base.
- Idiomas de lenguaje natural: no declarados; el uso está orientado a código y documentación técnica.
- Licencia: Apache-2.0 tanto en el adaptador como en los corpus de entrenamiento, lo que permite uso comercial sin restricciones adicionales.
- Uso en producción: el resultado pass@1 del 53,5 % en Rust y del 56,5 % en C++20 significa que una parte importante de las salidas aún requiere revisión humana o reintento; no se recomienda sustituir el control humano en pipelines críticos.
- El modelo base debe obtenerse por separado; este repositorio no contiene pesos completos del base.

## Enlaces

- Adaptador LoRA: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSystems-v2
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSystems-v2-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Corpus C++: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Corpus Go: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Corpus Rust: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Corpus TypeScript: https://huggingface.co/datasets/flintglass/PrismTS-Hard-Corpus
- Corpus FastAPI: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
